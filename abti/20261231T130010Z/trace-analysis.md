# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "gcastarter", "benchmark_version": "V4.5.106-GCA-Starter", "duration_override_s": null, "duration_s_per_game": 300.0, "games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "headless": true, "model": "qwen4-35b-a3b-compact", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "20261231T130010Z_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.05614810072556552, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.05614810072556552, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "historical_context", "compatible": false, "reference": "V4.5.13-GCA-Starter"}, {"classification": "historical_context", "compatible": false, "reference": "V3.3.121-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 72651, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 16972, "http_requests": 29, "model_calls": 29, "prompt_tokens": 232459}, "bytes_written": 150412226, "dropped": 0, "dropped_essential": 0, "events": 14394, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00013789883814752102, "instrumentation_overhead_s": 3.7636101527605206, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 1.0063023683615029, "total_instrumentation_overhead_s": 3.7636101527605206, "trace_bytes": 150412226, "trace_writer": {"bytes_written": 150412226, "dropped": 0, "dropped_essential": 0, "events": 14394, "flush_complete": true, "flush_duration_s": 0.00013789883814752102, "instrumentation_overhead_s": 3.7636101527605206, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 1.0063023683615029, "total_instrumentation_overhead_s": 3.7636101527605206, "trace_bytes": 150412226, "write_errors": 0, "writer_busy_s": 2.4817252517677844, "writer_terminated": true, "written": 14394}, "write_errors": 0, "writer_busy_s": 2.4817252517677844, "writer_terminated": true, "written": 14394}, {"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 14790, "http_requests": 29, "model_calls": 29, "prompt_tokens": 287261}, "bytes_written": 34504284, "dropped": 0, "dropped_essential": 0, "events": 16609, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00010822410695254803, "instrumentation_overhead_s": 1.444926043273881, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.45492865703999996, "total_instrumentation_overhead_s": 1.444926043273881, "trace_bytes": 34504284, "trace_writer": {"bytes_written": 34504284, "dropped": 0, "dropped_essential": 0, "events": 16609, "flush_complete": true, "flush_duration_s": 0.00010822410695254803, "instrumentation_overhead_s": 1.444926043273881, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.45492865703999996, "total_instrumentation_overhead_s": 1.444926043273881, "trace_bytes": 34504284, "write_errors": 0, "writer_busy_s": 5.3302569994702935, "writer_terminated": true, "written": 16609}, "write_errors": 0, "writer_busy_s": 5.3302569994702935, "writer_terminated": true, "written": 16609}, {"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 13318, "http_requests": 29, "model_calls": 29, "prompt_tokens": 274343}, "bytes_written": 81943813, "dropped": 0, "dropped_essential": 0, "events": 14458, "finalized": true, "flush_complete": true, "flush_duration_s": 0.000151944812387228, "instrumentation_overhead_s": 2.8205796799156815, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 12, "saturation": 0, "serialization_s": 0.6911479418631643, "total_instrumentation_overhead_s": 2.8205796799156815, "trace_bytes": 81943813, "trace_writer": {"bytes_written": 81943813, "dropped": 0, "dropped_essential": 0, "events": 14458, "flush_complete": true, "flush_duration_s": 0.000151944812387228, "instrumentation_overhead_s": 2.8205796799156815, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 12, "saturation": 0, "serialization_s": 0.6911479418631643, "total_instrumentation_overhead_s": 2.8205796799156815, "trace_bytes": 81943813, "write_errors": 0, "writer_busy_s": 3.68431975110434, "writer_terminated": true, "written": 14458}, "write_errors": 0, "writer_busy_s": 3.68431975110434, "writer_terminated": true, "written": 14458}, {"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 8197, "http_requests": 29, "model_calls": 29, "prompt_tokens": 98086}, "bytes_written": 74759869, "dropped": 0, "dropped_essential": 0, "events": 26405, "finalized": true, "flush_complete": true, "flush_duration_s": 9.499909356236458e-05, "instrumentation_overhead_s": 1.7269296532031149, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.6198050321545452, "total_instrumentation_overhead_s": 1.7269296532031149, "trace_bytes": 74759869, "trace_writer": {"bytes_written": 74759869, "dropped": 0, "dropped_essential": 0, "events": 26405, "flush_complete": true, "flush_duration_s": 9.499909356236458e-05, "instrumentation_overhead_s": 1.7269296532031149, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.6198050321545452, "total_instrumentation_overhead_s": 1.7269296532031149, "trace_bytes": 74759869, "write_errors": 0, "writer_busy_s": 1.8374030294362456, "writer_terminated": true, "written": 26405}, "write_errors": 0, "writer_busy_s": 1.8374030294362456, "writer_terminated": true, "written": 26405}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3884, "mean_s": 0.05528, "p95_s": 0.0771, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1744, "mean_s": 0.049453550350794635, "p95_s": 0.06930092605762184, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3884, "mean_s": 0.171157, "p95_s": 0.2522, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 2040, "trace_errors": 2040}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `441f08d7dd524ba0bc41385e483ea73d` at `1.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `bc5fe985ccb54968bdeee6f343883f73` at `2.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `34392b40109146d485c7e59964496cd2` at `3.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `687e422b0ffb4780a1276ce0c994272a` at `3.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e98d28f51d0642399e250fcf775dc60e` at `16.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `fe21b1d0bce6402da58b233734594e7d` at `16.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6ab2f6eff8574d4387eb92b2b011b6a1` at `17.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d63703b0df3d4922bc6294a9e899c5c5` at `17.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `2831af4091674a57b995362efecaca04` at `18.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `30c71df3dccc4e16a476d64a2f91a71b` at `18.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `661615b55aa247ad94e02b018c551de5` at `18.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `fb8356730dd4488784e8faa5fbec9f95` at `19.2s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 116, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 116, "successful_responses": 116, "valid_empty_actions": 0, "valid_empty_requests": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 116, "responses": 116, "unmatched": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 92, "lifecycle_owner_samples": 92, "lifecycle_samples": 92, "recovery": null}, "blarglike": {"decision_count": 70, "lifecycle_owner_samples": 70, "lifecycle_samples": 70, "recovery": null}, "cavebots": {"decision_count": 83, "lifecycle_owner_samples": 83, "lifecycle_samples": 83, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_owner_samples": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 4, "samples": [{"completed_actions": 53, "delta": -20, "effective_actions": 33, "game": "asteroid_capitalist", "issue": "effective action total differs from traced completed actions"}, {"completed_actions": 53, "game": "asteroid_capitalist", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 39}, {"completed_actions": 47, "delta": -39, "effective_actions": 8, "game": "cavebots", "issue": "effective action total differs from traced completed actions"}, {"completed_actions": 47, "game": "cavebots", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 36}]}, "asteroid_capitalist": {"completed_actions": 53, "completed_execution_ids": {"count": 33, "samples": ["0c77f6e5dded4863bf8921eb88b8edea", "0ee3f41b67fb48f68dcd3225debfff3d", "1565b5a05e2244549bba4d8230b036d6", "2b76edea14b64f56b223de88154a90e0", "308f8e8ca3b14fb1b9556712428264a5"]}, "completed_programs": 33, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 39, "cpu_suppressed_by_lifecycle": 39, "dispatched_actions": 39, "effective_actions": 33, "effective_minus_traced_completed": -20, "physical_execution_ids": {"count": 39, "samples": ["0c77f6e5dded4863bf8921eb88b8edea", "0ee3f41b67fb48f68dcd3225debfff3d", "1565b5a05e2244549bba4d8230b036d6", "2b76edea14b64f56b223de88154a90e0", "308f8e8ca3b14fb1b9556712428264a5"]}, "physical_inputs": 62, "selected_action_decisions": 39, "selected_decisions": 92, "selected_execution_ids": {"count": 39, "samples": ["0c77f6e5dded4863bf8921eb88b8edea", "0ee3f41b67fb48f68dcd3225debfff3d", "1565b5a05e2244549bba4d8230b036d6", "2b76edea14b64f56b223de88154a90e0", "308f8e8ca3b14fb1b9556712428264a5"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}, "blarglike": {"completed_actions": 34, "completed_execution_ids": {"count": 34, "samples": ["0414fe505aa4452e94ff5b76b9732ba0", "0705cd9a2f25417ba2f0735e0fba97c3", "0e8559392484486ead7746908fca53cb", "10fc584dd09541c3ba837725c3f3681c", "19ca002707a342789e21e1cb4ede5d67"]}, "completed_programs": 34, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 36, "cpu_suppressed_by_lifecycle": 36, "dispatched_actions": 36, "effective_actions": 34, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 36, "samples": ["0414fe505aa4452e94ff5b76b9732ba0", "0705cd9a2f25417ba2f0735e0fba97c3", "0e8559392484486ead7746908fca53cb", "10fc584dd09541c3ba837725c3f3681c", "19ca002707a342789e21e1cb4ede5d67"]}, "physical_inputs": 36, "selected_action_decisions": 36, "selected_decisions": 70, "selected_execution_ids": {"count": 36, "samples": ["0414fe505aa4452e94ff5b76b9732ba0", "0705cd9a2f25417ba2f0735e0fba97c3", "0e8559392484486ead7746908fca53cb", "10fc584dd09541c3ba837725c3f3681c", "19ca002707a342789e21e1cb4ede5d67"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}, "cavebots": {"completed_actions": 47, "completed_execution_ids": {"count": 8, "samples": ["3177b78e8611441f95eed7ec78466901", "458a1414e43f429cb0ec8bbe6a6a41a6", "47757048ef994c3fae8b86cfdc71cc75", "50a56b2f2f0b433ea036367d768029f0", "7210d41f572945568615d696d4ac884a"]}, "completed_programs": 8, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 36, "cpu_suppressed_by_lifecycle": 36, "dispatched_actions": 36, "effective_actions": 8, "effective_minus_traced_completed": -39, "physical_execution_ids": {"count": 36, "samples": ["01d2c4c38d57411fb0ecca811eb23a2c", "069d4ab375b343909ca1994edf399852", "1995fd9f8dec49c1a03d5c69de0e3fbe", "1f10e88f2238483e8ef33d8d59ef043b", "1f5279f3b96847518b7e2588b10c9352"]}, "physical_inputs": 36, "selected_action_decisions": 36, "selected_decisions": 83, "selected_execution_ids": {"count": 36, "samples": ["01d2c4c38d57411fb0ecca811eb23a2c", "069d4ab375b343909ca1994edf399852", "1995fd9f8dec49c1a03d5c69de0e3fbe", "1f10e88f2238483e8ef33d8d59ef043b", "1f5279f3b96847518b7e2588b10c9352"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}, "off_line": {"completed_actions": 749, "completed_execution_ids": {"count": 749, "samples": ["00143471ca634ef0b1c2627071d8cf6f", "007b5bc9aecd42f999eed29c3c1673c9", "01101eca04c249b0beb90b84688cef14", "011d1e1d585143a78d8a80402c6d934c", "0166e91cca5c40e8bdb28d3445608b2a"]}, "completed_programs": 749, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 750, "cpu_suppressed_by_lifecycle": 750, "dispatched_actions": 749, "effective_actions": 749, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 749, "samples": ["00143471ca634ef0b1c2627071d8cf6f", "007b5bc9aecd42f999eed29c3c1673c9", "01101eca04c249b0beb90b84688cef14", "011d1e1d585143a78d8a80402c6d934c", "0166e91cca5c40e8bdb28d3445608b2a"]}, "physical_inputs": 1383, "selected_action_decisions": 750, "selected_decisions": 1499, "selected_execution_ids": {"count": 750, "samples": ["00143471ca634ef0b1c2627071d8cf6f", "007b5bc9aecd42f999eed29c3c1673c9", "01101eca04c249b0beb90b84688cef14", "011d1e1d585143a78d8a80402c6d934c", "0166e91cca5c40e8bdb28d3445608b2a"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 824, "interrupted": 2, "started": 827}, "terminal_executions": 824}`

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
Value: `{"deadline_comparisons": 0, "games": {"asteroid_capitalist": {"count": 29, "median_s": 5.6061749930959195, "p95_s": 6.762298493878916}, "blarglike": {"count": 29, "median_s": 4.221785268979147, "p95_s": 6.2025887169875205}, "cavebots": {"count": 29, "median_s": 4.410957671934739, "p95_s": 5.66515214019455}, "off_line": {"count": 29, "median_s": 1.198786434950307, "p95_s": 2.5287443429697305}}, "outliers": 0, "threshold_s": null}`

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
Value: `{"asteroid_capitalist": {"fraction": 0.013561741613133477, "lifecycle_s": 280.2, "observed_s": 3.8}, "blarglike": {"fraction": 0.04878048780487805, "lifecycle_s": 16.4, "observed_s": 0.7999999999999999}, "cavebots": {"fraction": 0.003813882532418002, "lifecycle_s": 262.2, "observed_s": 1.0}, "off_line": {"fraction": 0.0013351134846461949, "lifecycle_s": 299.59999999999997, "observed_s": 0.39999999999999997}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 280.2, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 16.4, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 262.2, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.59999999999997, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"20261231T130010Z_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261231T130010Z_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261231T130010Z_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261231T130010Z_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 1744 | 85.423 | 0.049453550350794635 / 0.06930092605762184 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 116 | 5.682 | 3.8370963761960315 / 6.329158812062815 | 116 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 116 (100.0%) |

Physical execution owners (from confirmed action feedback): {"gamescaling": 36}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 92 | 0.06343497580129896 / 0.14738355088047683 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 29 | 5.221118805054896 / 6.762298493878916 | 29 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 29 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/29 | 0.0% | no accepted, applicable guidance influence record (29) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 64 | 0 / 0 | 43 | 0 | 0.0 | 0 |
| 30.0–60.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 60.0–90.0 | 10 | 0 / 0 | 7 | 0 | 0.0 | 0 |
| 90.0–120.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 120.0–150.0 | 7 | 0 / 0 | 4 | 0 | 0.0 | 0 |
| 150.0–180.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 180.0–210.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 210.0–240.0 | 8 | 0 / 0 | 7 | 0 | 0.0 | 0 |
| 240.0–270.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 270.0–300.0 | 3 | 0 / 0 | 1 | 0 | 0.0 | 0 |
| 300.0–300.3391588390805 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `779e0563fc5e4062aba953b66adaa494` |
| 1.8 | 0 | 0 | 0.0 | 0 | `bdaa26dfea0e486a965f2de21b717e88` |
| 2.8 | 0 | 0 | 0.0 | 0 | `c66d178b438f470fbf2cbd7a0cac2194` |
| 4.4 | 0 | 0 | 0.0 | 0 | `13804c48f67c4dd7bc539028afb9aae4` |
| 5.4 | 0 | 0 | 0.0 | 0 | `941a0c467cb146f0a761d39753f4a253` |
| 6.4 | 0 | 0 | 0.0 | 0 | `931c036db1174601aaaf09ffc5b98da9` |
| 7.4 | 0 | 0 | 0.0 | 0 | `6f4105a3a6d041c186870c75f4bb3425` |
| 8.4 | 0 | 0 | 0.0 | 0 | `47b321ca06a44c6d90e94cf920648328` |
| 9.4 | 0 | 0 | 0.0 | 0 | `a2e96124343b4807b1d0b1847018f787` |
| 10.4 | 0 | 0 | 0.0 | 0 | `8838368c5c0b4e4b91101493a2fd4f5c` |
| 11.4 | 0 | 0 | 0.0 | 0 | `a7491f3cd3b14b408fa1e4a903794191` |
| 12.4 | 0 | 0 | 0.0 | 0 | `713744e7f2b54f4aa9215efb18aae9bb` |
| 13.4 | 0 | 0 | 0.0 | 0 | `db0024019b6e49c9ada78215a8b3babf` |
| 14.4 | 0 | 0 | 0.0 | 0 | `d7c7e796362a4a119ad51eccc54d5189` |
| 15.4 | 0 | 0 | 0.0 | 0 | `d68eb5bd768f44a582c4c59c5debc971` |
| 17.2 | 0 | 0 | 0.0 | 0 | `39034d22ba8b495eadca9c7b0e14c461` |
| 19.2 | 0 | 0 | 0.0 | 0 | `9a946d2a0267401abbbfd2a7f4eaa722` |
| 21.2 | 0 | 0 | 0.0 | 0 | `985dc3500b1449b68d5db3e710478b83` |
| 23.2 | 0 | 0 | 0.0 | 0 | `6711854887604b3ab13c23031f7321dc` |
| 25.2 | 0 | 0 | 0.0 | 0 | `aab11df089394d44b1fc0bf7f7f3d290` |
| 27.0 | 0 | 0 | 0.0 | 0 | `bb110933661045498221ebb9b43f877e` |
| 29.0 | 0 | 0 | 0.0 | 0 | `9932af59c701413bb6a4229c0d36a1a3` |
| 31.0 | 0 | 0 | 0.0 | 0 | `a923117144264d70a5951781a3cf7007` |
| 33.0 | 0 | 0 | 0.0 | 0 | `712bd86a9c65428ea68883e9925c64f3` |
| 35.0 | 0 | 0 | 0.0 | 0 | `53ddf12c04734e5b83f8d3be3d570d78` |
| 37.0 | 0 | 0 | 0.0 | 0 | `3f78dffad7e04f59ad7eda4264504599` |
| 39.0 | 0 | 0 | 0.0 | 0 | `8a77cd26f9be498fb9f6ff73a6a91a8f` |
| 41.0 | 0 | 0 | 0.0 | 0 | `1e42cbf3056b4b9a93bea17eb33ab5e7` |
| 43.0 | 0 | 0 | 0.0 | 0 | `a7cd42e68dd144d6b8eaa80433de01f2` |
| 45.0 | 0 | 0 | 0.0 | 0 | `76c987f7e1d9420e94b393c9137a3d0c` |
| 47.0 | 0 | 0 | 0.0 | 0 | `ea8fab283eeb47049cf6006bb4bdaa41` |
| 48.8 | 0 | 0 | 0.0 | 0 | `16fc9a8e0e50472db23aaf535daad21f` |
| 51.0 | 0 | 0 | 0.0 | 0 | `ffd8a928d42947ba9c3f84d0969e1a78` |
| 53.0 | 0 | 0 | 0.0 | 0 | `d64736857d304045941c451e0e871bf2` |
| 55.0 | 0 | 0 | 0.0 | 0 | `5951193f10144fb0b0959fb04f12eae9` |
| 56.8 | 0 | 0 | 0.0 | 0 | `147d09950dd945388f033f7894a80bc8` |
| 58.8 | 0 | 0 | 0.0 | 0 | `8388fe791ad24b0b8b2639ecbeb23fc4` |
| 60.8 | 0 | 0 | 0.0 | 0 | `ced29f76d648472a9a335042e32776c8` |
| 62.8 | 0 | 0 | 0.0 | 0 | `2ba520502fae4a789a65d0a48390b284` |
| 64.8 | 0 | 0 | 0.0 | 0 | `3bea76301ac94efa92a46172c5e98b8c` |
| 66.8 | 0 | 0 | 0.0 | 0 | `b2029e91a0e4437f840fd8aa44adfda5` |
| 68.8 | 0 | 0 | 0.0 | 0 | `5a599c8d45b54d21abc37ddbb2cb14e2` |
| 70.2 | 0 | 0 | 0.0 | 0 | `6cb2c89babb74de8b287cb8f0110d739` |
| 71.6 | 0 | 0 | 0.0 | 0 | `ee87a642002b4515ac686120b73a5fa8` |
| 73.8 | 0 | 0 | 0.0 | 0 | `619113437d9c4479be8b6deb273e9f32` |
| 75.6 | 0 | 0 | 0.0 | 0 | `26c2201cc3bc4aa09f6f3eb880cfd354` |
| 77.6 | 0 | 0 | 0.0 | 0 | `ea978ec556064600ac47fc1643383eeb` |
| 79.6 | 0 | 0 | 0.0 | 0 | `575a846922624681b48c921b2b6f1f26` |
| 81.6 | 0 | 0 | 0.0 | 0 | `4558775fe2b2498ab5c93192f5f5b545` |
| 83.6 | 0 | 0 | 0.0 | 0 | `68cbaa1e33e74fba8e32b7dd75d7f358` |
| 85.6 | 0 | 0 | 0.0 | 0 | `0eb920237a3149f799b174c8dc35f431` |
| 87.6 | 0 | 0 | 0.0 | 0 | `8c29ab09c3f741779cd9d54776ad9460` |
| 89.6 | 0 | 0 | 0.0 | 0 | `d29d047d7b5d44fda0e89b8985b99489` |
| 91.6 | 0 | 0 | 0.0 | 0 | `4a0e2f9fd26c41d3bbab9e5341f62fe9` |
| 93.6 | 0 | 0 | 0.0 | 0 | `ba59557887264728b061e4ac09894f4d` |
| 95.6 | 0 | 0 | 0.0 | 0 | `fb61cbe289ff42a59b974adec62f8227` |
| 97.4 | 0 | 0 | 0.0 | 0 | `d32d3458b4e34f2a81f6d368beefadde` |
| 99.4 | 0 | 0 | 0.0 | 0 | `e78ac09544fe47ee8fb346c49d1e39d3` |
| 101.4 | 0 | 0 | 0.0 | 0 | `8a0829e51390489e825a970667514aa1` |
| 103.4 | 0 | 0 | 0.0 | 0 | `de18bf6676394b4fba1f53464a513a47` |
| 105.4 | 0 | 0 | 0.0 | 0 | `843e6e90f52f43b198bd6a741653b455` |
| 107.4 | 0 | 0 | 0.0 | 0 | `b3b5f5301c664a32bbe5e4285f7f10f3` |
| 109.2 | 0 | 0 | 0.0 | 0 | `0e89daac855846eda552bfd3ad753d9c` |
| 111.2 | 0 | 0 | 0.0 | 0 | `6ce5170fa61945cfb12cd3228218da39` |
| 113.2 | 0 | 0 | 0.0 | 0 | `86ee76aa88c54cb69220478c1e97e383` |
| 115.0 | 0 | 0 | 0.0 | 0 | `7871415c14664f238297b1bf5ce848cd` |
| 117.0 | 0 | 0 | 0.0 | 0 | `e295eedef6ed4552beea24df2163a79b` |
| 118.8 | 0 | 0 | 0.0 | 0 | `d062890b8f1643ba88fb1b62654ebbbc` |
| 120.8 | 0 | 0 | 0.0 | 0 | `34727699bb5c4431b2c0ba0f0d9c0c13` |
| 122.8 | 0 | 0 | 0.0 | 0 | `4addf2d2ad1c4eee8e7a8dc5241dea23` |
| 124.8 | 0 | 0 | 0.0 | 0 | `6cab321539dd4b6c9ad89c8a0acf373d` |
| 126.8 | 0 | 0 | 0.0 | 0 | `74dae1fc38bf4ae5b663e70805ad821b` |
| 128.6 | 0 | 0 | 0.0 | 0 | `9cc25164b3444dfebb5e7273d3592756` |
| 130.6 | 0 | 0 | 0.0 | 0 | `57d77ccaba184478a492f731140657f0` |
| 132.6 | 0 | 0 | 0.0 | 0 | `6c482f081d9e4ae3b9ccb8fb0a037bd9` |
| 134.6 | 0 | 0 | 0.0 | 0 | `7b9385d2dda146b6b4b6ec821ce360fd` |
| 136.4 | 0 | 0 | 0.0 | 0 | `766c0e7332794b52b47d6f9483ea8901` |
| 138.0 | 0 | 0 | 0.0 | 0 | `0e27f3d4f4fc498e89e090f518048179` |
| 140.0 | 0 | 0 | 0.0 | 0 | `16ddc166e26e4a09b6430ec291b63de8` |
| 141.8 | 0 | 0 | 0.0 | 0 | `e51571e520634513bed4e2d120fc938b` |
| 143.8 | 0 | 0 | 0.0 | 0 | `a18c9aa9a2024742a7db255d1f1b0a79` |
| 145.6 | 0 | 0 | 0.0 | 0 | `98d0508620b04f8195c67efff733a52d` |
| 147.6 | 0 | 0 | 0.0 | 0 | `40afed6927dd4c5e8adb050992ac12da` |
| 149.6 | 0 | 0 | 0.0 | 0 | `d9b74e91d62845819d15aa530dfdb01d` |
| 151.6 | 0 | 0 | 0.0 | 0 | `c88b3a826ab84e5cac91e0ef77e57274` |
| 153.6 | 0 | 0 | 0.0 | 0 | `75f9a962861c4fb6b8f493705e0221a7` |
| 155.6 | 0 | 0 | 0.0 | 0 | `4739e46e458e4bbe991fea043b4dde72` |
| 157.6 | 0 | 0 | 0.0 | 0 | `f18232c5bdbe4ee784024ba4670c7690` |
| 159.4 | 0 | 0 | 0.0 | 0 | `02f8fa3f69bb4587a1ea4cf09a33974d` |
| 161.4 | 0 | 0 | 0.0 | 0 | `a5f7dd8393c54cb087fa612cc40fff94` |
| 163.4 | 0 | 0 | 0.0 | 0 | `427044f90d994fdf85c6d436f8f5f5a9` |
| 165.4 | 0 | 0 | 0.0 | 0 | `de053012ef40426b8c1b8d3020fa49e9` |
| 167.4 | 0 | 0 | 0.0 | 0 | `ec6ea889452348e1975cd7ac454b3ced` |
| 169.2 | 0 | 0 | 0.0 | 0 | `36176cc7646d41b09d340138dcb6ddce` |
| 171.2 | 0 | 0 | 0.0 | 0 | `6c57293834324b48a25fd9ed03dcb5b4` |
| 173.2 | 0 | 0 | 0.0 | 0 | `0613271af62e4dd9b5b0c315692942b5` |
| 175.2 | 0 | 0 | 0.0 | 0 | `b524111471404c11b1e1ed84aebc2c1c` |
| 176.8 | 0 | 0 | 0.0 | 0 | `23522ed335214c7fbd534d5d7858aa61` |
| 178.6 | 0 | 0 | 0.0 | 0 | `0726574386dd40ffbddbeb75b5f3f9cf` |
| 180.6 | 0 | 0 | 0.0 | 0 | `603212690e3942afbf62af23f4b00cfd` |
| 182.6 | 0 | 0 | 0.0 | 0 | `528bb0838241402493e1829ae8a5f5bb` |
| 184.6 | 0 | 0 | 0.0 | 0 | `8d3261a444174de08c5491d4d2027caf` |
| 186.4 | 0 | 0 | 0.0 | 0 | `0b16a4756e004e829296900c413fe528` |
| 188.4 | 0 | 0 | 0.0 | 0 | `f2e7762bf9594a3781ebed8b88c2a42b` |
| 190.4 | 0 | 0 | 0.0 | 0 | `47b10e5ec354454fa87421d3202d78f0` |
| 192.4 | 0 | 0 | 0.0 | 0 | `649de6d75ea04b88bd7f43ebe77b2b71` |
| 194.4 | 0 | 0 | 0.0 | 0 | `58a238b9680d4d4bbf7cf4e309d08632` |
| 196.4 | 0 | 0 | 0.0 | 0 | `adcbf6d99113466b941ab9776a2dea72` |
| 198.2 | 0 | 0 | 0.0 | 0 | `553ec596f2614ad68503746a142063ba` |
| 200.2 | 0 | 0 | 0.0 | 0 | `432660feb0ca41a3bb746d7fd4181b14` |
| 202.2 | 0 | 0 | 0.0 | 0 | `5b42760236b94296bea7a1f55a8f9768` |
| 204.2 | 0 | 0 | 0.0 | 0 | `7d74374eee2b469b9015743aabdd86a0` |
| 206.2 | 0 | 0 | 0.0 | 0 | `e1107edd496b4f0daa508ebfb3296806` |
| 208.2 | 0 | 0 | 0.0 | 0 | `abb5e3dcf39b43338d8a9cb7a41822d2` |
| 210.0 | 0 | 0 | 0.0 | 0 | `7eccf30aff0e4dc2921b64692c87515c` |
| 212.0 | 0 | 0 | 0.0 | 0 | `6a2b4cc1a7564b5d8381885bedd3ca21` |
| 213.4 | 0 | 0 | 0.0 | 0 | `7240ad321a654583ad15c883e5e0890b` |
| 215.4 | 0 | 0 | 0.0 | 0 | `7f3a6fe8d8d0474ebc54203171e2d63c` |
| 217.4 | 0 | 0 | 0.0 | 0 | `23b45670ff904fce85ff51736ae2262f` |
| 219.2 | 0 | 0 | 0.0 | 0 | `0404a36b79344cea83011130304277e5` |
| 221.2 | 0 | 0 | 0.0 | 0 | `f1d5a13cc09941328d9d9e4d19d5926a` |
| 223.2 | 0 | 0 | 0.0 | 0 | `75405cfc7e8a4614ae743a11f72908dc` |
| 225.2 | 0 | 0 | 0.0 | 0 | `fa346d449bcc465c994b0afd43c51692` |
| 227.0 | 0 | 0 | 0.0 | 0 | `2890c3940c1049b98eff71867b3bea08` |
| 229.0 | 0 | 0 | 0.0 | 0 | `d9076cec9567417eb7443631428b06a0` |
| 231.0 | 0 | 0 | 0.0 | 0 | `4611ad2dedce44d3967e3143620c61b7` |
| 233.0 | 0 | 0 | 0.0 | 0 | `3a3389ddf3464be29a5ac8dcd1d0b0dc` |
| 235.0 | 0 | 0 | 0.0 | 0 | `f293e2efa9e4417688df463cb73aaf44` |
| 237.0 | 0 | 0 | 0.0 | 0 | `e242c77f42ad40da9dabe2389d3ae0d9` |
| 239.0 | 0 | 0 | 0.0 | 0 | `0e9c13847e2c4e659a7fabf4e56b0bba` |
| 241.0 | 0 | 0 | 0.0 | 0 | `fac086c4ed5d43c0a5e173ef53bdae55` |
| 243.0 | 0 | 0 | 0.0 | 0 | `099109ff887347cbb0ab80b7e4366f64` |
| 245.0 | 0 | 0 | 0.0 | 0 | `dd9e32a031b346c099856c9e4bd64d23` |
| 247.0 | 0 | 0 | 0.0 | 0 | `cc9b74acbfbc4c23a54393305a56c105` |
| 248.8 | 0 | 0 | 0.0 | 0 | `22ef4911893e4d49abc242be8277e886` |
| 250.8 | 0 | 0 | 0.0 | 0 | `f3a397edef3547838a7c7c975d115e3a` |
| 252.8 | 0 | 0 | 0.0 | 0 | `10bfb4797c104da2bf99a03bcc599cd0` |
| 254.8 | 0 | 0 | 0.0 | 0 | `8252f2728ba5412289e7de2d37edb3f0` |
| 256.8 | 0 | 0 | 0.0 | 0 | `443078a455bd4f20aafe6e90ba6dfbd4` |
| 258.8 | 0 | 0 | 0.0 | 0 | `fb1c3499a5734e3bb1e21709bc6eb225` |
| 260.8 | 0 | 0 | 0.0 | 0 | `c8880f0ce89945da831f3f32491fd452` |
| 262.8 | 0 | 0 | 0.0 | 0 | `6fa9fa192c7641cea7d1a8489bd7ca8b` |
| 264.8 | 0 | 0 | 0.0 | 0 | `c52e7f9f362141389993df07caf2136a` |
| 266.6 | 0 | 0 | 0.0 | 0 | `00582471d61c4c40ba4c6aabc35b823f` |
| 268.6 | 0 | 0 | 0.0 | 0 | `e82aae591c564662b81c60be477f5d3d` |
| 270.6 | 0 | 0 | 0.0 | 0 | `7752967ab00343c4af56ff84d5873b2b` |
| 272.6 | 0 | 0 | 0.0 | 0 | `b1e4373ed74a4ab79120fee1bb570ec2` |
| 274.6 | 0 | 0 | 0.0 | 0 | `99a5689a75d644e494d83e09cfe8238f` |
| 276.6 | 0 | 0 | 0.0 | 0 | `4c94ffebc83d4772bbe5052438bebd79` |
| 278.6 | 0 | 0 | 0.0 | 0 | `6017b31579a548caa3800adb43238cf2` |
| 280.4 | 0 | 0 | 0.0 | 0 | `08c1d23cf80046868245477cd8f0cd93` |
| 282.6 | 0 | 0 | 0.0 | 0 | `9d335fdf35b24b928925bfe139817128` |
| 284.6 | 0 | 0 | 0.0 | 0 | `182426cad04a4069b6666a8bea7eb82c` |
| 286.6 | 0 | 0 | 0.0 | 0 | `fb3bb897d3964cc185dfa74786f36c18` |
| 288.6 | 0 | 0 | 0.0 | 0 | `f435ce35738441b1afd5d738a776153b` |
| 290.6 | 0 | 0 | 0.0 | 0 | `d235ca4e8fa64d689f83806bc5158f08` |
| 292.6 | 0 | 0 | 0.0 | 0 | `5872610368f247ba8c6f340ffb6f2f32` |
| 294.4 | 0 | 0 | 0.0 | 0 | `eadb09bfb342448882ee2f207f57c6e6` |
| 296.4 | 0 | 0 | 0.0 | 0 | `df106a0b822042cca91d60b955d30460` |
| 298.2 | 0 | 0 | 0.0 | 0 | `0566aeb8361148ff9966faa12c90e505` |
| 300.0 | 0 | 0 | 0.0 | 0 | `4b38952d3f074b759803a86862dc0c08` |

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
- **Strategic LLM:** insufficient_outcome_evidence=29

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 70 | 0.058641532326250204 / 0.08772839512676 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 29 | 4.141543685442543 / 6.2025887169875205 | 29 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 29 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/29 | 0.0% | no accepted, applicable guidance influence record (29) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 70 | 0 / 0 | 36 | 0 | 1.0 | 0 |
| 30.0–60.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 60.0–90.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 90.0–120.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 120.0–150.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 150.0–180.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 180.0–210.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 210.0–240.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 240.0–270.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 270.0–300.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 300.0–324.05525639583357 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `ad2ce49c230f4ad0ade830e8a4f77d91` |
| 1.4 | 0 | 0 | 0.0 | 0 | `549506b6fc42412087f77ab0b9d03705` |
| 2.4 | 1 | 1 | 0.0 | 1 | `969cd0690a534c01a46b062279f36886` |
| 3.4 | 1 | 1 | 0.0 | 0 | `9cb309ad3273482291789134594a9caf` |
| 4.4 | 1 | 1 | 0.0 | 0 | `0582a0ddca7d4c868b2556c6a9a83e50` |
| 5.4 | 1 | 1 | 0.0 | 0 | `d6b2c66bbfeb47aa92ad9a873e27176e` |
| 6.4 | 1 | 1 | 0.0 | 0 | `d633b74987174e54a29ce3a487430697` |
| 7.4 | 1 | 1 | 0.0 | 0 | `c2afc306b9754ce5851db4bc01b47703` |
| 8.4 | 1 | 1 | 0.0 | 0 | `b8059257f34b47c3a8631d249368e77c` |
| 9.6 | 1 | 1 | 0.0 | 0 | `87d637fd9ed048d7ab3f6bfcbcd1ab84` |
| 10.6 | 1 | 1 | 0.0 | 0 | `431f002d43bc4f84a95632e9b185a961` |
| 11.8 | 1 | 1 | 0.0 | 0 | `27630dd92277484cb51449c42cb057d1` |
| 12.8 | 1 | 1 | 0.0 | 0 | `d60dfae4a59648bcb8f606f0312d4c32` |
| 13.8 | 1 | 1 | 0.0 | 0 | `4f61fc00332e4bfcb72b5d91f8c49c2d` |
| 15.0 | 1 | 1 | 0.0 | 0 | `606cff726ee340c99a03a79bada23584` |
| 17.0 | 1 | 1 | 0.0 | 0 | `c16aaa7f529e4e719061efa1c92862d1` |
| 19.0 | 1 | 1 | 0.0 | 0 | `03c619a13adb49039aa4d662af240fb4` |
| 21.0 | 1 | 1 | 0.0 | 0 | `673689d4944445f6b5873830541c69ba` |
| 23.0 | 1 | 1 | 0.0 | 0 | `9deb21b68fee40638b1c105d6f3ca085` |
| 25.0 | 1 | 1 | 0.0 | 0 | `c606a056661243c3bae3d7ffaf07316e` |
| 27.0 | 1 | 1 | 0.0 | 0 | `a4e4c29290ca4c41bca248353a6c730b` |
| 29.0 | 1 | 1 | 0.0 | 0 | `8ea7fbc211754cf1bb27d9255cb5f6f2` |
| 31.0 | 1 | 1 | 0.0 | 0 | `a005434371364eb19d7e726e561c8918` |
| 33.0 | 1 | 1 | 0.0 | 0 | `3285190b3b2045b4b85725b5bbdd378a` |
| 35.0 | 1 | 1 | 0.0 | 0 | `cc7a58ef4cd94914922dfb6a36190cd9` |
| 37.0 | 1 | 1 | 0.0 | 0 | `78b2178d4365462d8443b1c1f9604d03` |
| 39.0 | 1 | 1 | 0.0 | 0 | `ff640e6ea4dd4b88b24116db2d3e9ce2` |
| 41.0 | 1 | 1 | 0.0 | 0 | `198ee5ab47e1409b847fdde41c6c2c67` |
| 43.0 | 1 | 1 | 0.0 | 0 | `1d1b48b202db4bf9ba5274dea0f25c65` |
| 45.0 | 1 | 1 | 0.0 | 0 | `949a1dcc78584a6db24e49938390dc3d` |
| 47.0 | 1 | 1 | 0.0 | 0 | `3a0039960ff34fbe93e3a972c4d55b2e` |
| 49.0 | 1 | 1 | 0.0 | 0 | `ede861880f28417fbf796abf8b4ff336` |
| 51.0 | 1 | 1 | 0.0 | 0 | `af09a130ad1143fbbaa13d67de9e2113` |
| 53.0 | 1 | 1 | 0.0 | 0 | `035f2a3a0d014cea812997d0b660ffb5` |
| 55.0 | 1 | 1 | 0.0 | 0 | `7427524e21884d47b3ffb0c655a5e3a4` |
| 57.0 | 1 | 1 | 0.0 | 0 | `456cab02d05144498f84111e955f331c` |
| 59.0 | 1 | 1 | 0.0 | 0 | `fb1bfcba844949bfb4d4d5edc9ecf6e1` |
| 61.0 | 1 | 1 | 0.0 | 0 | `3acc62856f04411da4cad6030b62087f` |
| 63.0 | 1 | 1 | 0.0 | 0 | `9e954a96904943ee9371f93991b29365` |
| 65.0 | 1 | 1 | 0.0 | 0 | `231b768fc38c47a0afe9d540cd9e13bb` |
| 67.0 | 1 | 1 | 0.0 | 0 | `65421d2678fd468593a6df8492d8036c` |
| 69.0 | 1 | 1 | 0.0 | 0 | `36f8001a030d4da9ba428b6d328a1a4e` |
| 71.0 | 1 | 1 | 0.0 | 0 | `09dcbd9d7e874764ad35e29e0ae580ed` |
| 73.0 | 1 | 1 | 0.0 | 0 | `872279611b0c4d6bbeedc63b7f334454` |
| 75.0 | 1 | 1 | 0.0 | 0 | `f33f8fcf18444e7a9b2cd31af6467b43` |
| 77.0 | 1 | 1 | 0.0 | 0 | `5f9fbfc6db784d8493a8485273e7bfca` |
| 79.0 | 1 | 1 | 0.0 | 0 | `661141015e9b4fc39ea0465a3ade3faf` |
| 81.0 | 1 | 1 | 0.0 | 0 | `ca19cb24448e4bda97d865396f4505b3` |
| 83.0 | 1 | 1 | 0.0 | 0 | `66db854edbca4562b5cfe0b08129346e` |
| 85.0 | 1 | 1 | 0.0 | 0 | `6932245b5ee14b4a92b67a89c7b029cd` |
| 87.0 | 1 | 1 | 0.0 | 0 | `ca4563d90b1a411e813b9e30ecf8f0cc` |
| 89.0 | 1 | 1 | 0.0 | 0 | `b43c8be8a4b8410c91601389829c87be` |
| 91.0 | 1 | 1 | 0.0 | 0 | `481f5f8176f14fcb9d4fbae618e88c93` |
| 93.0 | 1 | 1 | 0.0 | 0 | `a4d196ffec51466d8dc4b74bf5ead3c0` |
| 95.0 | 1 | 1 | 0.0 | 0 | `ff1500408fec4bd3a2b9e0a5395a986d` |
| 97.0 | 1 | 1 | 0.0 | 0 | `ebf8c7d9bc9348b9a916420125bc14b9` |
| 99.0 | 1 | 1 | 0.0 | 0 | `d4d1df0ead984719bf4f94d17fc089a6` |
| 101.0 | 1 | 1 | 0.0 | 0 | `73821e5438a741f2a04d218d16c9af0f` |
| 103.0 | 1 | 1 | 0.0 | 0 | `d2b4da4c35fb4f2b96dc6c9b782a9b07` |
| 105.0 | 1 | 1 | 0.0 | 0 | `e22ab5b036a64bc59166ddc9ceb30d63` |
| 107.0 | 1 | 1 | 0.0 | 0 | `4f1fd573d5e74eea8e08a6323c6543df` |
| 109.0 | 1 | 1 | 0.0 | 0 | `c40fc8628f504db1a9f3cb963e036f34` |
| 111.0 | 1 | 1 | 0.0 | 0 | `742c49ff01f949dd99dedc9691565b76` |
| 113.0 | 1 | 1 | 0.0 | 0 | `992dbcfbbb3d4fb29d99894d7843bf36` |
| 115.0 | 1 | 1 | 0.0 | 0 | `b90ef8b0534d49b5b998ed2054abfe4d` |
| 117.0 | 1 | 1 | 0.0 | 0 | `c96024be149a479ab14d3b137141fb7b` |
| 119.0 | 1 | 1 | 0.0 | 0 | `ec038d2a26044aefaefcd7d6b04b8d1b` |
| 121.0 | 1 | 1 | 0.0 | 0 | `f71e1bf8836f41578430abc2f1aaedee` |
| 123.0 | 1 | 1 | 0.0 | 0 | `bdf3ba4d43a04fe7992f31b4c9fa01b4` |
| 125.0 | 1 | 1 | 0.0 | 0 | `8da64a07269d4286a52fc9f8a942acef` |
| 127.0 | 1 | 1 | 0.0 | 0 | `d8cd49e6851542d8be4282548ba97110` |
| 129.0 | 1 | 1 | 0.0 | 0 | `a1941d1e0dc348cdab516b164f4f8435` |
| 131.0 | 1 | 1 | 0.0 | 0 | `110223f082c24a589e58ca840188db4d` |
| 133.0 | 1 | 1 | 0.0 | 0 | `876af2a9134e4180b48e1fa4f8a83908` |
| 135.0 | 1 | 1 | 0.0 | 0 | `7283f474a06b48bea2470e64bfe42cc1` |
| 137.0 | 1 | 1 | 0.0 | 0 | `822f314bb5ee44f1ac42c0fd56c26c82` |
| 139.0 | 1 | 1 | 0.0 | 0 | `3e65079fa75a444ea22dd5ff0d61eac9` |
| 141.0 | 1 | 1 | 0.0 | 0 | `9bc5b97283f44f368fdad6855f419722` |
| 143.0 | 1 | 1 | 0.0 | 0 | `aab3cce896e44ab2bb340e6a0ecc86c5` |
| 144.6 | 1 | 1 | 0.0 | 0 | `f96cee66e6c3499c91576fa6cc454e70` |
| 145.6 | 1 | 1 | 0.0 | 0 | `04006f13b0e644a78f64264167ea2c84` |
| 146.8 | 1 | 1 | 0.0 | 0 | `4f167d47061345c5923024b48582deec` |
| 148.2 | 1 | 1 | 0.0 | 0 | `e37cd72497b14a16b5c9afd659748b9d` |
| 150.2 | 1 | 1 | 0.0 | 0 | `a01bf66a60e94e6fbe3fb1db5839f3e0` |
| 152.2 | 1 | 1 | 0.0 | 0 | `46f00965233d48929bc2685215171e2a` |
| 154.2 | 1 | 1 | 0.0 | 0 | `0c9ba1ab15334a8eba7b2165061a8b59` |
| 156.2 | 1 | 1 | 0.0 | 0 | `7eb036e0813f4d12a47ec07ba067cac1` |
| 158.2 | 1 | 1 | 0.0 | 0 | `c149dad251b842d5a0795a05f0b3baaa` |
| 160.2 | 1 | 1 | 0.0 | 0 | `e0d7df6e16c94c17aa727b33ff03acb0` |
| 162.2 | 1 | 1 | 0.0 | 0 | `37fae07b73c54274877b2979f6869dc0` |
| 164.2 | 1 | 1 | 0.0 | 0 | `a627188ba31249fbb94f0c8816dddc20` |
| 166.2 | 1 | 1 | 0.0 | 0 | `1a0184ee8db54f77b39e9600be63d0bf` |
| 168.2 | 1 | 1 | 0.0 | 0 | `b51b80711f4248d8b65a138e22d7ea18` |
| 170.2 | 1 | 1 | 0.0 | 0 | `4b3d12ad88f0414789883ec6e273fffc` |
| 172.2 | 1 | 1 | 0.0 | 0 | `bbe2bdd3a2254ebd8ea0d5888d40ea89` |
| 174.2 | 1 | 1 | 0.0 | 0 | `4decf62383bd4b2ca3be44ff5ecd7ee0` |
| 176.2 | 1 | 1 | 0.0 | 0 | `fd6fdab6cf4a459abb47325dd9d5c472` |
| 178.2 | 1 | 1 | 0.0 | 0 | `e23f44429e454a85a4d56fcb554715cf` |
| 180.2 | 1 | 1 | 0.0 | 0 | `f585830ec2ef4e77b29b78e83dabd440` |
| 182.2 | 1 | 1 | 0.0 | 0 | `514c829b4a024dcaa851299eaa11484c` |
| 184.2 | 1 | 1 | 0.0 | 0 | `4508f53113b147b2b58e3d012887db02` |
| 186.2 | 1 | 1 | 0.0 | 0 | `249448bd7e244804aefde9c14bb8a8ad` |
| 188.2 | 1 | 1 | 0.0 | 0 | `eeee3400077843ba8a602cbbcf494a80` |
| 190.2 | 1 | 1 | 0.0 | 0 | `8cfd78a6e17d4b18ac2fa8215ba4e1b0` |
| 192.2 | 1 | 1 | 0.0 | 0 | `1d79a860cdb94a47846386dcef90d890` |
| 194.2 | 1 | 1 | 0.0 | 0 | `66e97091d1c34517932e489d0e9ffcd8` |
| 196.2 | 1 | 1 | 0.0 | 0 | `8941eacb6f6f4778ba11d37e1f7bce30` |
| 198.2 | 1 | 1 | 0.0 | 0 | `f0e525f7315847d3ad9c80b0419be1e4` |
| 200.2 | 1 | 1 | 0.0 | 0 | `164065eea08240a2beadf5ba4e79332d` |
| 202.2 | 1 | 1 | 0.0 | 0 | `02f50b0157cf4388ac0540d0185bccd4` |
| 204.2 | 1 | 1 | 0.0 | 0 | `81c68e31bbb045aaaf841893a77b6d9c` |
| 206.2 | 1 | 1 | 0.0 | 0 | `9b634929f30f44d39a560aff569ec644` |
| 208.2 | 1 | 1 | 0.0 | 0 | `0ae4ffb108db4f029ad81667945a0cb2` |
| 210.0 | 1 | 1 | 0.0 | 0 | `7ed60cf94901420285eb37d0f9bc07c6` |
| 212.0 | 1 | 1 | 0.0 | 0 | `99c509b460bb44d4b62427d55b7248db` |
| 213.8 | 1 | 1 | 0.0 | 0 | `403ab49de2e247ddb461feca1d950e8d` |
| 215.4 | 1 | 1 | 0.0 | 0 | `421de9093bdf451996c9bef4ea54cac9` |
| 216.4 | 1 | 1 | 0.0 | 0 | `41c2eb7131434bc2a5d92d251d923410` |
| 218.2 | 1 | 1 | 0.0 | 0 | `954fcfc420c5483b8f032a75c326ac38` |
| 220.2 | 1 | 1 | 0.0 | 0 | `0090f72607ba44cea133e87aa0be9f4b` |
| 222.2 | 1 | 1 | 0.0 | 0 | `a513545568d44dcabae647e624c6430e` |
| 224.2 | 1 | 1 | 0.0 | 0 | `3f9135a452a045159a435fab1df88c0b` |
| 226.2 | 1 | 1 | 0.0 | 0 | `c369069eb5b3470fb606a7a6eceeffeb` |
| 228.2 | 1 | 1 | 0.0 | 0 | `24dfc0f743a149f0902b77a13bd1b192` |
| 230.2 | 1 | 1 | 0.0 | 0 | `f2adddf35dc740a38947b685f318aaff` |
| 232.2 | 1 | 1 | 0.0 | 0 | `4620a0f4309a484db1201a359fcc0b8b` |
| 234.2 | 1 | 1 | 0.0 | 0 | `d71019cd877d428c8825c8e8c219ada1` |
| 236.2 | 1 | 1 | 0.0 | 0 | `6212f2bfc1c34cc8a53e3c3058858cca` |
| 238.2 | 1 | 1 | 0.0 | 0 | `fd5af40b2f9e494f8bada4dc4948c84c` |
| 240.2 | 1 | 1 | 0.0 | 0 | `4b2b71f4a07148dbbec2dc35c9ea69f6` |
| 242.2 | 1 | 1 | 0.0 | 0 | `457f2953132041ec9c55f0410ba82eb1` |
| 244.2 | 1 | 1 | 0.0 | 0 | `8547f5e27ba040ca94b02c2dee6f9f93` |
| 246.2 | 1 | 1 | 0.0 | 0 | `45d13b8fe2a2449c8b8b0981ada35328` |
| 248.2 | 1 | 1 | 0.0 | 0 | `f49edcc99b364e0ab70b9c799bf4d85f` |
| 250.2 | 1 | 1 | 0.0 | 0 | `7e03c3b4701a485b85cb9cd930f38d17` |
| 252.2 | 1 | 1 | 0.0 | 0 | `23ca554e43cf487fad621c21b3fb610c` |
| 254.2 | 1 | 1 | 0.0 | 0 | `a69f746aa1674028b69fb3cb2dd7c75c` |
| 256.4 | 1 | 1 | 0.0 | 0 | `c5cd04d405a04093a97d13dd922066be` |
| 258.4 | 1 | 1 | 0.0 | 0 | `f2581544b8254e4a94fb02c1feeaa81e` |
| 260.4 | 1 | 1 | 0.0 | 0 | `f8c02264ecfb428e8bee16aa2141585b` |
| 262.4 | 1 | 1 | 0.0 | 0 | `6e06f2f00eaa42a6acbb7cf29a3e5afa` |
| 264.4 | 1 | 1 | 0.0 | 0 | `a466dea8c0594dee9475ebce2def09df` |
| 266.4 | 1 | 1 | 0.0 | 0 | `0ad82096916541d89fadf6b9f28f069e` |
| 268.4 | 1 | 1 | 0.0 | 0 | `cd9a1f635bff450e83d953b03d3cde8e` |
| 270.4 | 1 | 1 | 0.0 | 0 | `dc7485baf3374994aa435ede2ef679f5` |
| 272.4 | 1 | 1 | 0.0 | 0 | `a1822aca075d4969a48a21ccad38d179` |
| 274.4 | 1 | 1 | 0.0 | 0 | `3e71c899ca964da88d2f53489dff69d3` |
| 276.4 | 1 | 1 | 0.0 | 0 | `b69e03c9b162461fa7e8b96dd4295a30` |
| 278.4 | 1 | 1 | 0.0 | 0 | `493eef1d3b75410c96b131806e91ac2f` |
| 280.4 | 1 | 1 | 0.0 | 0 | `0f86124ed2a94279b9c158abe2a0be5c` |
| 282.4 | 1 | 1 | 0.0 | 0 | `0afb6a2ee2c54095a21aca85cdfd9368` |
| 284.4 | 1 | 1 | 0.0 | 0 | `2d59d4f3eea14757840bc699f2f976d5` |
| 286.4 | 1 | 1 | 0.0 | 0 | `0c6d6904689e4788b8792f30d1ccc529` |
| 288.4 | 1 | 1 | 0.0 | 0 | `3df7c35224cf4a3e908ccd47b1d63939` |
| 290.2 | 1 | 1 | 0.0 | 0 | `f6000e842a174900b819fdac0fcc1bb3` |
| 292.2 | 1 | 1 | 0.0 | 0 | `7f468a7f846d4b9e82be01636ac36540` |
| 294.0 | 1 | 1 | 0.0 | 0 | `9e844bbb024a44b492055c7e93a52989` |
| 296.0 | 1 | 1 | 0.0 | 0 | `27ffcd1a19ac473d9755623fde373595` |
| 298.0 | 1 | 1 | 0.0 | 0 | `0e77d8846a2a46358320dc1e61961566` |
| 300.0 | 1 | 1 | 0.0 | 0 | `89a78aa0e1194551a8c732191ef6a893` |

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
- **Strategic LLM:** insufficient_outcome_evidence=29

## cavebots

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 83 | 0.08586731978905308 / 0.2438156078569591 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 29 | 4.521292029301925 / 5.66515214019455 | 29 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 29 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/29 | 0.0% | no accepted, applicable guidance influence record (29) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 28 | 0 / 0 | 17 | 0 | 29.0 | 0 |
| 30.0–60.0 | 18 | 0 / 0 | 10 | 0 | 30.0 | 0 |
| 60.0–90.0 | 2 | 0 / 0 | 2 | 0 | 31.0 | 0 |
| 90.0–120.0 | 1 | 0 / 0 | 1 | 0 | 31.0 | 0 |
| 120.0–150.0 | 19 | 0 / 0 | 3 | 0 | -99.0 | 0 |
| 150.0–180.0 | 0 | 0 / 0 | 0 | 0 | 30.0 | 0 |
| 180.0–210.0 | 0 | 0 / 0 | 0 | 0 | 30.0 | 0 |
| 210.0–240.0 | 0 | 0 / 0 | 0 | 0 | 30.0 | 0 |
| 240.0–270.0 | 15 | 0 / 0 | 3 | 0 | -103.0 | 0 |
| 270.0–300.0 | 0 | 0 / 0 | 0 | 0 | 30.0 | 0 |
| 300.0–300.5147383939475 | 0 | 0 / 0 | 0 | 0 | 1.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `065f610e5814447cb6d41eb21efdbcc6` |
| 1.4 | 1 | 1 | 0.0016666666666666668 | 1 | `ab5db0cf6b5145c083570da65feae532` |
| 2.4 | 2 | 2 | 0.0033333333333333335 | 1 | `da7cf056c71b4ae3b918c468560d2562` |
| 3.4 | 3 | 3 | 0.005 | 1 | `39c93e94929e40a4abda63aeba63aad0` |
| 5.0 | 5 | 5 | 0.008333333333333333 | 2 | `15f9e10b6db3458fb9071fb2ed26f982` |
| 6.8 | 7 | 7 | 0.011666666666666667 | 2 | `ad2bfe17a7ed4afb98a4f6fae5cbbbd6` |
| 8.6 | 8 | 8 | 0.013333333333333334 | 1 | `cd0553c725e546aab3a2b7b1fd3d542f` |
| 10.4 | 10 | 10 | 0.016666666666666666 | 2 | `148f7fdc3abb47b1b3ba777b54ff285e` |
| 12.4 | 12 | 12 | 0.02 | 2 | `53f2f6ddf5da46af80b5480a7e08fbf6` |
| 14.2 | 14 | 14 | 0.023333333333333334 | 2 | `a5c44490dae04364a43fca5894c2207d` |
| 16.0 | 16 | 16 | 0.02666666666666667 | 2 | `b563dfe712db424488e0920272486e3c` |
| 17.8 | 18 | 18 | 0.03 | 2 | `574f3e70a08542d183233295c506e7fc` |
| 19.6 | 19 | 19 | 0.03166666666666667 | 1 | `311e946919d344de8c4bb07dc54a9911` |
| 21.6 | 21 | 21 | 0.035 | 2 | `fba2f1df18b843f7acf9f4e6d14f7ce5` |
| 23.6 | 23 | 23 | 0.03833333333333333 | 2 | `3607104b19ff46238bac50578280ffa4` |
| 25.6 | 25 | 25 | 0.041666666666666664 | 2 | `f488dcda1d6742338ec90e2f7c269deb` |
| 27.6 | 27 | 27 | 0.045 | 2 | `04002aacde224e8ca76faf1a37ef61d0` |
| 29.4 | 29 | 29 | 0.04833333333333333 | 2 | `898eec7e13ed41ffa216405083b35895` |
| 31.2 | 31 | 31 | 0.051666666666666666 | 2 | `7399a17d6289439582c353aa46a1cf4d` |
| 33.2 | 33 | 33 | 0.055 | 2 | `b9bebd0c769349a2887c12db02235079` |
| 35.2 | 35 | 35 | 0.058333333333333334 | 2 | `14bd52082f3c43689581ab86e5d7b4af` |
| 37.2 | 37 | 37 | 0.06166666666666667 | 2 | `bfbda3bd3f0b4066a9d58b08f4fa24bb` |
| 39.2 | 39 | 39 | 0.065 | 2 | `18adfb26c05b4bcfb4852d604b2f1c10` |
| 41.2 | 41 | 41 | 0.06833333333333333 | 2 | `0db6c27f784a46d69938cabeb3bd0c41` |
| 43.0 | 43 | 43 | 0.07166666666666667 | 2 | `a7852687cccf488ab5a0330cba382157` |
| 45.0 | 45 | 45 | 0.075 | 2 | `0f31f9d5c94444699207631f1c07fb5e` |
| 47.0 | 47 | 47 | 0.07833333333333334 | 2 | `404f580a78c14c25aa3a5aee547043c2` |
| 49.0 | 49 | 49 | 0.08166666666666667 | 2 | `26caccf3b7ff4f7f921b3025d8ef7e9b` |
| 51.0 | 51 | 51 | 0.085 | 2 | `f08fa5c951aa46499e538f92165c23c6` |
| 53.0 | 53 | 53 | 0.08833333333333333 | 2 | `05a8ba781b7542319beb47a35d68030c` |
| 54.8 | 55 | 55 | 0.09166666666666666 | 2 | `2fd445aa7a2644eabf2dc1ae9cd64699` |
| 56.8 | 57 | 57 | 0.095 | 2 | `122f01f702e94464b00bf2ea6b3cc6e7` |
| 58.8 | 59 | 59 | 0.09833333333333333 | 2 | `88fe858a124749b5bad276cd738123bc` |
| 61.0 | 61 | 61 | 0.10166666666666667 | 2 | `a888372170b14c19bf83b1f310ed1fe4` |
| 63.0 | 63 | 63 | 0.105 | 2 | `07a939897913494c934f4756f6324972` |
| 64.8 | 65 | 65 | 0.10833333333333334 | 2 | `39af52476ed548c59fda4243ab67c58d` |
| 66.8 | 66 | 66 | 0.11 | 1 | `78423a04e52b4e94b58adfff4a159474` |
| 68.6 | 68 | 68 | 0.11333333333333333 | 2 | `7667947810ee4a8f858c7434d2a942d7` |
| 70.6 | 70 | 70 | 0.11666666666666667 | 2 | `6b84e1cd422b4a8c8019e20cea972e82` |
| 72.6 | 72 | 72 | 0.12 | 2 | `64cf8c86869244a0aeb787e44fd32a45` |
| 74.6 | 74 | 74 | 0.12333333333333334 | 2 | `f2f4478dfab94175af18195a7899f102` |
| 76.6 | 76 | 76 | 0.12666666666666668 | 2 | `178e1bc8d39042c183913deefbab3441` |
| 78.4 | 78 | 78 | 0.13 | 2 | `0c764e864acc462f992bbdf3eec7577d` |
| 80.4 | 80 | 80 | 0.13333333333333333 | 2 | `bb65ffd106794ca081f90e5f5c1ac546` |
| 82.4 | 82 | 82 | 0.13666666666666666 | 2 | `f2055fd1974a48479087c21561473d4b` |
| 84.4 | 84 | 84 | 0.14 | 2 | `6d79d9fbf3824c599f2e20602667a5bc` |
| 86.4 | 86 | 86 | 0.14333333333333334 | 2 | `fdaa39da92d6434e86828121ee6afe13` |
| 88.2 | 88 | 88 | 0.14666666666666667 | 2 | `806755237d5843bfa36c912961c3ac04` |
| 90.0 | 90 | 90 | 0.15 | 2 | `cb38143ed3a3405b882e1a67bbc4b91a` |
| 92.0 | 92 | 92 | 0.15333333333333332 | 2 | `2c0b16c3e4c34fd0b2566defa9da7b38` |
| 94.0 | 94 | 94 | 0.15666666666666668 | 2 | `4f2c3ac95472457fad3a67d3d8bf4392` |
| 96.0 | 96 | 96 | 0.16 | 2 | `7e4255d917ca409786d5a12b9ea3c44a` |
| 97.8 | 98 | 98 | 0.16333333333333333 | 2 | `aadab94e8aa34fffb36af564a66df686` |
| 99.8 | 100 | 100 | 0.16666666666666666 | 2 | `4fe5cb9321994963baefcf12ca60c2a5` |
| 101.6 | 101 | 101 | 0.16833333333333333 | 1 | `bda92b150ff6472daa14fda0a3a5ff39` |
| 103.6 | 103 | 103 | 0.17166666666666666 | 2 | `6ebbbcc9e11d4762b4ea5413f210a53b` |
| 105.6 | 105 | 105 | 0.175 | 2 | `9b0170c605ca463ba5b54c48657e9be5` |
| 107.4 | 107 | 107 | 0.17833333333333334 | 2 | `525e0530523b4009828f1cfe6f2f4b79` |
| 109.4 | 109 | 109 | 0.18166666666666667 | 2 | `5a50732bb9a7470c96b363958bfdaa9b` |
| 111.4 | 111 | 111 | 0.185 | 2 | `64d7896ce15f4981b0dcd5659376a01c` |
| 113.4 | 113 | 113 | 0.18833333333333332 | 2 | `7cc600063af845e2b1742acd49d14318` |
| 115.4 | 115 | 115 | 0.19166666666666668 | 2 | `55419c2544d24ded9faf6e64573a4b3d` |
| 117.2 | 117 | 117 | 0.195 | 2 | `9cdc0e16e953435881d00ba446080878` |
| 119.2 | 119 | 119 | 0.19833333333333333 | 2 | `5da0a6bcfaee46058963ce07cefcfc9b` |
| 121.2 | 121 | 121 | 0.20166666666666666 | 2 | `6fc23474cf354977b8ffc41106afae34` |
| 123.2 | 121 | 121 | 0.20166666666666666 | 0 | `af1e1ee7466e4e29afea4e9700ed934a` |
| 125.2 | 121 | 121 | 0.20166666666666666 | 0 | `c660da61be1b4bbf8b84f64de4106c00` |
| 126.6 | 121 | 121 | 0.20166666666666666 | 0 | `a0dc6836340f4161ad607d4d64bfb455` |
| 127.6 | 121 | 121 | 0.20166666666666666 | 0 | `f32a8b40e696472cb983219996da207f` |
| 128.6 | 121 | 121 | 0.20166666666666666 | 0 | `f225cc40e5074e70855c92bf814d11cc` |
| 129.6 | 0 | 121 | 0.20166666666666666 | -121 | `f07e3bc334b74321acbd40a3b32dceea` |
| 131.4 | 2 | 121 | 0.20166666666666666 | 2 | `c50251f94fbe4b32a19507bfcca0ae1a` |
| 133.4 | 4 | 121 | 0.20166666666666666 | 2 | `b30dfbec83224c278102e07b23f1cd98` |
| 135.4 | 6 | 121 | 0.20166666666666666 | 2 | `a3a83577d265468c809a6a1e7adc2ad7` |
| 137.4 | 8 | 121 | 0.20166666666666666 | 2 | `3cf6158bccc74d2e9deac768bf8a0fce` |
| 139.4 | 10 | 121 | 0.20166666666666666 | 2 | `0656b46f37fd404b990832596d0bed2a` |
| 141.4 | 12 | 121 | 0.20166666666666666 | 2 | `b6d1b44730b04b19866f0f9750c97065` |
| 143.4 | 14 | 121 | 0.20166666666666666 | 2 | `b1f1237e58204e4a91dc2380fb3da86c` |
| 145.4 | 16 | 121 | 0.20166666666666666 | 2 | `d9c5e69865af4680b8fb7b207a3568ef` |
| 147.4 | 18 | 121 | 0.20166666666666666 | 2 | `f37a9e8375754171a7224d767c7e4c54` |
| 149.4 | 20 | 121 | 0.20166666666666666 | 2 | `caba440a40c84941944ab0ce251e2e7c` |
| 151.4 | 22 | 121 | 0.20166666666666666 | 2 | `cc9e62b1ad7b470380bd7d524b536ee2` |
| 153.4 | 24 | 121 | 0.20166666666666666 | 2 | `ed037a7605bb45368b36d3bfd679d54a` |
| 155.4 | 26 | 121 | 0.20166666666666666 | 2 | `6c050e53b7d84bd8a0dab04bce15ffa2` |
| 157.4 | 28 | 121 | 0.20166666666666666 | 2 | `6a10e9b0fcff44408727546fb1314d1d` |
| 159.4 | 30 | 121 | 0.20166666666666666 | 2 | `f886e5bf01574f019dd7cb99678f0a50` |
| 161.4 | 32 | 121 | 0.20166666666666666 | 2 | `0c0233c82a6c49fa934f3677419073d8` |
| 163.4 | 34 | 121 | 0.20166666666666666 | 2 | `4f03e61b74004b47b9f8ad563b44bf0d` |
| 165.4 | 36 | 121 | 0.20166666666666666 | 2 | `9a0aba7120e94c31ab2ae0e589adaf88` |
| 167.4 | 38 | 121 | 0.20166666666666666 | 2 | `e9ad3ccae2b448feaaf7e8a0ff6a73cc` |
| 169.4 | 40 | 121 | 0.20166666666666666 | 2 | `cda9de4ff34c49b8bda231efc4f9f61b` |
| 171.4 | 42 | 121 | 0.20166666666666666 | 2 | `ca0c2653dd9e47df94edf7c71436167b` |
| 173.4 | 44 | 121 | 0.20166666666666666 | 2 | `cf40a701f5ee4d3392f2ee811c9e6555` |
| 175.4 | 46 | 121 | 0.20166666666666666 | 2 | `bc5905115f6848c085e2674abbad83e6` |
| 177.4 | 48 | 121 | 0.20166666666666666 | 2 | `421468cd90cd414daefc401eadf15b39` |
| 179.4 | 50 | 121 | 0.20166666666666666 | 2 | `c71be002113243edbd57840d4c03e508` |
| 181.4 | 52 | 121 | 0.20166666666666666 | 2 | `f55da63b29c84a4585c508932306864b` |
| 183.4 | 54 | 121 | 0.20166666666666666 | 2 | `7aa1789c84604e8c93b3ee508e70e416` |
| 185.4 | 56 | 121 | 0.20166666666666666 | 2 | `41c67ce01c0f454cb9183d640f2f669b` |
| 187.4 | 58 | 121 | 0.20166666666666666 | 2 | `32f9a3cb4bd94c43a3c6db173847f852` |
| 189.4 | 60 | 121 | 0.20166666666666666 | 2 | `356fca65751b4c608ba041c49aef5b08` |
| 191.4 | 62 | 121 | 0.20166666666666666 | 2 | `6b938e52087c4f8f9e19cf9497e7b209` |
| 193.4 | 64 | 121 | 0.20166666666666666 | 2 | `897050aa342c448ca8a2cf7d65d4f61d` |
| 195.4 | 66 | 121 | 0.20166666666666666 | 2 | `1ef7f06a4ef04e61a25f29fb94ac5bbe` |
| 197.4 | 68 | 121 | 0.20166666666666666 | 2 | `eec5acdea0864c94b9c655323b71e1c6` |
| 199.4 | 70 | 121 | 0.20166666666666666 | 2 | `a081ac9041bd44d08635ea1bc9f21539` |
| 201.4 | 72 | 121 | 0.20166666666666666 | 2 | `688b94c10dad445ca5aada051d6a05fb` |
| 203.4 | 74 | 121 | 0.20166666666666666 | 2 | `1618a467db9f4858a99f91605fbdc518` |
| 205.4 | 76 | 121 | 0.20166666666666666 | 2 | `cd067546d4274209a7e30d4da33237f6` |
| 207.4 | 78 | 121 | 0.20166666666666666 | 2 | `37a8c643ba0b43989244ac2cdbe23a46` |
| 209.4 | 80 | 121 | 0.20166666666666666 | 2 | `451b8db9c6d242e78194124f0e79162c` |
| 211.4 | 82 | 121 | 0.20166666666666666 | 2 | `b5ae334ea39d40a29701bf0c563ab16b` |
| 213.4 | 84 | 121 | 0.20166666666666666 | 2 | `3909fb8237b84e08ae56c040d66464ea` |
| 215.4 | 86 | 121 | 0.20166666666666666 | 2 | `b2727842b6f449738fb6613a8fcd9b69` |
| 217.4 | 88 | 121 | 0.20166666666666666 | 2 | `fd6e576f457945e0a2ff6e9cbefe47e9` |
| 219.4 | 90 | 121 | 0.20166666666666666 | 2 | `fa64875f88e54a5d826f86e7b9eff027` |
| 221.4 | 92 | 121 | 0.20166666666666666 | 2 | `e82af6d58f964b7a9ddfdd2328108d08` |
| 223.4 | 94 | 121 | 0.20166666666666666 | 2 | `fdc45623a30541978828c5e4f0357cde` |
| 225.4 | 96 | 121 | 0.20166666666666666 | 2 | `de64f3da0a9e4aefbe948dbb6733e264` |
| 227.4 | 98 | 121 | 0.20166666666666666 | 2 | `88e9b40804aa47669335b020c8489786` |
| 229.4 | 100 | 121 | 0.20166666666666666 | 2 | `32e9b87c10234ef4b40b2b152bc2ae93` |
| 231.4 | 102 | 121 | 0.20166666666666666 | 2 | `876f5d9d5b6b4f47b46eef698086e808` |
| 233.4 | 104 | 121 | 0.20166666666666666 | 2 | `349e9cfb4b80404f949aa47e3c4c1140` |
| 235.4 | 106 | 121 | 0.20166666666666666 | 2 | `50e2037f1b7f4b5bbac8178d8a51b012` |
| 237.4 | 108 | 121 | 0.20166666666666666 | 2 | `8934b63211a24a3aa5fe02423a006cc3` |
| 239.4 | 110 | 121 | 0.20166666666666666 | 2 | `ffff863c719b476c9329e61a46072528` |
| 241.4 | 112 | 121 | 0.20166666666666666 | 2 | `8796128359394a528ca7d8760200c469` |
| 243.4 | 114 | 121 | 0.20166666666666666 | 2 | `130eedd18acb4a47aa368afc030b95e4` |
| 245.4 | 116 | 121 | 0.20166666666666666 | 2 | `a3fd053ec2074b9a90849985c32c103c` |
| 247.4 | 118 | 121 | 0.20166666666666666 | 2 | `513e67cfc849496fb74d4edda76d41cf` |
| 249.4 | 120 | 121 | 0.20166666666666666 | 2 | `43d9655d881b4841be9cc0a5a6f94fa5` |
| 251.4 | 122 | 122 | 0.20333333333333334 | 2 | `bf4650d049874ec099226f1c0b970740` |
| 253.4 | 124 | 124 | 0.20666666666666667 | 2 | `0c5d0cf055b5417dac9351f86b70cb5d` |
| 255.4 | 124 | 124 | 0.20666666666666667 | 0 | `27eb8b2eeeea4259aa003a206472324d` |
| 256.8 | 124 | 124 | 0.20666666666666667 | 0 | `cf4adce67b2c418c9e1dcfbc57b4ff13` |
| 258.8 | 124 | 124 | 0.20666666666666667 | 0 | `706b99c67f114fd79abeb2bd96412b54` |
| 260.2 | 124 | 124 | 0.20666666666666667 | 0 | `126d7e71cb394954a2a0e0592039a731` |
| 261.2 | 124 | 124 | 0.20666666666666667 | 0 | `1bf1e71333514c2f9d3fb7d95c883c29` |
| 262.2 | 124 | 124 | 0.20666666666666667 | 0 | `4863f07c7fe3458aa88cc115c54b70a1` |
| 263.8 | 1 | 124 | 0.20666666666666667 | -123 | `471f5ff0960d4e4fa72cb84e83902d0c` |
| 265.6 | 3 | 124 | 0.20666666666666667 | 2 | `0c79e628e049484685827bcf1ff7de12` |
| 267.4 | 5 | 124 | 0.20666666666666667 | 2 | `e150099cc7ec47efbe87a3c5c7467b42` |
| 269.4 | 7 | 124 | 0.20666666666666667 | 2 | `40331961f4e747e1895dad911f6a0df7` |
| 271.4 | 9 | 124 | 0.20666666666666667 | 2 | `215fa2328c0e44dd8814e9049a33ca74` |
| 273.4 | 11 | 124 | 0.20666666666666667 | 2 | `099773f781324e6096ff2f5b5d23bd61` |
| 275.4 | 13 | 124 | 0.20666666666666667 | 2 | `3431d6bc678e451b9f38056544f2a363` |
| 277.0 | 14 | 124 | 0.20666666666666667 | 1 | `d94d0a11e1d54238ae2b3059b2426a88` |
| 279.0 | 16 | 124 | 0.20666666666666667 | 2 | `234d755754e448dba40a537563ec79be` |
| 281.0 | 18 | 124 | 0.20666666666666667 | 2 | `c546155e757b49e3beaa9be9de8f4d70` |
| 283.0 | 20 | 124 | 0.20666666666666667 | 2 | `9c29c82efbf2497991b8f95e7031d2c0` |
| 285.0 | 22 | 124 | 0.20666666666666667 | 2 | `39ea8f0c1f6b433d930f00bf3efe417c` |
| 286.6 | 24 | 124 | 0.20666666666666667 | 2 | `49f4681f7eb04eab83769180e944680d` |
| 288.6 | 26 | 124 | 0.20666666666666667 | 2 | `e6f8be571fce45a3a17de55453795ab6` |
| 290.6 | 28 | 124 | 0.20666666666666667 | 2 | `85362de5584545718ee070148cdf5087` |
| 292.6 | 30 | 124 | 0.20666666666666667 | 2 | `5487c304558a497b8a81c574db32bcc9` |
| 294.6 | 32 | 124 | 0.20666666666666667 | 2 | `fea38116668b443aaa543ca21a1e2142` |
| 296.2 | 34 | 124 | 0.20666666666666667 | 2 | `4787b1422afa428d988e04d43c9caf07` |
| 298.2 | 36 | 124 | 0.20666666666666667 | 2 | `03ae328c32c549f9aed9249b5c480c6f` |
| 300.0 | 37 | 124 | 0.20666666666666667 | 1 | `a5ed440e96194df2a303f2f7113ab1e5` |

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
- **Strategic LLM:** insufficient_outcome_evidence=29

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1499 | 0.04615015292377413 / 0.05948248505592346 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 29 | 1.464430984984762 / 2.5287443429697305 | 29 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 29 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/29 | 0.0% | no accepted, applicable guidance influence record (29) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 149 | 0 / 0 | 105 | 0 | 9.0 | 0 |
| 30.0–60.0 | 150 | 0 / 0 | 138 | 0 | -8.0 | 0 |
| 60.0–90.0 | 150 | 0 / 0 | 143 | 0 | 1.0 | 0 |
| 90.0–120.0 | 150 | 0 / 0 | 142 | 0 | -1.0 | 0 |
| 120.0–150.0 | 150 | 0 / 0 | 143 | 0 | 1.0 | 0 |
| 150.0–180.0 | 150 | 0 / 0 | 142 | 0 | -1.0 | 0 |
| 180.0–210.0 | 150 | 0 / 0 | 143 | 0 | 1.0 | 0 |
| 210.0–240.0 | 150 | 0 / 0 | 142 | 0 | -1.0 | 0 |
| 240.0–270.0 | 150 | 0 / 0 | 143 | 0 | 1.0 | 0 |
| 270.0–300.0 | 150 | 0 / 0 | 142 | 0 | 0.0 | 0 |
| 300.0–300.05815277807415 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `c699ab7e642041f2847d19b919d86f68` |
| 1.2 | 2 | 2 | 0.002560819462227913 | 2 | `8a9c3c9e273f4acab19f175bf1c04908` |
| 2.2 | 6 | 6 | 0.0076824583866837385 | 4 | `daaa747a6ceb40bf91a3cfe13970fbf1` |
| 3.2 | 10 | 10 | 0.012804097311139564 | 4 | `8792f7bd788048e39fd00b1f88e4e3d6` |
| 4.2 | 14 | 14 | 0.01792573623559539 | 4 | `b55c9ee748b348979876f0c1dedad461` |
| 5.2 | 14 | 14 | 0.01792573623559539 | 0 | `8cb042a942c44d55abc46017e9cdac14` |
| 6.2 | 4 | 14 | 0.01792573623559539 | -10 | `81ae080a75b64adaa927ab42c83b9ed5` |
| 7.2 | 7 | 14 | 0.01792573623559539 | 3 | `52032b057aa34be2b560c966f101dda5` |
| 8.2 | 7 | 14 | 0.01792573623559539 | 0 | `50789d8faafb4b3fb4a8587cc758135e` |
| 9.2 | 7 | 14 | 0.01792573623559539 | 0 | `66285e4b60e940d8a121e89e5deac5b4` |
| 10.2 | 2 | 14 | 0.01792573623559539 | -5 | `3a682535e9ab431a90f888fc2ce4c4de` |
| 11.2 | 5 | 14 | 0.01792573623559539 | 3 | `4b42a8485f064af4843cf1f43cbe3f0f` |
| 12.2 | 9 | 14 | 0.01792573623559539 | 4 | `18f4a6297cb145c8ab5aec356ffa10f4` |
| 13.2 | 9 | 14 | 0.01792573623559539 | 0 | `549583ef0b084f0d9492f69e08a1cf0b` |
| 14.2 | 2 | 14 | 0.01792573623559539 | -7 | `7283ef846d49457fa98ede2114d5b182` |
| 15.2 | 4 | 14 | 0.01792573623559539 | 2 | `e5264077d90d477e9e2fc7e81383db7e` |
| 16.2 | 6 | 14 | 0.01792573623559539 | 2 | `f045fcbcf5c44595a7deb0287a5bf4ef` |
| 17.2 | 6 | 14 | 0.01792573623559539 | 0 | `e8da39e57ab1412eb37e2140392c74e9` |
| 18.2 | 2 | 14 | 0.01792573623559539 | -4 | `75786ab916814a5dad9f520d569c1b98` |
| 19.2 | 8 | 14 | 0.01792573623559539 | 6 | `f80fbb132052499ca18aac5de6dd9731` |
| 20.2 | 9 | 14 | 0.01792573623559539 | 1 | `4a46a2675bbb4fea92c49b61bc8fc569` |
| 21.2 | 9 | 14 | 0.01792573623559539 | 0 | `ed92098bc5554128bb516a59a6098823` |
| 22.2 | 9 | 14 | 0.01792573623559539 | 0 | `9400fd1d012b46108da6736e8016d557` |
| 23.2 | 5 | 14 | 0.01792573623559539 | -4 | `564808a77d864898929aec47b19a944d` |
| 24.2 | 5 | 14 | 0.01792573623559539 | 0 | `aab3bf76f4894f7a9c323df8da8fb61d` |
| 25.2 | 9 | 14 | 0.01792573623559539 | 4 | `072c5723aca84e90b808aba6039bafda` |
| 26.2 | 2 | 14 | 0.01792573623559539 | -7 | `fc23706c21b445ffa4269f7a2d6d5180` |
| 27.2 | 7 | 14 | 0.01792573623559539 | 5 | `9d744a7e17cc4cf493dece1c5d001ce7` |
| 28.2 | 9 | 14 | 0.01792573623559539 | 2 | `89f03c3fba8e41efb059b91fd78b1dc3` |
| 29.2 | 9 | 14 | 0.01792573623559539 | 0 | `8f7590d36b744f99b26f61dc63614397` |
| 30.2 | 2 | 14 | 0.01792573623559539 | -7 | `217904bd65a9453491487e6533beb66e` |
| 31.2 | 2 | 14 | 0.01792573623559539 | 0 | `e3e489ed6c8e422eb00de6f6b3caf3dc` |
| 32.2 | 2 | 14 | 0.01792573623559539 | 0 | `73f6be15a21f4a0e9d04389cf63f3530` |
| 33.2 | 2 | 14 | 0.01792573623559539 | 0 | `0a0f2975820b43ef835c39dacd38bbc7` |
| 34.2 | 2 | 14 | 0.01792573623559539 | 0 | `8ee017681c1a469298b2831646e9e0a9` |
| 35.2 | 1 | 14 | 0.01792573623559539 | -1 | `f13859443b5249279933751f0ccce566` |
| 36.2 | 2 | 14 | 0.01792573623559539 | 1 | `79996e0e392640b9964b675378558ebc` |
| 37.2 | 2 | 14 | 0.01792573623559539 | 0 | `ef088a3f9a974339a54425e6c12af829` |
| 38.2 | 2 | 14 | 0.01792573623559539 | 0 | `2423a38c0e794dc591556cb8027fee98` |
| 39.2 | 1 | 14 | 0.01792573623559539 | -1 | `807b5fe5199f4564b07c3d46089f08c9` |
| 40.2 | 2 | 14 | 0.01792573623559539 | 1 | `fa658061506e44abad5143b72930cae2` |
| 41.2 | 2 | 14 | 0.01792573623559539 | 0 | `73cf9e2565684a15b0b48ab65cb842b8` |
| 42.2 | 2 | 14 | 0.01792573623559539 | 0 | `c3e279b02cd54ca4972182c90d4db1cd` |
| 43.2 | 1 | 14 | 0.01792573623559539 | -1 | `04e27ccaff8149fb92af056065b780c1` |
| 44.2 | 2 | 14 | 0.01792573623559539 | 1 | `d16a5e38adac4d32ba01735df75376f6` |
| 45.2 | 2 | 14 | 0.01792573623559539 | 0 | `de2a3cf798c444398feb2496589234e4` |
| 46.2 | 2 | 14 | 0.01792573623559539 | 0 | `43932741ff9941b5a687c545a72abb44` |
| 47.2 | 1 | 14 | 0.01792573623559539 | -1 | `07d2ea3d23d643e08461d6dccc88b5a8` |
| 48.2 | 2 | 14 | 0.01792573623559539 | 1 | `faee1f9b29bf4409aa86c1af24c4ed81` |
| 49.2 | 2 | 14 | 0.01792573623559539 | 0 | `23c2d5fd57fd48898f2f2b2a6d1a78cd` |
| 50.2 | 2 | 14 | 0.01792573623559539 | 0 | `4225b53e3a7a40108120e301f897ef3a` |
| 51.2 | 1 | 14 | 0.01792573623559539 | -1 | `349736f55b47445cb068c126f94db71a` |
| 52.2 | 2 | 14 | 0.01792573623559539 | 1 | `4481b5d356c648cd9393e54ff5ce57c7` |
| 53.2 | 2 | 14 | 0.01792573623559539 | 0 | `6ccd71b07be14222bb58b925e6dd71a7` |
| 54.2 | 2 | 14 | 0.01792573623559539 | 0 | `0aa81f1c200e4f528b600f4fba1b2970` |
| 55.2 | 1 | 14 | 0.01792573623559539 | -1 | `0b664452e6c3491dbae492e6049b57a5` |
| 56.2 | 2 | 14 | 0.01792573623559539 | 1 | `b67de4781c4240ada1d7a007b4bb0b39` |
| 57.2 | 2 | 14 | 0.01792573623559539 | 0 | `288ed538498541658442dc8d6e793da7` |
| 58.2 | 2 | 14 | 0.01792573623559539 | 0 | `11a263c99c924f90ab0e1dfb79dba8e4` |
| 59.2 | 1 | 14 | 0.01792573623559539 | -1 | `170e55c921db4cdfbdfb004c86403acd` |
| 60.2 | 2 | 14 | 0.01792573623559539 | 1 | `025e621f18004751b7eaa3c4fb38c577` |
| 61.2 | 2 | 14 | 0.01792573623559539 | 0 | `763bcd6e04884e558e2da4a01ca6d251` |
| 62.2 | 2 | 14 | 0.01792573623559539 | 0 | `2b35e5b92b624643b60d483e895249d5` |
| 63.2 | 1 | 14 | 0.01792573623559539 | -1 | `226e47459b824adea2b9e6fd811e56ad` |
| 64.2 | 2 | 14 | 0.01792573623559539 | 1 | `51380604669f4825ae80db9579a7490b` |
| 65.2 | 2 | 14 | 0.01792573623559539 | 0 | `61176881f18b4eeb8f8d71ecd7b7862b` |
| 66.2 | 2 | 14 | 0.01792573623559539 | 0 | `5c1f9556a76e48c2b33c9a3fe3ec7451` |
| 67.2 | 1 | 14 | 0.01792573623559539 | -1 | `29065d43186347a8afcac00e64069186` |
| 68.2 | 2 | 14 | 0.01792573623559539 | 1 | `f54204b5fcfe4898bcc5d507a2a9f09f` |
| 69.2 | 2 | 14 | 0.01792573623559539 | 0 | `737b1f3baafd44048a367e4226c5ff90` |
| 70.2 | 2 | 14 | 0.01792573623559539 | 0 | `367e1cba434244eab5c6288cbfcb20f0` |
| 71.2 | 2 | 14 | 0.01792573623559539 | 0 | `b1393c75de0647fba031be5fb29a9144` |
| 72.2 | 2 | 14 | 0.01792573623559539 | 0 | `af33f56e700547c2af14d44e25d55685` |
| 73.2 | 2 | 14 | 0.01792573623559539 | 0 | `5bf725ae16944357a84b0bfe612e2b02` |
| 74.2 | 2 | 14 | 0.01792573623559539 | 0 | `e4a46c75246b48d484ded01abbd2cdfd` |
| 75.2 | 1 | 14 | 0.01792573623559539 | -1 | `c0e8228a2c174a54b8da7f32ae548a5b` |
| 76.2 | 2 | 14 | 0.01792573623559539 | 1 | `fb2d6396401d400f8586105197d873bf` |
| 77.2 | 2 | 14 | 0.01792573623559539 | 0 | `940b904247814655bd1e25e170389d82` |
| 78.2 | 2 | 14 | 0.01792573623559539 | 0 | `8f1333d4601a49de81e40cabf1d8336f` |
| 79.2 | 1 | 14 | 0.01792573623559539 | -1 | `469d3c5e227f466eb557e5a63c666580` |
| 80.2 | 2 | 14 | 0.01792573623559539 | 1 | `fcae2967c32b48b8bf1938e8521f4894` |
| 81.2 | 2 | 14 | 0.01792573623559539 | 0 | `9b52409e40eb4de288f39bbad6d128e6` |
| 82.2 | 2 | 14 | 0.01792573623559539 | 0 | `0f6aeb1c557b4abbb1f597ed7ae25fe4` |
| 83.2 | 1 | 14 | 0.01792573623559539 | -1 | `07c1149214ad4cc88872d2f24768c021` |
| 84.2 | 2 | 14 | 0.01792573623559539 | 1 | `2a2a680d3c964174996ca37c6a0f34e6` |
| 85.2 | 2 | 14 | 0.01792573623559539 | 0 | `47c7bfb5955c4a13a295ad6862a79cd0` |
| 86.2 | 2 | 14 | 0.01792573623559539 | 0 | `7e76477b0ea2473f9423ad3fe8348a54` |
| 87.2 | 1 | 14 | 0.01792573623559539 | -1 | `c897968a4c424fcdbf537f539edc68f8` |
| 88.2 | 2 | 14 | 0.01792573623559539 | 1 | `e5e8a3e9eafa43cd8dfd9231b4bb8db9` |
| 89.2 | 2 | 14 | 0.01792573623559539 | 0 | `2bcfc9abb87a42539d2adb3d2241b19b` |
| 90.2 | 2 | 14 | 0.01792573623559539 | 0 | `b85baef9c72f4cdf94a9e10e0075d2c0` |
| 91.2 | 2 | 14 | 0.01792573623559539 | 0 | `8ca373081fa741b88f56b5b92dc7f284` |
| 92.2 | 2 | 14 | 0.01792573623559539 | 0 | `6288d1cb9da740f7ae092924f8642a20` |
| 93.2 | 2 | 14 | 0.01792573623559539 | 0 | `7d785542232d4daf8a6e6e1f71dfa5fc` |
| 94.2 | 2 | 14 | 0.01792573623559539 | 0 | `9f2dc8e3ee104609a51c857816aeb8a9` |
| 95.2 | 2 | 14 | 0.01792573623559539 | 0 | `4ff0f998cfab48f08f1699d0b3f89109` |
| 96.2 | 2 | 14 | 0.01792573623559539 | 0 | `fb1bb01646c149e9a7e6677b2506c906` |
| 97.2 | 2 | 14 | 0.01792573623559539 | 0 | `01c79e34bb68429cad8c1d4737923bc9` |
| 98.2 | 2 | 14 | 0.01792573623559539 | 0 | `122ce3192e4d47abb2ead34515d6e76b` |
| 99.2 | 1 | 14 | 0.01792573623559539 | -1 | `1741e8c938fa4ad5b2fa17a8a29ad023` |
| 100.2 | 2 | 14 | 0.01792573623559539 | 1 | `d90a8c29108d49fcb5ccca2f304b2026` |
| 101.2 | 2 | 14 | 0.01792573623559539 | 0 | `8a51ee5238284e7280f62b5b97dfb11b` |
| 102.2 | 2 | 14 | 0.01792573623559539 | 0 | `f0b1f527ef9c4e86a0ab5122e8c2799e` |
| 103.2 | 1 | 14 | 0.01792573623559539 | -1 | `32e272c4666d4c8c89890b4949dcebde` |
| 104.2 | 2 | 14 | 0.01792573623559539 | 1 | `776e85ed5c08469eab0fa8df2bc69bb5` |
| 105.2 | 2 | 14 | 0.01792573623559539 | 0 | `a867a427c5734f1c999c842d80893902` |
| 106.2 | 2 | 14 | 0.01792573623559539 | 0 | `e887506b84bd4a86925ec882358b93c2` |
| 107.2 | 1 | 14 | 0.01792573623559539 | -1 | `9f10349a4df5467d9ac06dc2158e06a4` |
| 108.2 | 2 | 14 | 0.01792573623559539 | 1 | `1a1c51c9d8e94a1b8c692e8474a00701` |
| 109.2 | 2 | 14 | 0.01792573623559539 | 0 | `c897c1644f8d4ac0b8d755a60d10dd04` |
| 110.2 | 2 | 14 | 0.01792573623559539 | 0 | `c5e39c11dc37465381c41bfaf52ff84b` |
| 111.2 | 2 | 14 | 0.01792573623559539 | 0 | `eb91be8e6e6846319b726738f5dabf63` |
| 112.2 | 2 | 14 | 0.01792573623559539 | 0 | `a319e8acf4bd4282ac8b9d9c77932a65` |
| 113.2 | 2 | 14 | 0.01792573623559539 | 0 | `39cc0c6bc66f44fea40c33e7434d1ffb` |
| 114.2 | 2 | 14 | 0.01792573623559539 | 0 | `94ccf5be8489452fa4d29653ea37dfb7` |
| 115.2 | 1 | 14 | 0.01792573623559539 | -1 | `46a736a3ac764083a418cf6fbc5fdefd` |
| 116.2 | 2 | 14 | 0.01792573623559539 | 1 | `1a186df27cdd444d859f3fc449159717` |
| 117.2 | 2 | 14 | 0.01792573623559539 | 0 | `4794a6bdb5e948b5ad928a13ab4731ba` |
| 118.2 | 2 | 14 | 0.01792573623559539 | 0 | `9e4e16e16f8c4647a9efa11d9d80db65` |
| 119.2 | 1 | 14 | 0.01792573623559539 | -1 | `82709f97cba842a9842dcbedfd4f4952` |
| 120.2 | 2 | 14 | 0.01792573623559539 | 1 | `876c8533dd7f41b88c1ad359cacc9a9d` |
| 121.2 | 2 | 14 | 0.01792573623559539 | 0 | `460b2143c119426b90ad49f01a2192a7` |
| 122.2 | 2 | 14 | 0.01792573623559539 | 0 | `a6e1d220121548de89b543266960caa3` |
| 123.2 | 1 | 14 | 0.01792573623559539 | -1 | `55ae5ab2367e44f591287eed6460a9eb` |
| 124.2 | 2 | 14 | 0.01792573623559539 | 1 | `78ab547e72c24abf9a79ef01557095c3` |
| 125.2 | 2 | 14 | 0.01792573623559539 | 0 | `ebecaff293c8499e92b357ae490c6823` |
| 126.2 | 2 | 14 | 0.01792573623559539 | 0 | `4816835ff9be4db68473fc6e8ff0c6a6` |
| 127.2 | 1 | 14 | 0.01792573623559539 | -1 | `c227de370bea4027a3ff5e456c95dda9` |
| 128.2 | 2 | 14 | 0.01792573623559539 | 1 | `d1e6e96a1712470295c12174ae052aa8` |
| 129.2 | 2 | 14 | 0.01792573623559539 | 0 | `d4330b74ce78422796931a64fb1c0cdf` |
| 130.2 | 2 | 14 | 0.01792573623559539 | 0 | `d6825fda26084797bbbbcedb44ec4aad` |
| 131.2 | 2 | 14 | 0.01792573623559539 | 0 | `0addaf1b63c542468819d0a962401c22` |
| 132.2 | 2 | 14 | 0.01792573623559539 | 0 | `2933b403fbad4cb5b061d2ffb1495270` |
| 133.2 | 2 | 14 | 0.01792573623559539 | 0 | `776bb235152d4e7082cac2973f6419aa` |
| 134.2 | 2 | 14 | 0.01792573623559539 | 0 | `af21ba1d823b434cb8e6f16f039db60a` |
| 135.2 | 1 | 14 | 0.01792573623559539 | -1 | `a95013cac47c435ab658a4dd861ebf0c` |
| 136.2 | 2 | 14 | 0.01792573623559539 | 1 | `52828602e3014189acb8a58aefff6c59` |
| 137.2 | 2 | 14 | 0.01792573623559539 | 0 | `231ce31b581a4242940a83f58f27ac9b` |
| 138.2 | 2 | 14 | 0.01792573623559539 | 0 | `ab9895aecb104caa83c40515ebf7dc3a` |
| 139.2 | 1 | 14 | 0.01792573623559539 | -1 | `411c865408734bbf9d80d972416316e2` |
| 140.2 | 2 | 14 | 0.01792573623559539 | 1 | `8717d9d2dcb94cf19cd526485cb268e9` |
| 141.2 | 2 | 14 | 0.01792573623559539 | 0 | `086f10aebdc342b38209373c120e4a2f` |
| 142.2 | 2 | 14 | 0.01792573623559539 | 0 | `3074dfe1d4854567a956e9c2571f90a5` |
| 143.2 | 1 | 14 | 0.01792573623559539 | -1 | `ccae76dbe0f744ed868299595b475ae1` |
| 144.2 | 2 | 14 | 0.01792573623559539 | 1 | `538c52e6e3c54e2498f83aaa150e7dd1` |
| 145.2 | 2 | 14 | 0.01792573623559539 | 0 | `42c1024c85ed4d50b2fdeb1c00fa6581` |
| 146.2 | 2 | 14 | 0.01792573623559539 | 0 | `c6c72771ab9c41c58cae9e4eac9c9ab4` |
| 147.2 | 1 | 14 | 0.01792573623559539 | -1 | `fb005055c12640acbaaa75e9087b3cc9` |
| 148.2 | 2 | 14 | 0.01792573623559539 | 1 | `e8590ee78e7a47dc82dfb317e6f7fdd7` |
| 149.2 | 2 | 14 | 0.01792573623559539 | 0 | `131a441879c94a1d89955e6cc63a53b1` |
| 150.2 | 2 | 14 | 0.01792573623559539 | 0 | `2b2ed70cd6f24d51a97e39f141de1f20` |
| 151.2 | 2 | 14 | 0.01792573623559539 | 0 | `1ab7ea99dc4245cba8fc8ad4a8d5de2f` |
| 152.2 | 2 | 14 | 0.01792573623559539 | 0 | `3fbdbc4e1b694ea492fd47731f41b82a` |
| 153.2 | 2 | 14 | 0.01792573623559539 | 0 | `d3995f6af9504ea1b7c25f82e1c8ca44` |
| 154.2 | 2 | 14 | 0.01792573623559539 | 0 | `00dbe074b8d442d6994426ba2bbd32b4` |
| 155.2 | 1 | 14 | 0.01792573623559539 | -1 | `f241eaf9638f4e798eb1d24e99487819` |
| 156.2 | 2 | 14 | 0.01792573623559539 | 1 | `56878048b2d749cca317385972c60cfc` |
| 157.2 | 2 | 14 | 0.01792573623559539 | 0 | `0ccc592f1f9b40678ad7b5defc04713b` |
| 158.2 | 2 | 14 | 0.01792573623559539 | 0 | `d06c3b72c22940f49e7e2d118c57b734` |
| 159.2 | 1 | 14 | 0.01792573623559539 | -1 | `7d71f0b55ba740b29392016df776e543` |
| 160.2 | 2 | 14 | 0.01792573623559539 | 1 | `af182415194e467493f37ae94e147beb` |
| 161.2 | 2 | 14 | 0.01792573623559539 | 0 | `2cab0215be48429aa8a78d57b9b2368d` |
| 162.2 | 2 | 14 | 0.01792573623559539 | 0 | `e00006779d8640a5af84334d8f03b38b` |
| 163.2 | 1 | 14 | 0.01792573623559539 | -1 | `7c230a554b53422ba7534c3a2e781d14` |
| 164.2 | 2 | 14 | 0.01792573623559539 | 1 | `ce15c2772cac4ceda2e996d290f655a2` |
| 165.2 | 2 | 14 | 0.01792573623559539 | 0 | `c312f2fed7bc4b41911fcd1ebf06559a` |
| 166.2 | 2 | 14 | 0.01792573623559539 | 0 | `80f10456990a4d5a996db22d4be7264d` |
| 167.2 | 1 | 14 | 0.01792573623559539 | -1 | `316f00e1fd9c49168d0935a9ac91f7e9` |
| 168.2 | 2 | 14 | 0.01792573623559539 | 1 | `aa89d11a588b4c07abe69738d3e9402e` |
| 169.2 | 2 | 14 | 0.01792573623559539 | 0 | `ef357f7179804980a35a0780c10ca55a` |
| 170.2 | 2 | 14 | 0.01792573623559539 | 0 | `f6280bc67e6e42adb0e37a8c536d529b` |
| 171.2 | 2 | 14 | 0.01792573623559539 | 0 | `eb739f041c8e4f90846519a51ba9b396` |
| 172.2 | 2 | 14 | 0.01792573623559539 | 0 | `b26660f60d2b42a1807b3ec9cd2e796a` |
| 173.2 | 2 | 14 | 0.01792573623559539 | 0 | `5b3e0215eb6041a7b920f73650f6a999` |
| 174.2 | 2 | 14 | 0.01792573623559539 | 0 | `7e72bc9e85e34686b1b2b3c8d7fe3994` |
| 175.2 | 1 | 14 | 0.01792573623559539 | -1 | `91e9139c24ac457189f2429cd41c87e6` |
| 176.2 | 2 | 14 | 0.01792573623559539 | 1 | `de17461c83e14d4988ab44023e0cc771` |
| 177.2 | 2 | 14 | 0.01792573623559539 | 0 | `943f7128c379417384139ac2820fa086` |
| 178.2 | 2 | 14 | 0.01792573623559539 | 0 | `a93177c95d684ab581da2b195f4fbe3d` |
| 179.2 | 1 | 14 | 0.01792573623559539 | -1 | `65fbdfed89f7474da50e95cde2d0c787` |
| 180.2 | 2 | 14 | 0.01792573623559539 | 1 | `5c4922d5515d4843873645ad7e6c31c5` |
| 181.2 | 2 | 14 | 0.01792573623559539 | 0 | `62ac14bb87544ce59bfa00b413c34ff1` |
| 182.2 | 2 | 14 | 0.01792573623559539 | 0 | `1fa0c4a3157b4ca8a2e8ce4639b5972c` |
| 183.2 | 1 | 14 | 0.01792573623559539 | -1 | `a9e91c98701b4f158c3bf87b345194d9` |
| 184.2 | 2 | 14 | 0.01792573623559539 | 1 | `f1fd42e604b74a0193f96ccac1052958` |
| 185.2 | 2 | 14 | 0.01792573623559539 | 0 | `bda2fffe46794eb7ab0a58d01ea09411` |
| 186.2 | 2 | 14 | 0.01792573623559539 | 0 | `cd05c73287e348d4893958fd87079e89` |
| 187.2 | 1 | 14 | 0.01792573623559539 | -1 | `cdbb08e24edd4531b9f1ba3ace1a0ee7` |
| 188.2 | 2 | 14 | 0.01792573623559539 | 1 | `65722dd25815427fa2efc5a1c70bd28f` |
| 189.2 | 2 | 14 | 0.01792573623559539 | 0 | `f7149d9ba55c423684b40d675d0eef6f` |
| 190.2 | 2 | 14 | 0.01792573623559539 | 0 | `b5b5fcd1d2fc4cf897aaaa6c41dcae48` |
| 191.2 | 2 | 14 | 0.01792573623559539 | 0 | `2f98f14bee6848d78acf04ffbf6ef90a` |
| 192.2 | 2 | 14 | 0.01792573623559539 | 0 | `3511a75107cd475597d4aeaa661c7dad` |
| 193.2 | 2 | 14 | 0.01792573623559539 | 0 | `c7c526218a934e22b4afdf8ef1822e41` |
| 194.2 | 2 | 14 | 0.01792573623559539 | 0 | `32f229c77d584919a2d3b87bb547c206` |
| 195.2 | 1 | 14 | 0.01792573623559539 | -1 | `47da9c6c2f1c432a99b69ef6c0dd4dd9` |
| 196.2 | 2 | 14 | 0.01792573623559539 | 1 | `629dfc6a9bc5482f81cb1adb3d6d80ad` |
| 197.2 | 2 | 14 | 0.01792573623559539 | 0 | `ac2b834163c549ccbc4d72f5af1e94ed` |
| 198.2 | 2 | 14 | 0.01792573623559539 | 0 | `8f2c7cf950c54b9aa01cf20ecf4264e8` |
| 199.2 | 1 | 14 | 0.01792573623559539 | -1 | `f6ed33e35c074968aac89da00f368e89` |
| 200.2 | 2 | 14 | 0.01792573623559539 | 1 | `29fe0f2450624907910c31228affa132` |
| 201.2 | 2 | 14 | 0.01792573623559539 | 0 | `dac1823b920b4593b807b1b3f8d0c2cd` |
| 202.2 | 2 | 14 | 0.01792573623559539 | 0 | `e37c1611100b410a99bb83a06a7fdae8` |
| 203.2 | 1 | 14 | 0.01792573623559539 | -1 | `e5a829620c4846f996bcf1b57cf59c01` |
| 204.2 | 2 | 14 | 0.01792573623559539 | 1 | `fdd44b1a191441f0a5022b6e5781fb5f` |
| 205.2 | 2 | 14 | 0.01792573623559539 | 0 | `17e8cafcee1a44e7932038de755c1754` |
| 206.2 | 2 | 14 | 0.01792573623559539 | 0 | `59ef7a2ea50f4671903efba721174327` |
| 207.2 | 1 | 14 | 0.01792573623559539 | -1 | `9f38b5d6f8974e19a360ec322d88b0ef` |
| 208.2 | 2 | 14 | 0.01792573623559539 | 1 | `34bcfb3281474f0db59411c5df9ceed6` |
| 209.2 | 2 | 14 | 0.01792573623559539 | 0 | `3bf0aeb2d79d41f0a864a4fee328460c` |
| 210.2 | 2 | 14 | 0.01792573623559539 | 0 | `a09f2238205e462697941429b9d85585` |
| 211.2 | 2 | 14 | 0.01792573623559539 | 0 | `c30a4e080b3c4337801e9a7149e85e0e` |
| 212.2 | 2 | 14 | 0.01792573623559539 | 0 | `e5a3fc2d339446bda94bfe4d2248ee93` |
| 213.2 | 2 | 14 | 0.01792573623559539 | 0 | `bad0c86bc4d94c25a79f6a59266344c1` |
| 214.2 | 2 | 14 | 0.01792573623559539 | 0 | `dccf56b3f61949c2ab35dd602505b08f` |
| 215.2 | 1 | 14 | 0.01792573623559539 | -1 | `23d859059cbf43bab357b4558b25bcaf` |
| 216.2 | 2 | 14 | 0.01792573623559539 | 1 | `3cac934e46504781be02d9ee028294ab` |
| 217.2 | 2 | 14 | 0.01792573623559539 | 0 | `867b2228fbce446e86bc07d21431f1fb` |
| 218.2 | 2 | 14 | 0.01792573623559539 | 0 | `7d8084e6f094403d811fcdd4883aa857` |
| 219.2 | 1 | 14 | 0.01792573623559539 | -1 | `a8aaec33d0db4e7bbeb45bc545d740eb` |
| 220.2 | 2 | 14 | 0.01792573623559539 | 1 | `10c6ebd926c5487a96673dd66b8b8849` |
| 221.2 | 2 | 14 | 0.01792573623559539 | 0 | `8ced9d0dbb4a4e1fb5222abfa13f3986` |
| 222.2 | 2 | 14 | 0.01792573623559539 | 0 | `89027c91d2a143c990ef04b62a4969c4` |
| 223.2 | 1 | 14 | 0.01792573623559539 | -1 | `31a504d338234887813893e52a5362ee` |
| 224.2 | 2 | 14 | 0.01792573623559539 | 1 | `bc893a8d8beb446ab28a48e82429c3b6` |
| 225.2 | 2 | 14 | 0.01792573623559539 | 0 | `7b0bb16ad30e4c779f90cdd37b2fbbf5` |
| 226.2 | 2 | 14 | 0.01792573623559539 | 0 | `08eba10796104ebe8ac3a8020f7d44d0` |
| 227.2 | 1 | 14 | 0.01792573623559539 | -1 | `62d10c724af84dfeae1e7cb06c1f5980` |
| 228.2 | 2 | 14 | 0.01792573623559539 | 1 | `bf674c84503a47dda6d9e839b578937f` |
| 229.2 | 2 | 14 | 0.01792573623559539 | 0 | `ecc9bfc688dd4e519b172ff537fba2e9` |
| 230.2 | 2 | 14 | 0.01792573623559539 | 0 | `000e5abae1554f4bafe49294068f84b2` |
| 231.2 | 2 | 14 | 0.01792573623559539 | 0 | `3b5844a80e5049c4b4f44be904fb499c` |
| 232.2 | 2 | 14 | 0.01792573623559539 | 0 | `f1cda78feb3e46aa93df72d4a2611f4a` |
| 233.2 | 2 | 14 | 0.01792573623559539 | 0 | `e828c5968ee64273afd41e8066eebd59` |
| 234.2 | 2 | 14 | 0.01792573623559539 | 0 | `3848cc4a13f64b9eac874fe294fa8517` |
| 235.2 | 1 | 14 | 0.01792573623559539 | -1 | `799a976bd80c47229107f5109959eec4` |
| 236.2 | 2 | 14 | 0.01792573623559539 | 1 | `9e5b5791f53047e29bcc60ba6431cfcc` |
| 237.2 | 2 | 14 | 0.01792573623559539 | 0 | `3640456616ab4426902901f4659059dd` |
| 238.2 | 2 | 14 | 0.01792573623559539 | 0 | `ba89a623d2d84898b852338596fc2173` |
| 239.2 | 1 | 14 | 0.01792573623559539 | -1 | `1b5414d93a19473894192271a052c4cd` |
| 240.2 | 2 | 14 | 0.01792573623559539 | 1 | `835a2d419e674d5096a20e41239d3ee1` |
| 241.2 | 2 | 14 | 0.01792573623559539 | 0 | `8c280e3da65e4b56859790df76f20111` |
| 242.2 | 2 | 14 | 0.01792573623559539 | 0 | `e009af339de0468689df49b242c1818d` |
| 243.2 | 1 | 14 | 0.01792573623559539 | -1 | `42b060b7fdc94927ad493897b1b0c8bf` |
| 244.2 | 2 | 14 | 0.01792573623559539 | 1 | `629dbbab1ffa448792f307876aca1e46` |
| 245.2 | 2 | 14 | 0.01792573623559539 | 0 | `2559b54c5d304d9ab63271c4c427c8bd` |
| 246.2 | 2 | 14 | 0.01792573623559539 | 0 | `755df5555d5e4bb093922b54c086d781` |
| 247.2 | 1 | 14 | 0.01792573623559539 | -1 | `889757b71f344ddbaafd7c16afbd1aba` |
| 248.2 | 2 | 14 | 0.01792573623559539 | 1 | `c18680ab0bcf49a4b26124d6ee53d524` |
| 249.2 | 2 | 14 | 0.01792573623559539 | 0 | `05233c7c7cbf402db2886af5d1531e01` |
| 250.2 | 2 | 14 | 0.01792573623559539 | 0 | `b2435ad86422444b83671fc7b34506d9` |
| 251.2 | 2 | 14 | 0.01792573623559539 | 0 | `ceea124210e644fcba8a311deabb9e5b` |
| 252.2 | 2 | 14 | 0.01792573623559539 | 0 | `363c5ef01fb640d89ffeab705db52e27` |
| 253.2 | 2 | 14 | 0.01792573623559539 | 0 | `abb57d7b18e84206ab2739a176d8d5db` |
| 254.2 | 2 | 14 | 0.01792573623559539 | 0 | `4971dddef9314c2eb1643157e34f2d3b` |
| 255.2 | 2 | 14 | 0.01792573623559539 | 0 | `90cb3f32d8c24c6b8a33d96998a0a13b` |
| 256.2 | 2 | 14 | 0.01792573623559539 | 0 | `727af41451c849b9955ac6458c8c3298` |
| 257.2 | 2 | 14 | 0.01792573623559539 | 0 | `b07fa263073d408f9f2437b73e344731` |
| 258.2 | 2 | 14 | 0.01792573623559539 | 0 | `3e5f7bca8fcf4bc888094ac4eea77119` |
| 259.2 | 1 | 14 | 0.01792573623559539 | -1 | `a86ed69a173945488d9bcb9282051fe9` |
| 260.2 | 2 | 14 | 0.01792573623559539 | 1 | `56d1b10892aa43c2b774161c4db95c7e` |
| 261.2 | 2 | 14 | 0.01792573623559539 | 0 | `c38c1eff60674721ab35b783be8a74ae` |
| 262.2 | 2 | 14 | 0.01792573623559539 | 0 | `eb2aa46d30df431f926e9c40db90783f` |
| 263.2 | 1 | 14 | 0.01792573623559539 | -1 | `5e69eadc44ca40778fd75912352c5531` |
| 264.2 | 2 | 14 | 0.01792573623559539 | 1 | `c015d0106d4e42aa905e0e5526a20fa2` |
| 265.2 | 2 | 14 | 0.01792573623559539 | 0 | `03b596ac899741b989bfe8f8e16710ce` |
| 266.2 | 2 | 14 | 0.01792573623559539 | 0 | `bcc15dfef4ce418b922ef18dfd5d3c69` |
| 267.2 | 1 | 14 | 0.01792573623559539 | -1 | `38e1cd96cbd34c1c90dc8175801a1487` |
| 268.2 | 2 | 14 | 0.01792573623559539 | 1 | `2c56275508d04d50808d5c78c92bf18d` |
| 269.2 | 2 | 14 | 0.01792573623559539 | 0 | `5d545a9c953141d49e8f2c2b210afd50` |
| 270.2 | 2 | 14 | 0.01792573623559539 | 0 | `f7bd9755a14c466f9f58f56b3dd0a5d6` |
| 271.2 | 2 | 14 | 0.01792573623559539 | 0 | `c00a8756ada44807b8c3b241c5c970c1` |
| 272.2 | 2 | 14 | 0.01792573623559539 | 0 | `3d9668535d5c49aa99adfe4438400295` |
| 273.2 | 2 | 14 | 0.01792573623559539 | 0 | `2ce38a0200b74641aafb640606fa5fc0` |
| 274.2 | 2 | 14 | 0.01792573623559539 | 0 | `db557a02eab942acb15a3f7a9ca2ac31` |
| 275.2 | 1 | 14 | 0.01792573623559539 | -1 | `8f47a21c34fd487681e62b90294b72b4` |
| 276.2 | 2 | 14 | 0.01792573623559539 | 1 | `18bfff3a0ba94e32ac2ac1689a3ed39b` |
| 277.2 | 2 | 14 | 0.01792573623559539 | 0 | `aa1d0018cbb7466ca1d91042d4c615d6` |
| 278.2 | 2 | 14 | 0.01792573623559539 | 0 | `0e40e376dbeb4964b3c5a41f66de6144` |
| 279.2 | 1 | 14 | 0.01792573623559539 | -1 | `5a2dfef6a1204b0b86f7be9b49e6a193` |
| 280.2 | 2 | 14 | 0.01792573623559539 | 1 | `c113373c70e3432a9f3a0f518139f66b` |
| 281.2 | 2 | 14 | 0.01792573623559539 | 0 | `d8b819e421014c548c0d695918a62cfb` |
| 282.2 | 2 | 14 | 0.01792573623559539 | 0 | `4984b36f2c5942cfad2bd899296e9d17` |
| 283.2 | 1 | 14 | 0.01792573623559539 | -1 | `bb99c911dec0488ebae403f431d9d67a` |
| 284.2 | 2 | 14 | 0.01792573623559539 | 1 | `2a6315f8ca7f458b8fa21a7bdd36e8c2` |
| 285.2 | 2 | 14 | 0.01792573623559539 | 0 | `f2f719d80f884f9287b57420830036e4` |
| 286.2 | 2 | 14 | 0.01792573623559539 | 0 | `0ff49573cda84899bd0bcba04bdf72d8` |
| 287.2 | 1 | 14 | 0.01792573623559539 | -1 | `9710befd7dec4081a83be0d94c80ef3e` |
| 288.2 | 2 | 14 | 0.01792573623559539 | 1 | `17cebfcb17e74583ba8dc0f5a43ce068` |
| 289.2 | 2 | 14 | 0.01792573623559539 | 0 | `7de8fbd6a7bf4d41abf50eacc421208a` |
| 290.2 | 2 | 14 | 0.01792573623559539 | 0 | `ffb5b9eb62ce42e0a1c453dac94b543c` |
| 291.2 | 2 | 14 | 0.01792573623559539 | 0 | `3317754a37dd430297e3862ab6214969` |
| 292.2 | 2 | 14 | 0.01792573623559539 | 0 | `225adf5e75ba4beb93ac80ae73ad6192` |
| 293.2 | 2 | 14 | 0.01792573623559539 | 0 | `499ab47f73dc4ef88778bc4f47be9f31` |
| 294.2 | 2 | 14 | 0.01792573623559539 | 0 | `9173a3ea30104da1ab0d10607c810cc0` |
| 295.2 | 2 | 14 | 0.01792573623559539 | 0 | `d3d27fb2c3bd48bcab60ab11bd0e5e4f` |
| 296.2 | 2 | 14 | 0.01792573623559539 | 0 | `1f65562c9a0045f58a3507cbfa7c7d4b` |
| 297.2 | 2 | 14 | 0.01792573623559539 | 0 | `59f37e519c5d4b25af0defb0590f4f05` |
| 298.2 | 2 | 14 | 0.01792573623559539 | 0 | `623772af2b634e1fa4470a2fa48940b7` |
| 299.2 | 2 | 14 | 0.01792573623559539 | 0 | `ebcf72bb5fc546b3b3cecf2467d1e728` |
| 300.0 | 2 | 14 | 0.01792573623559539 | 0 | `99a9f01a1862497b8da70c1e6df75e70` |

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
- **Strategic LLM:** insufficient_outcome_evidence=29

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
| asteroid_capitalist | 78 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| blarglike | 66 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| cavebots | 47 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| off_line | 1321 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 76 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 70 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 58 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 1499 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=76.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=70.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=58.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1499.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — 20261231T130010Z_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1b6347f15e994878af12e3364a3cea84
- **0.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 21557f4d3f9d4609be08b3348dcbee8c
- **0.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 06b8b324c2af4a52b9071bb9847284c8
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:12; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7654f4ac1a243bdb4c87d84921d52c0
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f7c62877c5494ae5b084c7c49b92d1cb
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f45b7ad1d807481cacc855f231af9642
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 305eb0b3a04b4010a799675bdd111df1
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:20; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50f71b689e874c9eab07b5b31ed09674
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bad322fcd43346ed824bf5b0ecbe47fd
- **2.80s | G4** Action execution cancelled; refs: c6bb00a980834d9193ad3d53ddb79eda
- **3.20s | G4** Action execution cancelled; refs: 46e966cba375401b8432e38fe1e38b44
- **3.60s | G4** Action execution cancelled; refs: 55a6ccef7648471ebce3b40899139032
- **4.00s | G4** Action execution cancelled; refs: 4fd7061789194e1fb26c15351d7b7406
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:80; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: 44e865d258934623a099f7f7822ffd6f
- **4.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: 8a78d0b74fc94adf97402592d0ec6b3e
- **4.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: a19308791d7a4c3daa428c6ae0d6d29f
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:84; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 5.4s; refs: 42f37914760843cf80ede9f43a9030de, c30a6cc0bd0e4c81ae833c54485abb00, 2a33951af87c413ea41ea04176fdc163, +4 trace refs
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6bec0c8fce3340038952f72d6ad6b4a1
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4c4a9ace4a2340789266d25522181621
- **5.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 377b43b7cdb94247be8dfb2acd57024f
- **5.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 167c19814ee3492297c68ef30170cae0
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff145b3efaf640318fcef64d1310ec77
- **6.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9f4c4106dd6844a5a41cac8a85035b17
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 2e42afd4e119447c9b929a5ca7253d66
- **6.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6523cd57f7148e29e988bf7bfa45e41
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 187ece2159f04eb6b0495e9e78b194d0
- **6.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c12b54157314666b8dc73155bbe3bca
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: e9e2d6aa9ba74be589cb7e1cb8d0746e
- **6.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 102f123b8fda462ea1c9574ba97bce9b
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 131deb977bef4342861a0e2e009d745c
- **6.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a4e4a566bffd41a1a4327d105ee2cef7
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 4d6bcea8eda94c738a07601322cf2f46
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 92a75e978b854008aa8dc860f9e74474
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dd7f9bd6c24242fc94a6e82299c4acc4
- **7.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 462bd0fe718d4b0da5ddeffec8ef2ce5
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 8b565bfda97f4221b3971a645fdc5c1a
- **7.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fcbc085a13354cfcbc0b8b79a7d4ea42
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d06e3503539d4cde92e3eca203744f70
- **7.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f55bbb633ae44bddae73636ac18d0038
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f7789f47b8ff497788f28be6cd561985
- **7.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 173f47656c344853b300d8361e9d344f
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 965779c7a1b842f3be036192798e45e1
- **8.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ed2f7d4b6bc483f95b0496d05553823
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: bc3694073d344284880ff3d3200a1ba6
- **8.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb471acaa5414a2b8553f74ed9aed32f
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec13c00e87a94a1481ae053a608080a8
- **8.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8445e6ea18a6483692c63bd202c7440d
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "a"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: de1646cb265f461d9a56b389df510da8
- **8.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 93c7502b4362460ba09dc3d9880bfe94
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a3a04689628a4585ae5de71673ef1262
- **8.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 170b9dedbf54430f899b04c1e0de7248
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "d"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 135ee1ba9b44404d97e58c4c3930d80e
- **9.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fbdd231f6472439d87797527046fbda9
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af7a05f312a84b2d8085cc1572d75f17
- **9.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a4cb9da1fac48d5b7bc76114d73e12e
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: e33ac3a82e2748718675d029c600ed11
- **9.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 25bed59e01144503bfe163930f6f3575
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7083ba6275fe4413b25d57ef15db458e
- **9.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1b07cb1b2ed4efca5936ae2ff35c61d
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "s"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: d03b8d1fed794c8686ae7cfb09e67724
- **9.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e9610f8a9534ca39aba9fae26f4e260
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a3112e1fbc7142b28601547bcdbf0668
- **10.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a5692ac20ad4fc69f930b5365235247
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "w"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: c4910629d8334da1bafa678da63de0b1
- **10.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f86879b9d524e768e4114ef6ed28a24
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8e09009337b84465a49718cedd9847d7
- **10.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4be3b18d58b0411f9d6541e6bb33e7ee
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 562b3c112d10463ca840abfdefd8636d
- **10.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b2342ae01a246ceacf532cfa098714f
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9891f412e1404ce09c3eed54879fc001
- **10.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fb88e87e20ee44adacdb554ce8a1ab9a
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "s"]}, {"buttons": [], "duration_ms": 0; visual=unclear; refs: 1054b2a1303644b7bedf753cbcb00499
- **11.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65c179ac742f4da0889a7181ad33084f
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7a6042139ec3479e8216b600f4956e67
- **11.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d127a96ed3f4c579202d7fa2f2437f3
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "w"]}, {"buttons": [], "duration_ms": 0; visual=unclear; refs: 64ede4978b0f479f918c45b4f0a79c9b
- **11.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29292daa73544bb79615a6aa040e2fee
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:228; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7f4493246d674a71ad4264253139bc42
- **11.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8a3af3313104e8c9aaad74b5151e64b
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp", "a"]}, {"buttons": [], "duration_ms": 0, "; visual=unclear; refs: 838a350311234c10beb9df2d94e24f80
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ada6b6347424dd7a40a79ac910bb880
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e9275bf5f7c4d4db88a68a7bd73d55a
- **12.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f839d64e7c59493e80a5d0d65379bc8e
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp", "d"]}, {"buttons": [], "duration_ms": 0, "; visual=unclear; refs: df300e4b3f2e453fa87d33b147b829f3
- **12.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 71176c9d24df478a962571f8fb1be1b4
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe35e46a6d2f437d85a172657b15021e
- **12.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b31aa1880f645f395d6b4a83de23dcb
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a", "s"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: b39a62169eb0432f8b43c9d8e0fa5609
- **12.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 04e8e8415dbb4ccaadb07bdecd4def01
- **12.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5d4804d117c4fa98cb2d84b758d7bb9
- **12.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a91608d72f9413a929cbad9b76809af
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a", "w"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: 0e8c2ed440b2413c89f4d740f5c60cb2
- **13.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a23c613ae10a4381bff20c99aee39d0c
- **13.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bac43633cf764efdbea7f3d99d3c347b
- **13.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75453206a6c64db182b9d497b36746f0
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d", "s"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: 163ddca78a7e42f99b3a60cc225fa9d5
- **13.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e93359f27ddf4a8b95f15f98a8e4960a
- **13.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e4e654e5996a4a158e01ef2d07610606
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38d1b77f9c2348a18e521536304e6fe7
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d", "w"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: 42aa6fefd43e4d28ab05f0872dd19915
- **13.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4dceee744be4f13bc335d453990caa7
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 087d4e38b01e4600ba7303be0826b405
- **14.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 21f752488bc74b83a4ebe7ea9a157e06
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:280; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 200, "y2": 200}, "tool": "drag"}; visual=unclear; refs: 467af8de8e6d4c038950571dd18b1110
- **14.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 200}; refs: 577a1ae344624183b9a08c22ed216d5c
- **14.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 549116321d0549c19233b2a035f4472d
- **14.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:284; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 15.4s; refs: 91b7d35fe5094bf48711f69982eb9796, 7a5413b6403246fd85d851db9afaf468, ab28ea2c3c224e21b72b8d641a60acde, +4 trace refs
- **14.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f41aca27809241e4b79a450d6270c578
- **15.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: ed8b1a08c13f4e0a87aecd8d588e84c8
- **16.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c98018ee83254d7da11c9484f54eb820
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d3cfd4471c54645b613b98da26f8028
- **16.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e05d2c3e430d4fb68e2ff20f4167d0be
- **16.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f524ff4a48d7485686cd4126c32cea3b
- **16.80s | G4** Action execution cancelled; refs: 00c42cd8ed6e424abb3898251963c150
- **17.20s | G4** Action execution cancelled; refs: 0d289821ff6e4335b9a933f43078f1ad
- **17.60s | G4** Action execution cancelled; refs: 86e2c794cadc4ec0996e88907ba4ca14
- **18.00s | G4** Action execution cancelled; refs: b5a06f82cbeb48238aabf4b9fbc65b3c
- **18.40s | G4** Action execution cancelled; refs: 245f0313cd0a4f21ac402cbc70e23de0
- **18.80s | G4** Action execution cancelled; refs: 418ffab0d25d44caa440f9d60b27b078
- **19.20s | G4** Action execution cancelled; refs: c97e9c97ba1a497dae2d3a1e8d99d023
- **19.60s | G4** Action execution cancelled; refs: 95dada20f1eb4e18bc0a54ad7468e92c
- **20.00s | G4** Action execution cancelled; refs: 3149609946634b8a9fc3e1e795c9e470
- **20.40s | G4** Action execution cancelled; refs: 2dd8688be2a84853a056f06d06d25c44
- **20.80s | G4** Action execution cancelled; refs: b7fbf26a026448ac8e46358f4863c42e
- **21.20s | G4** Action execution cancelled; refs: 8b6089bf243e426681bb5a764fdc68dd
- **21.60s | G4** Action execution cancelled; refs: b965aca49284460fb6c21b952137fee1
- **22.00s | G4** Action execution cancelled; refs: 7d8cc9aa6119493090de3f0bbbf4b71b
- **22.40s | G4** Action execution cancelled; refs: 9c4aba3ce87746949dddc5dccae34f72
- **22.80s | G4** Action execution cancelled; refs: 05b204c5ff324aabbdda851e040e276b
- **23.20s | G4** Action execution cancelled; refs: 34d8dff14c4a4caa9e8acd15e64270ba
- **23.60s | G4** Action execution cancelled; refs: 6de69bd4e9b942db8c38ea1cb4788d6e
- **24.00s | G4** Action execution cancelled; refs: 9673e7d078f942bf87c5de6205e30f32
- **24.40s | G4** Action execution cancelled; refs: b1fbf477067140ca8f049653104b0123
- **24.80s | G4** Action execution cancelled; refs: 958ab41607ff4e5cb696f03dde8565f1
- **25.20s | G4** Action execution cancelled; refs: aa257ac29e9b4c85a97b76937215416b
- **25.60s | G4** Action execution cancelled; refs: c544c1520f8942fcb5ce85eb356c76a9
- **26.20s | G4** Action execution cancelled; refs: 494da7ea8002489599c45d96c81df6c3
- **26.60s | G4** Action execution cancelled; refs: e313530b650d466b94b36fc1acb1d71b
- **27.00s | G4** Action execution cancelled; refs: c084644a3c3f4b089e4a3165d67d77b6
- **27.40s | G4** Action execution cancelled; refs: 8c0e51f64de44c47960cb1d66d01bda2
- **27.80s | G4** Action execution cancelled; refs: bb844c26727146aa9820e23c8d92e968
- **28.20s | G4** Action execution cancelled; refs: 972e64f6c28842b79e367e62bc2e85fc
- **28.60s | G4** Action execution cancelled; refs: 127092fee93a450fbb8f75f37f9809b6
- **29.00s | G4** Action execution cancelled; refs: 2d011895269945c58c7e590655f29d61
- **29.40s | G4** Action execution cancelled; refs: 3f8b0297fe7242c1b517c5d4cfec3dab
- **29.80s | G4** Action execution cancelled; refs: bac09677e9d44eb1ba9af93ad3c7b7c4
- **30.20s | G4** Action execution cancelled; refs: 632c65c70790437b889f1f93e1dcb829
- **30.60s | G4** Action execution cancelled; refs: 9b77a29be10041e8ad22f91381289ec3
- **31.00s | G4** Action execution cancelled; refs: 95e8a79147d542e6ab90c7e04fdbd06e
- **31.40s | G4** Action execution cancelled; refs: ab63f98792a54e4ab52187629e4679c1
- **31.80s | G4** Action execution cancelled; refs: ba1490a607324711a77e32e596646b8b
- **32.20s | G4** Action execution cancelled; refs: d96cd35bdae341019f6b4b5f01305835
- **32.60s | G4** Action execution cancelled; refs: 86d9f020ba134e79affaeafdb8e27d46
- **33.00s | G4** Action execution cancelled; refs: fad587fc9b9341149bc3969ddb6d5aa8
- **33.40s | G4** Action execution cancelled; refs: fd5f355610384625b530f0e9532c8375
- **33.80s | G4** Action execution cancelled; refs: ec4ea59326c343978ce0f6560a43ae75
- **34.20s | G4** Action execution cancelled; refs: 843f24514d0044ccbc0f6155a6f11723
- **34.60s | G4** Action execution cancelled; refs: 65d34848a49244ab9c55c2b25b3d52f6
- **35.00s | G4** Action execution cancelled; refs: bdb19c67409a400a9e0b7404041ff375
- **35.40s | G4** Action execution cancelled; refs: 403b48bfd0e94284875b565b7e88c118
- **35.80s | G4** Action execution cancelled; refs: 4b2d48c945c04334b01663fbe92aff7b
- **36.20s | G4** Action execution cancelled; refs: 6f8769d204084e849e04bb540c3a413a
- **36.60s | G4** Action execution cancelled; refs: 9d9d2166893149759c53dbb0bc2a5323
- **37.00s | G4** Action execution cancelled; refs: 9189cf7781364bc69fb5d4531c22e3f1
- **37.40s | G4** Action execution cancelled; refs: 125a0c0caf4a4945931f63960101055c
- **37.80s | G4** Action execution cancelled; refs: c153c247ad964f618b74a3b404ac9c01
- **38.20s | G4** Action execution cancelled; refs: 16b84da43ee2445799c08f95e7d6d342
- **38.60s | G4** Action execution cancelled; refs: 14df97ace3834023a8111c1a537edda4
- **39.00s | G4** Action execution cancelled; refs: 4c2c0ae52f66461e84f89e450e1c4ee4
- **39.40s | G4** Action execution cancelled; refs: e8770f6a6b504baa94aa27e33dec5970
- **39.80s | G4** Action execution cancelled; refs: e72a282241c04d439f60b7c9634ee9b1
- **40.20s | G4** Action execution cancelled; refs: 7525195e0cc84e65a9131fd5c6bc06e6
- **40.60s | G4** Action execution cancelled; refs: 2e567015c68d4130b2e8d802c511805c
- **41.00s | G4** Action execution cancelled; refs: 9057edcbebec438e9499b364768f37ba
- **41.40s | G4** Action execution cancelled; refs: d1ab297585b84cb884f4cf73806b713a
- **41.80s | G4** Action execution cancelled; refs: 918a8857a9404031b8036483c6f4ea09
- **42.20s | G4** Action execution cancelled; refs: 7bc8a1ab3f0a42c29f323e8118ab226a
- **42.60s | G4** Action execution cancelled; refs: bd721e303d834c9a9e70f52e93997bed
- **43.00s | G4** Action execution cancelled; refs: fbc8342d77cb45eab5ac832157f47ae4
- **43.40s | G4** Action execution cancelled; refs: 837c7a49bea14613b23e3337c265fbaf
- **43.80s | G4** Action execution cancelled; refs: 5cb6ffdc81b442bb99a2773eaafd4a92
- **44.20s | G4** Action execution cancelled; refs: e5045d521fd9466497f0b73bf6781642
- **44.60s | G4** Action execution cancelled; refs: f71311d4302846419317df5c58f3ea74
- **45.00s | G4** Action execution cancelled; refs: 2991ee7790bc40fb8d8bda2e0bf881d9
- **45.40s | G4** Action execution cancelled; refs: 0a3e02f817074b3fb4a78702ccffb07c
- **45.80s | G4** Action execution cancelled; refs: 0d83e06f1d1d4d3a82369bc9cb4e9799
- **46.20s | G4** Action execution cancelled; refs: 9d221e8679dc44ec85c73bcc4cd88665
- **46.60s | G4** Action execution cancelled; refs: e6be3afb682d42a8b39a06da4ce619a6
- **47.00s | G4** Action execution cancelled; refs: 4f52dc05dafd418b85bac23876c32b3b
- **47.60s | G4** Action execution cancelled; refs: 4699bd6ee8f54d4f86aa61fa5d53c82f
- **48.00s | G4** Action execution cancelled; refs: 68ec1c4d1424491abcec8e0e27d6a988
- **48.40s | G4** Action execution cancelled; refs: b908f51fccbf43e4bc48316e75772f08
- **48.80s | G4** Action execution cancelled; refs: 4d2bbcaa723e44ce832993df000ef6c2
- **49.40s | G4** Action execution cancelled; refs: b88d6d14e806462b8eb34fec64c1a320
- **49.80s | G4** Action execution cancelled; refs: dce7962e30834ce6b660dfd838513891
- **50.20s | G4** Action execution cancelled; refs: 1c702fcfc4e5427698d71f3645772c77
- **50.60s | G4** Action execution cancelled; refs: 9ee910005c684721a4dab84c327a52d1
- **51.00s | G4** Action execution cancelled; refs: 6632317a99ef41b0a993aef9454211f8
- **51.40s | G4** Action execution cancelled; refs: cdabf7c8c85f476fa5fc66b9cdcc86c8
- **51.80s | G4** Action execution cancelled; refs: 62945d75df63478686e9a5b92824cbf9
- **52.20s | G4** Action execution cancelled; refs: 796630680cf44477bd9d5b3de3a6cc1a
- **52.60s | G4** Action execution cancelled; refs: b97736d0e2b445d8b879b49830547560
- **53.00s | G4** Action execution cancelled; refs: b055a34fd4454e6dacd64a1b06f7cd8d
- **53.40s | G4** Action execution cancelled; refs: d003e47e5f694116ad611d7262836aa0
- **53.80s | G4** Action execution cancelled; refs: ecb0d5e928894b4cace9ae7118ff3b91
- **54.20s | G4** Action execution cancelled; refs: 150cd7ddf0c343b1984d524c36ceb367
- **54.60s | G4** Action execution cancelled; refs: a430ea03dfcc4eb096a1ad1dfcf1c2b9
- **55.00s | G4** Action execution cancelled; refs: f232c14d8f6c4477a10c9babc292a4fa
- **55.40s | G4** Action execution cancelled; refs: 8f37581b2a5c4996b05c2abea216c5c2
- **56.00s | G4** Action execution cancelled; refs: 839fd58c31634e699f197033563c55b4
- **56.40s | G4** Action execution cancelled; refs: 054707f276fb4722b6d8ac23a0044fe1
- **56.80s | G4** Action execution cancelled; refs: 6589a0734a664863ae21449ad5e6fc4e
- **57.20s | G4** Action execution cancelled; refs: 0620e4f5fffe45b8bacc04d138c6c835
- **57.60s | G4** Action execution cancelled; refs: fd6ef749e2cf491b911842e46d1242f2
- **58.00s | G4** Action execution cancelled; refs: a7957552657e4f84aebc18bf23c3e75e
- **58.40s | G4** Action execution cancelled; refs: 4374772cc452424e8f95c71497394cf9
- **58.80s | G4** Action execution cancelled; refs: 491515288f0648d9938480952bdbda67
- **59.20s | G4** Action execution cancelled; refs: 0c440e246d4f46398494177fc255e113
- **59.60s | G4** Action execution cancelled; refs: 56ef885a06294ccbbfb2219d67eae87a
- **60.00s | G4** Action execution cancelled; refs: 301fb32ba3b64346ad2adc4deb379a40
- **60.40s | G4** Action execution cancelled; refs: a6c971061a7e4dc6b8b515134909eda9
- **60.80s | G4** Action execution cancelled; refs: 359f271fafbd4c6b9604a4293c00f05a
- **61.20s | G4** Action execution cancelled; refs: 77edf96ae101405dbcf5fc4bfb865a57
- **61.60s | G4** Action execution cancelled; refs: 44b66f595c2a41d7863603243669f9c8
- **62.00s | G4** Action execution cancelled; refs: 57f63c0b24004bf292a08af442cd9446
- **62.40s | G4** Action execution cancelled; refs: 01e75ae225d8412388bf0511526924fb
- **62.80s | G4** Action execution cancelled; refs: 7efa13611ea44196b7ee6ba24128188e
- **63.20s | G4** Action execution cancelled; refs: b949428b342540fbafc681dbfb91e666
- **63.60s | G4** Action execution cancelled; refs: 0576a874e25345dab138d5efe0b358d9
- **64.00s | G4** Action execution cancelled; refs: 258d3901c871426ca0fea882568d1d5c
- **64.40s | G4** Action execution cancelled; refs: 7a055c6ae9744587997db40e858884cc
- **64.80s | G4** Action execution cancelled; refs: a2103090b62c4c4893da997693090440
- **65.20s | G4** Action execution cancelled; refs: 0a7bdfbf40b144fea483d7a1b82d1745
- **65.60s | G4** Action execution cancelled; refs: e5e8a344e8f34deabdd888e45f136cdf
- **66.00s | G4** Action execution cancelled; refs: 1e5affd8dfe74cc1b8982f0f69a3206c
- **66.40s | G4** Action execution cancelled; refs: 05b6ff77253c486b894b8c13aed56686
- **66.80s | G4** Action execution cancelled; refs: 1cddec5aa2b34603a742c216e690c184
- **67.20s | G4** Action execution cancelled; refs: 5995e62caf7e4774ab87a70602f92fbf
- **67.60s | G4** Action execution cancelled; refs: 5d5bf7ced176407c82ff6f7269873a1c
- **68.00s | G4** Action execution cancelled; refs: ed1982367c4e4f6fb87eb66b0a701d83
- **68.40s | G4** Action execution cancelled; refs: 64f92acb4ead42e1a0f877d7115454c5
- **68.80s | G4** Action execution cancelled; refs: b4f092637db04839a518d81e52b071ac
- **69.20s | G4** Action execution cancelled; refs: bd2b82492cc740839c20831bad0f4074
- **69.60s | G4** Action execution cancelled; refs: 9f1891e0c2b54d79aa43a76f14a352be
- **69.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1392; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ab6e4254b33c4fce8073e91e301b1058
- **69.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 74dcc2fd56694a39a549ad44db8b0fc3
- **69.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 407a9ac5040749108af64f8c05b54cc3
- **69.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c8c688b377f84b7c97b5cabc221d4dfc
- **70.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 500cd8b01f4c48bf84c7266da6960610
- **70.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1400; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f4c201eecdea4541a915f45e9790226b
- **70.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9501e40ffac42dc9b1ec986d99f80b5
- **70.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7b21bf26cf854a2b9ce2f4033c39c168
- **70.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b05d7009b9d04aec8fd80a9abfb068a0
- **70.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1408; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: 15ad79ae7a8b4df3928798af959b47a1
- **70.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: 8f732636a2564deeb6aa7ab21b4b0fe6
- **70.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 3c85db5660c34db298d131cc01a8e61b
- **70.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1416; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 71.0s; refs: 96d8abbf3dba40ce8ac95b0713934a1d, ae77361e1ddf407b87fa5e1b5231e83c
- **71.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8777575b01694887a2d0e7efb4952ffc
- **72.60s | G4** Action execution cancelled; refs: 70f997fbe0444f1b9fb3235d39857fa9
- **72.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: db2b8b3fab894423a50d4ceb1e6693a2
- **73.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d3b161cab66d496fa218e06086633cf4
- **73.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56a22782cc8f4cb9adf4cb68fb18778e
- **73.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d00620c646e4de4812fb1191bacc6d1
- **73.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee38ea863fc4423f8d1ddcc5f8911fa4
- **73.40s | G4** Action execution cancelled; refs: f0ae5678026d4ce08a3d88fef38b2d28
- **73.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 5edad5a4ef834774afc2cb3b84e5c787
- **74.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 33192a18c37c4afd83f155a841052e09
- **74.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef85fc2ffdd840b39a5bad83afbc83a0
- **75.60s | G4** Action execution cancelled; refs: 8bc2e7ecf15c4a5784076953de0f9886
- **76.00s | G4** Action execution cancelled; refs: 58e9192efa7648989980cacc325880bc
- **76.40s | G4** Action execution cancelled; refs: 9b6fa9bb8a854eecb84efcd7cc3e5425
- **76.80s | G4** Action execution cancelled; refs: 0ac06a01c5514f15ad374baa2aa76216
- **77.20s | G4** Action execution cancelled; refs: 5da969c62990420d9c65cce4a915edab
- **77.60s | G4** Action execution cancelled; refs: 2995da10c5d643a89b69b584e38ef92e
- **78.00s | G4** Action execution cancelled; refs: f1323085764f4a5793789fc0c8e4b88c
- **78.40s | G4** Action execution cancelled; refs: 466cf028cbf94b66a1484211cff15e49
- **78.80s | G4** Action execution cancelled; refs: a0053786b1dd4f6f93daacf4b0ab40c6
- **79.20s | G4** Action execution cancelled; refs: 998c5dccb5da4c3296331604e7065b3e
- **79.60s | G4** Action execution cancelled; refs: d21d71bb2b6b47e9a4b89c32a9a383aa
- **80.00s | G4** Action execution cancelled; refs: c8148b3924b74bd391487d1323df94a1
- **80.40s | G4** Action execution cancelled; refs: 76a4cef519144493bf19011a6476a56c
- **80.80s | G4** Action execution cancelled; refs: 2be58168fcd741a0b6bb333d95c87036
- **81.20s | G4** Action execution cancelled; refs: 4938626cddd84ebdbf843a1410f744b3
- **81.60s | G4** Action execution cancelled; refs: b6a0e05635454fc08c7bb683be089ad5
- **82.00s | G4** Action execution cancelled; refs: b81ac1e8878a4f449b2ed9d3ee540b6c
- **82.40s | G4** Action execution cancelled; refs: 010604539aa74a3f87179917a1e64a99
- **82.80s | G4** Action execution cancelled; refs: 50bee8f58f2a43d5b7608d26baef2b8a
- **83.20s | G4** Action execution cancelled; refs: c447a9f00a324d07a164673d8d4e01a4
- **83.60s | G4** Action execution cancelled; refs: b9285451a8a74154bb72270cec4917c3
- **84.00s | G4** Action execution cancelled; refs: 5dfbd1f29ef2410eade1c4c2a5256b29
- **84.40s | G4** Action execution cancelled; refs: b93731ac1afe4f22aef966203ae3e113
- **84.80s | G4** Action execution cancelled; refs: be35826b8edc4575a185ab4f4387d40b
- **85.20s | G4** Action execution cancelled; refs: b7c4f5e4c55946ee9837c66bffa23a3e
- **85.60s | G4** Action execution cancelled; refs: 51408732f7264e6d9b4c1ff14d4157aa
- **86.00s | G4** Action execution cancelled; refs: 23bcf31cf984464c91514f3a6d5de399
- **86.40s | G4** Action execution cancelled; refs: 3306071bdfb8464ba30c8f3e7a4b17eb
- **86.80s | G4** Action execution cancelled; refs: b3a3d1f0a55b43a0bfa6533ea979ce89
- **87.20s | G4** Action execution cancelled; refs: dca6cd52d539474f9a418a27e1e39487
- **87.60s | G4** Action execution cancelled; refs: ce3b326260de46b6b201636433324991
- **88.00s | G4** Action execution cancelled; refs: 1101cc3379c74aac97695203e349bc16
- **88.40s | G4** Action execution cancelled; refs: dfcd5436f3834a478ffe9ba4df06df42
- **88.80s | G4** Action execution cancelled; refs: b0fed7a896f74408b0de57130e0cd851
- **89.20s | G4** Action execution cancelled; refs: bc8037d9322b42e0b631ecedc3c4c63b
- **89.60s | G4** Action execution cancelled; refs: a4357397e52647bd98893e4404b3dfb1
- **90.00s | G4** Action execution cancelled; refs: dc155c2545444e46a633298e6e3af2f8
- **90.40s | G4** Action execution cancelled; refs: 75cd5eeb0de6475f825a2831f108be54
- **90.80s | G4** Action execution cancelled; refs: e19cca4d42f3430abd04e42d5a929efa
- **91.20s | G4** Action execution cancelled; refs: c0b2f925803342649ae33eb9a933601d
- **91.60s | G4** Action execution cancelled; refs: 77d367232309442d8d32e97776be1921
- **92.00s | G4** Action execution cancelled; refs: 7cf88f2ff52f4204a59edb560d6d19cd
- **92.40s | G4** Action execution cancelled; refs: 9bc451d24a084553b325815813593091
- **92.80s | G4** Action execution cancelled; refs: ca77ec138acc45d4a7bed360ef99f682
- **93.20s | G4** Action execution cancelled; refs: 349026f72a9844b8aa7234e6e3a63a91
- **93.60s | G4** Action execution cancelled; refs: f56f47cdfd6649aa8fadc5776ba6a08d
- **94.00s | G4** Action execution cancelled; refs: 2fc09f89f9884272bd14aa9cd2127941
- **94.40s | G4** Action execution cancelled; refs: 10b407fb3d7d4c49adb6b09779e24dbe
- **94.80s | G4** Action execution cancelled; refs: 79e5edb439eb4771a1160c0476e07c71
- **95.20s | G4** Action execution cancelled; refs: 5b3af920471644e7925cbab52ff92ff6
- **95.60s | G4** Action execution cancelled; refs: d4d1aacb35cf4b41ac28a369d2af36d1
- **96.00s | G4** Action execution cancelled; refs: 12562443a7b1453492a7083d3b1f231b
- **96.40s | G4** Action execution cancelled; refs: 4e1d64b350be4ae78bba9e4213187a1c
- **96.80s | G4** Action execution cancelled; refs: d0e6a1f1d9da4c26a54183caa4878c55
- **97.40s | G4** Action execution cancelled; refs: 3d1d53f2a61448839bb90a33d86acb0a
- **97.80s | G4** Action execution cancelled; refs: 639c24da7710487daf5ef79e82880e52
- **98.20s | G4** Action execution cancelled; refs: 8967f24a16394e82901935c7c04e75e4
- **98.60s | G4** Action execution cancelled; refs: 52ac521e85c9480a9ede58d429488ada
- **99.00s | G4** Action execution cancelled; refs: 11d35a8534794ddd9c4d36faab2d1154
- **99.40s | G4** Action execution cancelled; refs: 308035e5a20d45f6bce63e4cc730cc69
- **99.80s | G4** Action execution cancelled; refs: 59523ea241fa421e8fbfc5f38ee68887
- **100.20s | G4** Action execution cancelled; refs: 3cd95680c5d74d3587b8d389238ce1d2
- **100.60s | G4** Action execution cancelled; refs: 137761ec59284c8aaa9e72057d52a36a
- **101.00s | G4** Action execution cancelled; refs: 77529611386b429c9ef23fc335c9df32
- **101.40s | G4** Action execution cancelled; refs: 12e3b44aa7f74728a644052126f7202d
- **101.80s | G4** Action execution cancelled; refs: 9074dbefb22a4fb79e9d72e54b09a511
- **102.20s | G4** Action execution cancelled; refs: 1b79affe5bd8479eb1ac5a3500b2e0fb
- **102.60s | G4** Action execution cancelled; refs: 82df86463c314de9a3c03b28d3c3328a
- **103.00s | G4** Action execution cancelled; refs: 600a479f24d445ac82c85967f5e55fe3
- **103.40s | G4** Action execution cancelled; refs: 386b8e7d4a094c7bbfabdf207483928d
- **103.80s | G4** Action execution cancelled; refs: 1049eeefc4f9495ca1428c619a042093
- **104.20s | G4** Action execution cancelled; refs: 67f377363fd344878be1020ba3c7416a
- **104.60s | G4** Action execution cancelled; refs: 94573d3b6e6c4d62bc42525ecb25fc15
- **105.00s | G4** Action execution cancelled; refs: 5ce4c1b170b64019abe38470aa12bb26
- **105.40s | G4** Action execution cancelled; refs: 0b85b594bc1042b0af3a1904c07e0b88
- **105.80s | G4** Action execution cancelled; refs: c71c75f467a54b7abbc7fe127cdc8d72
- **106.20s | G4** Action execution cancelled; refs: b1ea48570bb64b9ebf1df0edb8187144
- **106.60s | G4** Action execution cancelled; refs: 03e1543ec6e24ea18e74e0a04b7fbf10
- **107.00s | G4** Action execution cancelled; refs: f85c573226b14b6fa96928beceef3e82
- **107.60s | G4** Action execution cancelled; refs: fbaa3e7f13824f7caa78382f0dcf9fac
- **108.00s | G4** Action execution cancelled; refs: f311b7431d424dafb2b371e1b7ab9461
- **108.40s | G4** Action execution cancelled; refs: 8ebe0ee6e7774abdb3c2cfb9462674ed
- **108.80s | G4** Action execution cancelled; refs: 2a5acba420c044449fb927738ecfe2dd
- **109.20s | G4** Action execution cancelled; refs: 18129a22f72146d191e740ea9a3e1b59
- **109.60s | G4** Action execution cancelled; refs: 4969ad53995e445fb4d99d6e565a0fc9
- **110.00s | G4** Action execution cancelled; refs: 6cab770ec6984880857fd4e9c77064c6
- **110.40s | G4** Action execution cancelled; refs: fe5072dfb3974ef3a135d1af24b9f794
- **110.80s | G4** Action execution cancelled; refs: 7f1376ac1e6c46a6a644446501361dbb
- **111.20s | G4** Action execution cancelled; refs: b0586e2d0abf4ef0b8903203d0af2bc0
- **111.60s | G4** Action execution cancelled; refs: 144e40735a404c998de429d4803c3fa7
- **112.00s | G4** Action execution cancelled; refs: 1535453d22d14ea4ae8bcdac55a29f64
- **112.40s | G4** Action execution cancelled; refs: 16ab742fd0f84519ab68f383514a4cf7
- **112.80s | G4** Action execution cancelled; refs: 6e6f1a64111a4495a744a0b8f78680ee
- **113.20s | G4** Action execution cancelled; refs: 3f7679b6585c432eb23d83c3efe30d64
- **113.60s | G4** Action execution cancelled; refs: 8d84a37cd2a54277ba5b6e225596aaff
- **114.20s | G4** Action execution cancelled; refs: 48016b27d7aa487cacb4c4e830ea3b57
- **114.60s | G4** Action execution cancelled; refs: 5c26dc84e93c4dcd8f01704e41db0006
- **115.00s | G4** Action execution cancelled; refs: f875d0057d4c4b469c75e79b462f509e
- **115.40s | G4** Action execution cancelled; refs: 2317f26d662a4bda9df9fa6cea56c4c2
- **115.80s | G4** Action execution cancelled; refs: 61caa0c462e8454e818c6bf6973e69f5
- **116.20s | G4** Action execution cancelled; refs: 4dcf153072ac44438847208c1df2160e
- **117.00s | G4** Action execution cancelled; refs: 67caccdd628c4f02b4b622354124434b
- **117.40s | G4** Action execution cancelled; refs: 89bf2b73944e44e686893f3ce983a07b
- **118.00s | G4** Action execution cancelled; refs: a0c49ad3572f48fc921be518efba7f3a
- **118.40s | G4** Action execution cancelled; refs: 28cd871b6dbd494d93b59b2722c1edfc
- **118.80s | G4** Action execution cancelled; refs: 0d6644ed55bf44a194f1471529b009e5
- **119.20s | G4** Action execution cancelled; refs: bbd6a27abafa45ff8e26918cb8d91109
- **119.60s | G4** Action execution cancelled; refs: 18e718995f5b462d9eec411f6819a60e
- **120.00s | G4** Action execution cancelled; refs: edd5c04b1b194a7298268706e8c0b571
- **120.40s | G4** Action execution cancelled; refs: 4bcb5fe139714108a83a1a2597cdb3e6
- **120.80s | G4** Action execution cancelled; refs: 78ce65dfb1a94d108852965944cd16e1
- **121.20s | G4** Action execution cancelled; refs: 7db5cac3ddc54af4aa7012a206860a47
- **121.60s | G4** Action execution cancelled; refs: ac6505a64c0b4fa9a09f8d08584c0bfe
- **122.00s | G4** Action execution cancelled; refs: 757eed57bca84dc48d8342b115f8d339
- **122.40s | G4** Action execution cancelled; refs: 8387347f066f47a09b735ae703b3e30a
- **122.80s | G4** Action execution cancelled; refs: bc1f28dffd1543068a2a4a5f4b1cc626
- **123.20s | G4** Action execution cancelled; refs: 247c20c7b4da4aa18af297a97b438efd
- **123.60s | G4** Action execution cancelled; refs: 80273ce5d9e94702a97a6005bbecb2f5
- **124.00s | G4** Action execution cancelled; refs: 647df4263079459d90383dca1efa7d75
- **124.40s | G4** Action execution cancelled; refs: be9d0a699f63477b8c7bc3b2cda7efdf
- **124.80s | G4** Action execution cancelled; refs: ace46fb1e19b424c8d58bf886eaec53e
- **125.20s | G4** Action execution cancelled; refs: bf52033b0d2d404996ecfe3f741b8a9b
- **125.60s | G4** Action execution cancelled; refs: 0e39c38c72614e1aa1e480f46c4f316f
- **126.00s | G4** Action execution cancelled; refs: bdfd9c4929e64ad688bd3acfddf65456
- **126.40s | G4** Action execution cancelled; refs: 2a8630e376c9480ebf427cec8ad37d6d
- **126.80s | G4** Action execution cancelled; refs: 0e43e17e4023475796333f0903f9f54a
- **127.20s | G4** Action execution cancelled; refs: dbb955e8c1944a348644d0280cd677bf
- **127.80s | G4** Action execution cancelled; refs: 8b4719d0084240c48c93db5836f00549
- **128.20s | G4** Action execution cancelled; refs: 5d014f4b497142d79bf84910ec8bc903
- **128.60s | G4** Action execution cancelled; refs: b283fe4b74324852a4597cc9cd7fb94f
- **129.00s | G4** Action execution cancelled; refs: 92dce98591314a1996b1bad92b0aa038
- **129.40s | G4** Action execution cancelled; refs: 722fbe3b414f4c259176dbefe091a2b0
- **129.80s | G4** Action execution cancelled; refs: 9835e2972ac34acc8d0d584a7c07a548
- **130.20s | G4** Action execution cancelled; refs: 7e583e536f6949368841b0ea676b656c
- **130.60s | G4** Action execution cancelled; refs: 8ec40d4532024541a192c16fb8f72dad
- **131.00s | G4** Action execution cancelled; refs: ef15950c65a84034866a2c46ef7a079a
- **131.40s | G4** Action execution cancelled; refs: f204c4ed7a0042dc828e276c358fb1b6
- **131.80s | G4** Action execution cancelled; refs: 7a11f630757140ef92ded0aa89959f46
- **132.20s | G4** Action execution cancelled; refs: 60f2e5e9ae8d471d9045c3f7b95ef2d9
- **132.60s | G4** Action execution cancelled; refs: e5d1b4d32e724e17b9e6c19d2a163ffc
- **133.00s | G4** Action execution cancelled; refs: d864a7e40b3740208e3b561a16876c4e
- **133.40s | G4** Action execution cancelled; refs: bd8d61b2732b459da4cc4ac7c27427f1
- **133.80s | G4** Action execution cancelled; refs: 7129d11217934f7eb984d44a895cce04
- **134.20s | G4** Action execution cancelled; refs: 73d392ac12eb4d999e49712334aa0e9b
- **134.60s | G4** Action execution cancelled; refs: a15277fd47ff4919b0fdfebcd591c9a3
- **135.00s | G4** Action execution cancelled; refs: 5ad72b27a0254176a7a50ee6719ab05c
- **135.40s | G4** Action execution cancelled; refs: 779bf67064e5442b9fc1b03a86435f58
- **136.00s | G4** Action execution cancelled; refs: a8542756061744aabaf5b2f16d10e9e1
- **136.40s | G4** Action execution cancelled; refs: 9e23e19053af4acbaa6f1ee7a2e4e426
- **136.80s | G4** Action execution cancelled; refs: 2f24680f17744077a309f120d37f78ba
- **137.20s | G4** Action execution cancelled; refs: b848a692669d4d2c9c5963ebee119222
- **137.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2744; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: 686e71369c634aad84932f49d8186689
- **137.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: f2750e1bf01f41c78b7a1df13bf5cea9
- **137.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: ca4886eaf20642f781f2f8a18d5177e8
- **137.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2748; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 137.6s; refs: e1e6076ce6ba4c5b8ec2d442e761dafd, ca93a2844d1d419f982387f0e57983a7
- **137.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a4fd0dd746f43e99af61ecd426a4c88
- **138.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2776; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 32b3483a6500404b8bc8737e7be14f70
- **139.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0cc1f57536c346488322fed9f45de095
- **139.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f45f93e6c85c4364bbf3523812bc7fa8
- **139.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77b622d623074e73ab35d0e1b2408f51
- **139.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78ce0b5bf49146b99e8dd88724871a6b
- **139.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2792; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 850c5d4e80e04abc918f7716645754ce
- **140.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a6c5cdd218c4dc3b5ac88152c04f8df
- **140.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6cab525d0684b349d6ca55bf46e4dba
- **140.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d59189e9c90a4c8cb7c2a6eff3dc0f9d
- **140.60s | G4** Action execution cancelled; refs: d1bf73fb99a945949db163711573d711
- **141.00s | G4** Action execution cancelled; refs: b7b9d8b15a4142cbac9e7bc05e87c9c7
- **141.40s | G4** Action execution cancelled; refs: 7b0fce59b231442cb67b0b6ab27d7582
- **141.80s | G4** Action execution cancelled; refs: 66f811ecc72146468b6398056979ec26
- **142.20s | G4** Action execution cancelled; refs: e4e473b3fe5e4f9dafce740bcb4c70d2
- **142.60s | G4** Action execution cancelled; refs: d7e22076348f40928b43cddd7ae85a92
- **143.00s | G4** Action execution cancelled; refs: 4937f138347a47d88937634d89c42454
- **143.40s | G4** Action execution cancelled; refs: 6fcb14e7390e4094999e3d70ee6dfeac
- **143.80s | G4** Action execution cancelled; refs: 4add83940c0341879f28ce78c8c019f3
- **144.20s | G4** Action execution cancelled; refs: 2ab9662134934beeb2beb768b10d1aa2
- **144.80s | G4** Action execution cancelled; refs: cff3efa4bbf5419d956facd16ea379c9
- **145.20s | G4** Action execution cancelled; refs: 3c336289302141a4a75495dcc39d8d0a
- **145.60s | G4** Action execution cancelled; refs: 936d95cdd82d44ed92291f3b2336788a
- **146.00s | G4** Action execution cancelled; refs: 72fd3a7ceb5a4ddea88eb0f45e008bcb
- **146.40s | G4** Action execution cancelled; refs: 7a7b5ad2f1d1432292a4f28d7d510634
- **146.80s | G4** Action execution cancelled; refs: eb1aaad3e5844c6bbd7815db6c4d7d27
- **147.20s | G4** Action execution cancelled; refs: 98df4398b36b4b2d9fe7fe437fd2933d
- **147.60s | G4** Action execution cancelled; refs: 02fbf3dfd3534b11954b885be8feeeef
- **148.00s | G4** Action execution cancelled; refs: 93119fb029674d818d7b168b3cad157b
- **148.40s | G4** Action execution cancelled; refs: b0e2eec47246420283436a9be00a3189
- **148.80s | G4** Action execution cancelled; refs: 5e2ec04aed944909a12b53f4f55fd97c
- **149.20s | G4** Action execution cancelled; refs: 6469c176d98541cd9a99031c41db050a
- **149.60s | G4** Action execution cancelled; refs: a300f69f947e4ef79f925d8686ce5213
- **150.00s | G4** Action execution cancelled; refs: b19012334ad34b26acd82800409c2df9
- **150.40s | G4** Action execution cancelled; refs: 4be337187cbc4c11adeced57a74ee6cd
- **150.80s | G4** Action execution cancelled; refs: 85425308d92b4cc3bab2ae2f27cbd677
- **151.20s | G4** Action execution cancelled; refs: 19713da1f2bc4458bd4f34abf60754e3
- **151.60s | G4** Action execution cancelled; refs: 9211b26cabc34797b2948a71b28d54dc
- **152.00s | G4** Action execution cancelled; refs: c121718f36dd47a7b79c064393de45f4
- **152.40s | G4** Action execution cancelled; refs: 7f8d53ff14744f799952affcfe95e478
- **152.80s | G4** Action execution cancelled; refs: 0fa117cc339544bab71807929921e27f
- **153.20s | G4** Action execution cancelled; refs: bb9f94ef07c9496a9a9e4d5f91c145ba
- **153.60s | G4** Action execution cancelled; refs: addd27fc4a144cf5943f5a3c4eb644a0
- **154.00s | G4** Action execution cancelled; refs: 64c05fe2dfdf4edd86a01f207b11c812
- **154.40s | G4** Action execution cancelled; refs: 622bf6e53a634b15ac8840a06160bd55
- **154.80s | G4** Action execution cancelled; refs: c01a0e9aa1c74870a2d89cf92c4e4ed2
- **155.20s | G4** Action execution cancelled; refs: 599d8fb0272b49c78427e7288ac20f4e
- **155.60s | G4** Action execution cancelled; refs: b158a3cf268b444ab6bca53ccdbb27ff
- **156.00s | G4** Action execution cancelled; refs: 6cc8c9b54e6049c8ad13c7912c19b9f4
- **156.40s | G4** Action execution cancelled; refs: 38329277f41a47798b24f2e4a14bf828
- **156.80s | G4** Action execution cancelled; refs: ad739d95423d4411963963dc7ec075d4
- **157.20s | G4** Action execution cancelled; refs: 4746cde753d74d64a2cbb0ac2c19a0e4
- **157.80s | G4** Action execution cancelled; refs: 459dbe2ff05e436fa7a6e106761375b5
- **158.20s | G4** Action execution cancelled; refs: c7ccb2caf72c484e819eb9b702b35e85
- **158.60s | G4** Action execution cancelled; refs: 1a67548463044fcbaca461bcb07bb87a
- **159.00s | G4** Action execution cancelled; refs: 2ec93f5aa9674949b9fe03cf8d21e12e
- **159.40s | G4** Action execution cancelled; refs: cf3dd63cffdd4400a6a5182b26c82396
- **159.80s | G4** Action execution cancelled; refs: 914cbf8eec6e4bc2b87fbc0d2b5067dd
- **160.20s | G4** Action execution cancelled; refs: 68262de207e44034bcb9cfabd9580905
- **160.60s | G4** Action execution cancelled; refs: e545471690b34b658eda83ff111f9242
- **161.00s | G4** Action execution cancelled; refs: d7089dec608c4bf489dadf87ac0101d2
- **161.40s | G4** Action execution cancelled; refs: 56b3dae1fc4d4393aad1df2ceb54e5bc
- **161.80s | G4** Action execution cancelled; refs: ab17b3e9e9da4e0f9a86661ff80a847c
- **162.20s | G4** Action execution cancelled; refs: 6fab4fd84ad6448fbbf85c90fe657c52
- **162.60s | G4** Action execution cancelled; refs: fdead42a424147df8c0b22a2807aee98
- **163.00s | G4** Action execution cancelled; refs: a3955ca01d1040b38ec83bde13ba0b16
- **163.40s | G4** Action execution cancelled; refs: 1f460e9830b34ac3b072820bca48c6d1
- **163.80s | G4** Action execution cancelled; refs: 2f68e786aadb4114aab5066b4c9bdf2e
- **164.20s | G4** Action execution cancelled; refs: 3ef6fd3af5ee449abb7a5c9caf76f59e
- **164.60s | G4** Action execution cancelled; refs: ab65e657501448fb9986531edbc0337a
- **165.00s | G4** Action execution cancelled; refs: f0be2eab85f140ddb7dba8fdcd3ccd25
- **165.40s | G4** Action execution cancelled; refs: b4240f52e6ef40b1bb391dce7fe3fdfa
- **165.80s | G4** Action execution cancelled; refs: 554c72a7e21f41efa1d1af3c35aa23a5
- **166.20s | G4** Action execution cancelled; refs: 8d4c69bd00f946748916e946cb19e3e5
- **166.60s | G4** Action execution cancelled; refs: 81d7ab2edc3041d099259a4f7a052215
- **167.00s | G4** Action execution cancelled; refs: 9ce9b830a8ce48999f8e883f759783e3
- **167.60s | G4** Action execution cancelled; refs: 5b5ae8df8bb846dc8eea0368aaa1f75d
- **168.00s | G4** Action execution cancelled; refs: 4c97db48ec4741a0ac33bc6195b413b5
- **168.40s | G4** Action execution cancelled; refs: 471d6cae99454896850374b22926b947
- **168.80s | G4** Action execution cancelled; refs: 25d9b37844294e0c83305384bd0f9ae1
- **169.20s | G4** Action execution cancelled; refs: f619c337ea9b40a1bba80420c1395d8e
- **169.60s | G4** Action execution cancelled; refs: 26ec0a39994d42baa28e94a298923b24
- **170.00s | G4** Action execution cancelled; refs: 87f5351b2f684e5eaa77d59cefdf2fb6
- **170.40s | G4** Action execution cancelled; refs: 337bed3c67ce4995b7b50d7af0559bbc
- **170.80s | G4** Action execution cancelled; refs: d1f86a50bdc544eaac62b209262595e7
- **171.20s | G4** Action execution cancelled; refs: 04aff093d3704536a924bcf2875f4bd2
- **171.60s | G4** Action execution cancelled; refs: 133b2212f1b24f829c522de559619ab7
- **172.00s | G4** Action execution cancelled; refs: cc78bf953c2449f19db8f46cf19fcbd9
- **172.40s | G4** Action execution cancelled; refs: 2250a3981afe49339485d74940ed4047
- **172.80s | G4** Action execution cancelled; refs: 59980b433ac84678aeea42cfa1138eba
- **173.20s | G4** Action execution cancelled; refs: 607206bb27b2427e94070994e02a3547
- **173.60s | G4** Action execution cancelled; refs: 7b7f18d8529749d5a4350122773e6e42
- **174.00s | G4** Action execution cancelled; refs: 0504843f8040420a8072c6892157e0a5
- **174.40s | G4** Action execution cancelled; refs: db649181eba342bdae08201d4cecf4cc
- **174.80s | G4** Action execution cancelled; refs: eed97f97743746db988ddf3a85a0e2a4
- **175.20s | G4** Action execution cancelled; refs: c27c1a5b208042d6ac42cd1407e715f5
- **175.60s | G4** Action execution cancelled; refs: fff6f62e492541bbb0cd8945861e9426
- **176.20s | G4** Action execution cancelled; refs: b2f7676533d744c3889d7215ed983470
- **176.80s | G4** Action execution cancelled; refs: 6fdc763142c94fbca6050f0df65aa996
- **177.20s | G4** Action execution cancelled; refs: 1e47bcce3ff9477489fae8da949ff13e
- **177.80s | G4** Action execution cancelled; refs: 2f3ef3dcfd024e9ea1bd8c8ebb9a43a0
- **178.20s | G4** Action execution cancelled; refs: 1f93d7084d47476598849a02bdd90626
- **178.60s | G4** Action execution cancelled; refs: 4883b31d2df647a485f4239e9398858f
- **179.00s | G4** Action execution cancelled; refs: 4ec40faf99ce487bbecf0e137b56feb1
- **179.40s | G4** Action execution cancelled; refs: 56bf5c62fc3748e083347359416175ad
- **179.80s | G4** Action execution cancelled; refs: 788468667e52472db8909a92a374ace7
- **180.20s | G4** Action execution cancelled; refs: f80b6cfdeeb845b699e97c1abf991c47
- **180.60s | G4** Action execution cancelled; refs: 63e6bdf19be3419eac8410c83776aa03
- **181.00s | G4** Action execution cancelled; refs: 72690ec33ce64f338768a03931188cc7
- **181.40s | G4** Action execution cancelled; refs: 23f8c4ce9a9a4a7a9769489b7211214a
- **181.80s | G4** Action execution cancelled; refs: 40def450c9114e8f89ddfeeabfae1210
- **182.20s | G4** Action execution cancelled; refs: 8cfe1e737a144a9c92b97e76d94214ce
- **182.60s | G4** Action execution cancelled; refs: bd058c68a45a4bb6a250b14a8c0f9f57
- **183.00s | G4** Action execution cancelled; refs: 0a29354ddbc948d88d69c9d0872d64a2
- **183.40s | G4** Action execution cancelled; refs: 5721eb4f6e8248e29d12a82f03c4b223
- **183.80s | G4** Action execution cancelled; refs: b09deea19f2244bf92c161df58bb095c
- **184.20s | G4** Action execution cancelled; refs: 30c248bea55f42b3a93548aa07331303
- **184.60s | G4** Action execution cancelled; refs: ac1b99e7f3584a63ac59df9f0a0aa64c
- **185.00s | G4** Action execution cancelled; refs: 80b52233e5214dba82629c471a9e6618
- **185.40s | G4** Action execution cancelled; refs: 30a50c1949e64678a918b3be977387e1
- **186.00s | G4** Action execution cancelled; refs: 71b6a5f2b759401782a8086030b45ffd
- **186.40s | G4** Action execution cancelled; refs: 73164919827c421aa8ed099e7beabc04
- **186.80s | G4** Action execution cancelled; refs: 54d3da5cdb2a455480e01d1dfee6006b
- **187.20s | G4** Action execution cancelled; refs: 8a8d865082b442919915418ecbcf7289
- **187.60s | G4** Action execution cancelled; refs: b07285caab654672a57a97f42560a909
- **188.00s | G4** Action execution cancelled; refs: 07485ae0424e442eaedef63e8106ef56
- **188.40s | G4** Action execution cancelled; refs: 0a5b414777c74322826d8cbf64e78070
- **188.80s | G4** Action execution cancelled; refs: df623d6a2bbc4725b9337a2ae2dbbc2f
- **189.20s | G4** Action execution cancelled; refs: b95b720988c74dcea9cdf91163ee14a6
- **189.60s | G4** Action execution cancelled; refs: 2fd6eadbeda74f0fa40ce5b01eaf4ed5
- **190.00s | G4** Action execution cancelled; refs: 8412b9a1da114763b7bf4795438949ed
- **190.40s | G4** Action execution cancelled; refs: 61d029def87c45c2bc0ee6a722e08585
- **190.80s | G4** Action execution cancelled; refs: cf0bb6cbd9774118aec63c25f4506c6c
- **191.20s | G4** Action execution cancelled; refs: 62a4ae2f7224452c8e867a2246d30559
- **191.60s | G4** Action execution cancelled; refs: da39bdc8678f410585fffa91033648ed
- **192.00s | G4** Action execution cancelled; refs: 8b79c4b6fb844283bf81ad9e96b67b1e
- **192.40s | G4** Action execution cancelled; refs: 8fd4e179daa6452ea25759e8e9225a83
- **192.80s | G4** Action execution cancelled; refs: 91292c9219aa482cb442c8e01818611a
- **193.20s | G4** Action execution cancelled; refs: 3b36f8e8f7e040f08435f0849628790b
- **193.60s | G4** Action execution cancelled; refs: 9d3435abd34e46c98e9548cb58d53121
- **194.00s | G4** Action execution cancelled; refs: e2953dbb31d24fb8baf2e9ff1979e0e9
- **194.40s | G4** Action execution cancelled; refs: 1c6aea21ef824a57bb3b60b2bef7ecc9
- **194.80s | G4** Action execution cancelled; refs: 5714a736fa88466c9dedcbe45886de48
- **195.20s | G4** Action execution cancelled; refs: 42b75c2c24e44447959229da454e3507
- **195.60s | G4** Action execution cancelled; refs: a76855886c6d4d819621c0056ac42c3b
- **196.00s | G4** Action execution cancelled; refs: 1e5aad35f4954e09b2b35ad1721d331b
- **196.60s | G4** Action execution cancelled; refs: 61c9dedfc92b45b4acac39c272ba3e40
- **197.00s | G4** Action execution cancelled; refs: 2e5e73de192b44a1a36f6452ee3a1552
- **197.40s | G4** Action execution cancelled; refs: eb1637b991b740a6888f4fa73ec7024e
- **197.80s | G4** Action execution cancelled; refs: fe6e11d7eba3483eb7e2926d793d1364
- **198.20s | G4** Action execution cancelled; refs: c27fc70d5b7a4108989ef84183f00cb9
- **198.60s | G4** Action execution cancelled; refs: 0dbb2d125fda4b60a9276667eaa2f253
- **199.00s | G4** Action execution cancelled; refs: 2022ce84e6c747f79bb313138146e8ad
- **199.40s | G4** Action execution cancelled; refs: 90fb2b8a625541fcabf128714d5c85fb
- **199.80s | G4** Action execution cancelled; refs: ac817a933c8f4995a85501888e7a80a2
- **200.20s | G4** Action execution cancelled; refs: 866c26280fc84f3a8e2a4b2a325dcf7f
- **200.60s | G4** Action execution cancelled; refs: aa1ea8333e714b2cbe1f533e5afb7cf4
- **201.00s | G4** Action execution cancelled; refs: 1b43ccb60a3a4218b981c33a0387fa19
- **201.40s | G4** Action execution cancelled; refs: 90b2672a6e114462aa393f9aee645738
- **201.80s | G4** Action execution cancelled; refs: 6347ebc4cadd430ba2d5c7d41484b69e
- **202.20s | G4** Action execution cancelled; refs: 1e92374087f045f08b0b5acd578d9b54
- **202.60s | G4** Action execution cancelled; refs: 7ac6dbca94d943adbfacb53cbecc2b85
- **203.00s | G4** Action execution cancelled; refs: 25d85c10e6f64322b04b00dc947603e9
- **203.40s | G4** Action execution cancelled; refs: fd7c17a8375f4091b54c7b31706affea
- **203.80s | G4** Action execution cancelled; refs: ddfb4d7a1f474127aec2081855cfce6e
- **204.20s | G4** Action execution cancelled; refs: acf8193fb4ed4f9297aa04c2db35192e
- **204.60s | G4** Action execution cancelled; refs: da9a9d0c77df414da4264c489b5d12ae
- **205.00s | G4** Action execution cancelled; refs: 60d39d5a43934b33a992b1cbb175054c
- **205.40s | G4** Action execution cancelled; refs: 5133c4eb89ad4ef98a22d7541ef6ab4b
- **205.80s | G4** Action execution cancelled; refs: 14fb80b9de8f4dc59a310dc54bc14ab5
- **206.20s | G4** Action execution cancelled; refs: 5d9cf9ac440c4ab397d0397f02a7a7ff
- **206.60s | G4** Action execution cancelled; refs: ae749bee6dc240838b24df786a524312
- **207.00s | G4** Action execution cancelled; refs: a2ae147e2f574434b3d0fe75321540b6
- **207.40s | G4** Action execution cancelled; refs: 81881112f5c44af5aa95e19b2af4029f
- **207.80s | G4** Action execution cancelled; refs: f7fd5c1c18e04a7b9fa43cbdba94dd40
- **208.20s | G4** Action execution cancelled; refs: 29437063923a48e6890e8d0551310814
- **208.80s | G4** Action execution cancelled; refs: b24279cf469048a28d2f0528d8295b97
- **209.20s | G4** Action execution cancelled; refs: f9fe9487e33b4da186cfc2dc8cf47a8c
- **209.60s | G4** Action execution cancelled; refs: bada5782483a40ab8e506c890445e1bd
- **210.00s | G4** Action execution cancelled; refs: cb0bf6e7f0584f72b66e4b5841866b5f
- **210.40s | G4** Action execution cancelled; refs: 1674b2b311e64f33bef5811d9ab11392
- **210.80s | G4** Action execution cancelled; refs: fc91eaf5b5634ce484768d194fcfa322
- **211.20s | G4** Action execution cancelled; refs: b09b7fdb13584636b90ca86c3a2f1f26
- **211.60s | G4** Action execution cancelled; refs: bc17f0f04c5441c9a362d87874f1bc56
- **212.00s | G4** Action execution cancelled; refs: 1de8b86ce9f6434bae4b77b592a400bf
- **212.40s | G4** Action execution cancelled; refs: a328abfd239c44e192a1a254911c7244
- **212.80s | G4** Action execution cancelled; refs: 6520d85944d341aabf3f30ff4631d6b5
- **212.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4256; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: d9a9e009fb994517a93daa4ff682ade0
- **213.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: 9e89ce75214443af91c946e2550d10e9
- **213.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 805d61259c6c4649bf82d51c13175d09
- **213.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4260; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 213.2s; refs: f8552f1212d54b42a0643d6f71da0637, 1d9e20584eeb4ecab4244a82c2a7fdf1
- **213.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd3af15e965e452ebe3d8cea4a948544
- **215.00s | G4** Action execution cancelled; refs: b7e91d024f064347aea5cfe61df0dea4
- **215.40s | G4** Action execution cancelled; refs: 9f376c286adf416a8a64e347de5dcdef
- **215.80s | G4** Action execution cancelled; refs: f52e024d37b749b0b81f4afd5c89291c
- **216.20s | G4** Action execution cancelled; refs: e86f5b61ccee4ba98006bcfda243cadc
- **216.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 254f74b244984847a50b46ec840c49cf
- **216.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b2bff0a19d674262b25c380d155f4d78
- **216.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9942f1ba09d41d69ff0b15ab8f0feda
- **216.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7a6e7c7db0ac46938ca95b4d301fdbe8
- **217.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b62cf57a9b334d9397dc9a52d5060a43
- **217.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8a65fe49efeb43d591c3fd5f60840f68
- **217.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 357b16a3845e47a99d0c5b5c3d10e163
- **217.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03891f49464d4f92b59c5dffde77aba7
- **217.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79781efdbfd14a688c2184bb23d8a9c1
- **217.80s | G4** Action execution cancelled; refs: 2e56478bd7a0408daf65d87f0927435d
- **218.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: bec4e919d562422a80fbe372f23b1342
- **218.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7806598bbda1468fbf273e30f044d14a
- **218.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38390c252dce4e6e8b63312e7e58aa6c
- **220.00s | G4** Action execution cancelled; refs: 95fc0cb0a8ee4e53a83c2ae344491bf4
- **220.40s | G4** Action execution cancelled; refs: a35f23f8f2814376a4b3ba95cdb1d266
- **220.80s | G4** Action execution cancelled; refs: bde558bffc5d4687b2a17139e8a0765a
- **221.20s | G4** Action execution cancelled; refs: 2fc729df21c241248dd8548b51a0966c
- **221.60s | G4** Action execution cancelled; refs: 573bd43c4707497abd4ab6836900f402
- **222.00s | G4** Action execution cancelled; refs: 4e8e8ea03aec43e08b46834c76a1aece
- **222.40s | G4** Action execution cancelled; refs: 93c2a87d6365411286971313c646c044
- **222.80s | G4** Action execution cancelled; refs: 40da20694f2545b8a8918365e5633682
- **223.20s | G4** Action execution cancelled; refs: fde4ab66b3184f9ea82bd0f6274aca37
- **223.60s | G4** Action execution cancelled; refs: a2b375eda3e74a88b832561fe7094098
- **224.00s | G4** Action execution cancelled; refs: 99ff5b0ffdae45e58f2ceb5605e01c54
- **224.40s | G4** Action execution cancelled; refs: f4ef717ca48a4f45b805dfeac5852dd8
- **224.80s | G4** Action execution cancelled; refs: 838a6d5a6c3743d28471d511a6aa9ebd
- **225.20s | G4** Action execution cancelled; refs: 36df6dffb4af444d938cc1545f9ae853
- **225.60s | G4** Action execution cancelled; refs: c31a3cea6b8b4b22a22fc8891f531a97
- **226.00s | G4** Action execution cancelled; refs: fafacb80a82e4bde86dc62fe067e6483
- **226.40s | G4** Action execution cancelled; refs: 9400bf3e03d74988a91e74b1b0125a1b
- **227.00s | G4** Action execution cancelled; refs: 275aeab9b69f4bbd881f51b9f09b577d
- **227.40s | G4** Action execution cancelled; refs: 0ae5e747129a4144b7e375ec85166d65
- **227.80s | G4** Action execution cancelled; refs: 7f1f29efec9044bf8b653740a323639c
- **228.20s | G4** Action execution cancelled; refs: 9b61bc60c0564eceb32cfc76f6940135
- **228.60s | G4** Action execution cancelled; refs: 2ac01fa92d23434eaa63fcef0fde10ba
- **229.00s | G4** Action execution cancelled; refs: 5e166905fe44450793b9ad0c92753906
- **229.40s | G4** Action execution cancelled; refs: 8cccc01222c245f1b497b1e35d0c5278
- **229.80s | G4** Action execution cancelled; refs: fdc4cf3a7f3e410fbd5a691e5e678dd9
- **230.20s | G4** Action execution cancelled; refs: 5f0aebbd2f4f45e98cf46b256301538c
- **230.60s | G4** Action execution cancelled; refs: bbf18f44b2844af19b42a689dc28b7c8
- **231.00s | G4** Action execution cancelled; refs: ad80c812b9eb4c3eaa41a6e579b64b86
- **231.40s | G4** Action execution cancelled; refs: 114f222411c34c4cb9be518e7c8cd88a
- **231.80s | G4** Action execution cancelled; refs: 5e2e410d72c7475f9613c7b4414c38dc
- **232.20s | G4** Action execution cancelled; refs: 4a10a0eec6b848f0b14bc55d3a88b968
- **232.60s | G4** Action execution cancelled; refs: 77956ea063804f6797f249ed67339a91
- **233.00s | G4** Action execution cancelled; refs: c66a48d1bd7941bbb3f6918f33370baf
- **233.40s | G4** Action execution cancelled; refs: 41b91ac3a47c4217a37501850b359367
- **233.80s | G4** Action execution cancelled; refs: 443939e9ce57435d94151b4f3ec5e643
- **234.20s | G4** Action execution cancelled; refs: 54d614ea5739478582026ed38e7f9d41
- **234.60s | G4** Action execution cancelled; refs: 049f610e87be44c79dd5765001d66eed
- **235.00s | G4** Action execution cancelled; refs: e6113f8e3d11413fb9197fd079e29d9f
- **235.40s | G4** Action execution cancelled; refs: b5e33a593e624e88964e54369c0f2a3f
- **235.80s | G4** Action execution cancelled; refs: be45c0725c3545b1bb49959f472be576
- **236.20s | G4** Action execution cancelled; refs: 248f51f2937e48ed9875bd8e8a33b83f
- **236.60s | G4** Action execution cancelled; refs: 24f0c69e98174486a16041cbd881ebf3
- **237.00s | G4** Action execution cancelled; refs: 5787fbc446154dacb950b8b3ce1316d4
- **237.40s | G4** Action execution cancelled; refs: df5db637a543413f80d603b341133534
- **237.80s | G4** Action execution cancelled; refs: fb9bfc6f52fd4a78a5260d4e170a1ab3
- **238.20s | G4** Action execution cancelled; refs: 8d4f6822f1594d4ebe7481270c1050ee
- **238.60s | G4** Action execution cancelled; refs: bdfbee5e21724334bc833db8831ce7ca
- **239.00s | G4** Action execution cancelled; refs: 93f222a5a4c2478ebc7d09167a338072
- **239.40s | G4** Action execution cancelled; refs: e48e8edff8a54b5d82640447dc9ca2b3
- **239.80s | G4** Action execution cancelled; refs: 25bc52b5f46b4f1c9f131ce2cd6f9191
- **240.20s | G4** Action execution cancelled; refs: 3ed4a1f4d2b245db836dc8bdb68732aa
- **240.60s | G4** Action execution cancelled; refs: 578943434b044834bb1894bae8255f9e
- **241.00s | G4** Action execution cancelled; refs: ffaba908e9ba41cdb41dcc81c92f2359
- **241.40s | G4** Action execution cancelled; refs: c53e08b5c388446a9a7e2e1153ad4aa3
- **241.80s | G4** Action execution cancelled; refs: 354c878611d343dfa4eee248468431d5
- **242.20s | G4** Action execution cancelled; refs: 2f1e55ec238e43cea97def3cdd320798
- **242.60s | G4** Action execution cancelled; refs: e621265cf17e4f179175fcfbedab6e59
- **243.00s | G4** Action execution cancelled; refs: f359ed0a399c4762ba68802bed58542e
- **243.40s | G4** Action execution cancelled; refs: 2576cddd28ca47e89dafa1e36c42d3c8
- **243.80s | G4** Action execution cancelled; refs: ec09c580edae44ddb980e395eec271e1
- **244.20s | G4** Action execution cancelled; refs: 2e2ada1a48a347e9aa3d4bbcf49e4c42
- **244.60s | G4** Action execution cancelled; refs: 0f705cc9b0c44a128a879cbedce909d7
- **245.00s | G4** Action execution cancelled; refs: 871f2b7b19ef443fb4a74f4456d0df42
- **245.40s | G4** Action execution cancelled; refs: 00b62f7c31b244dfbcc3d6be8131e0db
- **245.80s | G4** Action execution cancelled; refs: e989f9c885b7439c88ab545ba50caa0c
- **246.20s | G4** Action execution cancelled; refs: 33fa58c4000f4ca9ad728192abf20539
- **246.60s | G4** Action execution cancelled; refs: e64cc12b6fbe429ab3eb0794214e7fa7
- **247.00s | G4** Action execution cancelled; refs: 33f6799359eb4038be2bd233864a1f85
- **247.40s | G4** Action execution cancelled; refs: 9209b2f26e6a4084ae59162c19137a39
- **248.00s | G4** Action execution cancelled; refs: 6ac60317483f4352b9370cf9148d3bbf
- **248.40s | G4** Action execution cancelled; refs: 84a32f2e4150438c99075e47d291fc73
- **248.80s | G4** Action execution cancelled; refs: ba38909a72d54d9795efe7d0c7a7154c
- **249.20s | G4** Action execution cancelled; refs: 2a310ce1e8a24d7dabde51d16084dba1
- **249.60s | G4** Action execution cancelled; refs: 874228c09a91424186e3d4b0f5542047
- **250.00s | G4** Action execution cancelled; refs: 56331db3dcd34430b0145a6f51c331fa
- **250.40s | G4** Action execution cancelled; refs: f0dd3c11ccab47c18938cb6c112e505e
- **250.80s | G4** Action execution cancelled; refs: 803e27470b584648bd023aae6c28454c
- **251.20s | G4** Action execution cancelled; refs: 0c4fbd9e5cf747208787a458217a90c3
- **251.60s | G4** Action execution cancelled; refs: a21178b418b846beb183c0dff0f73486
- **252.00s | G4** Action execution cancelled; refs: 549f522cf5c44323b354bb1d0d1a8cc6
- **252.40s | G4** Action execution cancelled; refs: a8ad552c05ac40939a9dddbba1f46326
- **252.80s | G4** Action execution cancelled; refs: 2d8e554bb2e343a4801d8aa05c0fc908
- **253.20s | G4** Action execution cancelled; refs: a529a19d003e4454ab07828c089902e6
- **253.60s | G4** Action execution cancelled; refs: 21244e3570cd48349f582e83836f02bb
- **254.00s | G4** Action execution cancelled; refs: f03c54b470454d1db9de6a7fe6f99bff
- **254.40s | G4** Action execution cancelled; refs: 3716960121174bbb8e5caa9f250a117b
- **254.80s | G4** Action execution cancelled; refs: 1f7e2fcb65b9492d92e8ba8e7ae7334f
- **255.20s | G4** Action execution cancelled; refs: 0248233e3cd9422da3fa9ca20e50e8a6
- **255.60s | G4** Action execution cancelled; refs: ba36d0e1d7a047cf89041ab31959ab0c
- **256.00s | G4** Action execution cancelled; refs: 6d0abc4a478a4c65a403f5b0837edf1f
- **256.40s | G4** Action execution cancelled; refs: db0cd3380836400a9e7675a986900eef
- **256.80s | G4** Action execution cancelled; refs: c6f693ac8db2459e959c838e63537e5f
- **257.20s | G4** Action execution cancelled; refs: 6d6f2a7fb41f475691252b5ebe1b1903
- **257.80s | G4** Action execution cancelled; refs: d515d1534f9a4d9baa4a2a9d6cd2394f
- **258.40s | G4** Action execution cancelled; refs: 4da9e6fed0df4b0e91ba39511f779c93
- **258.80s | G4** Action execution cancelled; refs: 3acc978a59ed48f7916c61174f11d4d7
- **259.20s | G4** Action execution cancelled; refs: 00e5bf3ceaea42a89cd79792b2c19ad7
- **259.60s | G4** Action execution cancelled; refs: 3cb16af6edce4de698a86d99a5b8c54d
- **260.00s | G4** Action execution cancelled; refs: 239bbc43661241fd834ce0cf2a45a75c
- **260.40s | G4** Action execution cancelled; refs: f3ecd4003caa41dcb687e748945a5844
- **260.80s | G4** Action execution cancelled; refs: 105e57d1de5f4c81a506ca78a9d811db
- **261.20s | G4** Action execution cancelled; refs: e408d7c15fd04d44b52f9211c7edab79
- **261.60s | G4** Action execution cancelled; refs: 97f58280bb494ead835d8ee100aac172
- **262.00s | G4** Action execution cancelled; refs: 81065a1a3805447e8219535b22035030
- **262.40s | G4** Action execution cancelled; refs: 3daf58b693d74e9985650b67f64bc675
- **262.80s | G4** Action execution cancelled; refs: d26bceaa0da74cd9b2f6b50877e03941
- **263.20s | G4** Action execution cancelled; refs: 26a0090a23bb41f39832eb6b147fd0d4
- **263.60s | G4** Action execution cancelled; refs: c6f7ed6ecf7247d0992a24b035ac6d5f
- **264.00s | G4** Action execution cancelled; refs: 7627d10abe814dfbb84581383b944db0
- **264.40s | G4** Action execution cancelled; refs: a0a64ce35e39417596eb5033764a482b
- **264.80s | G4** Action execution cancelled; refs: 123182c92cff4c56bdfcc2eb619e2d63
- **265.20s | G4** Action execution cancelled; refs: c18fd03b40974547bdc78ac93b9869df
- **265.60s | G4** Action execution cancelled; refs: de26261c2a864236bec98dab4d9c3d1d
- **266.00s | G4** Action execution cancelled; refs: b4e37638bb484e2bbfb340b926a61a3e
- **266.60s | G4** Action execution cancelled; refs: 5a8d1b36ac0a4d06a8e3b6625d5ff2a3
- **267.00s | G4** Action execution cancelled; refs: c1db6129ad8e4e8c9f173cebccb3a543
- **267.40s | G4** Action execution cancelled; refs: 8a756f75ac734b04b61f5b39bbd93ae1
- **267.80s | G4** Action execution cancelled; refs: efcb121a9a9c4ab7a236d30b38adf9f4
- **268.20s | G4** Action execution cancelled; refs: fcc07b4d824c472c936f08e1399e8936
- **268.60s | G4** Action execution cancelled; refs: 374a554b44f24d87bf86ca86c39a04bd
- **269.00s | G4** Action execution cancelled; refs: 48cc3fbf73ab4357b6c907082cc3b16b
- **269.40s | G4** Action execution cancelled; refs: a5bf282ab4c644e395cdb5e42b178edb
- **269.80s | G4** Action execution cancelled; refs: 5c6398c99dfe4b0897101eb293f100b8
- **270.20s | G4** Action execution cancelled; refs: e76a5823171a4afbbc3167861509afaf
- **270.60s | G4** Action execution cancelled; refs: b2a7fd09b2734c139fb356f2c8f65e16
- **271.00s | G4** Action execution cancelled; refs: 74fefe0db5294e489bfd3ff17055dacb
- **271.40s | G4** Action execution cancelled; refs: f1fea22e8d834deaa9a5ed5b69640c25
- **271.80s | G4** Action execution cancelled; refs: 2be1356f04324db0a5a52547ab5913b8
- **272.20s | G4** Action execution cancelled; refs: 6a33f90c7c8c42299fba239f4e0ca695
- **272.60s | G4** Action execution cancelled; refs: 035e2ec39a9645e7968be6a7a5555850
- **273.00s | G4** Action execution cancelled; refs: b6447192823d4d49b3d8161b6afb00db
- **273.40s | G4** Action execution cancelled; refs: b677f44f628a463fba4d1b4e7b9a8806
- **273.80s | G4** Action execution cancelled; refs: 2f396a24e43d4593b21b3d5739950211
- **274.20s | G4** Action execution cancelled; refs: b3f9eb7463974ff08198527a0617029a
- **274.60s | G4** Action execution cancelled; refs: 09871b5a56c4480c95a16dc9112ef874
- **275.00s | G4** Action execution cancelled; refs: e87423c0f77643d484c8203d5cf3e53f
- **275.40s | G4** Action execution cancelled; refs: 24d49b0364004de48fbd03aa6c0a4996
- **275.80s | G4** Action execution cancelled; refs: 74a20ac4131545cd832c76b14dd5ea8c
- **276.20s | G4** Action execution cancelled; refs: b397866633834a73ad941a991fc1e4ee
- **276.60s | G4** Action execution cancelled; refs: fbbac79932de46169ac8e140193b2a7a
- **277.00s | G4** Action execution cancelled; refs: fad489d424d8434d9090db83857f8d5a
- **277.40s | G4** Action execution cancelled; refs: 424935cf573a4bdbaf5284b0ecbafa8e
- **277.80s | G4** Action execution cancelled; refs: b179e48abb51404aafa891191df7df1c
- **278.20s | G4** Action execution cancelled; refs: a1a15ef16d7b4b49b2f7733285d42aee
- **278.60s | G4** Action execution cancelled; refs: df06198f24044f5b90a7203c39164dc6
- **279.00s | G4** Action execution cancelled; refs: 43d2c7ee5af049b6862b32986d651e74
- **279.40s | G4** Action execution cancelled; refs: ff0a4a6389584148837dd395695c898a
- **280.00s | G4** Action execution cancelled; refs: c4c741cd0186474699e6d0d377f972ad
- **280.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5600; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: 63c72a3a0f304f4ea494e15916e77142
- **280.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: b27683dcd7a04ae2bf677b845ff045e1
- **280.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 872256419d3b4c66b511c582c66186e5
- **280.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5604; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 280.4s; refs: 236a9d4f037e4c0b931dabe7fe29770d, a4a593642e15488f80c2e95cb29024a4
- **280.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c9135364fe9c4ceeb933bdf679442983
- **282.20s | G4** Action execution cancelled; refs: e8fdb185b74747a98254694cc936e616
- **282.60s | G4** Action execution cancelled; refs: c0d14defb1d547018b0756fadc54265c
- **283.00s | G4** Action execution cancelled; refs: 9aba08e633884878bd94155f2344085d
- **283.40s | G4** Action execution cancelled; refs: 2a344d37ffe04a519a9377857416db92
- **283.80s | G4** Action execution cancelled; refs: 439ae4dd88e3457ead0f93abb9eaee05
- **284.20s | G4** Action execution cancelled; refs: 995b9256fd5e4a1fa55d611639850bf4
- **284.60s | G4** Action execution cancelled; refs: b017209ef41248b29d86fd641fb0d420
- **285.00s | G4** Action execution cancelled; refs: c997a0f9bff64e88ada7a7368bd91ed0
- **285.40s | G4** Action execution cancelled; refs: 4ef3b1fe2ecd43f1b9f97d78a79f3b71
- **285.80s | G4** Action execution cancelled; refs: 84c163ab2f9d4ca282e55685046c1a6c
- **286.20s | G4** Action execution cancelled; refs: 7340f91cedb24925ace5d3554f5532d6
- **286.60s | G4** Action execution cancelled; refs: 0b3ac79d84154ae8a4727453d59db366
- **287.00s | G4** Action execution cancelled; refs: 242838f293ef4c44b984c0c92ce57204
- **287.40s | G4** Action execution cancelled; refs: eeecd6b0d7b14565b7c5fd0391279289
- **287.80s | G4** Action execution cancelled; refs: 50c9c3863e2b4557beae98aaeca49296
- **288.20s | G4** Action execution cancelled; refs: 4fa10468c8cd446984c57f008d00ebcb
- **288.60s | G4** Action execution cancelled; refs: f60aedff4e9b49759bfb26008aac276d
- **289.00s | G4** Action execution cancelled; refs: 197884c950ac438ca9e3e4ca568426d0
- **289.40s | G4** Action execution cancelled; refs: d92746618a6e4dd5a8e9433e9ecede09
- **289.80s | G4** Action execution cancelled; refs: fad570c06e9a4e8fbf62b7962efe23f9
- **290.20s | G4** Action execution cancelled; refs: f19e5fb192614f59a89df9724d8ee370
- **290.60s | G4** Action execution cancelled; refs: 55f7cd2ef5a5463b91ea22c49191e28d
- **291.00s | G4** Action execution cancelled; refs: abe07c6f609344fd823942d5202ecc38
- **291.40s | G4** Action execution cancelled; refs: 4643f8b4167f43eb9285ef5dbc0c0fca
- **291.80s | G4** Action execution cancelled; refs: 2f987d87c6074da4bcad24da28e73e27
- **292.20s | G4** Action execution cancelled; refs: b973fca479904bb98e00373b3716aa6c
- **292.60s | G4** Action execution cancelled; refs: 20f5c6d5f7a745db9a89348101f6e9d4
- **293.00s | G4** Action execution cancelled; refs: ea5e7b07f2524dc69e363277484826e1
- **293.40s | G4** Action execution cancelled; refs: a56ea85f636746758cacab4c6758afbc
- **294.00s | G4** Action execution cancelled; refs: 53693048114b4ae59b27a70a429d5e54
- **294.40s | G4** Action execution cancelled; refs: bffe6fadd5904c0a954e5e108f3ea8cb
- **294.80s | G4** Action execution cancelled; refs: 2ee2d55ccbc24f72a5e856de3f1c373c
- **295.20s | G4** Action execution cancelled; refs: 398c58dfc3f8410589bab1fad769439c
- **295.60s | G4** Action execution cancelled; refs: abff2bc24ac0437d80c843ca46b76a29
- **296.00s | G4** Action execution cancelled; refs: 933fb325303741afbeb04606fab7a044
- **296.40s | G4** Action execution cancelled; refs: 6013412c31b148be9c99ea6ac1505e37
- **296.80s | G4** Action execution cancelled; refs: d3faf69992f94ae98abf43c6698fb083
- **297.20s | G4** Action execution cancelled; refs: 8f87a13116d34edcbcdd7c6829ded9a3
- **297.80s | G4** Action execution cancelled; refs: bbe2399dd692407b8efb143053615cda
- **298.20s | G4** Action execution cancelled; refs: 216f646870a84b928a085057bcf60df0
- **298.60s | G4** Action execution cancelled; refs: e7e31df92a0044988d58e5adbffa4cb6
- **299.00s | G4** Action execution cancelled; refs: a88c47f6979945a2a7cd5ca5e8e521b9
- **299.40s | G4** Action execution cancelled; refs: 67580a8fa5b64931a6c0a252d3f1ae35
- **299.80s | G4** Action execution cancelled; refs: 15ab3bf12fe6465395cb0a8614d3eff7
- **300.34s | G4** Inputs released during interruption; refs: 70fc47acc62f4075802cad5254a55bb6

### blarglike — 20261231T130010Z_r01_02_blarglike_blarglike

- **0.60s | G4** Action execution cancelled; refs: c6d58a4190254a69b002d45375b6dec5
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 51c6d79e5719446ca784f3602fd62da1
- **0.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: feb03e4368714d9482ded63660cefcc6
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0959c1397f594d438cf7b2918ba34fa9
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b00992a3c5c542dfb0198fd00e4154da
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f431d4d4810f4b1e974d498c35bf6ffd
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 3f78fb150d6c44ab83f8c3d34603e288
- **1.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff5f76b747264666a2b1a2058b9699f9
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:24; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ecf761553c464ef09de8030ccae5ec3c
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3269030e66ea4ebb829a584092708257
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 747d9c7881694831b093a85b609f5d4c
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 96fce702365147b39f9874b375f29645
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa5d26530fad48b6bd9e64ee09ea4afc
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b2542ee3536402e90db19150ead28c1
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c9055b689ec04da992a7553892eeb3d5
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be8806827e154ec9b07cbe5934032b88
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:40; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 95f4ddcb47aa431ea88edecea4888c90
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b2557e6a98f4ecabeeead3a07782d9c
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7c56eb237a0445bfb4df00e4d7664fbf
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2426378dda874827ad4055a6dffe347a
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 23dfca9581554a63a434aa722b0ece01
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24fd113342fb4f6487ef72e198e4ffe2
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 721d804185904a42b9946fc815f8a285
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7149adaf21047f5bd0335c69364ead3
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d77b311091c9458bb9963579a2c08f01
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bbd0d3e7f5d14314be0a00a7ded18984
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 22c035ddc89f43bbb0bd3a850f2edb6c
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 914fa22350ae4220b4bb53d29d81b3c3
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b8ff64faadc4296bb0cd16e91cb71ac
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2cd2ea4754ca461d802a2969183c4adf
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 2a7dedb196104264aba57a31d91ab78a
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed8b0580ab1c42d18e5cf5a46e41a6bc
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c352f83fcfc46f3bf4f09455423c5f8
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f74dccf887a24bc6a5facb7aae4c7a41
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4912da84be6a49d5814b1cb26fbd20c6
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 181568030b2b42798940fbe60b308fa6
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f8d6a46cca042d9b3535b1c98b80b16
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3dd4b6a6933f46d68da9389fa982307e
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2581ae005bb34844bf0d1033e3b4fd4c
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b099f6ddffde4671ac597d32b21009d6
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 60dfb096404242f99a48007b7d0e5f75
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 43ee7023e5e14abd82b60b8735496cbb
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cbea21eec8e34c6c815185724e4d051b
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6584ea3186194a29b0c09522468ad3cc
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 105213e393ec4471b55dfc37f4aa3cd6
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 39ad63a104a94e26b67bcf57f34df375
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3004ef6069eb4843b3097eca97cd3806
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37aa967a6e0d408fa35205666646c7be
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b330663de8db4ff99f63fb3c81ee63ca
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96dad028947b441c8b87b978f67ee4d3
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c8330fc3ea364889888d90350507a375
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c4d0503bc4542a0a9839b9850aad096
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e0ef702506bb40ba813cb8f6f0a61ba9
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 297e3c8df13548eaacbc80860197d6cb
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0946cc230df34f9194ba5dd32c3259e1
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54d27f7191bb4b00aef7a55589f68a40
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a1517b8f2cd47f48b642c6dc270571d
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6da438e09c19411ab184e3e15992a41b
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: d8356503296646d1aef8e9f450d25ed1
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4cda9cc7428e498fbe133579b131ee65
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8a859efc37345639d0dae538b953c06
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 588db844afe54e61a4931a45c65d3fa0
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 86f983663d8744fb95e13c38e256283c
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a50428bc6f14e88ba44f19bfcd009fb
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b559bddb4c02403a95a333e16091c68f
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75f46888c8444828abe8239fc9739b06
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7318b79c544c48f5b657f13e928416bf
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 503b9f3a25444bb19c71e7994b67b402
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b72a62662f8344e4970add3c77de394c
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2115b4b76bb24125a388c53772926395
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: b5c9bb53705742d9bcbbe3e4177a8721
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a4ccbe48e51430eb0a88bbb417379c4
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae3395249f964fa1a4be4eb4f7d3bda8
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0da55d8dc280474e8d169d053c753979
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 46e090a5927241058aa629ca071449ea
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 99c3642c6db84ecdbe4f599302b02963
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9bfa5d6aef32415788a4b96cdc812c63
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a6abb8ac7c94bc7a6e537371dde99ca
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 2e6b26e3ee9346a9a77b93757daf8d73
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6406f6ddfe64b9b8ff07334fa0e177f
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 457f94c3b1474d3b93b9e754f6da3dbb
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4472aebe4af443f3a256d5e43503f02f
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ed58c17f3b504dc2950d469da0ac6c58
- **9.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53fad34d09514be8a448990ea792ad1d
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6bb758905ff641b99d046b906172025e
- **9.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01342d9616404b4dbc2d275421b31e2c
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cd0a8f3627234058905fda5e6902d094
- **9.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29195b8f93594c7f826b33239f23847d
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1c45c6ccc370490eadde4b0bf6df665b
- **9.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec0d230c5fc74f85835b56fdfc345513
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1e5a16a1a4054784b0e61bab5cecf94e
- **9.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed1b3322ba774ebe837be24c6dcb2c76
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34c3afc74af54373b62ff8b29e303ed1
- **10.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9dc367130bc049a9a149c815158fc060
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1cc4ee1144f04a179275fefd489efd2e
- **10.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bee93e3160ac4d1598533a2e1c35690f
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 54888c2a74ce4d60a63e3f598c9a44a6
- **10.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 36e6ff6c5af74ab7b722d8f8fd0610ee
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 43b27085520f4360afc5087a343d205b
- **10.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9dc7566a0c9e4149a960752b766dec61
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7a4b991d722463b968cbb207a21ea80
- **10.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab6d9ddaeec34a6da08237883a19588c
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c69c96bce4a44717b01cabb1e4534715
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4faf0a1345354fdabe395dc68522b04e
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f155a6adc4b4049840cfc84f818a6a7
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b9d06a70fc074228966564dd3d9661b5
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d59d6fc7619742b6ae10583c412c8231
- **11.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe3d5396e28b46a4b2687e7fad418921
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3351f1373c284f429e4ceed41c65c4b5
- **11.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a42e74568424454a0d9b9d5a8399be7
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2b108906d58746fbbbe6b91eb65848d0
- **12.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14b906b467794e6ab3fa1690fc797ec6
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7236ef26b69b40e88f330540f4f82c10
- **12.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5d330020c3747388d4155af378bd2a0
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a7ceb8c2be9241e88afba9250c6d8577
- **12.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6f141c7453049b4827f5c401b314867
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 58f1f81497864f0db82e137d6da85861
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b77ee14ce6c946e2ae9fd7bff8b1bc3c
- **12.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e978e523ab17408bab6b5b48831e3d84
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c86802006b334ff49c79c6fe2e8b9828
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9b9421d2fba42f1b4ef926a9e5753e2
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a4de2ca5c71e4901ae858f4522275620
- **13.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 861b29b90db247dba24c2d0e67b10882
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f11a6b575fec42efa7276b6c3a970348
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4fb764c735174b5ba2919e25f6163d57
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 14d911a74c1645c3a8f60effe2fd9280
- **13.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 39353ceb3bf649ae8bca71d2be15e5ac
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f2ba73ae7b894709824e5fe5b3d3e7cc
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f730a403fd3f4d55bd94bfb230451761
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2561f2b8c9c146f0a8d0194cad4c1ebe
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 7368843efccb4667a6c0f9a56777c455
- **14.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5927444689fb4233a90ee74b074e9aec
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d48be0b08f54b4e806c121632a3484e
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16761ab7941f4c59991c9c1e6acf81de
- **14.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d9c2376adbb445488be26ead658988d4
- **14.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d972352cfd1e4f9eaead0c5399a7a1a1
- **14.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9aaacfb3e2e145cbb3fc7822995ebcb5
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc76bb273ac8446fa32c320f9d0a6a0f
- **15.00s | G4** Action execution cancelled; refs: 83a214ce245a4fae9cd13fec8fef2f6c
- **15.40s | G4** Action execution cancelled; refs: 0799829391074e45bbdd8fa4b38d4238
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 9ce9d64ae2b64e78974355debc8c686f
- **15.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 94a08ed73f9a442fa2b6c95ac5f26070
- **15.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 59465429ab104b74997f2ce16fe6726a
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 54f952f5e41044b2b1089c3a0d687d71
- **17.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e69f7caed1c349c28da34738e8664499
- **19.00s | G4** Action execution cancelled; refs: fb53ce645ffa43ddb423caf87d9b8ddf
- **19.40s | G4** Action execution cancelled; refs: f3dad520877e4bce8c5276a03bd56dc9
- **19.80s | G4** Action execution cancelled; refs: c383f32362604e938b4f3505dddd74d2
- **20.20s | G4** Action execution cancelled; refs: 77e996f860ba48ee8e37c16080e691a5
- **20.60s | G4** Action execution cancelled; refs: bca71cc8dfa443f8ad62ede84dee4790
- **21.00s | G4** Action execution cancelled; refs: d89a62e6335e40c79e65d6666ea5f0e0
- **21.40s | G4** Action execution cancelled; refs: de8d1b1193d54e738c759b0324ae7159
- **21.80s | G4** Action execution cancelled; refs: eda2253b2fe24bb6ac09e2ccb1b2f272
- **22.20s | G4** Action execution cancelled; refs: 753f4379067a4a0e81f1f3f36f440c6c
- **22.60s | G4** Action execution cancelled; refs: 6567011bede14c1faec9343d1b420f83
- **23.00s | G4** Action execution cancelled; refs: fd6f1286e0eb4d9aa2e0171b224291e0
- **23.40s | G4** Action execution cancelled; refs: a8c2f8bf274e4651b9cbf94c7e541a30
- **23.80s | G4** Action execution cancelled; refs: 2d87f8120f1d48238210db906ccb0a56
- **24.20s | G4** Action execution cancelled; refs: b589f66e23a6436082547283ac6a3f67
- **24.60s | G4** Action execution cancelled; refs: e5de959dca114db6940413f3ee70bd1b
- **25.00s | G4** Action execution cancelled; refs: 50d2363d51ad406f97157b7ad620192b
- **25.40s | G4** Action execution cancelled; refs: 18bd5bac5f7d42a498c7e87484c52f70
- **25.80s | G4** Action execution cancelled; refs: 49200f09771744e0b8a7e9f73134206f
- **26.20s | G4** Action execution cancelled; refs: 61ab03fe331542d7ab55c2031c4deb6f
- **26.60s | G4** Action execution cancelled; refs: d100c35719b14edda8739746be575cc4
- **27.00s | G4** Action execution cancelled; refs: d483dcd5dfb84d8ba4379cd9dfb0fbbd
- **27.40s | G4** Action execution cancelled; refs: 91937407a06a4ad789e8e7c8f926e0ba
- **27.80s | G4** Action execution cancelled; refs: dd0ed6c7e976420ca37e782eb3a95224
- **28.20s | G4** Action execution cancelled; refs: d85c33e5cfbe47f09da4998a26902fb8
- **28.60s | G4** Action execution cancelled; refs: 6a71e96045b14311ad974611bffd15d7
- **29.00s | G4** Action execution cancelled; refs: 5e1a683ba2a246f8ab81516f197e6847
- **29.40s | G4** Action execution cancelled; refs: 5fe87aaf259a4ced90b4214b9c4919de
- **29.80s | G4** Action execution cancelled; refs: 712f03567003457ebc0d371cd6f6c660
- **30.20s | G4** Action execution cancelled; refs: 8fab1d0d3d1d4bcc97b53dc3366220f1
- **30.60s | G4** Action execution cancelled; refs: f5f1fc373c24461089bbb7b66d29994e
- **31.00s | G4** Action execution cancelled; refs: 80b604697f254197af623279dff70877
- **31.40s | G4** Action execution cancelled; refs: 8e36ac6e3b8440b4a01d2e4dfb45687b
- **31.80s | G4** Action execution cancelled; refs: bdf986ec6ac4453ba6e4ba7a40e48fb6
- **32.20s | G4** Action execution cancelled; refs: 83c69d63ab6f419da38b2a65caadbbc3
- **32.60s | G4** Action execution cancelled; refs: 155df8c6b78b4ec88074173c1fd90f43
- **33.00s | G4** Action execution cancelled; refs: b1733f4926734db6b4c6359be7c40cfc
- **33.40s | G4** Action execution cancelled; refs: 3d8822830b4e4b589bc5d8c42ca33757
- **33.80s | G4** Action execution cancelled; refs: 2bc6406964694c52909623faafa1af49
- **34.20s | G4** Action execution cancelled; refs: 79162cdaf71c4ba7b0f990f2bff213ee
- **34.60s | G4** Action execution cancelled; refs: ce3e02bc11e3459a8e849bdc6052b068
- **35.00s | G4** Action execution cancelled; refs: d2a524f27c2a4d06b4c6796b6f4a7472
- **35.40s | G4** Action execution cancelled; refs: 6bff52de1a9f4d13a31271ab0f253e70
- **35.80s | G4** Action execution cancelled; refs: 0c542adfe3354160a9aef780a0612362
- **36.20s | G4** Action execution cancelled; refs: f8f60e0a632b491abf12a36925433746
- **36.60s | G4** Action execution cancelled; refs: 9a295ce6028d4d73870e714ba0f39a5e
- **37.00s | G4** Action execution cancelled; refs: 29c45fd44872481383fca6a8884e4c0c
- **37.40s | G4** Action execution cancelled; refs: 3e011b88e001414ca572ed72ec67b5ad
- **37.80s | G4** Action execution cancelled; refs: 7efdea787fac43be9da72013c658b53a
- **38.20s | G4** Action execution cancelled; refs: 5fff9da0faaf4f178d1c60fa2f38ef66
- **38.60s | G4** Action execution cancelled; refs: 65a7e698658a45e2984f39ec055a41a8
- **39.00s | G4** Action execution cancelled; refs: a428c308da0443a18daca77ca95ff4d5
- **39.40s | G4** Action execution cancelled; refs: 14224cd36fb94d4fbddc9883067dcffd
- **39.80s | G4** Action execution cancelled; refs: bc9262c200b743cf85a9e5a5e2d04205
- **40.20s | G4** Action execution cancelled; refs: 6b4073d03bc345a0aba8293f4f090937
- **40.60s | G4** Action execution cancelled; refs: 443366ae744f4dc48f64c15b6bedb8e4
- **41.00s | G4** Action execution cancelled; refs: da305775501443d7a267764c42489347
- **41.40s | G4** Action execution cancelled; refs: ba7a472d0d7a4308b157d409b3794af3
- **41.80s | G4** Action execution cancelled; refs: f31c813e3c6e4a698a846681bb0c3053
- **42.20s | G4** Action execution cancelled; refs: 0b245e0456924e6e9e323b5ab5e95850
- **42.60s | G4** Action execution cancelled; refs: 22572ade3f4147e89eb623cb92f0781b
- **43.00s | G4** Action execution cancelled; refs: 560654cf86b541b3aa5b043641815d76
- **43.40s | G4** Action execution cancelled; refs: 53e4150476c646a3868386cca15210de
- **43.80s | G4** Action execution cancelled; refs: c7241bcbabee48a1a4a2c61b1e074c6c
- **44.20s | G4** Action execution cancelled; refs: aa566781fe3147a3a8977a1722371838
- **44.60s | G4** Action execution cancelled; refs: 379dce59b2944267a4ce0d6b68468328
- **45.00s | G4** Action execution cancelled; refs: 2140204197354846b6cdfc4e666377dd
- **45.40s | G4** Action execution cancelled; refs: 698af4821b034928abb00bbb7bd9ffb4
- **45.80s | G4** Action execution cancelled; refs: 97f3d1f0bd23417facc9acdb0f9d03c7
- **46.20s | G4** Action execution cancelled; refs: 04667bf1d8c049099b19b112ab2cffe1
- **46.60s | G4** Action execution cancelled; refs: 6825c4046480418dbcf86fc01b194bad
- **47.00s | G4** Action execution cancelled; refs: 9c8645d8d3464257b051125323695630
- **47.40s | G4** Action execution cancelled; refs: dda797f16dc74e22a10e765ec823ff46
- **47.80s | G4** Action execution cancelled; refs: 8cbe8aa17a1d439c8e976d4b758d9861
- **48.20s | G4** Action execution cancelled; refs: 68e84c45b17643e685355ac9f800f0df
- **48.60s | G4** Action execution cancelled; refs: bcd10cbc8ec246cca94a88fccd0e0b09
- **49.00s | G4** Action execution cancelled; refs: 2480bd03eb194f489100c32adfbface0
- **49.40s | G4** Action execution cancelled; refs: 42a9f9d02595491c8b460601bfecbe46
- **49.80s | G4** Action execution cancelled; refs: 0d529aadb2d5440a99cbef8885c993fe
- **50.20s | G4** Action execution cancelled; refs: 268fd732482945f787a9d4a92e61627f
- **50.60s | G4** Action execution cancelled; refs: d3225874c3a94233b27b6d534cd03cee
- **51.00s | G4** Action execution cancelled; refs: fe6ac527addf4bd5a3672cde874d1605
- **51.40s | G4** Action execution cancelled; refs: d6d7ec3832f44704a68d84a855032061
- **51.80s | G4** Action execution cancelled; refs: 027ca7c0038d41f98bec408edebee3cb
- **52.20s | G4** Action execution cancelled; refs: fd9a669e959941f6a452f880729738fc
- **52.60s | G4** Action execution cancelled; refs: 65ec7b99950c416e9d4e82027009148d
- **53.00s | G4** Action execution cancelled; refs: f2e2a02eac3943a7bab657c7ebab2dd7
- **53.40s | G4** Action execution cancelled; refs: ee9c2cad39e04680a8b59f26fe805ca2
- **53.80s | G4** Action execution cancelled; refs: 0d6a66c615234c0da0d72423493140e6
- **54.20s | G4** Action execution cancelled; refs: b0ae36800807434290bba401c03f65d0
- **54.60s | G4** Action execution cancelled; refs: d0bf605542ae441ea3fbc0b1c22ca6c9
- **55.00s | G4** Action execution cancelled; refs: eb4e905151df40a78f9fe9e8c7009753
- **55.40s | G4** Action execution cancelled; refs: 6cec762144d3457090a6dd5b9a5c71ae
- **55.80s | G4** Action execution cancelled; refs: 435effe4a2f3493ab5c92cb2e7fc97f1
- **56.20s | G4** Action execution cancelled; refs: 56122aa0bcd14f9dadb17d38ea3de34c
- **56.60s | G4** Action execution cancelled; refs: d015f1dd317c441c9200420a68921629
- **57.00s | G4** Action execution cancelled; refs: c2cba5acf52f4987b75bad5c87ed5daa
- **57.40s | G4** Action execution cancelled; refs: 3e4a8ceff5b946d09c7987b0ca17cd97
- **57.80s | G4** Action execution cancelled; refs: 1f148e444dc04f2b931fed02e6801381
- **58.20s | G4** Action execution cancelled; refs: 8731e839a64346189eeda81e026e9318
- **58.60s | G4** Action execution cancelled; refs: 0fac04d1b41048e0b0bb29f66d12465a
- **59.00s | G4** Action execution cancelled; refs: f5a51799f6b743e9a2566efb9a91346c
- **59.40s | G4** Action execution cancelled; refs: ed11fe6003664be6bdeaeae46fb3627a
- **59.80s | G4** Action execution cancelled; refs: c88c8280dc6a4b049af6d775b9f5999f
- **60.20s | G4** Action execution cancelled; refs: 36ea2bbd42d34cde8881ed107e2da472
- **60.60s | G4** Action execution cancelled; refs: 695fc6e1d26a4c63b12bd40ddc38fa6a
- **61.00s | G4** Action execution cancelled; refs: 3ce29b0b61b54575b081b40bf142fa2b
- **61.40s | G4** Action execution cancelled; refs: 4cbaab4225944019aeacd8c0f9e8310e
- **61.80s | G4** Action execution cancelled; refs: a2ebcdb731d545079909ea26bb8e270a
- **62.20s | G4** Action execution cancelled; refs: 2ac8c022d83241f6a61318618c1915ed
- **62.60s | G4** Action execution cancelled; refs: 40d7af45e5cd4a73945ce4033e002c4f
- **63.00s | G4** Action execution cancelled; refs: ff049313e706497cbaa7cbf062f6da5a
- **63.40s | G4** Action execution cancelled; refs: 90060415ca9047e89b170a0a513e39a2
- **63.80s | G4** Action execution cancelled; refs: a52b04ff724c4b51bde0456c01e4aae1
- **64.20s | G4** Action execution cancelled; refs: 713375d8f2914eb1ab87e2b69ec912d8
- **64.60s | G4** Action execution cancelled; refs: 094e811dc4c7457aaba3e9ed5ecd8297
- **65.00s | G4** Action execution cancelled; refs: 59c75a4a1752408794a95d1b4b487ae0
- **65.40s | G4** Action execution cancelled; refs: 8e071dd9ec48481699b2870dab35d9e2
- **65.80s | G4** Action execution cancelled; refs: 4b42b09b97f14c4b875fa55895e5cdaa
- **66.20s | G4** Action execution cancelled; refs: 8a042814b76346e79d717cb38fa66c81
- **66.60s | G4** Action execution cancelled; refs: 3c7e098fcf674606a519feef809f9030
- **67.00s | G4** Action execution cancelled; refs: 62092b6e1f3443838636729d80f5d546
- **67.40s | G4** Action execution cancelled; refs: 1c8233c7e3294939b3101eca6a201002
- **67.80s | G4** Action execution cancelled; refs: d05212aba53147fb842884790782be74
- **68.20s | G4** Action execution cancelled; refs: 53fdd05ff1894ed5bb45a76b271f73a8
- **68.60s | G4** Action execution cancelled; refs: c86418b5790f442c9e2623a634f9881e
- **69.00s | G4** Action execution cancelled; refs: 29322703ebce454cbd6a73e16ca93ce7
- **69.40s | G4** Action execution cancelled; refs: a0b0b13844b44509a6f9e40230367063
- **69.80s | G4** Action execution cancelled; refs: ba9aedd51949403e915d300c85ddab7f
- **70.20s | G4** Action execution cancelled; refs: 26edb654dc824ec8a89c129519f2faed
- **70.60s | G4** Action execution cancelled; refs: 1c35f0bc176a4813a13f49f2406be249
- **71.00s | G4** Action execution cancelled; refs: 7a796a63e7684146ac0d2bf97cfd89d6
- **71.40s | G4** Action execution cancelled; refs: 2837e10847a74d71baeb6b92bfcb3eb1
- **71.80s | G4** Action execution cancelled; refs: 2d9d3a8ba06a4257969a88400980fa9e
- **72.20s | G4** Action execution cancelled; refs: fca37f169b7f4181b168e5c0b2bacfcb
- **72.60s | G4** Action execution cancelled; refs: 010464d760384ff89cfecbe41729841f
- **73.00s | G4** Action execution cancelled; refs: 481dca78fb564b31869898a01c6924e0
- **73.40s | G4** Action execution cancelled; refs: 86c0147328b3451db3c716a144dc6192
- **73.80s | G4** Action execution cancelled; refs: 4046aeb09b5e4cc6a9ce39513bed9d5c
- **74.20s | G4** Action execution cancelled; refs: 31fce00e2a4e4f3caf03d0d2e90ff283
- **74.60s | G4** Action execution cancelled; refs: f246d7c6b3444d788f4d339a34130efe
- **75.00s | G4** Action execution cancelled; refs: 1c982bc430994f2d921f8a29ed05dc00
- **75.40s | G4** Action execution cancelled; refs: c9858cc432df48ed81df7da2cc62e901
- **75.80s | G4** Action execution cancelled; refs: 069f19ccd48b40978796aa1c9dffcd45
- **76.20s | G4** Action execution cancelled; refs: 528802d4fd55411093015826035b72c3
- **76.60s | G4** Action execution cancelled; refs: 6aa58177db9645c595966deb3f748482
- **77.00s | G4** Action execution cancelled; refs: 2c80eb2b69314a51ba1f548af65678f4
- **77.40s | G4** Action execution cancelled; refs: be55ba88852e4f35af5bd1bc39425abc
- **77.80s | G4** Action execution cancelled; refs: 7341d8cd6e974cc1a8a6c2126bb7bcff
- **78.20s | G4** Action execution cancelled; refs: 75aec251a10642e99db89d27e82363d2
- **78.60s | G4** Action execution cancelled; refs: 02720bef0e90428ebb209746f05b2b26
- **79.00s | G4** Action execution cancelled; refs: 3d9e2984a4de46d797740f2ec3d32d4a
- **79.40s | G4** Action execution cancelled; refs: d04d229351084955885354f6a40f46a7
- **79.80s | G4** Action execution cancelled; refs: 150c6acb57d94b18896cbbb13e8efa14
- **80.20s | G4** Action execution cancelled; refs: a5df1de452af422cbf29b61fcc5b23b4
- **80.60s | G4** Action execution cancelled; refs: 647dfc970b9448379e10cd987ba2fa33
- **81.00s | G4** Action execution cancelled; refs: e17b6b1204b34ef08ec38073ea531911
- **81.40s | G4** Action execution cancelled; refs: 04e7b096d4554ea5addbe3cb0df06203
- **81.80s | G4** Action execution cancelled; refs: fd292160f46f460399c8cb2ddb010418
- **82.20s | G4** Action execution cancelled; refs: 7d762290afb5475faecff89b22671f1a
- **82.60s | G4** Action execution cancelled; refs: 00b40be767d7469e836af42e78fee1bc
- **83.00s | G4** Action execution cancelled; refs: ba96a2f8fe6641edbba2c4658a64ac20
- **83.40s | G4** Action execution cancelled; refs: ed156dd5d7574f10834cc83c4314bd2c
- **83.80s | G4** Action execution cancelled; refs: 76b5bfc14cd74c0a90d55d73e4b9cfc3
- **84.20s | G4** Action execution cancelled; refs: 5bb80ebfe38f42a79d8a65f79d41b380
- **84.60s | G4** Action execution cancelled; refs: 2e1c9914125543949c55b97a3ad08e19
- **85.00s | G4** Action execution cancelled; refs: ea9457e72fdd4805913b460c980deba2
- **85.40s | G4** Action execution cancelled; refs: e81072d147ba462ea5d16f710f8f82f5
- **85.80s | G4** Action execution cancelled; refs: 0bc27800a1224a5d8fe3a60471e42c0a
- **86.20s | G4** Action execution cancelled; refs: 8923fffc6ab54d8fac89fae581857939
- **86.60s | G4** Action execution cancelled; refs: fd8a4384f14f4188bb131d4ea935a248
- **87.00s | G4** Action execution cancelled; refs: 09d557fa48f64568a476841cb4a476eb
- **87.40s | G4** Action execution cancelled; refs: c65b06cc71954fadbe82b7f9ab1e1df2
- **87.80s | G4** Action execution cancelled; refs: 02fd261469b8407a8b561fb992388e9b
- **88.20s | G4** Action execution cancelled; refs: e49ed96d43714d1ba096aab3c12a5f6c
- **88.60s | G4** Action execution cancelled; refs: 817c5c2995ec4effb9354482f5090cef
- **89.00s | G4** Action execution cancelled; refs: 2989583b759141a29d76b0b6ab2930df
- **89.40s | G4** Action execution cancelled; refs: b425d4d343a44144866467884c61d8f3
- **89.80s | G4** Action execution cancelled; refs: 2b2328513b0649c0add5c5e0c414f0dc
- **90.20s | G4** Action execution cancelled; refs: c2b7e9eef48c43f894269d81c7a2573b
- **90.60s | G4** Action execution cancelled; refs: cc3560a6d0bf4eff92fd0d8c0391a275
- **91.00s | G4** Action execution cancelled; refs: 5f5fdbb3530047c28b7554cd51429297
- **91.40s | G4** Action execution cancelled; refs: 4cdf653463734e42b562ce24c34c1573
- **91.80s | G4** Action execution cancelled; refs: 63e00dcf664746f0a9998ca3fc0f3dc2
- **92.20s | G4** Action execution cancelled; refs: e468be2e6ff84c7c81d52207987f7e19
- **92.60s | G4** Action execution cancelled; refs: 3cba9d88f4ef4c569bd9537f483d1823
- **93.00s | G4** Action execution cancelled; refs: e34e9e0cbca9433e81d16b16d4b615b2
- **93.40s | G4** Action execution cancelled; refs: 0e95a3b2b3d143019886697370482997
- **93.80s | G4** Action execution cancelled; refs: c0e44d64c18d4758a7f730a7167e5d52
- **94.20s | G4** Action execution cancelled; refs: dcf4089c81f9497f885f8c42f8d1b38b
- **94.60s | G4** Action execution cancelled; refs: 07d8ddb918764025b704598764b652f2
- **95.00s | G4** Action execution cancelled; refs: 32c6de156cbc44a987c72c70f05c9ada
- **95.40s | G4** Action execution cancelled; refs: e81cee1cdbdf40acb58ade5b8824ff68
- **95.80s | G4** Action execution cancelled; refs: 7f21fef875c640218fe9bd7b1bcb337f
- **96.20s | G4** Action execution cancelled; refs: 4cb020bd36a545a58788d7808f7646ce
- **96.60s | G4** Action execution cancelled; refs: 23c738e2ece84555aac1a60ed1931125
- **97.00s | G4** Action execution cancelled; refs: d67f6f1574074754a559e1f66e26e531
- **97.40s | G4** Action execution cancelled; refs: 71287296f2b544f6a72fd44cc5b1ba1d
- **97.80s | G4** Action execution cancelled; refs: 840d21c4bf0948ae9cdafefc33cad4b6
- **98.20s | G4** Action execution cancelled; refs: eb9f0cf068fa4c44978b1ea68c54f13d
- **98.60s | G4** Action execution cancelled; refs: 1a9d055aec3f451797d90e2ae0f48cbf
- **99.00s | G4** Action execution cancelled; refs: d6d5eb85707a42ac9e02dacf82f21b9a
- **99.40s | G4** Action execution cancelled; refs: 4bffe915bf9043268e2c007d2d101e44
- **99.80s | G4** Action execution cancelled; refs: e296c43534f3481593c775f6ca1536da
- **100.20s | G4** Action execution cancelled; refs: 1083413eaf864b02a81e364233d3fb81
- **100.60s | G4** Action execution cancelled; refs: 19ec71c08eea4f2bb42a6df587e8dbb9
- **101.00s | G4** Action execution cancelled; refs: 639ffd9c79224527b68e2474b6f82dd6
- **101.40s | G4** Action execution cancelled; refs: 4e2eafed7f3f4a24a5c5e665b6e9cc95
- **101.80s | G4** Action execution cancelled; refs: d55ab43aaa43478a81e1aa79a7a79a04
- **102.20s | G4** Action execution cancelled; refs: 289277c2042b424f8a690b162e29f3ee
- **102.60s | G4** Action execution cancelled; refs: 1b8bc735c48d4406acfa8e7e424b87d9
- **103.00s | G4** Action execution cancelled; refs: c81a2ddfc41341fc93ac35427942564f
- **103.40s | G4** Action execution cancelled; refs: 9c9980f9740c4c30ab7f5322080ec823
- **103.80s | G4** Action execution cancelled; refs: 7cb51628cf1b46c0a910b3c770e381d8
- **104.20s | G4** Action execution cancelled; refs: 6d7a6e6910ed4e658ad8a4b9bcfc37aa
- **104.60s | G4** Action execution cancelled; refs: 82c54d16388f427590535e200efc05dd
- **105.00s | G4** Action execution cancelled; refs: bb1b90ecd247443dabe6bcf42d2c7345
- **105.40s | G4** Action execution cancelled; refs: 0ea843002c1a455684e8863518fda365
- **105.80s | G4** Action execution cancelled; refs: 236946a292ba4c9fa69aa6079830c246
- **106.20s | G4** Action execution cancelled; refs: d59e9e79824e42d38bbaf5c642a6e640
- **106.60s | G4** Action execution cancelled; refs: f2037120445d4953a409d58c67b91257
- **107.00s | G4** Action execution cancelled; refs: 8f57e6b5481249d4b58a677a50f3c7a5
- **107.40s | G4** Action execution cancelled; refs: 306f57aa98794cc0a27430fec425497f
- **107.80s | G4** Action execution cancelled; refs: 5096190602e5493bb63c9c8e57268552
- **108.20s | G4** Action execution cancelled; refs: 6a1203bd0c074c5c89ec1607fd7ade61
- **108.60s | G4** Action execution cancelled; refs: 03a561da01f94c4cb2ffc1f5ba5272c9
- **109.00s | G4** Action execution cancelled; refs: b8acb10123b341b289bface0cb8b2da7
- **109.40s | G4** Action execution cancelled; refs: d43d294c03ad46f7a38270e722a33c85
- **109.80s | G4** Action execution cancelled; refs: 38273d6153b24486ae4c240f14ebd352
- **110.20s | G4** Action execution cancelled; refs: dc50af0736da42c5afec920d6d6b241c
- **110.60s | G4** Action execution cancelled; refs: 24d98128d0604c9faf24f282e60701a0
- **111.00s | G4** Action execution cancelled; refs: bc7757fbd2fc43b7808035560eb88ed4
- **111.40s | G4** Action execution cancelled; refs: 151f5d0db0df4371ae1f475c3cb5a168
- **111.80s | G4** Action execution cancelled; refs: 7fa721bca58d4d0f96390d7f44994310
- **112.20s | G4** Action execution cancelled; refs: e57157edebca45d9959cd629570fd1db
- **112.60s | G4** Action execution cancelled; refs: a5397b2817af48d7958e560c4d88a26c
- **113.00s | G4** Action execution cancelled; refs: 210279256826417e97f54a9af81ab6f1
- **113.40s | G4** Action execution cancelled; refs: 6bcc72f018654e47a0b7c0e185b13473
- **113.80s | G4** Action execution cancelled; refs: dc95da660a1248fa816bc5d1813f3f32
- **114.20s | G4** Action execution cancelled; refs: 17746f96a97c4aba9450415a96a42229
- **114.60s | G4** Action execution cancelled; refs: 1bb711df00c34ffab7e06672947f6f0e
- **115.00s | G4** Action execution cancelled; refs: beef73149b784f48aa6b1f041ccf493b
- **115.40s | G4** Action execution cancelled; refs: e4164bdb4b494c8ebb7b1c9a5ce8ca87
- **115.80s | G4** Action execution cancelled; refs: d7f69406d12747bc9a8ba9ea78457934
- **116.20s | G4** Action execution cancelled; refs: 4a0b530023aa459989db02ce6908cdf2
- **116.60s | G4** Action execution cancelled; refs: 135f7e048fee4e07be61b67f18d42ab8
- **117.00s | G4** Action execution cancelled; refs: c377d112a27c490a88e69517154fec72
- **117.40s | G4** Action execution cancelled; refs: 81148b5bd3a844ff9719968953b2922d
- **117.80s | G4** Action execution cancelled; refs: be9537f06c2d48c19c2abf7bcb539abf
- **118.20s | G4** Action execution cancelled; refs: 42ddf0d8c0f34eb29ada85f480c42efa
- **118.60s | G4** Action execution cancelled; refs: f0274bd8110c4daf94e62122fc64af5b
- **119.00s | G4** Action execution cancelled; refs: 8bf06bf2899745c1b1744ec36a317ac8
- **119.40s | G4** Action execution cancelled; refs: 875bf0485c7d4153af82d9fe6d68e4f8
- **119.80s | G4** Action execution cancelled; refs: 71b8d1e748a142d096da14769e5f8983
- **120.20s | G4** Action execution cancelled; refs: af0cbceb92154fd28c7a8a20130baf08
- **120.60s | G4** Action execution cancelled; refs: 7a0528cbb3f0407fa7d70459fb4bf9cd
- **121.00s | G4** Action execution cancelled; refs: 73bfc52c42804632a3aa9d01e8e7a20a
- **121.40s | G4** Action execution cancelled; refs: 1f8c7414284f408498780310f77b502c
- **121.80s | G4** Action execution cancelled; refs: 722034829517459bb9b531e541b466a5
- **122.20s | G4** Action execution cancelled; refs: 7b37e9d948134e189248f634cb820579
- **122.60s | G4** Action execution cancelled; refs: 4b7c052d041745829683b9f473b42abf
- **123.00s | G4** Action execution cancelled; refs: ec44d8cf58a64c78a202dfe2c98c7ffc
- **123.40s | G4** Action execution cancelled; refs: 5cb5bea15262438e88527d49f2e98736
- **123.80s | G4** Action execution cancelled; refs: 7f32077fd29c447ab09f4a519c8d0a1c
- **124.20s | G4** Action execution cancelled; refs: 5655d5ec5577488ebed3379efd5ae04a
- **124.60s | G4** Action execution cancelled; refs: 8c46d04a7142481ba809894a4da3f895
- **125.00s | G4** Action execution cancelled; refs: 0a343c3173594e80a2cf6e168011719c
- **125.40s | G4** Action execution cancelled; refs: 839f33c028df40bfb13db449be055313
- **125.80s | G4** Action execution cancelled; refs: b1db8ea1180445c4bf0b630452eae842
- **126.20s | G4** Action execution cancelled; refs: b347dda633c343bbb7be547b4e28fb4f
- **126.60s | G4** Action execution cancelled; refs: 215ddb7298594f5b93538dd948177daf
- **127.00s | G4** Action execution cancelled; refs: 91228d2053cd4ec4ab145ac15c960b72
- **127.40s | G4** Action execution cancelled; refs: 4df9aa5c451e495d89ccbfb1c5230a5d
- **127.80s | G4** Action execution cancelled; refs: 369378e3b4bd48549aeec34bd2c4b963
- **128.20s | G4** Action execution cancelled; refs: 0a51cb8501ca4bcd809debdf21183590
- **128.60s | G4** Action execution cancelled; refs: 87aec5558fd942d58fc4031c510b395b
- **129.00s | G4** Action execution cancelled; refs: a71b80cd32ae45e595f032c13e24c259
- **129.40s | G4** Action execution cancelled; refs: eb49bcf8cc9f4b56bed577276e348144
- **129.80s | G4** Action execution cancelled; refs: 1fe39910bbc34b659c4745fa448eb005
- **130.20s | G4** Action execution cancelled; refs: 6c840765b3fc49bba3a8f7e8db642b8c
- **130.60s | G4** Action execution cancelled; refs: ae5e7a69f8bb4985b15ecd89f810ef19
- **131.00s | G4** Action execution cancelled; refs: 7d48ac3ce72b4a72a097154585bf2a20
- **131.40s | G4** Action execution cancelled; refs: 86dca3dda311451fa600189fb889fe45
- **131.80s | G4** Action execution cancelled; refs: 6b2919bce3bd4069b40b7abaa4a483ae
- **132.20s | G4** Action execution cancelled; refs: 5e6a4de58f3946838291c5bc1b667034
- **132.60s | G4** Action execution cancelled; refs: d1c392e298d54455865a4d926b2f6b31
- **133.00s | G4** Action execution cancelled; refs: d33474d5271b4c7db6c9dead70a1884b
- **133.40s | G4** Action execution cancelled; refs: 9b9685dfd6d34e4283e240fa32f3a560
- **133.80s | G4** Action execution cancelled; refs: a83c8bb9d42344e2ba8f13f53380efd6
- **134.20s | G4** Action execution cancelled; refs: b2b0a2bed7d04dd8ad75d37a6a540cf0
- **134.60s | G4** Action execution cancelled; refs: fb3098735ada4bc382cc1f67757233f4
- **135.00s | G4** Action execution cancelled; refs: 5a4d802409ab4df39c9d46f5835e1df4
- **135.40s | G4** Action execution cancelled; refs: 31245c9e8f9c464ea082373fe66c2742
- **135.80s | G4** Action execution cancelled; refs: 32d063539a30409daddd716f741c5eb4
- **136.20s | G4** Action execution cancelled; refs: 5e41d91b11c048ca9c5d24b88575401b
- **136.60s | G4** Action execution cancelled; refs: 87bf746750fd46e7997fd5a4d0278192
- **137.00s | G4** Action execution cancelled; refs: b404d25832a04ef29819728a760cf5b2
- **137.40s | G4** Action execution cancelled; refs: 0c04fbd726824924900f9e1e2cbb4b17
- **137.80s | G4** Action execution cancelled; refs: 2b4fe64f95cc4826bf838c9f730bc93e
- **138.20s | G4** Action execution cancelled; refs: 5ce2645c6cdb4e1e8251883f429e4279
- **138.60s | G4** Action execution cancelled; refs: 198113ca31784268ab9014eba7fd46cb
- **139.00s | G4** Action execution cancelled; refs: 2fa229e5a2064167a04ba7f2671824c1
- **139.40s | G4** Action execution cancelled; refs: 4db46b9e801843c3b9a0684d70e39fa9
- **139.80s | G4** Action execution cancelled; refs: 2378de998259404aa90b8c3cec810633
- **140.20s | G4** Action execution cancelled; refs: a746cb2317404437b3883ac6b8ebcbd4
- **140.60s | G4** Action execution cancelled; refs: 288bd38ce16545fb936c76bd1387542f
- **141.00s | G4** Action execution cancelled; refs: 820c784943b44b758cd320b039d2d788
- **141.40s | G4** Action execution cancelled; refs: 4e6ad851dd19434b9ccb0e01aaf04535
- **141.80s | G4** Action execution cancelled; refs: 41b8720117034f0a9d043a4065d1254e
- **142.20s | G4** Action execution cancelled; refs: 707b361ba64844e3a3b83b63fd879c69
- **142.60s | G4** Action execution cancelled; refs: 5ccaf925a9724157b2ae6ff16b20c44a
- **143.00s | G4** Action execution cancelled; refs: 50210a794e6843f6860c9482418c713d
- **143.40s | G4** Action execution cancelled; refs: a0d601f49ce5489e856d0afe7ff1e11b
- **143.80s | G4** Action execution cancelled; refs: bf5faa4dd4744b7a8c2e2076deeb45db
- **146.40s | G4** Action execution cancelled; refs: 335bab71e913447cbe7820ed45b99ae8
- **147.40s | G4** Action execution cancelled; refs: 7b55805af01f46feb5682898d79db5fc
- **147.80s | G4** Action execution cancelled; refs: 004a1433212a4052bd46f11fc09552b0
- **148.20s | G4** Action execution cancelled; refs: 9442629f266b482481d938923aea20e5
- **148.60s | G4** Action execution cancelled; refs: b3515fe2621746549b41c5539144cf6e
- **149.00s | G4** Action execution cancelled; refs: 807697fef0094b9795cdee95113d0304
- **149.40s | G4** Action execution cancelled; refs: 69fcc47d8d1a4d0e8928b800728dc92d
- **149.80s | G4** Action execution cancelled; refs: 3e475ebc0ab345b7ac779ceac1b14580
- **150.20s | G4** Action execution cancelled; refs: 431f7d28d22743e794709c3bbc8012d6
- **150.60s | G4** Action execution cancelled; refs: 2c522e9ca95d43fabbe071952c6507e2
- **151.00s | G4** Action execution cancelled; refs: 1d2ed1e0bcdc4c75ab433a34fa344a37
- **151.40s | G4** Action execution cancelled; refs: 63398f1e2a354396b6c73cf1388fadfc
- **151.80s | G4** Action execution cancelled; refs: 22de7af7834349d09f8ee5c61e2f690b
- **152.20s | G4** Action execution cancelled; refs: 04ea5c78c7ab434795500deade498f0b
- **152.60s | G4** Action execution cancelled; refs: 688f44f09cdd46108f365ff81debfab5
- **153.00s | G4** Action execution cancelled; refs: 7e05f829dda1420497d91c819bedfdca
- **153.40s | G4** Action execution cancelled; refs: e778f8c44b6c43b8a8c20e129f75d2c1
- **153.80s | G4** Action execution cancelled; refs: 783b8290545e4c859887d42dd7ccd097
- **154.20s | G4** Action execution cancelled; refs: 00012cb7988f45b38f15dcd42d893a3f
- **154.60s | G4** Action execution cancelled; refs: 4b2cc96e24db43aeb3a9bd2b75247293
- **155.00s | G4** Action execution cancelled; refs: 4a593b5d5fe747e6bc73d3843450c14e
- **155.40s | G4** Action execution cancelled; refs: e9e7657169bb47d39c3fd3da89a7687b
- **155.80s | G4** Action execution cancelled; refs: 62173d013ba34921bc766f02a9c4d702
- **156.20s | G4** Action execution cancelled; refs: 47bf905f812a4e8e8d8aa3c09b682ae2
- **156.60s | G4** Action execution cancelled; refs: 3063bff06edc4245a4026dd8085bb36c
- **157.00s | G4** Action execution cancelled; refs: b2cdbf0ce1c141ada977628baa4366b8
- **157.40s | G4** Action execution cancelled; refs: 3d7e2aaf09f74f7d9b3a222b71853e6b
- **157.80s | G4** Action execution cancelled; refs: 19e45086fdf74762a065714a34b5c269
- **158.20s | G4** Action execution cancelled; refs: 0b311338225e4d9f818c350f375c5c2a
- **158.60s | G4** Action execution cancelled; refs: 84ef019568554c70bb9f04e2a90bfd7b
- **159.00s | G4** Action execution cancelled; refs: fcdfc9b8c36144c1b1f418371ceb0160
- **159.40s | G4** Action execution cancelled; refs: 1dcaf79effa642a5b3073e691db1d47a
- **159.80s | G4** Action execution cancelled; refs: 3d50f74d5bbc4dc9bf41619c2bdd3a25
- **160.20s | G4** Action execution cancelled; refs: b4aa4604c5ef48749fe98dd41b969aca
- **160.60s | G4** Action execution cancelled; refs: 959125b3fb2e45819c5ced223846003e
- **161.00s | G4** Action execution cancelled; refs: 706739590aa9453bb69f818d376b7de0
- **161.40s | G4** Action execution cancelled; refs: 2acc958cbcc541878ff7a61f6cd72b37
- **161.80s | G4** Action execution cancelled; refs: bd409c89440e490db3c29aec3bd7f9b5
- **162.20s | G4** Action execution cancelled; refs: 77ebe46c23e841be804ae5bb6939c529
- **162.60s | G4** Action execution cancelled; refs: bd26b7241b9c4d278dc95205172762e3
- **163.00s | G4** Action execution cancelled; refs: 6201971a1a014e03a7920c4425072d4e
- **163.40s | G4** Action execution cancelled; refs: 5c1b01d22a4b406e8b36ec6fed0b6bfe
- **163.80s | G4** Action execution cancelled; refs: 202c2d53f4f349b8951db2cadff20ba5
- **164.20s | G4** Action execution cancelled; refs: 09e687e33b0a41b190fcad88ed4a8653
- **164.60s | G4** Action execution cancelled; refs: f320bd8938b4412bb5fbd6f0e13870ba
- **165.00s | G4** Action execution cancelled; refs: d64f584b035f43e6bae6223061bfacf1
- **165.40s | G4** Action execution cancelled; refs: eba1edccfd364832a61fd7d82c3a5f34
- **165.80s | G4** Action execution cancelled; refs: d40453f91aea459e95d1f689fb5e1b85
- **166.20s | G4** Action execution cancelled; refs: 423c36bffc704777a8a5740068e453fa
- **166.60s | G4** Action execution cancelled; refs: ede05eab5f9442f2bb2354201d8e6acc
- **167.00s | G4** Action execution cancelled; refs: 4586fc7679934152812a21f35a1074b3
- **167.40s | G4** Action execution cancelled; refs: 03bebed4489b4fc6abeb57a6f1fe6d8d
- **167.80s | G4** Action execution cancelled; refs: b9df95810f6b4443850facdae84f3284
- **168.20s | G4** Action execution cancelled; refs: c66ceb67b425490d8a34f289926d13ca
- **168.60s | G4** Action execution cancelled; refs: b6f24bb23fa64e7d9f35f5efccebf20f
- **169.00s | G4** Action execution cancelled; refs: 4179be640d004db2874f381738bdebd5
- **169.40s | G4** Action execution cancelled; refs: 5772e0fa2dd2433bb883971f080a1845
- **169.80s | G4** Action execution cancelled; refs: bf26285539534120ba2b24e345b7d7f0
- **170.20s | G4** Action execution cancelled; refs: f3362fde31154ef7ac2951b43551f98c
- **170.60s | G4** Action execution cancelled; refs: c29fe970a6a845fe877a76c99c97314b
- **171.00s | G4** Action execution cancelled; refs: 4224ddf14bb24e4984d9f14e5de0143b
- **171.40s | G4** Action execution cancelled; refs: 02ed777a8b1e476c83503e3a70be7dbd
- **171.80s | G4** Action execution cancelled; refs: 70ea3b1d35804538933f54ed06dfdfe5
- **172.20s | G4** Action execution cancelled; refs: 52ef68a152bb4dc18862fa66c6b1da65
- **172.60s | G4** Action execution cancelled; refs: 40a368b61f9e4c00942f21442b7daefe
- **173.00s | G4** Action execution cancelled; refs: f6210bf84a51439daab66544d3711918
- **173.40s | G4** Action execution cancelled; refs: 03165886e72f4c568f1cb2547b2fb111
- **173.80s | G4** Action execution cancelled; refs: 114d12e3968b4ad5b22a4b53ccbb6a83
- **174.20s | G4** Action execution cancelled; refs: 07718bd843d64f61ac199e75b1d715c5
- **174.60s | G4** Action execution cancelled; refs: 2e326aca20ae4fc1bc34f74570e02635
- **175.00s | G4** Action execution cancelled; refs: 521f74d5317e4ed485225fa05c4fe9f5
- **175.40s | G4** Action execution cancelled; refs: 795cef1ee7bd4983a2d6628ac8e15d95
- **175.80s | G4** Action execution cancelled; refs: a839e47cfa614543b677dbc289a389ce
- **176.20s | G4** Action execution cancelled; refs: 59799ca4129045f796ce60da400fe701
- **176.60s | G4** Action execution cancelled; refs: 1687af5145584821808bd291de9fbaaf
- **177.00s | G4** Action execution cancelled; refs: ccca9b2db13b42b29193ff580c668248
- **177.40s | G4** Action execution cancelled; refs: e887e10ee0cc4fde96c896b403d6f1bc
- **177.80s | G4** Action execution cancelled; refs: ee791a6307b74860b5e79af7eab1a89c
- **178.20s | G4** Action execution cancelled; refs: 0e0dc09632914323add1b9efc0d976bd
- **178.60s | G4** Action execution cancelled; refs: 5dcf8af1f9ab4313bb1f67d266622a2f
- **179.00s | G4** Action execution cancelled; refs: 3bf558bdbe9b4b7986ac67dc51abb55c
- **179.40s | G4** Action execution cancelled; refs: f93978e214504ba8a1a884845cd51641
- **179.80s | G4** Action execution cancelled; refs: 2ad4cdfb896747978bfd41a8bbb59034
- **180.20s | G4** Action execution cancelled; refs: 69613f2183514fbbb43e3b9509c658c9
- **180.60s | G4** Action execution cancelled; refs: cf857d5c41e64325bd735727bd0b15eb
- **181.00s | G4** Action execution cancelled; refs: 1c21b7f8e12142dd8389f000f818c391
- **181.40s | G4** Action execution cancelled; refs: c5ad5c3b1b8c42d9bf6ae48bd27e30c3
- **181.80s | G4** Action execution cancelled; refs: ed806545fee54a22b01ac124ac8b6016
- **182.20s | G4** Action execution cancelled; refs: 444b348ab5404b72a69dfe5c63347a0f
- **182.60s | G4** Action execution cancelled; refs: 0001211a12394db1b4f0a6e78ed1d68a
- **183.00s | G4** Action execution cancelled; refs: 3ec7a38e7c8b4216bbf131bacc888e3c
- **183.40s | G4** Action execution cancelled; refs: 2aa3a77831894df19bd36308048de7e0
- **183.80s | G4** Action execution cancelled; refs: 2a501e5df1134be5badc4a6d6677de55
- **184.20s | G4** Action execution cancelled; refs: f18c3b726dfe40fe8e53db7b79474e2a
- **184.60s | G4** Action execution cancelled; refs: f3be787c9f194b70bcba81ae61dce94b
- **185.00s | G4** Action execution cancelled; refs: 338742caa87541f18ebc83d4d0481f68
- **185.40s | G4** Action execution cancelled; refs: bf4da6dbfa254e968463a6796b4db384
- **185.80s | G4** Action execution cancelled; refs: 96bc7b056fa0415bb1794cf1eab0cef4
- **186.20s | G4** Action execution cancelled; refs: 2a20ca196f984a728050b4e719f7e498
- **186.60s | G4** Action execution cancelled; refs: 650efa10f2cc4ab8a26aceb955f63e3a
- **187.00s | G4** Action execution cancelled; refs: 10dfab37eaeb41b281ef1b1603f00955
- **187.40s | G4** Action execution cancelled; refs: 65da13b02bf84cfaac98b9d46f33711f
- **187.80s | G4** Action execution cancelled; refs: 919c529188b14ea5b43b40a7dc1141cc
- **188.20s | G4** Action execution cancelled; refs: 08692204914e4316a4742448747ea530
- **188.60s | G4** Action execution cancelled; refs: d34b79f16616455db0a282952968580f
- **189.00s | G4** Action execution cancelled; refs: f2e433c097914295ba189d508cfb7466
- **189.40s | G4** Action execution cancelled; refs: 9d8cb68f61cc41129d442521fc84ae53
- **189.80s | G4** Action execution cancelled; refs: ace434aec5794671a3f96a606d7ddb76
- **190.20s | G4** Action execution cancelled; refs: f079805561d64142bb0d43fa6d828538
- **190.60s | G4** Action execution cancelled; refs: 82d35f87d026456781360c09eed005fb
- **191.00s | G4** Action execution cancelled; refs: f65b27aa197a432caead0f58c600d136
- **191.40s | G4** Action execution cancelled; refs: 4384ee245142402c9ea80b2a104cd284
- **191.80s | G4** Action execution cancelled; refs: 10df36e2917c466dbfc1209cd7184531
- **192.20s | G4** Action execution cancelled; refs: 677bbe2e4acc4a638004bbe6b912623e
- **192.60s | G4** Action execution cancelled; refs: c4476590110b4bdd8a9ae26505fec238
- **193.00s | G4** Action execution cancelled; refs: 6e2ec3c638b748479cf194d82884eb60
- **193.40s | G4** Action execution cancelled; refs: e62cc6b12d444f88a18f836259719efa
- **193.80s | G4** Action execution cancelled; refs: c332b42962824277921ef790f6449812
- **194.20s | G4** Action execution cancelled; refs: e75810d7daef4be090cf207db186c2a0
- **194.60s | G4** Action execution cancelled; refs: 3d3ebb98664a4075a9187f207794a7fd
- **195.00s | G4** Action execution cancelled; refs: 22e2b040a45d44c79a71624c5dd6e7a7
- **195.40s | G4** Action execution cancelled; refs: 01675c3eacaf4df7bd31b41e778961ed
- **195.80s | G4** Action execution cancelled; refs: 9c9743e6472a420d9694e1f350a25720
- **196.20s | G4** Action execution cancelled; refs: edac18d3cf9c4b929ac81291735953ca
- **196.60s | G4** Action execution cancelled; refs: 2dc588606c4f49ae8a6fb5ff1d431fe2
- **197.00s | G4** Action execution cancelled; refs: b038db080c1743a680f85f4f4d82474d
- **197.40s | G4** Action execution cancelled; refs: 2bbf668a035c40e4b131ed74c53500ec
- **197.80s | G4** Action execution cancelled; refs: deb450b810d24037b9b09db4b4f37c7c
- **198.20s | G4** Action execution cancelled; refs: 5217c9aae26f4dc4b69bd91b2b235f67
- **198.60s | G4** Action execution cancelled; refs: 5aa9c22e0df2461891f6a32e7784ff73
- **199.00s | G4** Action execution cancelled; refs: bab3037c921040ea8c475f1fd8b7d303
- **199.40s | G4** Action execution cancelled; refs: 80797fd7e8ae4c7bb49a9fc9ffa49bd6
- **199.80s | G4** Action execution cancelled; refs: 5e1d7001abee4d7f877993d099278b50
- **200.20s | G4** Action execution cancelled; refs: 33eb52e7362d4362aa5d479d1c5029d1
- **200.60s | G4** Action execution cancelled; refs: 704212d4fa0842c3b9eab73fdd9a1183
- **201.00s | G4** Action execution cancelled; refs: 5119226984f64b80814e9ea868d07108
- **201.40s | G4** Action execution cancelled; refs: 9002d651bdc24689b255fe2d5c83c8fe
- **201.80s | G4** Action execution cancelled; refs: c3deca2a1c6549b1a4b0d0317ab84450
- **202.20s | G4** Action execution cancelled; refs: 42f48d2f5b5a47628433a7f0eba11725
- **202.60s | G4** Action execution cancelled; refs: 4cb9ffc11ff94bdb87436bc0076447f5
- **203.00s | G4** Action execution cancelled; refs: 49c04b756f3944979d998cdb789821f1
- **203.40s | G4** Action execution cancelled; refs: 0d3bad7f6fa04db3a8cc2ad14badb9bf
- **203.80s | G4** Action execution cancelled; refs: 6cfc04aec5974440bc431b195828a1bf
- **204.20s | G4** Action execution cancelled; refs: 39c7c3a5be534c3fb9784babb60afd10
- **204.60s | G4** Action execution cancelled; refs: 03de621ad1bb44188e47d89e5031623e
- **205.00s | G4** Action execution cancelled; refs: b55f92ca0c95462c8b00302bd7bd9b8f
- **205.40s | G4** Action execution cancelled; refs: 0c1d222b5d8147d2aa814d8eb2b2e653
- **205.80s | G4** Action execution cancelled; refs: 39e0960b786f4f2ca61ae92c51004b93
- **206.20s | G4** Action execution cancelled; refs: 7bfb4c0a60664c3eb4aef5ead2b256f5
- **206.60s | G4** Action execution cancelled; refs: a773eaf8c95847dcbbf9dd7073bb825e
- **207.00s | G4** Action execution cancelled; refs: 93677ca3323f4023a907f9278e3f8b64
- **207.40s | G4** Action execution cancelled; refs: 578745baaa254cf2b59a10a7848dbf96
- **207.80s | G4** Action execution cancelled; refs: a488e98c43ff4f668dad9339870b2db6
- **208.20s | G4** Action execution cancelled; refs: 2782e2f9899343e1ad65c77626a13672
- **208.60s | G4** Action execution cancelled; refs: a028b245c2684037bab88a1fdad06270
- **209.20s | G4** Action execution cancelled; refs: b5e44c06e1c6459bbd09bd6d85c67f55
- **209.60s | G4** Action execution cancelled; refs: 521928a03e2d4290aa9f1e51d2a467c8
- **210.00s | G4** Action execution cancelled; refs: 8516e43bbeff4427ac9d91ef04dbd22a
- **210.40s | G4** Action execution cancelled; refs: 01f05a6040164358b59f0e27705945f9
- **210.80s | G4** Action execution cancelled; refs: 2a402f69fd2f418d822e9f83e95577c8
- **211.20s | G4** Action execution cancelled; refs: 61ddbec5fdba4408976437c91549840e
- **211.60s | G4** Action execution cancelled; refs: 7ab5afde40eb4b729b53a9897d8f57ca
- **212.00s | G4** Action execution cancelled; refs: 35ab598ec9d74243bc230f2d75ad23f0
- **212.40s | G4** Action execution cancelled; refs: eecc39e9ae3a4ba4aad8641a09f05db6
- **212.80s | G4** Action execution cancelled; refs: 43b09f79b49f4333bfc6a94fd8428e92
- **213.20s | G4** Action execution cancelled; refs: 40f4a126227348009e2f60c94dc88dcf
- **213.80s | G4** Action execution cancelled; refs: 4c9a94bce8b04227af29ea380155935b
- **214.20s | G4** Action execution cancelled; refs: 5b341730599a48f3ba83a70d7880f3dc
- **214.60s | G4** Action execution cancelled; refs: dbd7a94eb744434d90860a04a3bfe331
- **216.60s | G4** Action execution cancelled; refs: 8ce6d703c4c24be5b8fba8ff6892bb7a
- **217.00s | G4** Action execution cancelled; refs: 6244f12c65094bb3a42a319d47d16ab7
- **217.40s | G4** Action execution cancelled; refs: 2b7d170b3e014537b19e72b06aa34412
- **217.80s | G4** Action execution cancelled; refs: d9075d10416743da95ab9295db4f741c
- **218.20s | G4** Action execution cancelled; refs: 64401d1b6f2a40619001118277c4f7eb
- **218.60s | G4** Action execution cancelled; refs: 67e35da195664d4aad2516549a1d0a34
- **219.00s | G4** Action execution cancelled; refs: e51ad9075ca94b818c1d8cc249df68d9
- **219.40s | G4** Action execution cancelled; refs: 2a766df5e1e54996a28969c258400c02
- **219.80s | G4** Action execution cancelled; refs: ec3c7d3c7374453ba4e0ed7ac6bb7122
- **220.20s | G4** Action execution cancelled; refs: f01f418e75b645f5bf580182118bc83c
- **220.60s | G4** Action execution cancelled; refs: 1317c8a6eac44ac494e2054970a75f63
- **221.00s | G4** Action execution cancelled; refs: f74c57aa0c2746ddb3867ece9464a02a
- **221.40s | G4** Action execution cancelled; refs: aa61d424bfe64538807c590bca6bc26e
- **221.80s | G4** Action execution cancelled; refs: 7adab6f8a92a48f58a6c736aa69cec00
- **222.20s | G4** Action execution cancelled; refs: 685b6be83e2b4765baf85bbaf00bb07c
- **222.60s | G4** Action execution cancelled; refs: e2343e2d978843c0b25a857c19c79be1
- **223.00s | G4** Action execution cancelled; refs: 1c25360496e243b4b04e92284f59a54a
- **223.40s | G4** Action execution cancelled; refs: 4b9a4a8b576b41a0a9e7f40bd3780f86
- **223.80s | G4** Action execution cancelled; refs: 1e90d00036a349eb81051626cc00baec
- **224.20s | G4** Action execution cancelled; refs: 0c8d180779c8479fb21993fd46666825
- **224.60s | G4** Action execution cancelled; refs: ec40a6374e6641bbb0e5a5377e4e37f1
- **225.00s | G4** Action execution cancelled; refs: 51c7ac4089ed45e19d38af2ccfb84053
- **225.40s | G4** Action execution cancelled; refs: bbd80b943f6a46279af97d85b4cc62ba
- **225.80s | G4** Action execution cancelled; refs: bb98347ae71c467887427a47023d3c83
- **226.20s | G4** Action execution cancelled; refs: 54126a12108a4030a6f2d3047e286310
- **226.60s | G4** Action execution cancelled; refs: 1f16c8fcba4645468159ca8d841aaa60
- **227.00s | G4** Action execution cancelled; refs: 05d02d142209491cb00d785b49b9e0c7
- **227.40s | G4** Action execution cancelled; refs: 6581b872a6de46e9a02a366150f747bf
- **227.80s | G4** Action execution cancelled; refs: 0dcae0f332034bd9896f0284af8bd6c2
- **228.20s | G4** Action execution cancelled; refs: 0cb7e7ffcdc844ac8ee9010103df69aa
- **228.60s | G4** Action execution cancelled; refs: 6a7842dc873c4c29a4ca6f7bbd3f20f3
- **229.00s | G4** Action execution cancelled; refs: f5a3ec7a3b97465d88ee74e30f773438
- **229.40s | G4** Action execution cancelled; refs: 601e646b8d9a4568b61da677a211696d
- **229.80s | G4** Action execution cancelled; refs: 47c2bd0d1f114c8282a049405945464c
- **230.20s | G4** Action execution cancelled; refs: 04160ad16b9f457ab5893f5cf47f930c
- **230.60s | G4** Action execution cancelled; refs: b959af4fe76242f884d709997625f9dd
- **231.00s | G4** Action execution cancelled; refs: 39da8dbb5ed34ab4843e3020f7e7be87
- **231.40s | G4** Action execution cancelled; refs: 06e006d1992344b4954bbe286ae7f3a4
- **231.80s | G4** Action execution cancelled; refs: 8fe4a50742b647afbb865ae361fce85a
- **232.20s | G4** Action execution cancelled; refs: 9db69c74cd4d47a0a1ede784bf50e57e
- **232.60s | G4** Action execution cancelled; refs: 22ab0ea108bb41dd9b7c7fce746fbec6
- **233.00s | G4** Action execution cancelled; refs: 80995c3ca61342138513657d38327080
- **233.40s | G4** Action execution cancelled; refs: e125063558474b3ebc4f706a50106519
- **233.80s | G4** Action execution cancelled; refs: 1accbf03fd034ec69656e36b3077678b
- **234.20s | G4** Action execution cancelled; refs: 2662491b0cc543ed9f81f559f454d3da
- **234.60s | G4** Action execution cancelled; refs: 889624b84288490db77042fd1ce968e1
- **235.00s | G4** Action execution cancelled; refs: 62fb11432c58448f998c90578fbbaf06
- **235.40s | G4** Action execution cancelled; refs: 7bd6ca0ef0ef454aaf025e42bdd8720f
- **235.80s | G4** Action execution cancelled; refs: 33f24df2a8424ef18165110bb7c052ff
- **236.20s | G4** Action execution cancelled; refs: c8d63661ca2142e5839e0699ce9dd671
- **236.60s | G4** Action execution cancelled; refs: 75effe2226004d91b8f0ae83991c794e
- **237.00s | G4** Action execution cancelled; refs: a75ce6dd5474403b996e4b031562eb14
- **237.40s | G4** Action execution cancelled; refs: 8ee19c10c3194aa38303b9ebf8e924f2
- **237.80s | G4** Action execution cancelled; refs: b9de61c550074d538f04a5fd52bee976
- **238.20s | G4** Action execution cancelled; refs: e65ecb50256948c5acaab087dfdc6b08
- **238.60s | G4** Action execution cancelled; refs: b6531afce6ea4605a076102d44a2e421
- **239.00s | G4** Action execution cancelled; refs: 458ebf80233d4d4c8584409fe44437e1
- **239.40s | G4** Action execution cancelled; refs: bf833dbba8244a47ba08f54d7ec0e70f
- **239.80s | G4** Action execution cancelled; refs: 1fe8d8e48f1941d2b1cc2921ce836d1a
- **240.20s | G4** Action execution cancelled; refs: 8b73e159b3454aa2903ac22aff32b035
- **240.60s | G4** Action execution cancelled; refs: 0968a0c7f8d74cbc97305b0ef5923afd
- **241.00s | G4** Action execution cancelled; refs: dcd5c7c61a1949848a1626fb8a1a07c7
- **241.40s | G4** Action execution cancelled; refs: e2269dec5d064d878ae30628cb493a19
- **241.80s | G4** Action execution cancelled; refs: 3e9aa143f84947d88265b8ffb634f79e
- **242.20s | G4** Action execution cancelled; refs: a6407952a4514cdb8b9b49fb30a912fe
- **242.60s | G4** Action execution cancelled; refs: d1bb8ded6c2442318b5c688e60ba94a5
- **243.00s | G4** Action execution cancelled; refs: f030f3344ef24ae694057559de0a72dd
- **243.40s | G4** Action execution cancelled; refs: e0a969682bdb4b458299c25daf156ca7
- **243.80s | G4** Action execution cancelled; refs: b88de93fbee243c7b0fc5725f998d87d
- **244.20s | G4** Action execution cancelled; refs: 9f32e63ca55843dd859fd51592ab649e
- **244.60s | G4** Action execution cancelled; refs: c19e96e945a441ea8d278d49d6f6b93b
- **245.00s | G4** Action execution cancelled; refs: f5036f57714e47c8ad2e613064b740c1
- **245.40s | G4** Action execution cancelled; refs: afb756e0787544978fee3865cd635c54
- **245.80s | G4** Action execution cancelled; refs: 9fc95f3a9a72474d8b3e747494af513a
- **246.20s | G4** Action execution cancelled; refs: 847088d6aa9a47debe0ef331510d339e
- **246.60s | G4** Action execution cancelled; refs: eb1cd7410eb94953838c60cbc218746a
- **247.00s | G4** Action execution cancelled; refs: 2b13d8c25bb54700bee95c4f0e01f830
- **247.40s | G4** Action execution cancelled; refs: 0cedc4885ffe420096eccc123fb5b897
- **247.80s | G4** Action execution cancelled; refs: 4d953b2bc02d432196d4333fa481e8fb
- **248.20s | G4** Action execution cancelled; refs: 4dcfd1ec46884e57b1f06f8692074bcb
- **248.60s | G4** Action execution cancelled; refs: 5033ffd713644f24ac32d703cc66b28c
- **249.00s | G4** Action execution cancelled; refs: ba3926556b9244be9a9b3a0011146aa8
- **249.40s | G4** Action execution cancelled; refs: 916c966a6aa8451d814eecf9400d0360
- **249.80s | G4** Action execution cancelled; refs: 954f0efe639d43b89b1bd2523246428b
- **250.20s | G4** Action execution cancelled; refs: f4152008478b4febbb2e32889a101364
- **250.60s | G4** Action execution cancelled; refs: bac33165e7264dd8a2a548ea3e59cb86
- **251.00s | G4** Action execution cancelled; refs: 31492b52f72e4c55aca252c5e8a7f615
- **251.40s | G4** Action execution cancelled; refs: 7f13bd7f8b1747a3a7f4cabe7049d5d5
- **251.80s | G4** Action execution cancelled; refs: 9411e237230144afb141f99d4e9f1f90
- **252.20s | G4** Action execution cancelled; refs: 7669b5793a9b43eaaa62db6344040e9c
- **252.60s | G4** Action execution cancelled; refs: aa65f53445034f7fbcfd10bb5fa9123c
- **253.00s | G4** Action execution cancelled; refs: 92cc20073cd743b6abbaf02cd631652d
- **253.40s | G4** Action execution cancelled; refs: 454b47697e134c21862b399f9b584e54
- **253.80s | G4** Action execution cancelled; refs: 3ebdcf307e83436694e625cab4cc11f4
- **254.20s | G4** Action execution cancelled; refs: 3cf1c7a9afb54b639611b3a7add01c12
- **254.60s | G4** Action execution cancelled; refs: 1a0d59f01bf1402aa970f23744be17da
- **255.20s | G4** Action execution cancelled; refs: 0353df4ba42f40a48603b3c588117bda
- **255.60s | G4** Action execution cancelled; refs: c735fee1862d4aa5934d9082c45e03ca
- **256.00s | G4** Action execution cancelled; refs: b9f5502aff33425da3d15877af6f65db
- **256.40s | G4** Action execution cancelled; refs: 5d978ffec9e84a878edabe827734107f
- **256.80s | G4** Action execution cancelled; refs: 1192d99f8a11487ba319ee2e5460ff15
- **257.20s | G4** Action execution cancelled; refs: 81d8b1c2c92143af978561d26afde6ca
- **257.60s | G4** Action execution cancelled; refs: 8ab15cc781034116b5801b6fd44c48a5
- **258.00s | G4** Action execution cancelled; refs: e96ee4d037124a86bc1423c88f90a7bf
- **258.40s | G4** Action execution cancelled; refs: 50b592b09ca14e88a54e953ed58e3d15
- **258.80s | G4** Action execution cancelled; refs: 731c3d13341343b7b2fe6512bc728d39
- **259.20s | G4** Action execution cancelled; refs: 7290b4252ed54b4cb81b4ab38be9e978
- **259.60s | G4** Action execution cancelled; refs: 9248cfd3129f435f938073e837e71b8c
- **260.00s | G4** Action execution cancelled; refs: b00684e340ea4eb4a5978ed9cb1abadb
- **260.40s | G4** Action execution cancelled; refs: a78fc748e56a4343bd08eaa933ce8989
- **260.80s | G4** Action execution cancelled; refs: 8ed2c7e328b34fa7b8e208c6ef7d3513
- **261.20s | G4** Action execution cancelled; refs: 258d77c62c934ac1a4de0c11ad7bbf26
- **261.60s | G4** Action execution cancelled; refs: 3ad65f6967e644ebbc2853e14aef988e
- **262.00s | G4** Action execution cancelled; refs: 749e0dfd7c394073a5e2370d54d8e31e
- **262.40s | G4** Action execution cancelled; refs: a82f9a863f5146259cc2361489668afc
- **262.80s | G4** Action execution cancelled; refs: 984d8f83ea914b5b90a14ebd2297b346
- **263.20s | G4** Action execution cancelled; refs: bc38a3ecff6746abb65a47e83a28f37c
- **263.60s | G4** Action execution cancelled; refs: b0bdc068a66f463382a8b606313ef44e
- **264.00s | G4** Action execution cancelled; refs: 66fcdc5688814b83ab2453013b03c36c
- **264.40s | G4** Action execution cancelled; refs: cd22760a22424b51aef3fa4de2efd5a6
- **264.80s | G4** Action execution cancelled; refs: 8111d67ad67e49a38e57a8ce61d58ca0
- **265.20s | G4** Action execution cancelled; refs: a8b523e077f44efca074b107548fcf79
- **265.60s | G4** Action execution cancelled; refs: 8dde6c2f98084e44a0e61e9f71fe7f67
- **266.00s | G4** Action execution cancelled; refs: f579334ba54742f3852011caf20a88d6
- **266.40s | G4** Action execution cancelled; refs: f8c47d2acf374bbba80c6d382167c935
- **266.80s | G4** Action execution cancelled; refs: f2377b6985624a6c9f63ff352d655e17
- **267.20s | G4** Action execution cancelled; refs: 84d9bf71e13b4e488c229974672c994f
- **267.60s | G4** Action execution cancelled; refs: 8c121d0435df477fb025179aaec7e726
- **268.00s | G4** Action execution cancelled; refs: 959d3e92e467445693350a6ecf86414b
- **268.40s | G4** Action execution cancelled; refs: 87fc9b9e6ac24e47aec77726af57c809
- **268.80s | G4** Action execution cancelled; refs: 1c9dbdf4c9d941649f12ceedfe77cb80
- **269.20s | G4** Action execution cancelled; refs: 3ae66924b9664986b27e3f366192b844
- **269.60s | G4** Action execution cancelled; refs: c15759f9e00940dab552a4a1e7db3250
- **270.00s | G4** Action execution cancelled; refs: 24e5883bbe064551ad0a59164c7f0077
- **270.40s | G4** Action execution cancelled; refs: bba5c5bf36a94086af0bb2d91b2b24ff
- **270.80s | G4** Action execution cancelled; refs: 858a1d95b3a04be38ebdeb9195aebc57
- **271.20s | G4** Action execution cancelled; refs: 3e2619fb1a3641a3baa344bb39918e32
- **271.60s | G4** Action execution cancelled; refs: 9f3edadc56694472a01eb60bcb04d2d4
- **272.00s | G4** Action execution cancelled; refs: e20a26a103664b19b162f563cd585b14
- **272.40s | G4** Action execution cancelled; refs: f6b3cd9fd3c9406f8ac1166a0b2b70b6
- **272.80s | G4** Action execution cancelled; refs: c803ac2ebd824d2fa37bcefb0f0a309d
- **273.20s | G4** Action execution cancelled; refs: 5acc7599a1fc4f548b0aa8c1c1d3fdaf
- **273.60s | G4** Action execution cancelled; refs: d5f566e680774b27a15f144b9cb498e7
- **274.00s | G4** Action execution cancelled; refs: f3c65dcc60f34814aafceab736f7fb2c
- **274.40s | G4** Action execution cancelled; refs: 856d550e8a4445deb9dd44f95ee42128
- **274.80s | G4** Action execution cancelled; refs: fcb9d1a7ee744900bfacabcfe2dc3906
- **275.20s | G4** Action execution cancelled; refs: e0573bf6fd784c86abef4b3ec15fd2c2
- **275.60s | G4** Action execution cancelled; refs: 9e1f109ed1e248b097eb39964aaabfa9
- **276.00s | G4** Action execution cancelled; refs: 78c3f2702a7f4698a84fb64b961991c8
- **276.40s | G4** Action execution cancelled; refs: ce1ba40c1d0c4942814eb97d29a22834
- **276.80s | G4** Action execution cancelled; refs: f1a23d752aa64430a1feb0032f61a9b4
- **277.20s | G4** Action execution cancelled; refs: 4ac157c8d0ef41e1b74cbb4c92fa1636
- **277.60s | G4** Action execution cancelled; refs: 8eeb065cc6714b6c8faabf29567732dc
- **278.00s | G4** Action execution cancelled; refs: af7fbf1a7ecb41bda11a262c681684dc
- **278.40s | G4** Action execution cancelled; refs: 52defdde785a40ab83d71d699afc957a
- **278.80s | G4** Action execution cancelled; refs: 31474402bcbd427f9b1d32f08e282d95
- **279.20s | G4** Action execution cancelled; refs: 899b449fd0d04b6cb51837ab3abf4734
- **279.60s | G4** Action execution cancelled; refs: e52e5b04af174c9a8d34cf4ab132c24a
- **280.00s | G4** Action execution cancelled; refs: c138496a55af4380ab48bb741fb69dbc
- **280.40s | G4** Action execution cancelled; refs: 6c025171c0ea4573a5cda159e7f85ce9
- **280.80s | G4** Action execution cancelled; refs: b689c8525af54439a716c349a9b46776
- **281.20s | G4** Action execution cancelled; refs: d7555d01dd6e4f179ece960c8e974347
- **281.60s | G4** Action execution cancelled; refs: 32712b1629274fe8b5dd98de39c64696
- **282.00s | G4** Action execution cancelled; refs: 3b7b46b06faa49ca9e81e2deb826c67c
- **282.40s | G4** Action execution cancelled; refs: b525ae7c770340fab5f4f31e3d008cc7
- **282.80s | G4** Action execution cancelled; refs: 35b1906776c841f38f3edb3b6d213640
- **283.20s | G4** Action execution cancelled; refs: 7d95cf15f6be4f6db512af34307ef09c
- **283.60s | G4** Action execution cancelled; refs: cdcace521bb54b27a5165d282dfa419d
- **284.00s | G4** Action execution cancelled; refs: 0d203f087ac74f0dafd525af6d9d61c6
- **284.40s | G4** Action execution cancelled; refs: e68653e94fab4ac2a408e418a26dcaf2
- **284.80s | G4** Action execution cancelled; refs: 46c32693ef5d406bbe36e1a21b06c6cf
- **285.20s | G4** Action execution cancelled; refs: 6a13c8ee05284d2081e636e62137175f
- **285.60s | G4** Action execution cancelled; refs: 5a866b3b58b941d195574fc5a7da8d8a
- **286.00s | G4** Action execution cancelled; refs: ee0e3f6458534b629fa0f3ba9cfee697
- **286.40s | G4** Action execution cancelled; refs: a84cdd9cda484a189d994b339e79e69b
- **286.80s | G4** Action execution cancelled; refs: c9baa3ec346e446ea8163fb679c67eea
- **287.20s | G4** Action execution cancelled; refs: 6440ebe0e63541fd85285feaa8d79ea2
- **287.60s | G4** Action execution cancelled; refs: 04b8bd1f9d9445cbba8f8931299b22b2
- **288.00s | G4** Action execution cancelled; refs: f458a13c019648edb2bc6b3ff6a4a17f
- **288.40s | G4** Action execution cancelled; refs: dca5c1188ce34520adabbf5d8f578d79
- **288.80s | G4** Action execution cancelled; refs: d6f82d23b3bc4ba69e18b4484a5a0df6
- **289.20s | G4** Action execution cancelled; refs: 633db3b5c4614c16b5a6bf44dd3b039d
- **289.60s | G4** Action execution cancelled; refs: 014c9a915d894a81aab8d572f401a944
- **290.20s | G4** Action execution cancelled; refs: ce41f695445942c79e2ba746b500a514
- **290.60s | G4** Action execution cancelled; refs: 76b075347129420fb5a69941d457f255
- **291.00s | G4** Action execution cancelled; refs: 9b4e308698a0408f9373332b48d1687e
- **291.40s | G4** Action execution cancelled; refs: 89986af71fdd4cba9cdce3240ac6ea32
- **291.80s | G4** Action execution cancelled; refs: 80a30e2f26304f5f8665a0704aaf5398
- **292.40s | G4** Action execution cancelled; refs: 6081a7f081b5470bae582d318a8a03f9
- **292.80s | G4** Action execution cancelled; refs: 6e3ba750be4b44f4aacf168b3e633e7e
- **293.20s | G4** Action execution cancelled; refs: 89a76f89011343528c0dc28b05230c55
- **293.60s | G4** Action execution cancelled; refs: 72ce3916ef474797969925d0e17cad81
- **294.00s | G4** Action execution cancelled; refs: cc6d1f09bd4d44ab9405b74a4749375e
- **294.40s | G4** Action execution cancelled; refs: 465fe5bbce4a4ceb84dc9ccd04e0b72a
- **294.80s | G4** Action execution cancelled; refs: a85e664a65714f3ebb566b53463ac130
- **295.20s | G4** Action execution cancelled; refs: 24406b63eaaf4c49b5bef34441fc301e
- **295.60s | G4** Action execution cancelled; refs: 8215667823844570a2c3f1e608de301c
- **296.00s | G4** Action execution cancelled; refs: 7325024f7e604ba5a20e7db0cd3ba925
- **296.40s | G4** Action execution cancelled; refs: c166d3811abe46fda6658c4de3069c82
- **296.80s | G4** Action execution cancelled; refs: e314f42d699046109d20d8854a1a8e2c
- **297.20s | G4** Action execution cancelled; refs: dbf9cc8bb8fd4863bfe057b02b6a3c89
- **297.60s | G4** Action execution cancelled; refs: 9a49e63a482f4f0ea534eedfe237325b
- **298.00s | G4** Action execution cancelled; refs: d43bc7a902a2489593649169eb787a82
- **298.40s | G4** Action execution cancelled; refs: a89868813a2f4844b920a5a3e2ed7e52
- **298.80s | G4** Action execution cancelled; refs: 3659eadc3fb143f5b90f95e5cf3390a7
- **299.20s | G4** Action execution cancelled; refs: bf1634210e7649d3b9b7d8ec330ea79b
- **299.60s | G4** Action execution cancelled; refs: 8758f686612a48d1b80ccdc3fc96879e
- **324.06s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 3f29873e8b2c4beb834f0a293abc01ac
- **324.06s | G4** Inputs released during interruption; refs: fa1dbc65a4fd485d9f7645d5e5bd60c3

### cavebots — 20261231T130010Z_r01_03_cavebots_cavebots

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 69464d0ab37f4805909d7c6806cd6e01
- **0.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 55e77495b68842e098e7c56c0fc9979e
- **0.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd66ad13a13e43ac943bee2c3c71efc7
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:12; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50feb100b9c048d08dd91d61fc8c84a4
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c5a519ac78f488397b380ae34f000c7
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a4967a42cf5a477b88490d82a238cb81
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 06cc058dc3f14f97b6222619066e65c2
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:20; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c68ac4ebe1e8433d8833069d09169368
- **1.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 056384cd225b49a8b056171de4a4d356
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:24; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 51b8966fc63649a9980617e1067294c7
- **1.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94c0e2c63574424f92730f5051e44370
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:28; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b6917f01b4284e04942ddcf92e36e19f
- **1.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef7cb90c5eed460593d6afe5d68c0b61
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c9169f3e922d4844b7e2eedcbeabfd49
- **1.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eda3597268014ac8848332b8862f8db0
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:36; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 89d6210af579491c90d2d853f98b20dd
- **2.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d263c2e17144d1bb0dde871301bfa1d
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:40; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 4f09c515156f4f8091b6d765baa8ca27
- **2.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 523e8c4238ce435e91dfeb14bc0f8285
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:44; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4039314e468342739cbe13d28cc97c9d
- **2.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6740916fde824887882a48dc59926b50
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 1535d594ee464e4fbd7db36a77204d7f
- **2.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dd26cd1111244cf1ba4246c24e7b11fb
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:52; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e8092609e86c450590d5924fe134a2fd
- **2.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d5ff6837d27f4418ae962591815f282a
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 03a8c47cd9af4a59947dabf1af1ef125
- **3.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e903b80d42a48edace4bac7c0649faa
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:60; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d6bb79a3346f4033bc839b86e71d4a35
- **3.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a74d16c1e12b4cceb74dd74a99fcab23
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 527a30ba791b478eaf889d14e0a99aae
- **3.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51d65b66f0c749c3a05719337d2b8e76
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:68; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4020b76cdd5e4a02bf78d2052714eeee
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3498948820cd4bc5a6140dee88103c62
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:72; action={"params": {"button": "right", "hold_ms": 200, "x": 200, "x2": 200, "y": 180, "y2": 180}, "tool": "drag"}; visual=unclear; refs: cd7612880da748d1a670a1b1d5a508d8
- **3.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 200, "y": 180}; refs: 11e736c77ee24ad1a5df67960c46edda
- **3.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 7565e497edb448eab9a6d35c4588eab9
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:76; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b333ba0c2560464da81a82230e826f33
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab18d2cb5e2e4d75b26e678f3739c536
- **5.80s | G4** Action execution cancelled; refs: e5e0543a2ff64dca93f4899311e4a700
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:116; action={"params": {"button": "right", "hold_ms": 200, "x": 200, "x2": 200, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: ee915e76f4a048a88bcb49a8288b4199
- **6.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 200, "y": 540}; refs: 7bfb68c4993247428e0fcde5e177920a
- **6.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: e8019def10ce4e99befa5797cb72bcbe
- **8.00s | G4** Action execution cancelled; refs: fd98a794ed6e47f0a40e753ad85aec28
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:160; action={"params": {"button": "right", "hold_ms": 200, "x": 200, "x2": 200, "y": 720, "y2": 720}, "tool": "drag"}; visual=unclear; refs: 2abd337d1b10452ba9f41294e5f9c0e8
- **8.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 200, "y": 720}; refs: cd0dde2a48e44cdd861864d03ebd203f
- **10.20s | G4** Action execution cancelled; refs: eff6ee1a0bcd4e3098bcc0fda0c8c40c
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:204; action={"params": {"button": "right", "hold_ms": 200, "x": 400, "x2": 400, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: 85e90d204f3a4cd498bd0330cbce3474
- **10.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 400, "y": 360}; refs: 00f8fad673954dfbb1d17ea4bd3f4a75
- **12.40s | G4** Action execution cancelled; refs: ee861089f69340408199e5e6355389c8
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:248; action={"params": {"button": "right", "hold_ms": 200, "x": 400, "x2": 400, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; refs: 4d32e57bf19d4113bac28d85131be5b0
- **12.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 400, "y": 562}; refs: 6d749e7f1c674ca6ba8858f20857a975
- **14.60s | G4** Action execution cancelled; refs: 7fbabd453bda4c6fbb3aeb0fc6b93787
- **14.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:292; action={"params": {"button": "right", "hold_ms": 200, "x": 600, "x2": 600, "y": 180, "y2": 180}, "tool": "drag"}; visual=unclear; refs: 8555c3b4bd7048ccab4caa143cc7205f
- **14.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 600, "y": 180}; refs: f8725ef44a8740fe909013700b711563
- **16.80s | G4** Action execution cancelled; refs: a5c8d4ecab794af5b0a35f13f2ca01ee
- **16.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:336; action={"params": {"button": "right", "hold_ms": 200, "x": 600, "x2": 600, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: da13d0a046b6432b8b8f31b4f3fc9000
- **17.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 600, "y": 540}; refs: 2b851cc900fd4cf999df3555ceebaee7
- **19.20s | G4** Action execution cancelled; refs: c17b25448dbe450591a339d5ba8cb9a2
- **19.60s | G4** Action execution cancelled; refs: 8b804c386e1947db85aed2c899a2528e
- **20.00s | G4** Action execution cancelled; refs: 6a43ccf1b78949d38c308f8ae7f0e4f0
- **20.40s | G4** Action execution cancelled; refs: 6b75bd87b2244c5bbd1fb47da0db98ac
- **20.80s | G4** Action execution cancelled; refs: a0ae824b146241f386279bf7cf5f1b23
- **21.20s | G4** Action execution cancelled; refs: 0518897d990d4cdc8bee33b98712425e
- **21.60s | G4** Action execution cancelled; refs: 86bfdc02c41b4b48a73bd89290e000d0
- **21.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:432; action={"params": {"button": "right", "hold_ms": 200, "x": 1000, "x2": 1000, "y": 180, "y2": 180}, "tool": "drag"}; visual=unclear; refs: a9a35c739358451aa790907bff182ba3
- **22.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 1000, "y": 180}; refs: 0472cc9aa1304e5e819038d421280676
- **22.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 48794ec37e33415b99e3e6bb2cefeeae
- **22.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 083b9bdfac9f47f4a5c862735c4f9e66
- **23.60s | G4** Action execution cancelled; refs: ae6becb66db34526b9e10aa2d503fda2
- **24.00s | G4** Action execution cancelled; refs: 7da97221a7e2463c97721ce4f17ad025
- **24.40s | G4** Action execution cancelled; refs: c68bba5d60a244aba22e4e742458f9d6
- **24.80s | G4** Action execution cancelled; refs: f85ce4a5069741bda0a88455ab129aa0
- **25.20s | G4** Action execution cancelled; refs: 4a43d87dcef0450580336f3fd00a34aa
- **25.60s | G4** Action execution cancelled; refs: 41502463f735484ca0e5d41a3d1979b4
- **26.00s | G4** Action execution cancelled; refs: ad177eee288b4af58daaa3d5690dd53d
- **26.40s | G4** Action execution cancelled; refs: 4ecc22c39278480cbc1a94273020af40
- **26.80s | G4** Action execution cancelled; refs: d346bc0acf70429f8b500cf612874c2c
- **27.20s | G4** Action execution cancelled; refs: d32fc73ce1284e54a15e9dbcebe36fbb
- **27.60s | G4** Action execution cancelled; refs: 533d2c5b303a420cad9ad3200f3dc633
- **28.00s | G4** Action execution cancelled; refs: 3bd115de8a304e268d273987ab1305be
- **28.00s | G4** Action execution cancelled; refs: 97c68901ff94411087c47dcf1cd8c848
- **28.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:568; action={"params": {"button": "right", "hold_ms": 200, "x": 1400, "x2": 1400, "y": 720, "y2": 720}, "tool": "drag"}; visual=unclear; refs: a8c060d53b8b4933b2f4a6e668bac77e
- **28.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 1400, "y": 720}; refs: 51c5c4818e08450b8f315ebef6179855
- **28.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: b52da61399ad4c538426f26796ee14ad
- **29.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 78bf564d181046868fc04acdbb2a9a0a
- **29.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 646d6d1160fb4506b890c9fc101c6cc9
- **30.20s | G4** Action execution cancelled; refs: 0b093c80e404427f8d4b71d9c4449cc4
- **30.20s | G4** Action execution cancelled; refs: 1ba7e6aac080455faf96f92cab2ad5a3
- **30.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:612; action={"params": {"button": "right", "hold_ms": 200, "x": 200, "x2": 200, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: 063ac98afed24c8d8b560eedabf72beb
- **30.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 200, "y": 540}; refs: a69e133711b547f19e006d86fc229400
- **30.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 52f8a76e871c49bda223963aac0db3e6
- **32.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:640; action={"params": {"button": "right", "hold_ms": 200, "x": 200, "x2": 200, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; refs: 2f02a48f5222414d93c8b6444e015931
- **32.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 200, "y": 562}; refs: a14ad232b32e4e2db3ec6fc574a8fed0
- **34.00s | G4** Action execution cancelled; refs: ebb4acc21a9e45e4904eac01b1f682dc
- **34.40s | G4** Action execution cancelled; refs: 2a573f937b75495c989ed17651edf302
- **34.80s | G4** Action execution cancelled; refs: c5f66ad17d624fcc8a8a9323518f47a3
- **35.20s | G4** Action execution cancelled; refs: 46718dcc21c34e88a2833b6b24ec3a4f
- **35.60s | G4** Action execution cancelled; refs: 3a18029eaf3c4c748800775364ec1a31
- **36.00s | G4** Action execution cancelled; refs: 76cc2c0e75904589bb6e3a0720a14aff
- **36.40s | G4** Action execution cancelled; refs: 7842188ca682411eb4585fcbb74717e2
- **36.80s | G4** Action execution cancelled; refs: 3461f27cbe7a4dadb41ad9337da731c1
- **36.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:736; action={"params": {"button": "right", "hold_ms": 200, "x": 600, "x2": 600, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: fecc3ec088b34630b987d5da16272fe5
- **37.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 600, "y": 540}; refs: 4799135cb19f46c386af167e926da7e3
- **37.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:744; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 38.0s; refs: b2c30ebd4e1046f4b79905a30cddaa2f, 2439e84cb4b240e39ce4083d9018d2ed, f5e35f7179134d65803e43b077cb4312
- **37.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18bfc87d15144deba33b91150e925e0b
- **38.80s | G4** Action execution cancelled; refs: 011644151ae54fca9248073d2e7c12e4
- **39.20s | G4** Action execution cancelled; refs: 60f692e965c34c4fac76031a8310b277
- **39.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:784; action={"params": {"button": "right", "hold_ms": 200, "x": 800, "x2": 800, "y": 180, "y2": 180}, "tool": "drag"}; visual=unclear; refs: 85196f484ed84da990d41f7fd0b88665
- **39.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 800, "y": 180}; refs: f1f65ae99c5e4b8d9ce4cf9a591bb775
- **39.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 8f9b74e1d57c4c66a1f602d399db958e
- **39.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1d2aea11273f429cb036d9d6cdb029da
- **40.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe7f1a82761f4c26a470193c8badb5d4
- **40.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:816; action={"params": {"button": "right", "hold_ms": 200, "x": 800, "x2": 800, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: 04ce97c4d1b4478d8e86d5093568527e
- **41.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 800, "y": 360}; refs: 45294bf0e7cf4cec820a0f4b674e2bbc
- **41.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 02c2d80d12524ed993e747cb7f873c2b
- **42.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9cebb21402654799bad4d3f011360052
- **42.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4bdfcdbc1e1a476883073cf844d6479a
- **43.00s | G4** Action execution cancelled; refs: 7cb3b3ceb28b415691baaeedf97ddc41
- **43.40s | G4** Action execution cancelled; refs: fe2c361aad0d4971a5de3bd8299ce41b
- **43.80s | G4** Action execution cancelled; refs: 6bf4b466b6b24dee92e06cdc6a99fa35
- **44.20s | G4** Action execution cancelled; refs: 98594f9f86044d13849223842efa3ce2
- **44.60s | G4** Action execution cancelled; refs: 70d89ec4f14e4abcb7f831398ef9aae5
- **45.00s | G4** Action execution cancelled; refs: 1d786f0f59664a739f020449a14dc349
- **45.40s | G4** Action execution cancelled; refs: 7d98e5ffaa5447549c8daba04e247710
- **45.80s | G4** Action execution cancelled; refs: d184cbc25a0340beb6eabc6f2c2cf453
- **46.20s | G4** Action execution cancelled; refs: ad321c398f7b4c3f98f1e6fe15719b27
- **46.60s | G4** Action execution cancelled; refs: 5c26134b81584ef687ccae46ca921e2e
- **47.00s | G4** Action execution cancelled; refs: a81067daea674657b5b1a6350dc04dc2
- **47.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:940; action={"params": {"button": "right", "hold_ms": 200, "x": 1200, "x2": 1200, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; refs: ea33e436204e4f4aa3ac6dbfaf497e6e
- **47.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 1200, "y": 562}; refs: 1cd70e928d31491283388f6446a9dfb9
- **47.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 220c1523366746bb87191f26107fa181
- **49.00s | G4** Action execution cancelled; refs: 1322b7811fd44c7ab977295bf91ddb6e
- **49.40s | G4** Action execution cancelled; refs: b297f47aed7744c8a51059f9a0407363
- **49.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:988; action={"params": {"button": "right", "hold_ms": 200, "x": 1400, "x2": 1400, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: cf851cfa353b4649a97e1a74b2ef0186
- **49.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 1400, "y": 360}; refs: 29d92a6903594ebb81593b9c9fefe8c9
- **51.40s | G4** Action execution cancelled; refs: 2e89337dce4d4827baa1c2c70bdb1205
- **51.80s | G4** Action execution cancelled; refs: c75c7648383d496786a7227cac3cfc69
- **51.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1036; action={"params": {"button": "right", "hold_ms": 200, "x": 1400, "x2": 1400, "y": 720, "y2": 720}, "tool": "drag"}; visual=unclear; refs: deff8000ef8c4e98a6752c406fa62133
- **52.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 1400, "y": 720}; refs: c988ba1f1eee4f08ae8c571e91f923d0
- **54.00s | G4** Action execution cancelled; refs: dfca17e56c01417aa198e26ae6853985
- **54.40s | G4** Action execution cancelled; refs: e024f28fafca4015b234e15f82ef5417
- **54.80s | G4** Action execution cancelled; refs: ef962278230f485e9e2cf8a3dcceb85e
- **55.20s | G4** Action execution cancelled; refs: a5f775af0b5949c3a71bab1897c5dda4
- **55.60s | G4** Action execution cancelled; refs: 81a510202e30497db364f0b5da0febe5
- **56.00s | G4** Action execution cancelled; refs: 4cde697ea1674ffd92e77c19f536efdd
- **56.40s | G4** Action execution cancelled; refs: b4cc57e18cfe45f9a97e3d94a4f3f28d
- **56.80s | G4** Action execution cancelled; refs: ddf0cfae8d9342bcb89d2e63cf69562d
- **56.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1136; action={"params": {"button": "right", "hold_ms": 200, "x": 400, "x2": 400, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; refs: a981903e6ac4425883a3f20bbb3fb5bf
- **57.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 400, "y": 562}; refs: 9cb40d2c85e64e93a7f6dd651266d4b8
- **57.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1144; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 58.0s; refs: 7bd4eeb08aad45ebbd62976cee5e00d2, 57e283672ee342c5b78b1c0d156e00e7
- **57.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8fd6117b539e41ce8bda7211920fb6c3
- **58.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1168; action={"params": {"button": "right", "hold_ms": 200, "x": 400, "x2": 400, "y": 720, "y2": 720}, "tool": "drag"}; visual=unclear; refs: f7b878690eb64d849e80bb8114ca8c7e
- **58.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 400, "y": 720}; refs: 4811d0ceaefb49dea58b6215fdb1de15
- **58.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: c26bfac51b4743bf98faebd1c2efb10c
- **58.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f627a8b1f00d45719f5db46ae78fff06
- **59.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe46547b78ce4b3686b51991076037f6
- **60.60s | G4** Action execution cancelled; refs: 077a73ecb3064ed3ba1a483cfcfc2a22
- **61.00s | G4** Action execution cancelled; refs: c023c1b49c294ce19656093046a14e1e
- **61.40s | G4** Action execution cancelled; refs: 0bb3766163ef4256923c5dd7b1371cf7
- **61.80s | G4** Action execution cancelled; refs: dac38e22626d486d8fd8cf161fbcddfd
- **62.20s | G4** Action execution cancelled; refs: 8ba19e4ed1ea4ae981d0cb8c93c4491a
- **62.60s | G4** Action execution cancelled; refs: 0c52f8bfc8b94bfeb4082ad11d5d7b9f
- **62.60s | G4** Action execution cancelled; refs: c2c4999215e8465092a3c2f711385cfa
- **63.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1260; action={"params": {"button": "right", "hold_ms": 200, "x": 800, "x2": 800, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: 44e03a2c0b4c42499743ce619749b59d
- **63.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 800, "y": 540}; refs: e9e927a2e3294cde9441b4896f58a7bb
- **63.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: d5968d62d4544835bb21663bec481ef3
- **64.80s | G4** Action execution cancelled; refs: 7a357b17f8394a558ab6013adf725eb1
- **65.20s | G4** Action execution cancelled; refs: a47698d242124c018a6daaea5a862f71
- **65.60s | G4** Action execution cancelled; refs: 5d5f7f9fd13e4a7eb1131e7f1efd50db
- **66.00s | G4** Action execution cancelled; refs: cba37f015db04a5cb78877ede725055b
- **66.40s | G4** Action execution cancelled; refs: c014929ee9254461b8ba195fa164be29
- **67.00s | G4** Action execution cancelled; refs: 7d43737afe9f4b46b49acece88ab807a
- **67.40s | G4** Action execution cancelled; refs: bd102d5d0ecb40329bd52b6bc4572dbc
- **67.80s | G4** Action execution cancelled; refs: 13b5a251e6a049859ef7900b0fcd976f
- **68.20s | G4** Action execution cancelled; refs: 8d7ffc58bb9c480697020fdf0b5a729e
- **68.60s | G4** Action execution cancelled; refs: 552eb9801a814c0389bf50db8c479445
- **69.00s | G4** Action execution cancelled; refs: 803ccb513fe447d3afb19051dc653f4f
- **69.40s | G4** Action execution cancelled; refs: 6780aac166df4004995213abbd79432a
- **69.80s | G4** Action execution cancelled; refs: 1337f149d7db49b5a837246f85415fd7
- **70.20s | G4** Action execution cancelled; refs: 0979b73ea42d40ca8b47a9fa1866276a
- **70.60s | G4** Action execution cancelled; refs: ca724aa133244a96801fb4570c9fec51
- **71.00s | G4** Action execution cancelled; refs: 047ed102f9e74a839d4158d7a490c7c2
- **71.40s | G4** Action execution cancelled; refs: 5f560a427b3847fab28c80407d50e34f
- **71.80s | G4** Action execution cancelled; refs: 7b50dc0ace994908829e9cea6db33635
- **72.20s | G4** Action execution cancelled; refs: 194af53b864e41efbd293687b0a98ab4
- **72.60s | G4** Action execution cancelled; refs: 718c93930661483abe61546e6970d887
- **73.00s | G4** Action execution cancelled; refs: 3005a0ad29e04d1a95e58f5448b69642
- **73.40s | G4** Action execution cancelled; refs: 67b6b7a6a87f4c0f921e0ec4f64bc0e0
- **73.80s | G4** Action execution cancelled; refs: f74be580d35f4df08cd81b0010f86b70
- **74.20s | G4** Action execution cancelled; refs: 3c8d13467c3c42678ecedf3440f9526d
- **74.60s | G4** Action execution cancelled; refs: 7b6f0640f8f444869328aaf0cd05fab2
- **75.00s | G4** Action execution cancelled; refs: d8e6818500374786bffabce3ea216efd
- **75.40s | G4** Action execution cancelled; refs: a148f0a24417444db1b32c684b5d072e
- **75.80s | G4** Action execution cancelled; refs: 5e6adacb59794ca29022a85eae5cda3a
- **76.20s | G4** Action execution cancelled; refs: f26c65153c594b018693ab8a6f29f455
- **76.80s | G4** Action execution cancelled; refs: d1bdc341342c481c86211e8179c2bd42
- **77.20s | G4** Action execution cancelled; refs: 14b754d372f64532b65f765c9f5c8628
- **77.60s | G4** Action execution cancelled; refs: 7cd93a2fc7ca4de9aff3a6fed8565017
- **78.00s | G4** Action execution cancelled; refs: e599795c1f3045c2980df739bb084c0c
- **78.40s | G4** Action execution cancelled; refs: d0f443e3109046f58d0ea6ee0c6eaa9c
- **78.80s | G4** Action execution cancelled; refs: c34259bd74694d7585f23c59b95946c4
- **79.20s | G4** Action execution cancelled; refs: 6d07f98fee48446fbe4ddeeafb814e4c
- **79.20s | G4** Action execution cancelled; refs: 19fbc989a6ac4bb2aa9c9d2cac2d4b06
- **79.60s | G4** Action execution cancelled; refs: 00585c8688fa4f06b664438e8e0f844b
- **80.00s | G4** Action execution cancelled; refs: dc560540c99b441b9ecb0c479d47f215
- **80.00s | G4** Action execution cancelled; refs: a169ea0b01984437ab1e89a4d3a59625
- **80.40s | G4** Action execution cancelled; refs: 69ca9e401c0640c4843a0465ab66d177
- **80.80s | G4** Action execution cancelled; refs: 2bb8d8c706cb4556bcfd3bf90c8fe650
- **81.20s | G4** Action execution cancelled; refs: a8c2971bc577487193e6e295da18b9da
- **81.60s | G4** Action execution cancelled; refs: 7f6c8f62bde44db8bfe016bdb622a738
- **81.60s | G4** Action execution cancelled; refs: c9050779741445cf95ee0f9c4b18c1d5
- **82.00s | G4** Action execution cancelled; refs: 5823bd49143444cabf50d5b2db13ffdd
- **82.40s | G4** Action execution cancelled; refs: fe0e7d8ce042403a81dedfa21cb98b45
- **82.80s | G4** Action execution cancelled; refs: 92e868c11fcc418aa6a287971af65cfc
- **83.20s | G4** Action execution cancelled; refs: 3cd6f5b46593496cb77d4386fa1a8335
- **83.60s | G4** Action execution cancelled; refs: aa8f1f495b9a4a65b80c7303255c3094
- **84.00s | G4** Action execution cancelled; refs: fde8fdd18e14476799c512458a5b9620
- **84.40s | G4** Action execution cancelled; refs: 2b62b813781e4b1396745c18829b1522
- **84.80s | G4** Action execution cancelled; refs: cc57c0e0909b41bbbf67adc3f861952f
- **85.20s | G4** Action execution cancelled; refs: 0493b6bb929345fcb13392383a37c707
- **85.60s | G4** Action execution cancelled; refs: b93895af53ae485ebd89004f3028f2df
- **86.00s | G4** Action execution cancelled; refs: 32ae73c5965749fc8f0dd2e74ef56054
- **86.60s | G4** Action execution cancelled; refs: 4575481da02247948d1018904f75853d
- **87.00s | G4** Action execution cancelled; refs: 92a2ed5eec35441081445afac00ee7ae
- **87.40s | G4** Action execution cancelled; refs: 90c1cfc40ccc4655b86611ec57ab3bd3
- **87.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1748; action={"params": {"button": "right", "hold_ms": 200, "x": 400, "x2": 400, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: 77887ef116044a129f9a0fb68dd60630
- **87.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 400, "y": 540}; refs: d937696cfeae4ba8a408d0eda3399696
- **89.60s | G4** Action execution cancelled; refs: 636513ba01734f5aa67da548be155945
- **90.00s | G4** Action execution cancelled; refs: b8be859dc4f3427482dfc8cbdb855260
- **90.40s | G4** Action execution cancelled; refs: f7113297a2f140c2a95abcc4cd8f368c
- **90.80s | G4** Action execution cancelled; refs: 595d29dafee64a8f8f7f79d76c967ecf
- **91.20s | G4** Action execution cancelled; refs: 12f6da4d41814bc4bf4c0ced9035273b
- **91.60s | G4** Action execution cancelled; refs: 686488a1935046338676983da8fc0811
- **92.00s | G4** Action execution cancelled; refs: 62ea8e681f9b4c2ab8acdd5831ae3248
- **92.40s | G4** Action execution cancelled; refs: 6e8bb81050584da2b22164d2508e91df
- **92.80s | G4** Action execution cancelled; refs: 79c1473e4fd04a638f3e9a46da85e8d2
- **93.20s | G4** Action execution cancelled; refs: 926b09b25a114f3fa88f64d54a150855
- **93.60s | G4** Action execution cancelled; refs: c0adf2ecf72443ccb8014d64b2faf3fc
- **94.00s | G4** Action execution cancelled; refs: 76c18aacccb44278bd421b28f3f9efb1
- **94.40s | G4** Action execution cancelled; refs: aff4f603796444799f557ccac442d4a8
- **94.80s | G4** Action execution cancelled; refs: c3da5cdc3f9446dfb3f7db8e770eea0d
- **95.20s | G4** Action execution cancelled; refs: 4125ccb223904f7abcf8d72015374472
- **95.60s | G4** Action execution cancelled; refs: fd8b98f958e14f10bf4febbc7b238c67
- **96.00s | G4** Action execution cancelled; refs: 73bb4312f35a432684b78b7359ad4b2f
- **96.60s | G4** Action execution cancelled; refs: ff4072ee0a56490ba995ffb4777757a5
- **97.00s | G4** Action execution cancelled; refs: e063d52332e8469eb1583fc57864f7ec
- **97.40s | G4** Action execution cancelled; refs: 7cc9a424ebfd4c3fa9bef291055e9209
- **97.40s | G4** Action execution cancelled; refs: 994a7911d35f4d44b59cbb522e468cd9
- **97.80s | G4** Action execution cancelled; refs: e446237c45ff4381a20973bd0eeedcf5
- **98.20s | G4** Action execution cancelled; refs: 37a72f172bf34b07ad49fb0d32a67bbc
- **98.60s | G4** Action execution cancelled; refs: e5d4922dc31b46408c33bcb1bb860aaa
- **99.00s | G4** Action execution cancelled; refs: 5460eb7399014a02b4dd4bb5659fd218
- **99.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1980; action={"params": {"button": "right", "hold_ms": 200, "x": 1400, "x2": 1400, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; refs: 2bf33abe59c041ba8e85f9d10abab98e
- **99.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 1400, "y": 562}; refs: e236a2f8338e4f03870b75a7141a620b
- **101.20s | G4** Action execution cancelled; refs: 1099e98549d940f0907db9d8369f3fb2
- **101.60s | G4** Action execution cancelled; refs: f2f201c412794107ab1dcf42c576de97
- **102.00s | G4** Action execution cancelled; refs: 5bd17f05002a4155972f674f206d8cfa
- **102.40s | G4** Action execution cancelled; refs: c597dd2289e249cb8f734259824be529
- **102.80s | G4** Action execution cancelled; refs: c335126c895b430ab14e25e19e5cd1a1
- **103.20s | G4** Action execution cancelled; refs: 738f67fc4e364be8bad9768786484448
- **103.60s | G4** Action execution cancelled; refs: 2a69579bcffd4419821ed8f02b9b649c
- **104.00s | G4** Action execution cancelled; refs: 826d3433673e4cbfa2314bfdabd2f3d5
- **104.40s | G4** Action execution cancelled; refs: 6df812e81b224bffbbc19bf832601889
- **104.80s | G4** Action execution cancelled; refs: cda3ab65153e42f1966e1551c5e04280
- **105.20s | G4** Action execution cancelled; refs: 70356349e7e24ced8290459bf480081f
- **105.60s | G4** Action execution cancelled; refs: 553005253371410ba0178c2576403325
- **106.00s | G4** Action execution cancelled; refs: 244973dc73314ff0a8fa96774c4dadb5
- **106.40s | G4** Action execution cancelled; refs: 2a26b3583cd04e078e467d340c1ce675
- **107.00s | G4** Action execution cancelled; refs: 65354a21b0c1430bb53ae8ac59c0db8c
- **107.40s | G4** Action execution cancelled; refs: bf832284bde9452e870e872018a77acb
- **107.80s | G4** Action execution cancelled; refs: 76ad4515c217496ca9ed7527ea29c87c
- **108.20s | G4** Action execution cancelled; refs: f8bfb1864821451f8e18aa5b8d549660
- **108.60s | G4** Action execution cancelled; refs: 7bc951e7cf70447eaa741fdfe276f8b5
- **109.00s | G4** Action execution cancelled; refs: 679f8991fd92472db4218ef698f23ce4
- **109.40s | G4** Action execution cancelled; refs: 1e46e438a62a44e6aed3f2623154685f
- **109.80s | G4** Action execution cancelled; refs: f321175a35d64794a832448e6d5d8998
- **110.20s | G4** Action execution cancelled; refs: 5b5a1b26a5434a0daf20043c19883eaa
- **110.60s | G4** Action execution cancelled; refs: a8febf02107b4dcb8c95b4ccede8aa28
- **111.00s | G4** Action execution cancelled; refs: 6b6e6acb4dee4b169639512a474a6ad1
- **111.40s | G4** Action execution cancelled; refs: a9adfa97b95d4ed79bd6b9d8f67db83d
- **111.80s | G4** Action execution cancelled; refs: 58df9c1fc8a84796b7732e0128781fbc
- **112.20s | G4** Action execution cancelled; refs: 2d834c5ee2b240a7ae909d7c5d5b7c55
- **112.60s | G4** Action execution cancelled; refs: 9eb2fa9197f2458a8b670ee422c7a6fc
- **113.00s | G4** Action execution cancelled; refs: d15ded1e32554c1a8101ab76cfb4fa8b
- **113.40s | G4** Action execution cancelled; refs: 86f595942882474fbc8fba7e0f7ec885
- **113.80s | G4** Action execution cancelled; refs: 6af12517b39d4171bb5cde0badb826b4
- **114.20s | G4** Action execution cancelled; refs: ce977780aee3472f83fa1ae55f5d860b
- **114.60s | G4** Action execution cancelled; refs: 21279e529cc2412bb2bfb6fbb9ca53e7
- **115.00s | G4** Action execution cancelled; refs: eaa473bb087e4d249438ec514a1e5239
- **115.40s | G4** Action execution cancelled; refs: 21cff8a081754eadaa97e5d72be61168
- **116.00s | G4** Action execution cancelled; refs: 5efde6c5bbc94d1899c107fcad93a0f8
- **116.40s | G4** Action execution cancelled; refs: 13c94c24df094bb3aeacca2a7936e1fc
- **116.80s | G4** Action execution cancelled; refs: d60997c367c742f88f2ba8feedfffaec
- **117.20s | G4** Action execution cancelled; refs: 8719153381dc4741a5f6b992e2ac93da
- **117.60s | G4** Action execution cancelled; refs: 080e9a9b85c94514b1cdfdc268dec55d
- **118.00s | G4** Action execution cancelled; refs: baea216448d844658cfcd0b6b274e998
- **118.40s | G4** Action execution cancelled; refs: b6496450a6714175b09ee44af18c0c9e
- **118.80s | G4** Action execution cancelled; refs: c5e4c3e567b84082bdf04c805848173e
- **119.20s | G4** Action execution cancelled; refs: d50f9f795ea246c2a1a8a4410fa1d9dc
- **119.60s | G4** Action execution cancelled; refs: db9b735e783545dda7d576601065f64f
- **120.00s | G4** Action execution cancelled; refs: 35518e614ea6432e9bf2d61ba0132293
- **120.40s | G4** Action execution cancelled; refs: a1401f3581a743f7951af5cb68694b2a
- **120.80s | G4** Action execution cancelled; refs: 8cd1d7c3a69548b5ba3eb3b45100c98a
- **121.20s | G4** Action execution cancelled; refs: 02a101df356847ca8aa53b3b31639110
- **121.60s | G4** Action execution cancelled; refs: 1c54b9e0db424798903539564667e861
- **122.00s | G4** Action execution cancelled; refs: 3a69ec1439b74a78b60e92014d13dfbc
- **122.40s | G4** Action execution cancelled; refs: 1b34931f6a6f4617bb5e85780c300b0b
- **122.80s | G4** Action execution cancelled; refs: 2690b6159910439e93ae8f2d56bb9c98
- **123.20s | G4** Action execution cancelled; refs: 72de247df477469582c5693b8d564def
- **123.60s | G4** Action execution cancelled; refs: b3bfc566ff134627987044d3be9e719b
- **124.00s | G4** Action execution cancelled; refs: b3d70b8a64fc49a990af6fc8c2184b4a
- **124.40s | G4** Action execution cancelled; refs: ff509245f3054fa792a5918e7381bc85
- **124.80s | G4** Action execution cancelled; refs: b88a051e7c264a638186ce9780d3887e
- **125.20s | G4** Action execution cancelled; refs: 0255a54b545446e89f69030f03623c56
- **125.60s | G4** Action execution cancelled; refs: af812518bca945888f77e02c895f941b
- **126.00s | G4** Action execution cancelled; refs: f216fc7ed1c24c8583a861b7a4fc9722
- **126.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2520; action={"params": {"button": "right", "hold_ms": 200, "x": 1200, "x2": 1200, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: 960f5d1014194395956ee1c1655f9abf
- **126.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 1200, "y": 360}; refs: 06e91251685344908df9b647f8219f7e
- **126.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2524; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 127.4s; refs: b4b3e394c99648998cef82c744aff2f4, 15cbde766ff54e9e9d53c677a7c601a3, 559d67b669b74f9fafb83f9dd62e8fa0, +4 trace refs
- **126.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e099f1d280a468f877365c2e4b61d33
- **127.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2552; action={"params": {"button": "left", "x": 800, "y": 596}, "tool": "click"}; visual=unclear; refs: 35b9008faa6144399f1eb0c2a73e0af2
- **127.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 596}; refs: ef7297e43a5f444ca38750e274365d44
- **127.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 6790b6d4360d4aeea79164a5912db5d9
- **127.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2556; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 129.0s; refs: c8b89b370da244db949db4a2b56da7d4, 262c6b5b037e4ae39a8b37fa39ca88b1, 97f15e3f564f42fcbf6574994f5bff8a, +4 trace refs
- **128.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 10144f418cce42f8be85f4dc5c55eea4
- **129.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2584; action={"params": {"button": "left", "x": 800, "y": 336}, "tool": "click"}; visual=unclear; refs: e262bca377b9446282ebd66a657ecdf9
- **129.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 336}; refs: 3e87fef6d68f462c8a15a0fe9890d324
- **129.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 6fc9a134cb2e4097be8c15e3aa7a9688
- **129.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2588; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 129.6s; refs: 7f7e91bbd31c4aeaa2a5fe4da411185f, 7245ded795de4d61ae4e690b7777fa60
- **129.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2476348560f14bdc805f01ce781e0056
- **131.40s | G4** Action execution cancelled; refs: d2a150fbf71c405db00b745e22765cc2
- **131.80s | G4** Action execution cancelled; refs: d2f9ff87ca984430b471e539365bc546
- **132.20s | G4** Action execution cancelled; refs: 384a82a96cdf474f83309cdd63e450d8
- **132.60s | G4** Action execution cancelled; refs: befd55a1303542a7bd390fa0c23de827
- **133.00s | G4** Action execution cancelled; refs: 1e31e0fe926e433f899185ec9627238e
- **133.40s | G4** Action execution cancelled; refs: ef9b5da814654b60bca9d78a74a9747c
- **133.80s | G4** Action execution cancelled; refs: ee7e27e21d754f409fbd94da069ebba6
- **134.20s | G4** Action execution cancelled; refs: 427bba299b644c998c18b8ea5c842169
- **134.60s | G4** Action execution cancelled; refs: 236cb08e8dc84bd39f5e6ab08599e044
- **135.00s | G4** Action execution cancelled; refs: 4cac3331022841fb9d2944585bf0785e
- **135.40s | G4** Action execution cancelled; refs: 02efb5ad037d47d4998151da4b72d576
- **135.40s | G4** Action execution cancelled; refs: 0dfc8b2ab38e480db58e0c88a94766ae
- **135.80s | G4** Action execution cancelled; refs: 110e741534c2401f8b848a179c2be983
- **136.20s | G4** Action execution cancelled; refs: 4a60e91502ad4bb3a89c69ac7e833a34
- **136.60s | G4** Action execution cancelled; refs: 92e7b668ba0e4b9b92ea4c52e751fad8
- **137.00s | G4** Action execution cancelled; refs: 7c453ddd8acb47218237e9a2abc99681
- **137.40s | G4** Action execution cancelled; refs: bd1b113731244f6cb6da1d4983ad446f
- **137.80s | G4** Action execution cancelled; refs: f45438d60c9b4f70a5d04b902ffe2bdc
- **138.20s | G4** Action execution cancelled; refs: 2909d8f723d249debb869993d4352d0f
- **138.60s | G4** Action execution cancelled; refs: 2110483d4d064bc682e522e80cf9ae6e
- **139.00s | G4** Action execution cancelled; refs: f14a0a0ec6bc4d32b3be4c367f6e30f2
- **139.40s | G4** Action execution cancelled; refs: ec3a8e7803674ab1b9ac08028b65ad8d
- **139.80s | G4** Action execution cancelled; refs: 9e0f51e2287d4034b6b3eda471ce685e
- **140.20s | G4** Action execution cancelled; refs: 4c4a866a179043a58fb474523dc18ee6
- **140.60s | G4** Action execution cancelled; refs: 99c9fac7ed9147098acad615fd3e1a98
- **141.00s | G4** Action execution cancelled; refs: 69c966878d60479e82ce7be89da2de19
- **141.40s | G4** Action execution cancelled; refs: 78fcbca5d9024ff1af3b7f5755337739
- **141.80s | G4** Action execution cancelled; refs: 9038a81c054d4b30a8ce607e7c31bccf
- **142.20s | G4** Action execution cancelled; refs: 7987a34768b64ff2b9e1bfe8e183434c
- **142.60s | G4** Action execution cancelled; refs: a118507962b3450aa88b88222a76f9d3
- **143.00s | G4** Action execution cancelled; refs: 5cb683936e4d491fb8e31379e7f92592
- **143.40s | G4** Action execution cancelled; refs: ebcfe115599e484ab9dc63aa0a961428
- **143.80s | G4** Action execution cancelled; refs: cef20c161ee24d2e990825da4fa57d31
- **144.20s | G4** Action execution cancelled; refs: a69c4a49031e4c8fbca47570e79cea82
- **144.60s | G4** Action execution cancelled; refs: a296ef7f45674f8588106c72ad62a77a
- **145.00s | G4** Action execution cancelled; refs: 677a8421d246430b97043a0aeec44aaf
- **145.40s | G4** Action execution cancelled; refs: 47a68a62116e4e7bafa22689ca32ff35
- **145.80s | G4** Action execution cancelled; refs: fde55d988aca42ffa9ca5b16a41f9539
- **146.20s | G4** Action execution cancelled; refs: 9d5b023d7f6e431fa7c3b0327eace7d9
- **146.60s | G4** Action execution cancelled; refs: 9f3884f307cc4288a6a52883eeedd23b
- **147.00s | G4** Action execution cancelled; refs: 8f12ed321615411aa65f0c857443aa04
- **147.40s | G4** Action execution cancelled; refs: 1422e40e8f164b108eb824ec960adf86
- **147.40s | G4** Action execution cancelled; refs: 05aca1fcb0a240dfaf9e06c135f7ed0a
- **147.80s | G4** Action execution cancelled; refs: 35a5ad0bc5364d02912fc80d2e42c271
- **148.20s | G4** Action execution cancelled; refs: e43705d4885b42be98b4106e92b782d8
- **148.20s | G4** Action execution cancelled; refs: 7df7f8631cb6498bb8d67f05c7609d37
- **148.60s | G4** Action execution cancelled; refs: c9f8a46ed42b40609947951d13756057
- **149.00s | G4** Action execution cancelled; refs: f86941259fe44b18b329b9dc2a3812cc
- **149.40s | G4** Action execution cancelled; refs: 30ffc373396c49ca8e52d97cfdbf2756
- **149.80s | G4** Action execution cancelled; refs: 9059ab3feb924d839e30ce103cbf26f2
- **150.20s | G4** Action execution cancelled; refs: 114235621eeb40a9a457cca87b8f08f0
- **150.60s | G4** Action execution cancelled; refs: e3e4c4f01a9448f6af2cec1de0a2b132
- **151.00s | G4** Action execution cancelled; refs: 91affdfc1c7d4e9cb2d13c4d042c93ea
- **151.40s | G4** Action execution cancelled; refs: 1dd7d297719b479a8820248aa3b208c8
- **151.80s | G4** Action execution cancelled; refs: c699328fd03b4b84a2eea9d48f897a84
- **152.20s | G4** Action execution cancelled; refs: eacaceb32e8b4b139bbaf72c1cc29376
- **152.60s | G4** Action execution cancelled; refs: 22b77ca3dc7441899192935b42965754
- **153.00s | G4** Action execution cancelled; refs: 813d06d0b021498ea8c849f8379e3010
- **153.40s | G4** Action execution cancelled; refs: 53415422bccf48389cac674dc13dd07a
- **153.80s | G4** Action execution cancelled; refs: 2e02b1de5b314b7793868c05f45a010f
- **154.20s | G4** Action execution cancelled; refs: d6e8760bc485489382d6cab8e49646ef
- **154.60s | G4** Action execution cancelled; refs: 5ca1f876d8734b44a02906f8f491c617
- **155.00s | G4** Action execution cancelled; refs: e9caaaf9442b4a1588d6cf98489deaa7
- **155.40s | G4** Action execution cancelled; refs: 30205230ca0d42fa8328ef96fa0653a4
- **155.80s | G4** Action execution cancelled; refs: e7673f3e3c7242d9a26d8fe9657ef42e
- **156.20s | G4** Action execution cancelled; refs: 3b58f088dc8041148c42e92d41ac122f
- **156.60s | G4** Action execution cancelled; refs: 68c5b39252c84167b278cf4ffcef0296
- **157.00s | G4** Action execution cancelled; refs: d3e62b1609b3451e95891207639b8572
- **157.40s | G4** Action execution cancelled; refs: c868736c74e94fc195d2d25df572884e
- **157.80s | G4** Action execution cancelled; refs: 3439c3541f7747a6bd3512bd4774ba4c
- **158.20s | G4** Action execution cancelled; refs: 44e71a27a79c4c07a8c763ccfa0e83cc
- **158.60s | G4** Action execution cancelled; refs: 7e56d2c669ca4e1cb38bf0009be39227
- **159.00s | G4** Action execution cancelled; refs: c2ad85a2caa0456c9ac06f109a4212f2
- **159.40s | G4** Action execution cancelled; refs: 66ae0d82fb1b4696887df47780510048
- **159.80s | G4** Action execution cancelled; refs: 30c0229328724d8ab4224436b562f42c
- **160.20s | G4** Action execution cancelled; refs: 75216f6cf20b42f6aae91b9b31410d76
- **160.60s | G4** Action execution cancelled; refs: 6d0d242c2dde4bbfaf565175bd1d97f6
- **161.00s | G4** Action execution cancelled; refs: 5d1cca2bd5f04aff838e05c5f13d841b
- **161.00s | G4** Action execution cancelled; refs: f526ad5c58b3412fa175b05b5519475a
- **161.40s | G4** Action execution cancelled; refs: 1a77455ac0b3484788d1532a3954f77a
- **161.80s | G4** Action execution cancelled; refs: 53d9e8eba277452284733e32930ede97
- **162.20s | G4** Action execution cancelled; refs: 18d811dbefea4d5c8404610072140c58
- **162.60s | G4** Action execution cancelled; refs: 8c5dd89a68b74ee084f134ebe3077dbf
- **163.00s | G4** Action execution cancelled; refs: 43bd77a4ddbd4d80826743da5f358f72
- **163.40s | G4** Action execution cancelled; refs: 6a28ce4b16cc45bfa5f2f445ae54e98f
- **163.80s | G4** Action execution cancelled; refs: 623176e37236471890b4bf287495ce66
- **164.20s | G4** Action execution cancelled; refs: c9e40c587ba24b3eb5d15d0c51825146
- **164.60s | G4** Action execution cancelled; refs: af983a3adbbe419db4576ca2d073ba63
- **165.00s | G4** Action execution cancelled; refs: 7fed112ca475423fbdf88a7291ac2d5b
- **165.40s | G4** Action execution cancelled; refs: bbaa72982bde4d4196bb08fb3970d72b
- **165.80s | G4** Action execution cancelled; refs: 59daa9cce56641ce90550b72cc0e2b22
- **166.20s | G4** Action execution cancelled; refs: 3e8d8ac0693a437d9781ffb00b9bb6bf
- **166.60s | G4** Action execution cancelled; refs: 7358d5f847c14a5ea13077ac5706dd5b
- **166.60s | G4** Action execution cancelled; refs: 2f02ac9b6b4e4fe5838a10a7bf348354
- **167.00s | G4** Action execution cancelled; refs: 6cbdfa51fa554f379cb6656b5b2ae64b
- **167.40s | G4** Action execution cancelled; refs: b2725b04b30141d9b88da1d31ee9b2c8
- **167.80s | G4** Action execution cancelled; refs: e1e27e97c4934cddb3e826ca69f5efc7
- **168.20s | G4** Action execution cancelled; refs: b016730a086f452ead0459c5bf1a0653
- **168.60s | G4** Action execution cancelled; refs: 75ce6bd30f254faa84e806e0afda94d8
- **169.00s | G4** Action execution cancelled; refs: 999827e4b35942f3a2c955ca7fd4a385
- **169.40s | G4** Action execution cancelled; refs: 7ba1abed79244b3aa212e19022a3a8c4
- **169.80s | G4** Action execution cancelled; refs: 86767330dd834440a875b752e0b06811
- **170.20s | G4** Action execution cancelled; refs: 3b8d37e7cf1346deb52e933fc018258f
- **170.20s | G4** Action execution cancelled; refs: 0562856c53fd43bf9cef83f18905f825
- **170.60s | G4** Action execution cancelled; refs: f6a552a299214b0c93539d0685302a8b
- **171.00s | G4** Action execution cancelled; refs: dbf281bd06fd41b3924362731ed8d4a1
- **171.40s | G4** Action execution cancelled; refs: c9d8a15c85724f99917c90a231e0fd9c
- **171.80s | G4** Action execution cancelled; refs: b0922849951b4d728a65ca7df5442710
- **172.20s | G4** Action execution cancelled; refs: 5a97c33bd09c450d87417654bf4d5265
- **172.60s | G4** Action execution cancelled; refs: 2556bddc4bd3453684bfb89121b5e0e0
- **173.00s | G4** Action execution cancelled; refs: 9ea8edf010af4d029106f836182b0134
- **173.40s | G4** Action execution cancelled; refs: 1de03ba2005047758cc440e55ef384c2
- **173.80s | G4** Action execution cancelled; refs: f4adfb3a9ae741ca99f60d0467a17d05
- **174.20s | G4** Action execution cancelled; refs: cc2c099165ce4f75a7f0cb32fe8f6df2
- **174.60s | G4** Action execution cancelled; refs: 5bde31f68f934b7cb2399ca0fa01d096
- **175.00s | G4** Action execution cancelled; refs: 1b58b465bb764eb18a5c95ecbf9e6faa
- **175.40s | G4** Action execution cancelled; refs: 858ddbabc6a84b9d9dd1260ea9dc1993
- **175.80s | G4** Action execution cancelled; refs: 54d7086e5e7b46359a641d32decc09dd
- **176.20s | G4** Action execution cancelled; refs: 0d8107715f2b496c8a905595f0ecc7b5
- **176.60s | G4** Action execution cancelled; refs: caf79c4d03b04cddb4bbb760fe8d816f
- **177.00s | G4** Action execution cancelled; refs: 389663ccfc7a4bf887a6798a14d79b25
- **177.40s | G4** Action execution cancelled; refs: 7e068c31d7c84ba2a49854d36aedff30
- **177.80s | G4** Action execution cancelled; refs: 979d03a5f9bd42999b5f528ddaee9c17
- **178.20s | G4** Action execution cancelled; refs: d64b02595bdf41ee9ce99e59ea2b25a8
- **178.60s | G4** Action execution cancelled; refs: 88d1ee4af2744c3797e8a6922eafc917
- **179.00s | G4** Action execution cancelled; refs: 6de75145530d4c07be3247f3f8b8fbe6
- **179.40s | G4** Action execution cancelled; refs: 97962972bada43e78a8b960b5df51900
- **179.80s | G4** Action execution cancelled; refs: c5bea5f5dc094393a46b2b80de09ed01
- **180.20s | G4** Action execution cancelled; refs: eff63d71e23c4c5ab7f08b4f2e07dda9
- **180.60s | G4** Action execution cancelled; refs: 4a7d51027971481a88a358efcfe739e4
- **181.00s | G4** Action execution cancelled; refs: f772b85f2b044205b25fc262eff6fd23
- **181.40s | G4** Action execution cancelled; refs: 39cb9c62318f4485b07589891e01f8a6
- **181.80s | G4** Action execution cancelled; refs: 5cb3c4fc21dd4e408cfe09051195c10c
- **182.20s | G4** Action execution cancelled; refs: 2fa07b9dbf7c4686b5924b728a630cba
- **182.60s | G4** Action execution cancelled; refs: 8b4af599925f49349b9f67c036259691
- **183.00s | G4** Action execution cancelled; refs: 8276edb5765d4e69a11d37e3138c5273
- **183.40s | G4** Action execution cancelled; refs: b9979e92e8624225aea0e24c54708529
- **183.80s | G4** Action execution cancelled; refs: 9f0261f9c09e4fbd904db0970461b167
- **184.20s | G4** Action execution cancelled; refs: 131ed021c74e4e33b17bb5ae8d1b1b36
- **184.60s | G4** Action execution cancelled; refs: 4949307136e64d17a1fa81857d66317b
- **185.00s | G4** Action execution cancelled; refs: bbb2dccaab30404b84381817fec5d202
- **185.40s | G4** Action execution cancelled; refs: 8e6483fb46a348e6932ca2167e2e3187
- **185.80s | G4** Action execution cancelled; refs: 357d865d89f3441aa747f32cb5756e70
- **186.20s | G4** Action execution cancelled; refs: 11af6467488140dbb3aca2e3cb4426a7
- **186.60s | G4** Action execution cancelled; refs: ef83d82f31214159af35ba7fddfc640f
- **187.00s | G4** Action execution cancelled; refs: 958d5fc5a43a4de09f5d759565d2de79
- **187.40s | G4** Action execution cancelled; refs: 7ee8659307024fd3b4b47a86c8fc7a78
- **187.80s | G4** Action execution cancelled; refs: d9015fb14a494608a9d87a2be15772e4
- **188.20s | G4** Action execution cancelled; refs: 9c8eaf2ad1424fc9951a8c2c8b1747a3
- **188.60s | G4** Action execution cancelled; refs: 1bba0119532e4ea1aa4b4a2f7864d663
- **189.00s | G4** Action execution cancelled; refs: 61c92414f46a450d8c914e25c505e7b5
- **189.40s | G4** Action execution cancelled; refs: cb39e688b4844bb5997af102692ff5e4
- **189.80s | G4** Action execution cancelled; refs: 08f04aa5952c4d17b937f236d709fa1c
- **190.20s | G4** Action execution cancelled; refs: cda21ea48c944e2c801a34f9be01c03a
- **190.60s | G4** Action execution cancelled; refs: 806443e934994c889be6072a1ccb9d12
- **191.00s | G4** Action execution cancelled; refs: 17ac80231705425fa396e6e15d589250
- **191.40s | G4** Action execution cancelled; refs: 5230637e323d4871bdc0e6c69ad58973
- **191.80s | G4** Action execution cancelled; refs: d2b2ce7f410048bea319b3347cda2554
- **192.20s | G4** Action execution cancelled; refs: ba2e49351578448ca2d4c7f149f5f5cc
- **192.60s | G4** Action execution cancelled; refs: f3a55f1c57b74c668e8cc04715f46fd6
- **193.00s | G4** Action execution cancelled; refs: 587f108989914394ac9510062a04adb0
- **193.40s | G4** Action execution cancelled; refs: 0a29d347b44b47f1b82d5483390760fb
- **193.80s | G4** Action execution cancelled; refs: 99b0a1a592d94cc79a7ba9b0330d8f2c
- **194.20s | G4** Action execution cancelled; refs: 648fe84d306b465083be2ae0bbb73f32
- **194.60s | G4** Action execution cancelled; refs: a75e466975c94473ad76af9226c8608f
- **195.00s | G4** Action execution cancelled; refs: 34a4f11f148f49979087dca7d36d2e42
- **195.40s | G4** Action execution cancelled; refs: 40656c8f60a74c8db8837e3f02fdf22f
- **195.80s | G4** Action execution cancelled; refs: dce37f97cf834cbfb40561c4c55c55b7
- **196.20s | G4** Action execution cancelled; refs: 1cb3c54dabcd4980b66ef8c903efa427
- **196.60s | G4** Action execution cancelled; refs: cd65ea1fd6dc4f60885e194df9f86d69
- **196.60s | G4** Action execution cancelled; refs: a4e2c438b72e4d7ea5cfb5ef64f41b7e
- **197.00s | G4** Action execution cancelled; refs: 9a292297896c4493b71d08f5244bc07b
- **197.40s | G4** Action execution cancelled; refs: 8ab54ec90d06441481b5181042c4dc0e
- **197.80s | G4** Action execution cancelled; refs: dc29ec9b611c44db9bcbd9cd25c9d3f1
- **198.20s | G4** Action execution cancelled; refs: 1d0308515cd24c1da600d29bb9befb80
- **198.60s | G4** Action execution cancelled; refs: f6963a1f2e804d7a9e0d60170d9451f8
- **199.00s | G4** Action execution cancelled; refs: e5933ae842364cde81b11db33d568ef2
- **199.40s | G4** Action execution cancelled; refs: 5a17bda6575e496687390180645b4b47
- **199.80s | G4** Action execution cancelled; refs: 90ac4f525e3f4539b509aa65576cfac7
- **200.20s | G4** Action execution cancelled; refs: 2bca2fd1e2da478685aa0e9ce4221e1d
- **200.20s | G4** Action execution cancelled; refs: f3c8572d7a0d4cdb81ceb0214048c47f
- **200.60s | G4** Action execution cancelled; refs: 15bdd2715b08492ab156aeac44b40b32
- **201.00s | G4** Action execution cancelled; refs: f09334ece31d4017af09eafcaa9655a3
- **201.40s | G4** Action execution cancelled; refs: cdf90095cd2248f08ccc8df19b49353f
- **201.80s | G4** Action execution cancelled; refs: d2408def69b0469db3f84ab8e873ed5b
- **202.20s | G4** Action execution cancelled; refs: 2991384bc0b44d77baf4fcefa8a2e73b
- **202.60s | G4** Action execution cancelled; refs: fb76a32e5b354edeb32f726dd2851672
- **203.00s | G4** Action execution cancelled; refs: a2f1751e09fc469cbf4b8a4f197fedf5
- **203.40s | G4** Action execution cancelled; refs: f2385e14685249a983434d55accfc8aa
- **203.80s | G4** Action execution cancelled; refs: 9fe627553b934ea7b5a16376118a9007
- **204.20s | G4** Action execution cancelled; refs: 452cb132dfbc4d69a0631411de9c3470
- **204.60s | G4** Action execution cancelled; refs: a637340f71164927bec14e80a5d9aeb2
- **205.00s | G4** Action execution cancelled; refs: bacccddacdcd48f59fd0e3c6dcb8b629
- **205.40s | G4** Action execution cancelled; refs: e21cb27bb1d842ac94f77c0eb501ca0e
- **205.40s | G4** Action execution cancelled; refs: 567738e67e5547b8b391187074fa8de8
- **205.80s | G4** Action execution cancelled; refs: 15e5e9c42d8846e2a5373cfb6d825b57
- **206.20s | G4** Action execution cancelled; refs: d08a3949886b4f6f9ad37effa0dd57e5
- **206.60s | G4** Action execution cancelled; refs: 6b802ff5086d4dfa816d48fe95db4ca9
- **206.60s | G4** Action execution cancelled; refs: 9ae818d9a449455494f80ce5a978ad63
- **207.00s | G4** Action execution cancelled; refs: 3eeefeb394864930a462b4faef24dcc0
- **207.40s | G4** Action execution cancelled; refs: 45ad5cd5f5b041fc8da2a81efcd16e3c
- **207.80s | G4** Action execution cancelled; refs: 41db8d7b3ff74174aaf6e7da80c9b3e6
- **208.20s | G4** Action execution cancelled; refs: 7f1e6baedcac48da9bea7aee7bd313b8
- **208.60s | G4** Action execution cancelled; refs: 277383e7ab584d7aac9a0c13765f987a
- **209.00s | G4** Action execution cancelled; refs: 27b2f16b410d4a2bb2550b0910eb40f5
- **209.40s | G4** Action execution cancelled; refs: 5270241fd8e04d2985db9b4e368aa83c
- **209.80s | G4** Action execution cancelled; refs: 3b1e96f4b02c47e48dd3edb4b9f7b04e
- **210.20s | G4** Action execution cancelled; refs: 1b6add3c422a49cd9375a8c4c6df6b9d
- **210.60s | G4** Action execution cancelled; refs: 96f84c7a09134475990fc520654e0b84
- **211.00s | G4** Action execution cancelled; refs: 9618f53b57e548949f212dfcd796a8ee
- **211.40s | G4** Action execution cancelled; refs: 666a8828efed4497bb83b77301a11e6b
- **211.80s | G4** Action execution cancelled; refs: 5940480061034ba097f820d6c83013a5
- **212.20s | G4** Action execution cancelled; refs: bd61dfb75dd84df5a7359dfe473eeba5
- **212.60s | G4** Action execution cancelled; refs: 1308ba4d8c344e0ea4010cd268af8dc6
- **213.00s | G4** Action execution cancelled; refs: ce5862eb9697487da054e9faab444274
- **213.40s | G4** Action execution cancelled; refs: 5511c408f5b5422798b66c07604ae62b
- **213.80s | G4** Action execution cancelled; refs: 0874792f756b49ddbda5ecf9cff91e8e
- **214.20s | G4** Action execution cancelled; refs: aec46a94ce7646cdae4ac25162b2e86c
- **214.60s | G4** Action execution cancelled; refs: 89712e1097a442cf907ccb3409016f80
- **215.00s | G4** Action execution cancelled; refs: 9c18a5caf6714ce890d22414c2a698ae
- **215.40s | G4** Action execution cancelled; refs: d119bea7289242e08f8c0a3097797037
- **215.80s | G4** Action execution cancelled; refs: 727d836b44484a0abdf3babc63f7f06b
- **216.20s | G4** Action execution cancelled; refs: 4089a7c11c164f3892dd243877a994e4
- **216.60s | G4** Action execution cancelled; refs: 4c525e2d866946949e0ac8db65e58e89
- **217.00s | G4** Action execution cancelled; refs: 1cd55c3f261e4e549137e9b17f6a04d3
- **217.40s | G4** Action execution cancelled; refs: 95fe43e3deab4efc8edc8fd7de1b9287
- **217.80s | G4** Action execution cancelled; refs: f6a36baadd5341c5822a1ddfb931c71c
- **218.20s | G4** Action execution cancelled; refs: 7c51f5ed6c2141bdb911c07a8a72abeb
- **218.60s | G4** Action execution cancelled; refs: 4a86041f21224b918834e10e92425dfd
- **219.00s | G4** Action execution cancelled; refs: 80ea03062a2e47b2a0dcb38a931a26bc
- **219.40s | G4** Action execution cancelled; refs: 8196f34bd1e0436dbab82c6bca34cd5b
- **219.80s | G4** Action execution cancelled; refs: b72e79625d794be5b43da2ec54e6838f
- **220.20s | G4** Action execution cancelled; refs: 983a4a8d869741549d38424b08873ec0
- **220.60s | G4** Action execution cancelled; refs: 972dd445ee22450bbc9f66fdab2521e0
- **221.00s | G4** Action execution cancelled; refs: 92b6b24838bb4d1c9f03b832674ba9e5
- **221.40s | G4** Action execution cancelled; refs: 3003c1a9b006451186e622fc3b020c30
- **221.80s | G4** Action execution cancelled; refs: 1d817c81387e4837b521d704a5855697
- **222.20s | G4** Action execution cancelled; refs: 7b49436dd2cb43bc82f59a7bcb7ee36e
- **222.60s | G4** Action execution cancelled; refs: 4e140bd7ce034b4d9dd595aacda72834
- **223.00s | G4** Action execution cancelled; refs: 9d521171875c4e52a9a0c2410bea03ec
- **223.40s | G4** Action execution cancelled; refs: 7ce23c97f5b84e9eac56396eadc0c032
- **223.80s | G4** Action execution cancelled; refs: 7dbe2cbef58b49a5b331b9a4e5de0eec
- **224.20s | G4** Action execution cancelled; refs: 0e5245dc48bf4aefba2247cf6f700a71
- **224.60s | G4** Action execution cancelled; refs: d03c715705eb4333b85f5439a33ae8b5
- **225.00s | G4** Action execution cancelled; refs: 807b2a9e2cea48b4abb39381e8b1d77a
- **225.40s | G4** Action execution cancelled; refs: 47e07e42f76443dc8319fd72e8ff91a6
- **225.80s | G4** Action execution cancelled; refs: d78c6d8c18804c2d8bc772f53e0bbd6f
- **226.20s | G4** Action execution cancelled; refs: 902c83b171414aba95cf2d8ba1e65304
- **226.60s | G4** Action execution cancelled; refs: c79098628677432cb362f41ab4b89dce
- **226.60s | G4** Action execution cancelled; refs: 4c95272789dc43fa8459b493dc83e7bc
- **227.00s | G4** Action execution cancelled; refs: 9e9c40539b3d4c06b9bffc8aee1422c1
- **227.40s | G4** Action execution cancelled; refs: c98378d744834bb2bb3cc1f0eb6b1996
- **227.80s | G4** Action execution cancelled; refs: 94acc5e9df144e26a1cbb1ac3ef67096
- **228.20s | G4** Action execution cancelled; refs: e6d1416dec204aa584df0732db6bc879
- **228.60s | G4** Action execution cancelled; refs: db4039bdf9694f0f9fcb36997d1fb101
- **229.00s | G4** Action execution cancelled; refs: 60bddadf6e7540b99a01172119dd4f57
- **229.40s | G4** Action execution cancelled; refs: 707fc8b4ed3c4f008d0f7feb1874cead
- **229.80s | G4** Action execution cancelled; refs: 68617d7d0f71445eb676c5fbb1760e03
- **230.20s | G4** Action execution cancelled; refs: dc649bacd8054ee3869628492e56e747
- **230.60s | G4** Action execution cancelled; refs: f09d0f5e51cb41aab4ccf3f507d5f391
- **231.00s | G4** Action execution cancelled; refs: 30fa37ac6f064edd8a3ddef34853c620
- **231.40s | G4** Action execution cancelled; refs: 86d6b6b8436a40dfab8b7a2a32f730b5
- **231.80s | G4** Action execution cancelled; refs: 39b4cb5bb5de4b1ba90bb7ff951dc4ba
- **232.20s | G4** Action execution cancelled; refs: 0389420deedb444a887e3fca40ee1079
- **232.60s | G4** Action execution cancelled; refs: a9f1b932f0cb4af18edb73e34cfc04f3
- **233.00s | G4** Action execution cancelled; refs: 018b79be0dbd46a6822d3aeccd51f15b
- **233.40s | G4** Action execution cancelled; refs: 30041ed9f0564db3851a2db6fae6767c
- **233.80s | G4** Action execution cancelled; refs: a7cd249503fa4103935455a22ec1ac42
- **234.20s | G4** Action execution cancelled; refs: 501dbb98f73a498c807a289fa7522ef4
- **234.60s | G4** Action execution cancelled; refs: a2d9bee3cd6047abb8e3ccdf920082ac
- **235.00s | G4** Action execution cancelled; refs: 7a45f5716ae5462eba4c6f021b4a8e85
- **235.40s | G4** Action execution cancelled; refs: 68ce9ed3061e4fa1b8898c8f02741414
- **235.80s | G4** Action execution cancelled; refs: b7be37340be14a0493aaf4dc13bc6d03
- **236.20s | G4** Action execution cancelled; refs: fdd272e92e9548a58d398c37ad150070
- **236.60s | G4** Action execution cancelled; refs: 1a91e920a8cc4e8a9272e19000815519
- **237.00s | G4** Action execution cancelled; refs: 205889fe79c0495bbe1a213548fdf342
- **237.40s | G4** Action execution cancelled; refs: 0b3afa5d770f401d80da3ff83ab2e94d
- **237.80s | G4** Action execution cancelled; refs: e6bd4cdf41394a5eafdd455439d4929d
- **238.20s | G4** Action execution cancelled; refs: 538451cb9f5c4cbaa594026c99e0fbba
- **238.60s | G4** Action execution cancelled; refs: 4f00ef43a3eb41b886c16f572251d2de
- **239.00s | G4** Action execution cancelled; refs: 187a4956e26b4234ba8b18855d9aa4bc
- **239.40s | G4** Action execution cancelled; refs: 47c56b48d3444ed8acb7fe9ecfff20eb
- **239.80s | G4** Action execution cancelled; refs: 8abe87516daf4f93a62370f78d384de5
- **240.20s | G4** Action execution cancelled; refs: ada5414982b641d79c7a3bd16d857b60
- **240.60s | G4** Action execution cancelled; refs: 361f8c2aa80e4ca4a7c976f68c779b32
- **241.00s | G4** Action execution cancelled; refs: 1adac0eeb284413caaff27b9a5bf8687
- **241.40s | G4** Action execution cancelled; refs: 89111d126e5742d1b43ddc7d545ca736
- **241.80s | G4** Action execution cancelled; refs: e7787de020f54d18bcaadf4f04b41c25
- **242.20s | G4** Action execution cancelled; refs: 9a2c167992da48ce9012d61d73a1c328
- **242.60s | G4** Action execution cancelled; refs: d7993510b02a4277a0ca13b9ea51779e
- **243.00s | G4** Action execution cancelled; refs: cda824256b2642edabf605ab383f2e72
- **243.40s | G4** Action execution cancelled; refs: 2fe332d1c65a4c018aa560a246256bfe
- **243.80s | G4** Action execution cancelled; refs: a3c16e7fae32435ab29cebcb629bb551
- **244.20s | G4** Action execution cancelled; refs: 2fcb29a42c49497bbef68e7cbf1eeed6
- **244.60s | G4** Action execution cancelled; refs: 434271e299c54604956d5deb5502cb41
- **245.00s | G4** Action execution cancelled; refs: 431fe428ac794b19991c0f0c372b8446
- **245.40s | G4** Action execution cancelled; refs: 84666f984ca340069a8ec1b655bb8f99
- **245.80s | G4** Action execution cancelled; refs: 992c0eb4230c4ef99da12447a5e56124
- **246.20s | G4** Action execution cancelled; refs: ffd6af05bc554860934f49580eb9c547
- **246.60s | G4** Action execution cancelled; refs: 186518fd15a4475e86d956d6ed094877
- **247.00s | G4** Action execution cancelled; refs: 7ed10eed20fc44ba8f08e266c7e92d96
- **247.40s | G4** Action execution cancelled; refs: 7211798edb194755a16eb5b049530f39
- **247.80s | G4** Action execution cancelled; refs: 4600d1af0622405c850b3af34a056e95
- **248.20s | G4** Action execution cancelled; refs: 8280593bd94c4787a3eb78d640877ff7
- **248.60s | G4** Action execution cancelled; refs: fa903e49176f42b2bcbe51bc72bdd41a
- **249.00s | G4** Action execution cancelled; refs: 7b77e460403f463ab7e1a0f11e97e031
- **249.40s | G4** Action execution cancelled; refs: db5e70a6805845b7a9542be9642f3803
- **249.80s | G4** Action execution cancelled; refs: 95099f7281ed487bbc6291af9ec16ffc
- **250.20s | G4** Action execution cancelled; refs: 47b92c8a850a48c0b23c85433e00b7a3
- **250.60s | G4** Action execution cancelled; refs: fd5428bbefc142be8cb8d1f1c1f312f8
- **251.00s | G4** Action execution cancelled; refs: ddbbe783623b4ff4b4c0e62bb8b7315d
- **251.40s | G4** Action execution cancelled; refs: b8f167c0c03b42a189b32f6ddacb0dae
- **251.80s | G4** Action execution cancelled; refs: b4010d42dd2f4884b6a5ef8349f0955b
- **252.20s | G4** Action execution cancelled; refs: cfeb6830902b4bfcbe15f6f1d07f5d5a
- **252.60s | G4** Action execution cancelled; refs: e319c2b3962b4b528a048ab75e26cf20
- **253.00s | G4** Action execution cancelled; refs: c06f92ed54894de1b3cb2a3555b68c15
- **253.40s | G4** Action execution cancelled; refs: 88da5b8b9ef34e9a9fbc7183dac9311c
- **253.80s | G4** Action execution cancelled; refs: f8861f169b9d4ad6a65decc6627a6648
- **254.20s | G4** Action execution cancelled; refs: c977c04119614f07b1e6a5d40541b516
- **254.60s | G4** Action execution cancelled; refs: 2a1bb18616b649a1a3bab0e8af54d4d2
- **255.00s | G4** Action execution cancelled; refs: 85962a0dc87440d19541cca2284e8778
- **255.60s | G4** Action execution cancelled; refs: 5c64307e94ef416fb5da35f9ab5691d3
- **256.40s | G4** Action execution cancelled; refs: c751447ee3e84298b623ac02015de19f
- **256.80s | G4** Action execution cancelled; refs: 2745e1e7fa384566a2064fcf003a3101
- **257.20s | G4** Action execution cancelled; refs: 4b80e2000f6545dfb2ba0856b82d3459
- **257.60s | G4** Action execution cancelled; refs: 06c5ebd646bc46c79758beaccf52a3a0
- **258.00s | G4** Action execution cancelled; refs: b4603ff860554b69ac8daad0dd754dc0
- **258.40s | G4** Action execution cancelled; refs: 576b84a96639470b94d07c9cbfb511c5
- **258.80s | G4** Action execution cancelled; refs: a148f4d0b8c1488bbdee773a000d9095
- **258.80s | G4** Action execution cancelled; refs: 1bea5ec8b1e04988a09e454fcecfbc40
- **259.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5184; action={"params": {"button": "right", "hold_ms": 200, "x": 400, "x2": 400, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: bcb6c8faab2242309a6cd064fac7939d
- **259.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "duration": 0.2, "x": 400, "y": 540}; refs: eea5bf7a8678422db5f0e11007100fcc
- **259.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: ed5157a3d9f34456b3d4b4622f90d893
- **259.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5196; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 260.2s; refs: abf80ddc45b14395aa2dd7f43c37ae95, 7e10cdc84037442fbaf967b19ac85687, 76eba94fd158436d9747d3131f7a4906
- **260.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0daff4d7484743a1a7208005c0d64d83
- **260.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5208; action={"params": {"button": "left", "x": 800, "y": 596}, "tool": "click"}; visual=unclear; refs: b8bec2ee2a194c90950ed1d13936c095
- **260.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 596}; refs: e29569d409404e10afd3ac9474fedc2f
- **260.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 0407d7f23972422ab867426b4ca6d5eb
- **260.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5212; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 261.8s; refs: 76844138a9ca416c9b5b4d96ef6ae95c, 05d29e56bdce492197124e3ebc2ddb86, 67ee6a4bacc747d58fe122a5a73adfbb, +4 trace refs
- **260.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a7512d6eb314e61be19de64606fe9de
- **262.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5240; action={"params": {"button": "left", "x": 800, "y": 336}, "tool": "click"}; visual=unclear; refs: 30150a3f217243ca8381d9344e3cefde
- **262.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 336}; refs: fad310f173cf43bdafa45326d98c6a9d
- **262.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: de3bacc2b5794ec685f414c4064e78d7
- **262.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5244; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 262.4s; refs: 4b0b31a814044b4e99dad247b33a39a0, b29bf6b00b4f4aa3a35982d1f290932b
- **262.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 285e6cbd40a046bd8b06bc9c8a1fcf80
- **264.20s | G4** Action execution cancelled; refs: 6848d795fab14891b5a002849e666344
- **264.60s | G4** Action execution cancelled; refs: 47b82831501f46f59324c8500ceb9fb2
- **265.00s | G4** Action execution cancelled; refs: 6899977f8271463f9bdda3065c6d823a
- **265.80s | G4** Action execution cancelled; refs: 56506524e80649cb9eecc75cba91605f
- **266.20s | G4** Action execution cancelled; refs: 8e423ce415d04418b358343054820889
- **266.60s | G4** Action execution cancelled; refs: e077a0749c5d45e6be9787ef042b8d51
- **267.00s | G4** Action execution cancelled; refs: feaf5d58d51e454e8c7743a8e33e96cd
- **267.40s | G4** Action execution cancelled; refs: c69ab31263ac44dfb420917499fe27cb
- **267.80s | G4** Action execution cancelled; refs: b6186deb72784065a0094b5c9d4a0380
- **268.20s | G4** Action execution cancelled; refs: ff89363b18f3479da2bc211097637bfd
- **268.60s | G4** Action execution cancelled; refs: 96fb557143364f90ad5c5ef2c5d9e344
- **269.00s | G4** Action execution cancelled; refs: 494ddd2b82c94394a225e1fb106a4a7e
- **269.40s | G4** Action execution cancelled; refs: a21266739b2646ffa2aae09009e8f1d7
- **269.80s | G4** Action execution cancelled; refs: ae73a04bf83d4e0bb008bbdbd19c3a7e
- **270.20s | G4** Action execution cancelled; refs: e1fabbbc15754a9a9db103dbf8f28c16
- **270.60s | G4** Action execution cancelled; refs: 363d71cf4f854b47ad279c190482a967
- **271.00s | G4** Action execution cancelled; refs: eefde0589a0d472f96f1504b2f01eadd
- **271.40s | G4** Action execution cancelled; refs: 709e59b2ec684f6cba11e5bb49eff828
- **271.80s | G4** Action execution cancelled; refs: 51a3f75c7fbc45bbba15a5a374bb121b
- **272.20s | G4** Action execution cancelled; refs: 85e60d628c254555ae0dcf4daf4ca124
- **272.60s | G4** Action execution cancelled; refs: 30788a385c714db1b05d44d3ceccbfb2
- **273.00s | G4** Action execution cancelled; refs: 0d60ac621a6c4cc3ab357115513787e2
- **273.40s | G4** Action execution cancelled; refs: 2104e20e851e4ef9aea04b3a1a156276
- **273.80s | G4** Action execution cancelled; refs: 894e9bbc1e564a9c88512d0c399cc4cc
- **274.20s | G4** Action execution cancelled; refs: c19140d0202d41468c51dc85a5c031a5
- **274.60s | G4** Action execution cancelled; refs: 7b2e7a35c38946afac2320a4c65c7297
- **275.00s | G4** Action execution cancelled; refs: 82b447557a2044f19aabd8d06c92f3da
- **275.80s | G4** Action execution cancelled; refs: d88097e0f31b418b82817642928ff145
- **276.20s | G4** Action execution cancelled; refs: cf53b05c872043e79d0e5de81e6e928d
- **276.60s | G4** Action execution cancelled; refs: 18d3dfc6292a46cc8f1f9148210f4dde
- **277.00s | G4** Action execution cancelled; refs: bec131a0cfbe4fca8df2f1c0025417e1
- **277.40s | G4** Action execution cancelled; refs: 4a69b23c04d64ca894be549855d649da
- **277.80s | G4** Action execution cancelled; refs: ef4a4a7f5b68469eb8dfd25f68492a77
- **278.20s | G4** Action execution cancelled; refs: 1c5ee597331340d09c889cc29b31f078
- **278.60s | G4** Action execution cancelled; refs: 1ac6b2ebd7f44a51a0045cbcfdca8095
- **279.00s | G4** Action execution cancelled; refs: f2e0bb1ffc3840b2bf604fde9d24372d
- **279.40s | G4** Action execution cancelled; refs: cf50a42b72d54ec496772bcb90a85c70
- **279.80s | G4** Action execution cancelled; refs: f9ec5ea6797e43fca0246fd7db1ef961
- **280.20s | G4** Action execution cancelled; refs: 685896074c2845cebb44d8f80cdc3d1d
- **280.60s | G4** Action execution cancelled; refs: c78146e87a8d4a98a8f676c492f1d58a
- **281.00s | G4** Action execution cancelled; refs: df5e77f7ee024eed905ea15f5134e540
- **281.40s | G4** Action execution cancelled; refs: c86922b829644fada80ae3f3c648b91f
- **281.80s | G4** Action execution cancelled; refs: 66ba55beacad41bca78e7ed03d7cfa9a
- **282.20s | G4** Action execution cancelled; refs: b49e67a4709e4da584389aeadcf58041
- **282.60s | G4** Action execution cancelled; refs: 3b39a0c068f9489491def3b86e99dbd7
- **283.00s | G4** Action execution cancelled; refs: aadd782d9f59461199e8ede15a4ba07b
- **283.40s | G4** Action execution cancelled; refs: f1ce43f75aa54b489b5ff67c4125ecb5
- **283.80s | G4** Action execution cancelled; refs: 77cc840ffd9146f2ad8b19cbfaa28def
- **284.20s | G4** Action execution cancelled; refs: 8182204e19f54d1495ded18fe292516e
- **284.60s | G4** Action execution cancelled; refs: d0ec5ff16fcb4b4f85a3229855e1eee6
- **285.00s | G4** Action execution cancelled; refs: 3efbf2eb504f4de0acabb2020f4773ea
- **285.80s | G4** Action execution cancelled; refs: c41ada191473459ead706fdd5d3d858e
- **286.20s | G4** Action execution cancelled; refs: 2ce7aae0034d4c44977ed99068ed98e6
- **286.60s | G4** Action execution cancelled; refs: a6fe7ef604fc41faa28ffa667b574501
- **287.00s | G4** Action execution cancelled; refs: e72ee7b24b9f43f1ba673792c46f7bb1
- **287.40s | G4** Action execution cancelled; refs: a57170ad0c664f18aec32c12cd6b8676
- **287.80s | G4** Action execution cancelled; refs: 2c9cbed70a3943b1959852d1b2602fb7
- **288.20s | G4** Action execution cancelled; refs: 634d9862bd744c90ab595d696a4ce630
- **288.60s | G4** Action execution cancelled; refs: 92418da891d849c4bba501c8dfa1b960
- **289.00s | G4** Action execution cancelled; refs: ff63b4702b4a43719c570c021ac4ff30
- **289.40s | G4** Action execution cancelled; refs: 1f47a0616cbc4f1d87a032f0a697f844
- **289.80s | G4** Action execution cancelled; refs: fc101f51279948ce8ec20e6096cd37df
- **290.20s | G4** Action execution cancelled; refs: b7eaa808345849cfa3417cb41dbde245
- **290.60s | G4** Action execution cancelled; refs: 3e48c3b1d15b491ea4010ac8e12d3ada
- **291.00s | G4** Action execution cancelled; refs: 8166ad5749794860b5f4d89d7641836c
- **291.40s | G4** Action execution cancelled; refs: 2b1f234f579a476eae360cd6e5bfaf10
- **291.80s | G4** Action execution cancelled; refs: d8fdd75c1bf74f2abc036c87ce86195d
- **292.20s | G4** Action execution cancelled; refs: 14d0a795c8e34bbeb59d56912b312b20
- **292.60s | G4** Action execution cancelled; refs: 7c9d50fad96e4f009ddc9426d0c5387b
- **293.00s | G4** Action execution cancelled; refs: e51e49f15422425093504f8a3227b796
- **293.40s | G4** Action execution cancelled; refs: a8737f6cd2a0474cb888a7feb6236a10
- **293.80s | G4** Action execution cancelled; refs: ade141f0196c4230aae91c95578247b7
- **294.20s | G4** Action execution cancelled; refs: 71fe978a2fc34c31bb44b11af7856281
- **294.60s | G4** Action execution cancelled; refs: bd83e7dd54ec4b6d9dec5fedfe05bbfa
- **295.00s | G4** Action execution cancelled; refs: 4192c68c11a3400a98a60f238c17da13
- **295.80s | G4** Action execution cancelled; refs: 227a48d43cfd483c991a3a4315ff3c19
- **296.20s | G4** Action execution cancelled; refs: 7263689cc1b24f4a9542efc8af3a9d2b
- **296.60s | G4** Action execution cancelled; refs: 399a24e0921a4c02abd32ce448ca5dc9
- **297.00s | G4** Action execution cancelled; refs: 1bbc9d36e1cb4fe0890a440f0397cb56
- **297.40s | G4** Action execution cancelled; refs: ecfa6a58218148fc8e4761a92d411135
- **297.80s | G4** Action execution cancelled; refs: 80b5031dbe714a90b07ff5d667edcf5b
- **298.20s | G4** Action execution cancelled; refs: b2fedf67760b4c3e8bcc2b921d5a110c
- **298.60s | G4** Action execution cancelled; refs: 91b7cd6c26eb4921b373eff5b631e5a4
- **299.00s | G4** Action execution cancelled; refs: 68322ef6e9fe4f2aa156abca19c00a1f
- **299.40s | G4** Action execution cancelled; refs: 83a49e768727467fab180a27fd17ed13
- **299.80s | G4** Action execution cancelled; refs: 274e34f0d9b449bba97d42fabd56be71
- **300.51s | G4** Inputs released during interruption; refs: b488b00a7d464264919443473915a502

### off_line — 20261231T130010Z_r01_04_off_line_off_line

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 971cba9f87fb471b9fe59c48961c3ec6
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 817b23c4b10a4c1dab2770b696aa402d
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 41ff64f9f8784499a5344b01c4c05fda
- **0.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:8; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 79db239244ce4618a97746fd3e17f54f
- **0.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d68d5c8104d841c797a5de521243f892
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ac710add61584a39b237a26fc903416c
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0afdfcd10dc146fc85f84e3e4d311cb3
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: abfac2fb4f984530bdcf1e33e562fc39
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d6fe72dce5054c8690dee5e367420d1c
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e89c182562674ee6a6b04fb7a7edf3be
- **1.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc38f4de0a7949579dd188b0fd51a9bc
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:24; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b0f74b7010c4495594892ce3671e4a4d
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3732c8b8abc4445877a280ed7ee55a4
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: dceedc2e8dfb4a62bc0b0d629ef4694f
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a91016e920a408fbd472031197e5cfe
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0651cbd4d9a943abbf032f052b270116
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d54d442d6c94507806694aa68a76b0a
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5dadede04fcc491eb58683a5e5bba473
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba7f6de777554685a16f4477f1975501
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:40; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aea4b97ea99a4b48861999bd2000a4b5
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ffcf8712ea74d62a956eac7559d1aeb
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 760085a7bb2347898a5bfb2e318e84b1
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3692ab9a5372406eb866cfcf57e61827
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 62dc21eaea53478788433e649ba8daeb
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3cc7469415e94de8828494bd69c0f263
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: fafe1dcbcb584ec0a375ef4c54999e78
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a83382bf8c7547ba980c140b1850a25f
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92a8e161449047378526b51471543d53
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa53bee4630646baa86eb23714cf9ed7
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7d539fdd62e84eb7ba1f3550e110966b
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f99fd5187fa474a911c1c2f8bbcc880
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: df2ec945172c48b493c9c5a58d74d94b
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 809b8f10b203405f91d0548925a19250
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 1bf001d1889049c28a0b7c800344fe89
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc48ec4e3a004bca93b594e6efec6a6e
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c5cb922ec0b444a987dd8abc8ccfdf4
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24589dd9d59344239f641523b3eb70d2
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 09db74512cad4335957f8ddd7d927afc
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c8e7bc64d8974fc7a94cc1bd1b5cd94d
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72c5be8833a945deae4a3283e1eaeab1
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e317663e17b84e92bc36fc58622413d2
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 34eb7c35d7374dbe80b2f5dc058adf92
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa10ef4b218f4ac19aa1d2da724435af
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a1b2d831eda42faadc7717c0b53bc77
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd9c585997454cf1b4b57e8c6e337d0d
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3fb9b411c3734c348d5b1313c14cdea3
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d89f8306ae7409cbf1687829129dc8e
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 06a3da79e96c42a8b6763fd88dd7a66a
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a450f6af87e84ed19c1f1e81e1982bf9
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 1948a9d56dd74460ad8f92c896b596a1
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ff5d56df5924a3088e98aae836aefee
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7f1045a193c042d5a22316b836bc6fb7
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 470b701f3ff643fc86410979be8d3a80
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 000ba3072ae14e80b3abcc52b5480b4c
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 558e24f44d7d42b9a519b5eb57b7940c
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7d51409bb8414b07a0d9f77e0ee9bb40
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 13ab86ea0b254a588936e3adcf43adce
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9fe7472b7df94ce6b1774df4a4a39513
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c39d06031bb47aab2bfb3b045973a26
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 569700f60b3c4ea9843fffd934e9f36d
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a851c8a54b6f404c917a838493a0a609
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 770f58015b9440c1b2baf1261c4dab9f
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb24e09313594fd8b959438dfb05ee96
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71fce62758374c69a56a753e7b21c0f7
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f71e9e13e4042ffa341406704071286
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f87e2db43d3d424db1a4ed8c437b22f9
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3ae0d0669c5419ab1f5541ff6d15bd8
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba9e32b8d9c54ca9ba59c13628ba240a
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d6ac54a1629e4b659e12a9cb4b700544
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2cd97a655cca4559b5bbf255e9509069
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 89c668400c4546bca610903a99f031ee
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57820104e6bd4da6b5608526a3b426df
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bed68767d01c47e9a7ddd628774bb47e
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 25412fc7409a4fa6991ead829a49a741
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc6b66b1780a45afaaf2c6a6f8ed6f63
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de3613aa00334ca6b4a12a0a7478dda8
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d54c7166a5af469b8fbbe801eae0a7c3
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 0bf7cc47c8ff4930baf1b383c14e1f70
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4328c28da8524aa5881e2fde15a8614a
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e4986074faa4cedb7d7f13ccf506e32
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 26cb8fbe200049ce8a99e3566666d57f
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c3694e73135f49ae9990380c1bebe4a3
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d95af8249c97403a89605dc9aafa9f92
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71fffd6f168848149f5c72d6200db7f6
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71775827a43e434bb65abe33b7a9251a
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0c6abc0ec2624b389d35534edafb90ef
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7d73f5dd4d346b89e124e13d4978e3e
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 23ca80e4708747098344f8cfd9591f7f
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cfee47e97977494fac64fa685ae7c3ee
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: fd095b54e97e45c0872996c92e880a53
- **9.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be634ec07e5e4f1bbc7603b5e1935134
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: df2a39708fde4cd4904fa43ea490b338
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0db03ac378a94e06bc30cf239440caba
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6a29aa5bad7047f98e3a89ce448e4022
- **9.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 775ab9000d7a488ab868983dd7519c80
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c44c123fab149168be93f0c6abae49f
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: afe8bb356abd4e2498472eaabedc2188
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: a256cbde81424a5b8729bf4729e2e2b6
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 07bf3d153f8b4f1eafd8daac906022c7
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ce740d278fe4b90b42a88c1bd5f5fe1
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 42fc35e5c036481190b26ca92809d9f0
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 09ed84d6f5014058b628a523955860da
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d38d0e636f9498680ff8a4a79cf7ddc
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3aa7db1c9a54e35ab027dade14fab57
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6ce3569be2242779f1789caebf1410a
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 85b0578e82554136b788ffe573cd8f1b
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 115d5152bd064867b50c983106fc9fd5
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 15354bbacd2341708eecdf7f690df330
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef24000c521c497f9d7a77caa79cd733
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 64515b8b669d4f1db68abbe95fef6d85
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16e0223d17be4c2ab14a679d20013069
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c187cdf1a7b741bea19b7c2fc2dd1cff
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b459e38c6624fdfa293daeda6fa02c5
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fcbf50fc17d64d9b84abb2197c687467
- **11.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f44100bf68c49ab89439323f739e377
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca024027836f4482a7d3406c1205e8ef
- **11.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 259045b5d1284f479edb0cdaf6ddfd54
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 1c977061f00b44b5a81f58266d0d91fc
- **12.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3016ccafb6842019b443006de6ada2e
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7efafa0a731f4847ac10fd91bc2d03d4
- **12.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9bc7ab9169e840bd9524a9d59be20d7d
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e43ac073472a480ab14708aae80c04c8
- **12.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 15b3281092044462966d1f078b33efe6
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 825d503f493b47a2822dec7684021aa0
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: caf788a634734d75b9b933921d7c7fb8
- **12.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c9d58a7faf7243a8baa11481851bb4bf
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57d68e2e8d3b480a9da84252c2716b4a
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ade5a8c80504b608ed690736f90c668
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9804901b7b9343c19e4915c710b7379b
- **13.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 77fb77413e3242afa55d8e7572a1e233
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5078b74e2b304f16a3dfe7be7fb9b447
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d3b29edc4d54d0b92de48399407e878
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 23d9e87460cf4613834061510b341ed7
- **13.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a742391f64d34f48b3a44248ebccadbb
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e86f2b7df0ed45b2ac99d671701cb1af
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57088e7a8554471d9c57b7fe0dd48d9a
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 989ec91fe3a44dbea047fa43a5ee8427
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: d1c555e0f4454d07a33c0083486133d7
- **14.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 929bc6908d894667af1b2544fc32b22b
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f01446aab1434e278e98d26d989bb1d8
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc76fd3808664e7dbf045af249812bed
- **14.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 2fc229aeae0744208168c338e50429da
- **14.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be719b09aeed44dfaca55bc3576cd173
- **14.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b310721767474137859e78266f0b29bb
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f2200e0b53d4130aa8d0cbe8afb52fb
- **14.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0e75486251e645c8af331c763f002738
- **14.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c8416c53a3944b148394147ad54e43c7
- **14.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 90ed87be6e2a400bb941d53ff6fbf157
- **15.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce2ecb98aae1489a9d9970f97251dacd
- **15.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 4cc6bd6604be425cad299ae62e6e300e
- **15.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: da82114a5a554648b3efb2509c14ab7e
- **15.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d52ccf2b09654755b043b6f89376f278
- **15.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d6df494a9984475e92c0fdc65d733e86
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 88a46baf5ad94fb5bd142d20c1b33c80
- **15.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ca382b53301c44a59b58e57a02d92bd9
- **15.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8638e8d5e7d44f15a781cb5cbfa281e4
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c0f2d661f6b4237ba6bd5317498c66c
- **15.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 06e716eac2214515a835dc16acebe99a
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8cdc55cde15242448d60baadddda9178
- **16.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 886f1318710b4226a75e0acd0e9a6104
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4aa0ede42d5c4d078571e33a023882ed
- **16.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: fc68e66bfd244803876331fd2e58ebe0
- **16.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1bfdc9d2e6b34761bca4e210412ea3d8
- **16.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44fdf3c0209644a39f3e7b0fb66ec13c
- **16.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b7961d75f144bc6a2871ada17d595c4
- **16.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 5f1d7c0979ff497fb238fec4a04ef236
- **16.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f20f5dc00a0e479798c1f6018db15839
- **16.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65212f4ac9ba44e288d19eb4ea00c4fc
- **17.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c008f86c5968439287392ab3fc95f022
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 28e2794b1c374b179f58d0c2e25b5fe4
- **17.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2663c2ead4b0428fb73cf2616003b66c
- **17.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 273fa158e03c409b8b278a8097ccedbb
- **17.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a2bcb5ef919442df89661fd4cbd9db52
- **17.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a9d75e4b868b4a958e1f95322afef1f8
- **17.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0265800cb7444699b10ac81254a8646c
- **17.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f8f734b8e214dad9b6967afced69752
- **17.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da74b2d2642b4c4aaff4c5c3230557b2
- **17.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 203abefd6155452b997aa8c88d40e36a
- **18.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c812dcb64b8546dcb2d3c5d57b891ccc
- **18.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8af1a6ac78de43dc83e6fb821e89f7d2
- **18.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5643d8701df146379cbb437401c851c5
- **18.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2d0d444e20e04d98b4f8266abd0570f4
- **18.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2fbfb5ed185e4a3fbcce0f6325ad0bdb
- **18.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44e7b2b9f69446ee9b2c095f30a3c418
- **18.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 951f266b84fd4e1781f7c391428baced
- **18.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: cfb38377e2584290baf7b7c61773e4f3
- **18.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef1258a651d84c8db6180357734cca78
- **18.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b088578afccf4745b3e35aadda4d7095
- **19.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16bd7f82bca0480eb0f4579de95ccf14
- **19.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1708bab325a74d8b9be8942dec2d23d2
- **19.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c553f7ab6b904377847bd8a20224b135
- **19.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cf4f0650e2724c0b8a760acd2138d934
- **19.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e711015aced34a5ba52ca877095ef5ee
- **19.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 847a84d6530646a384986237e6e7cc70
- **19.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c7b5c9037104249bb8f430ed648e565
- **19.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 689202d593d2461b9d50d4672482222f
- **19.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a14a953d552248b0bd35eecc9f4dd67b
- **19.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: b123ad7456174d71ab5b23d9924144ba
- **20.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1067b672b92f46e59127358e6e5b633c
- **20.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9570ae0f844471bbf79d988d3aa7b85
- **20.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84d033b1ead54de7858d19e33657dbde
- **20.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 15f97a432d37461f8bb18acb38dec3fa
- **20.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 759dc67a0db146f78c19a7669383e85a
- **20.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 28b46538c4da4f2ca0c730e26701b62d
- **20.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e4e8e95eb85d45d09dfa668e7fcbeb6e
- **20.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c7f744f50b484e5381e0290575ed071e
- **20.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ace840823132499ca2c57ba022b9c9de
- **20.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f370322f292a4e479fbf2ce6d03f863d
- **21.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1738ac921aa94423b641124deec6b466
- **21.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f99ab937c4074f9997ebb65430366906
- **21.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4bc66527d9945c09a2a461ea3a2e62e
- **21.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3664000dcbed42b3af1519b458725661
- **21.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 99fa299338cf47d7b7b81b1df7a8b044
- **21.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f3654130e2474992b5a09f7cc989d2d9
- **21.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4130294af8d4a97add68eba71557d84
- **21.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3bb01c9e83104a93b2fb81d6ee3d2c3e
- **21.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b7923b3786142d7a926d990da70f47d
- **21.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 81286af087784a44bdf0bd693967008d
- **22.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a0e1c7e8cac4b14a56a44d86906f9e0
- **22.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ec85819bb284ddaadcc3257394ed6f6
- **22.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a777127d304d4f5185d1da40bd12100b
- **22.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 1df39402cea64c809115917b3bce44fb
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ed9dc81444d4b2b958fdbce7c2b0642
- **22.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eae9b630567c481aa08c9761db00dbce
- **22.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0ccd84bb0db47f6824c1a91beda9e7a
- **22.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: acbdb2b55da544dcacd39956bc8852e1
- **22.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a21a9576b73b4161bc76b6162a86a4bb
- **22.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a214987841643bb96f40a7bceb8c685
- **23.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f0e814e9b434a22b2da75b5167b2d18
- **23.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a2c7f2c841d54dc5afa5e3a172fd56e6
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e87a2884d3a34faa8964bbb5c828eac6
- **23.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ca8c815b97a4240a934618f31d7daab
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c51433738134aae8429162f60caa287
- **23.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f0cdd632e6e543c8a60aa98da40c260c
- **23.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69ce18bc67684c858b97f274152c9424
- **23.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 60624bb7ff6544b6ab71e144f1a255da
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2fdc45511b6c4c47b501da42486b2358
- **23.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 344cf1487cd14ba0b630dec48f1e6a9a
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82a7b76e20f741aa94f34f42da68e79c
- **24.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8cb818e5c2be4bc18ace028ae6eec7c9
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b55015791e3d4be7ade4c0bf1e642f47
- **24.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a180d39851244dcdb53b82d130b38a56
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1f63a51bffa0461688873b70f942005f
- **24.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c17fe557994340b899bb6b5c56cd47bc
- **24.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd053174139e4fde9e604e390f5afc83
- **24.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 867636637f334261b5d98cce9f84c776
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8fc09fa9384b44c79bcb08ced5427c25
- **24.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 255d756c1c9b4619bb368fde62b14f17
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 546d63cea79d4ea3875f2879c68c734e
- **25.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b23fabed1e9b47009d401714ba48d4d5
- **25.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e701f6c732fb40fd93645155e0d82d92
- **25.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a338d365b2e44d5bc36cf0a0e0207af
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce792866d5814057a4385176ddf4c674
- **25.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4c023ccf0a904d08b7e927c989611a23
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb6e9a35097a4336a413b3a059c3af15
- **25.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 81a05d766aff4991bc8be6fe8684398f
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02b30cfff2884d3193f02e32bb293fdf
- **25.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 034b040f728740cfa1f5f6858428157c
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50df4d01487d462d9505e12d879d8f6b
- **26.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bbcf45c30af9452d99c45eb1e3f316ce
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5d7dd5f090044568edb77fb3fc4c0c0
- **26.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: efe4719765da4ed193438f3af1ee5974
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e211073380b641b4ab72f6879c44a0e7
- **26.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 21b51039a94f4b52b745ab6a5ea1ba02
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c452d511e4b404eb964c5f0affdb3a8
- **26.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 894bec2095e84d9fb7e098b512122e92
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a531f054fd54850a1cb8b851be655e2
- **26.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f6806b64742f48f095ab362d92ecc60b
- **27.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ebc223a5bffa4efeba795996a56dc499
- **27.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: d0a76b24beef4dac9f93f70698da17fc
- **27.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 901be2e6468245c6bc413dcf12aae923
- **27.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7443d181b4c94fa4941ec360eb92ccbd
- **27.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f49fe6e01d8645199cad4886de4e0b8f
- **27.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b6342551f5904f8293cb4b41391955ed
- **27.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1bf727c839cd40e2bc89e43a96585ca6
- **27.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 05a82dd935ae415485d15ca15c3a86b8
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e52e471121e435c9762c7c24e8a49a2
- **27.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 61c56b0f84684a7a94420418d3764798
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b3aaa7284f842849745ffd24a8647de
- **28.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 97342e1d83de49a6a44bd4e393bf0b33
- **28.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c087faa968f4c7caea8b058c72ebc25
- **28.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 15e5eca83c5144af9ec26e20e2648744
- **28.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc9cf57e2a9343018b1ca926d7eb0bad
- **28.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 806863d258504681af950b466b140893
- **28.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8344751627f140a1b7e505e24bf5a200
- **28.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: fedd1ed119b243a983740ffd153b72c0
- **28.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef424eae2a3b4cd1bd0fa6e769f0fb8a
- **28.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 520d7c2541bb427eb7bc1c236f5e4752
- **29.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 224b261f14a64693853d3c1891f0d2ad
- **29.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9c3f072aebce403aa0b000e76c07fc8a
- **29.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 99591313eff7412290531767aa0ff05c
- **29.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e9c1513b75d94fb9b42139250338cece
- **29.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 228311603fc547c8ae03ee55c8ea5214
- **29.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 931ebe6b2ac5498d864e36b8f9e24eb8
- **29.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 898380379c5749c89e2aebbb3c46562f
- **29.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f663f81a563494fa1c97809d875376f
- **29.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79ce57327d0d42a4884eb91de17781f0
- **29.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f36683ecaadc410abcc8666da27a7d85
- **30.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ff1208646f746f9a19d02b2a4cb6b2d
- **30.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c80b01ae0a9c40d5be048d8fd74d9213
- **30.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5473b2b0a24242938d07609dfe102bf7
- **30.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b5ba141b591c44a59dcdf77027195ac2
- **30.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8e2b3149997416b949f5478b1c2d3c8
- **30.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6840213cc573423bbb7d0e3616267d97
- **30.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0f40d0cb7a74e20b964306a698b7128
- **30.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 13bbb77f9b2b4caeb7e6970496f5f1f7
- **30.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2723fd5a19d94ff3b27485d938254a27
- **30.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0810e335990249c882f0de82aa0ed2af
- **31.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8cacd75854e3488da28ccbc779db5c61
- **31.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5233da9799aa468e8ee352d3ec1e4995
- **31.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5305cd869a2d4ce9adf2104da0c34f4d
- **31.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4674a3dcca8d4e62931abb3bb96ad674
- **31.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49f2eb49da434890bd2cef694401cd10
- **31.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f497f911abab4b4a85cb25e06b4aeb31
- **31.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f99dcfaac59466d9b0c4f880618335c
- **31.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fd7da87d755d4a3e972b2a9dcc82fd29
- **31.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b057e9e5f8704ddcbc5804030900ab27
- **31.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 29bb216b79c04f76ad0634d45481b66c
- **32.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa2dfd145bbd412f8dca403d3a25f54c
- **32.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77c81dd82a264f2fa8dca70f4343bd41
- **32.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e4baa192d12647fa82d87d088038705d
- **32.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 359d538fb2c641768e6848bd4930023f
- **32.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9aa4f26201e34e80a8cc153999932812
- **32.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 518193ec559a46b6a1fb9130e230e408
- **32.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30e78461dc3e49cb8f527aa83165c91a
- **32.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 42b28a8f20f94e03aa8c5567bd459ae3
- **32.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54b99b30198b4e06bd0127af921277e3
- **32.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a8976065e7a457e9a4f4efebbc828ee
- **33.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c909e30e6604da5823bf495ffb9772b
- **33.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 712536e7aea24f89a5f744ad34114600
- **33.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c8e9ea2ac154af985c0636f56384a2a
- **33.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba267134063f4c3090d9050bc9b0cfdb
- **33.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ff6a10972f6d4dacb2b10277ba995fe5
- **33.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fa43532e612d4db8900144fee7f65500
- **33.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81e1cc83809744999c29c8a7fe6346c9
- **33.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e97978247ca486f952edd2c7a0ccd3b
- **33.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5bb59b0d5cd43769a1a7b9d06591d49
- **33.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 83be8e74b65f452bb10b20738031dce9
- **34.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de172964139a419aafab198c63684dc6
- **34.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f8d51683810430b8c4a4f41356638b8
- **34.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c50a72df08644b5daffd883777f0672f
- **34.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7c853af92abe4326a8839b69da1e1d5d
- **34.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c28c8e92a69499d96b2aa150e7f8f22
- **34.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e2f02b2f45b84c908bae35148044e51c
- **34.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 10c8e984eaab4efeb0ac458949b21216
- **34.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b4fcdc4672c34f6f84683cf0b076fec4
- **34.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d9644f7293e41ca849ec845f1ec4b5c
- **34.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 201a2ef407e84765b1aaf2fe4c153e56
- **35.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: acb0b3ed309f49b38579746b3af16cb7
- **35.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:700; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 025bc9b3cd0d475f82e912912a044cec
- **35.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 051313e662d5490f960d37e9553f1295
- **35.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8cef562a7eaa45d583273c792f3b1e32
- **35.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b234cd8fe07645c8a299e36774f763da
- **35.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 763144e3ddff4d8d98d81bc487ea9131
- **35.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d2f2d471863475185056c56d037cdc2
- **35.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1110f6a60c164f6ea736f905994dd368
- **35.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a80766abb97481d8ef40cfa6a88ac1b
- **35.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a406014983c54b528e83bb79fcc50fa1
- **36.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e804bbfbbb344b3941c0ec5f61668c8
- **36.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3370dcb079b047d6b887164b3e9e485a
- **36.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4731f0ddd8924f17a7f2d3f407a9c378
- **36.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6229baee97e54c53a0e4da69fce8ea4d
- **36.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01f69d46a1fb45fdbba7e259872ad8bb
- **36.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe09b2e5f9314d278a99e164491e81bc
- **36.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 350abd87c84e4dd19c7cfe190276f82b
- **36.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 99f199ad9286453f92531e63144f1bb3
- **36.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e76d7699b1364517b2e394028b478a8c
- **36.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 931351a34a0142a6af4499d9a38c3426
- **37.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a877549c6a4f4f518384a79cd86cc3ee
- **37.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cc9613e898d547e4881a5861655110c0
- **37.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 549756d55dd44d1b86db7ee3cfb1907d
- **37.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 83064cfcc0c9417e8d134c20ce8db6fc
- **37.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9f3820baddb640c2a371ba297ebf9157
- **37.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3cc3ced9ce824750a845310f08b9fc99
- **37.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0842396430e466c94731fd16b5e9700
- **37.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e6c73ebf8904b298345e4f81b7ec38d
- **37.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c9c9c1ede8b43ffb86c16b712c97336
- **37.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 86d2d3cd1d214c79812ce6a46f6d7f78
- **38.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 354e583ef02d4c23ace71374e833f343
- **38.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e16bfcca1623453e8206d6384e24ba31
- **38.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d61e82223c1462da83db5518b3bc8f5
- **38.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1213cb01d0084a2ea9c373acd909ad7d
- **38.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 045eac996f994fa8826e765f3f7bc8d2
- **38.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9e1f01085f8c4ab68ad447be34e0f5ad
- **38.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d968c6dac2743a1bdcf0244906b5541
- **38.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7eb68cad824c493d8d9a5a9c88d49e99
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ad588240bcc49fab95a98f2c9d90c93
- **38.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c57ef62c93e74890a7676c564cc15405
- **39.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e3a9f46093b74d8ea3fb1033d8be1d3b
- **39.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 9035257a4e5847b6aad8695674ac5d9d
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 25c44540d90d4d7b9c1bd73d9a1af9fe
- **39.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 73192a51017d4b67b870034b0381f75c
- **39.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c9b2d508fd2414c87f4b79ce3dfd471
- **39.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b7fd7cec9c384ae6ba916d9a62763f5a
- **39.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d915df5184740b4a7de87d5918edec3
- **39.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0d795abc461b40d0ab6ecd2b782d0bd6
- **39.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ce572175f5240b9a95227702a234e6a
- **39.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 94acb50c103242ddbdfa3f083c571eb8
- **40.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3552f12c5e164e199272f9a01eb00087
- **40.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2b0e765dc084797844803e9fee4a10c
- **40.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b5c46e0e3ba4095849ee59842368588
- **40.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fa11d58894514d529734493eabba7c56
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dd25fb0c45b34576bf0c0b74eef0774f
- **40.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bba0957b9aa440c8978d8f045d0f5e8f
- **40.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1b6120a5a3f40c5945b75552d165610
- **40.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7b913875483245ef8cec67c8ec63409c
- **40.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2f572e873154a7597f5e60372f32279
- **40.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a9d047ce589425388032d66797d8817
- **41.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75db4efa20794638af53c792fe98445a
- **41.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5df47f8cc97b461d87347f2fc5405f94
- **41.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4194174c18e04a13b230584264907c13
- **41.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b426fcf09b2c4fbf804cd77c05673076
- **41.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4498b9d7596c4008a7183edf31399b1a
- **41.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a0e013a370904f9dae5cbaaf1d5d282a
- **41.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df4c537b3ae54f75bdd962166a0e5a56
- **41.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f9e74b4d952e49769bc920c3a327b932
- **41.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f15c7c5db6b84d04a64a3dfb2b615b3b
- **41.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c349da2b9d3f4a4ca8a152980bcab88b
- **42.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1f8adad8710c4d699891f7de8eeb868f
- **42.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 295f96d759e0442784921da694412c9d
- **42.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28647a6d4293496ea53b3ecc84df0809
- **42.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9dbf33cf33e9438abbb051ed43ba92bf
- **42.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8bd17caa94804b7a89a6f75f04d6f551
- **42.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 21175cb006604288a7b91a398761504c
- **42.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 393ea7f28b9641b6ba6742ffaef52a37
- **42.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cb56479790d84b488f854dac51503c00
- **42.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a6f919f084e49258b00307dc7f9af0c
- **42.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 08e80a40cacb48cd822ffb653ab115cd
- **43.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e3787f53e7c4798b1bfe75b92bfe98f
- **43.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 869876b4dad548669307643898b5b164
- **43.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f25642c828a442678cf7eb5589645ded
- **43.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2cad2df05a78411a92b45919c67aa9e9
- **43.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 092db3cf6b534f0eb178b558fb8f925e
- **43.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 77997f07646240a68e879fd5c9da3a31
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8004a97c9c7b450c9bbd8d4a3885fe4c
- **43.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8286ac9e4b734605b08850030c1e55e1
- **43.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dac80b5ef42340bf997c08de07b5aee1
- **43.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d28a09c3d72c4c8f8242e3a361f7ae88
- **44.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 43c02944f75d40bba4ee72d2fa725324
- **44.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 512f04eac99e4931b682fa1f8a5fe60a
- **44.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a26b72b36e74bf0a50c5a586f2c32f4
- **44.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3311a7cd1e65428f98b93af5cae0f3b2
- **44.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 55dfa9a3bb554cd9a17ebcda4219d4a7
- **44.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92f40d0be6314ed9b3fb3c26207f5824
- **44.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef270443edab4ec08b2c44094556a9da
- **44.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5d84aac77e294413b4700df7e41afa65
- **44.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 396f89091cd2464a8761ec2f9b9bc811
- **44.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d03472d32e8e4686948e0251d9fa2a21
- **45.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08d3ce088ece4f949427d993c2768b5b
- **45.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d135916437d74301b3c9458e36b0d134
- **45.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4831221bc27e44cebc9cd2a54e0d1bcc
- **45.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 668f9d5217594cb3bd141e794a6702da
- **45.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fdda73ef04d84156875f040e7e132c66
- **45.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 008d97c0779f4a93961f377bc29ece78
- **45.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a34bde1e630467bb1cff916209a7e22
- **45.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d3949af0e684e19bbbfb6d2ad5fc3d8
- **45.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88251fdd24544113a60e9bc0bd6d20ab
- **45.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1c0bb4f8ddbe4dcdb0aff12d9bccd259
- **46.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 84fc05a510034058af9796602821b9a5
- **46.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4382360634a847dab274542c6e589baa
- **46.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41a19922ff6a401d8a4b6380016fc10e
- **46.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e346d33e172e45089fd99279e8e8e46e
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f8a03a9efb374659bf71cbb1fde27819
- **46.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff3ea7c0b7044e52a9470326b97a7e41
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d5c0b7cbeae48338168aa608ffb2773
- **46.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4313d75b059f4711ab3153c043b6d045
- **46.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8997b8c2de764a2484b1283de9a820d3
- **46.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31b24fb4653443cd8eb3179198aee12c
- **47.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6a305bf943d4e28ac915599316bae56
- **47.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: d5834c4d613c4ba098f15e13cc4ecea6
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90e972bd008b446890822d9a55a0ef7d
- **47.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 29cc33908f804a1ba8bcd1c5d440ea5e
- **47.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab75e2670bf6484e8e21abcb080a7072
- **47.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d3d2a2beb98341dd86e878e3da23f3f7
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 808d8d7da8564690a3c902bd6600d5fc
- **47.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a4f96419ff0b4203be4f8097ad9e280d
- **47.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7413578d41243dbaefa04faa996d51f
- **47.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c90ecd301919415da075f753edbb0723
- **48.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80c6e4d82b704c388c39284ab8c12ad8
- **48.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6f7f97a47f3d4781b9ab512f232ea53a
- **48.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1f94502876144beb4ae1eb91eb5fd71
- **48.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2e7dae3dd97146f19e5085d1b998b1c5
- **48.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 85b172d045554bc08517c8248e44e900
- **48.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 923f6a71e4a44f9bb90c646db1930a93
- **48.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 786c8e96448f4988aebf5cb018006930
- **48.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 922c7932f7e648d7982d6ca84bdb074c
- **48.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 717da0ae91cc4cccb1b8ddae8e4e81bb
- **48.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c22c2c8cdad04c1c86dc35ad93a4bac0
- **49.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 37819e5b7a6840d6b1b3fceb0d12141d
- **49.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6806f9fb6a254bf2909d59d04be34bca
- **49.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3019ceb59f254a198d96edba33e44b14
- **49.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ea48b7da57f4f108373e188216d7cde
- **49.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5a71948e3d240aa876e4b2f6473e7c2
- **49.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ff2d617b92b14aac9efaf29f382b1049
- **49.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d1e9996f5a9d47499db6058267976358
- **49.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 22acac5debfb4ac79e3dda99a19feaad
- **49.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5b0a8f7ea234472ea64efeefe8bd122f
- **49.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9feaeb3a38f94546bd7c58052e32c922
- **50.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3520a6fd06f8446e995a6520e7d6e5ac
- **50.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a69a1fe989c4d82a5b7be81fb46ecbc
- **50.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef5b626d8330419585182914a020aca3
- **50.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a7de7a6834a2495c84db818bbffdbd4f
- **50.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6eb24916946d49578aca0b021c3734f8
- **50.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a89b5f8781ce4d71aa930b206cb87d3e
- **50.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 442cc45b971d42e58acba3d61eb63c30
- **50.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: afed87a69982455d9e0efc8a34f8d4d1
- **50.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cee1e4ad48044604a12da84302530f72
- **50.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 363b5ab2fc364728810b1d22a74a4408
- **51.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30351a4e890b4d45aa99d307f58c568c
- **51.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e53a4742081b418ba3273ac4fddcf302
- **51.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f24b552551704a4e9ba4450dc528d859
- **51.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c64bacf7dce4312929ff380458601e0
- **51.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 39456c94b6a94b9eab59c9f8e4c7e037
- **51.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fc85dbab015c449bbe321dbe574ff792
- **51.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed75d51836b44d51b057a542775fe565
- **51.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 809cf9c61b284fbeb5d14f428c98b18a
- **51.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c70230fb3f842df8bfb738bb975ba69
- **51.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 41ec43c34bec451e91886bc1cf78f0d8
- **52.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce8b3b9397a74d83a4e9efa888667e91
- **52.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7fc8fc3d49f4d5e9488a6342ae4b142
- **52.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a04c33482644107844466590f9a4625
- **52.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cdb324592a3d4b6f8c8a8d0aa1a6c7fb
- **52.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90dd27af32ee4dfe8914c118834758da
- **52.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f49a4b721c6c4352a44867f3f1722ada
- **52.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d9ec321aca2f46c48e6594bb3850a02a
- **52.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0655086009994b04a8f4bb7c03916dec
- **52.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d4c9ead158d4d49b44d2065815eb22b
- **52.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bbdf88a9c1f1463aa85882bbbd8dc307
- **53.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba527ebb9e274d57bc54370ffef47a03
- **53.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 568d0b30392045c89172fd5ff008bc62
- **53.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: acd710951fac4d68a86f208859408049
- **53.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac718bc12d644511b7832adc91e3081b
- **53.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a97a412ec9fd4212b0d6b20d76355801
- **53.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 58e4b3047c1d4c709502355b779e4ad8
- **53.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b020fd9b2985415f830c0ecb63063423
- **53.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 59e9bde5b7ae4bd19b9f6c0a29b81fde
- **53.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16b56ec0490a40b6951760e4fceeba19
- **53.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 473aae9f44db46dcba966b5335ac9600
- **54.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba14638d991a4a449f1af313a237f904
- **54.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6f732fe816a540afa5a53cb797a90d96
- **54.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 309cc9a958794e88afac9cbf7082d788
- **54.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6595f953555e4d7a8537eda328815890
- **54.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2fbb0138a05148878d03cab96c961d7a
- **54.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d81dffa4a9e4f5c9240687bc1c2d678
- **54.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8984d5c9f43540979f707420ac59d73a
- **54.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 30cb229ccd504411854b2eca5e23aecc
- **54.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aafde5aef2054f7c8f10601da34461d0
- **54.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd9ab2541a5a4d5b84910d9698d38140
- **55.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7d7f492b07984a8a805fdb4d2482a2a9
- **55.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 9b8b1c24e0f949f09264390c1fa73f5e
- **55.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc2ea116561148009103cdbe7015d3b4
- **55.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 116eb3864c704e8ba84652365ce89369
- **55.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb937f60acce4f1cba437b3eb8739547
- **55.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7111b40308654443a7a05a9798399786
- **55.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 41e09d978bb94d7aa609c0c23ce5456d
- **55.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 856f919f81cd45128e6da2ab6e142fe1
- **55.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a838c437610f4c50b8f51837de13c9d3
- **55.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9b3fdc456d2a45f7b7d698405f63bd80
- **56.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aeb6976e3788442784b364bff45c9f0a
- **56.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 83b210d7ce544c409d7362dfdb5e94cb
- **56.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ff2757bc538455d9b86d96037885f4b
- **56.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 67dceec1c32645fd9df91346f71fad90
- **56.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: adab83e903be47c3b9cb3fddb8088aaa
- **56.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c2627b724fd48c088727fa0b250d629
- **56.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1000ef99eaa455d85aeee5425bcd8ce
- **56.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 67837d65ac6d45beb9492f02bb633e95
- **56.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 942c5d0ba26145c885ba6693b4045c61
- **56.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 798d24c86b8f4c0e9f3e8a21e1530c8a
- **57.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a47a527e73174edb91e1dd844584bc5d
- **57.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d92fef76dda24d8fbf09e831ee541540
- **57.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 429eab6b6c6342d4951ae9c7dec280cd
- **57.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 70953b594eba494c9f4c17909b277f9b
- **57.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d5ac954ac964dcb8181f8962bd994a3
- **57.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 673562d9369b441a93dff025fb48238c
- **57.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6bab615d50fe4b08b59111489ae577c0
- **57.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0d582b57eb2146ff933ba322e25c2aa4
- **57.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a38b208d56a4002bb9536d55067c63d
- **57.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cace837a65de448d93032d211113d9ff
- **58.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8945645a85114b07972ba7f727c0aa6b
- **58.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11c3d2a2dce64d7e94a4e463c88ec645
- **58.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d997ce36c22b415981f3c7203f67879f
- **58.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: aa95e8089ef04bd7948ffb9c828d5faa
- **58.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b87ef056ea684dcdbc6b48b9b95a7467
- **58.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7070b3f274ba41e8a9a2aacf1e7648f8
- **58.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b0039d1bbf247758aab6613cb324535
- **58.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 954ad80a1ddc40a99d4395fee672b230
- **58.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88fbfa0323364c7eabc1d1444b760c06
- **58.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84127bd4b0c54bdbb2305587bdeff428
- **59.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84ad42ffdc9c4727ae531bc39538dda7
- **59.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 552274c81f4047aaa9a955532bafa77a
- **59.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc3adfa6b4864fc29f38846073e50e20
- **59.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 100321a88dc6485dbe417811d2e5ff48
- **59.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 19f446c3a93f4c09a4c4d9eeb23fc67c
- **59.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6a44b470acf24cecb502352ccdaf280e
- **59.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b2724f9c0c04cff8ab30625ace55357
- **59.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fdecedd32286483885538588d2ff8752
- **59.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e30aa086e1d49c1b5e6cd4b050d60c3
- **59.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2c358cb69efc49d8b9275fff2ee3b9cc
- **60.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9bf4413f27564943a5993f35b82927e9
- **60.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1984ef9122054051aa443a2ca1cd28b4
- **60.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c8f68940a0449b18776f9cfe39be610
- **60.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 85c08d8ecfde423eb0b2236dea607553
- **60.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f0d5625d119f4f1588e3c0e45500ecf8
- **60.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f84f3dc7100436fb8d5839403ed52db
- **60.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c98affe7cff54bbaa461374d1c19982e
- **60.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3f14a1357e0143f7bdfe2a07aeb3ab99
- **60.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f215c32d165e4812a49428a2c9f3293a
- **60.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c34430469714a258f8540bcb7099dcc
- **61.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34ca7d9fd8864a0091293b1350bc4753
- **61.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4edf0450b275442ba58b2b6138002877
- **61.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e864da59f2b48b28861bacabbb9eb96
- **61.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea7997c704334a639fb36e1bcbd3f73e
- **61.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12c607fa98b24862ba668dbb993d5853
- **61.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8b079093e9de43c985e46e60298b9672
- **61.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 526cc3258e1e465cbe89e6b1fae3a64f
- **61.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 010693c3f18343b18a084f29020277ec
- **61.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a78f1e6e12c46ada99c822d5368dce9
- **61.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d33b8dcca7244fb6899490fdba9b515e
- **62.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a2b33fb64e74e279c32e0719d04a838
- **62.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 748113221deb47d9ba7b15fe6a4cfdf2
- **62.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b70dd2ff03f041b39a49dc57d9a11703
- **62.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: bf19769af0fd4b10a0640ffc34c0fa4d
- **62.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cdf440879a384e92a00496b82eec6400
- **62.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1d8c9ac693fd41698665316b369e2d2b
- **62.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9769e4405b5c4bea8cd83b6a4fe997bb
- **62.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: aba4b4648e0241958f996b3567cb10d3
- **62.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d73862ddcfd44627a54e6c71a77df9cb
- **62.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 28e342a5a6c64c18afd1a887941d5878
- **63.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e005626c467945bcbed5aa2cbbb63655
- **63.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1260; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: be9fd698a2284cd993384471edf7b965
- **63.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c05da09afa3f41c8bbfab630df58a025
- **63.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7e4354e2232248d98c63835f4af9a85e
- **63.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af6e8b9ddbca46d493ef7b916fce9a76
- **63.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4810d88d15fd42fbb5569a9989dc947c
- **63.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e4ec90500e74bfa8db4a55cbd3ce77a
- **63.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a3303fd77b3c4615af35474c36fd6bab
- **63.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1c93cd1f24fb46b287007121af4f99b7
- **63.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8f7010284d39457a835dbd3798a20ffa
- **64.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e2e9d3e371534c5eaa06d821c3037cfa
- **64.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d658d380cdf5457d8a63c69e47228d68
- **64.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 50dd4956de18432f8dc7feb806c67b9c
- **64.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e901fa9aa75c46da933bc10a523b71a4
- **64.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4330027ff0304fb68e910ac256aff9ac
- **64.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ba033fef71e44d1896f9b10e9b36044
- **64.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ccc7cec3857b4bf09b9b7716163253f8
- **64.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 161d5df329974bb496a1158a57d7c63f
- **64.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7bc0bd1fb824604a2caebcc923c97b2
- **64.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c985525469e44b41b6aa67774ccfc386
- **65.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ab2056da0d147a6ad0006cb35961a37
- **65.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 15024537a2ac49d881f1eae7176aed2b
- **65.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 742d29b832a94c898736f34ff6eb9472
- **65.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6723bb51a37b4ff2b2b48750c47e2948
- **65.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c211169dbd194fa18eb32f212e071281
- **65.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3212cb1fcb534a44a587180f179d2dac
- **65.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bed90fb5e03f4580a14dc16b3289d72e
- **65.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3dfdb7d1e199413685fa9b9b63b1ed56
- **65.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 283f318c1eac4ed1b94e6bd9cb23a894
- **65.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6dca9425ae9646a4ba483aa0bfc19ad2
- **66.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0593dd3e7a7f4be8b7a2a281c27d93ea
- **66.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 799a5a2d1e2444249f7a70adba023a0b
- **66.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 59d2c5093f3e4fb390e699407d777185
- **66.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 56fd88853f3a414091b1659056fb5862
- **66.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd0769caaf504b1d9d982a0b15e23bb7
- **66.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6bca4b08b63e49b5a075bf5b69bd1114
- **66.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a37997035720461f81205c18bec4b0ba
- **66.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9c70d209e0264f7b9ce0f9e3d4ae715f
- **66.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f8572ec7f48d44b9afcfcc9972ac7846
- **66.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d138c54773fb4cec856072c125316708
- **67.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b24463584d342b994bc455da1e4912b
- **67.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1340; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e95a187a9ca4408ca181513437a332e5
- **67.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b336c2f308a7435e96e658d0f7273d69
- **67.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 551c0d7d4c294f0cbb1e23fbcb760acd
- **67.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12bac77d7eb14447b08c44fd6cde8c4e
- **67.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c73f55ae026b4b96a472b21b159c8e13
- **67.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 560b17a1f8984be49f2bd90a85715b58
- **67.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 397a8ec51cbf4fd8a75e4f39ee294a82
- **67.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 26923e43331040ee82c862fe8c9bcf82
- **67.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: db41f62c7239422687953f4b78a5bff9
- **68.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f9bf289463e04a9cbe49c9197b552fdb
- **68.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3f5926439eed4b739c2a3eee767caa4f
- **68.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7672d1a0c80246cc987c72f15cbde3ec
- **68.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 40541b6f92934117b1e483d782d15822
- **68.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7341b605c9cf4a3aaa19bea2b245fa6a
- **68.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d6591b96a2d346a4be8444ab3e98761e
- **68.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8591c1797e7d409ca13a4ca53b96d6d5
- **68.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e7be7e16e4e6450ebad186beefe2cbd0
- **68.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c9abd63caef49ef8d1f8a99a7ba4591
- **68.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad672333574e4361a49775f4032514e5
- **69.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38cda22dd8644754aac4dd34edb3bcaf
- **69.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cdaff7bc62714a77bc91e3ae07fb11ab
- **69.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63168ce31d8c4031bf64b21b55f28005
- **69.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d83b2912a38f49638edc189bc8f2c8c4
- **69.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5ffb591533564a37809f9b6224c35664
- **69.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d793513058ce48839532e5413e1b2374
- **69.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d562d666189409fb6156230870659b3
- **69.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4dae15450070455ab33cd6557eb10150
- **69.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b8c48b1a80845948a31aa6a08b8e6f1
- **69.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 885359bb6e9a4c89a0119189b0c198bc
- **70.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c3a470c307f43adbb7510e381cbf8dd
- **70.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8b0dd01cd82e40638807b49e8151ca2f
- **70.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86fa18f9acee451d991cd561380bc49d
- **70.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 837b8dda432b416395f277df6e27ff80
- **70.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d83de733d1bc4ec8b115a2e21b648342
- **70.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d76eb83214244e4808b5b3fb24c00ac
- **70.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe091c10e2e142f2b115c09b223bc7b7
- **70.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8123e112ffc546dcbf9f8953e531178c
- **70.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb33030488764c0ca822b20fd96a59c1
- **70.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7d1f1e003f84080a3b3d36aa820f9a9
- **71.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97b23ce97bbb40a7a542cb255017ff04
- **71.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0634d9dcce3044899b67ca6ef3bc9b0b
- **71.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ea922a7e5a7472c9d8bae216c84c3aa
- **71.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae68fad483f542ebb624d5d8ee744818
- **71.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2529881bb42476b985e4dccadaa18fe
- **71.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1428; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 2c7b0d5789c247ff8bc1d052b5e5db5f
- **71.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cda4f0f258704015870fc68e8f29272d
- **71.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09d50206463b4c4599d54d40bdf5f7a7
- **71.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd199192ef8b4247af767a0361ea5865
- **71.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 478d80aa294e4a44b6cc47d239ad06cb
- **72.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 97f46eb721a74b3f8e9de60ef180c06e
- **72.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 091402570896451b8ffa3d8d8848dc7c
- **72.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d5cfc8ee7724b63b030a1cdd3b00f1d
- **72.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 72b65479401b4b74857840600138eff0
- **72.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9317336e2ec04af38b46f5b9edf4caec
- **72.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b76bd2f92e1e40439d9623b4738670a8
- **72.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac11fa057e8642febd4abf4911502c00
- **72.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8accf08b62de40dd99b5201deee0a058
- **72.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3bb8af3e2fde4d36928ce97a4f4cb900
- **72.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 29703b1e7bfc484b81b923083ba89b2b
- **73.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 027bcb58ef7649b6b1ca4c1716ba719d
- **73.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 41a1ccf6e3a448afb0c050c9bdc8fed6
- **73.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af0a58f9bb914903a75c66b28ca4ada8
- **73.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2279f2f4e6c94d5f8d695a4462dcac22
- **73.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 845a58ffab2a45138a96d47c85b6f836
- **73.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 665271055fed4c37ac8ce8cc025fc2cc
- **73.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f81520e054094d9daf6bf4fa0193957c
- **73.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ed59c0a2bd844f19932eb92163a0c06a
- **73.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2095f7166b294a9e866d611cccda5137
- **73.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c6c012340c5b4917a603ebdc974c39d9
- **74.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1119824f0eae44159da7a0354d1cdb8e
- **74.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fd4977a1b28c4239ab4f9ea83a77fa4e
- **74.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97688d11aa1d45e09d0229004301c19a
- **74.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dca1616e1f60441b8812d18fc53d8668
- **74.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f5da36279c2942e198a12df5159411a3
- **74.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4798a59d712347d7854ded0281571fc0
- **74.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 558d9be28c34413d9d01b554e640a4e7
- **74.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f28a1b34a0614126b8528e9e048bad4b
- **74.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: edd2abb851c8450cb9ebea1f0e611d0b
- **74.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50fbbe8da02646499ee5b3983c73ed24
- **75.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 267c537000af408ca31bd220166c8ec5
- **75.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1500; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 2c5c1d4a6ddf468184e1fd65406f0da3
- **75.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 45f050ceed72431fbd272a684021a060
- **75.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 83d0baae69154fb58a3399445241e77a
- **75.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2748125bdf524e35b8e978b93c9d1e30
- **75.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b8f011afcbbd44ceb96c2c76e5ad8967
- **75.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 43cb603eb9544d50b427178f868e86af
- **75.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 37f29656c6a14e5baf459709f1969130
- **75.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e9d0bbb7966841589afd3a33931293e1
- **75.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8e74f695f45c4894a3602ecbc3cac86f
- **76.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56059ea5a8394d92bd82efaf5f9f4cd6
- **76.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0d2870cb6a4249e5a773db3a7e329594
- **76.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32860dd77bd2449b85e249426ae97d42
- **76.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 67cbd852abd64a87a20c4eaa0b4834b0
- **76.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74634c6766154149a76214e6373306ee
- **76.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3f5ebb2f9f9a4eef8aa48b405f452095
- **76.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e94995541774a4e838874fe7d3fcac5
- **76.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 240dd69ceef24568be516e894551714f
- **76.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2fbd1d55edb47099760e6dbab64af7c
- **76.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e9c1efc99aa747e7ba5a27d7c320c683
- **77.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e9d50cf40fa45fb91d90979abd216bf
- **77.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: be586c39a0154b238eba16eae21bbafd
- **77.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c0475ab14a94723a9f2e3ddc97e50aa
- **77.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 495faec772df4df089ab8b9a6563c5fd
- **77.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df41e4bedbd942f294d89b326aa024a6
- **77.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ca50f3493fa34caf9fc877d0dfd0488d
- **77.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02282cf434ca4223aa4df59a93be5d9a
- **77.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6ad3e6e52144d6584a93dfdf8a12d94
- **77.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4002039921d74c36a72c8e29f1fff6cf
- **77.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f71afd1883cc43df8767512cf117c657
- **78.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ac834cc58d940d49b03ac2cd61f52bc
- **78.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a75b1d53d2a1469399ec1c42e3d4b508
- **78.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49155f47b7e64b2c808ede96d25c4235
- **78.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: eb84dd6f659448eea28c876e21736dbe
- **78.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dcccdaf111c245d6b416b161b920a140
- **78.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f4c726954d94fd683b27807566fac45
- **78.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97f250d059124780ad0a3ff7b0c52b19
- **78.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9a47335f7c374d3994bf487b6352048e
- **78.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9caeb3f02d1e407ea9ab463239daaa12
- **78.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8eee3fd329824fdbb7419f6a987bbb2c
- **79.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0681ec042691403ba2b365de50060d31
- **79.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 336672bd8d894ce4b9fbd6c560628965
- **79.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ff35dd5c8004ef68f904e0ae1cb5f23
- **79.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f64da977a9ea4954bfe7f5a177e7337e
- **79.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86378296c5924dd6a92558fa8fc7cbec
- **79.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f50a937d7fd54c1f94b60dd75d181092
- **79.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa896fa8b35748ea876585f356bef614
- **79.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34cf053bcbb24be4b130102124e4e174
- **79.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b59aaf63d2ac4fb699ea8a99d2269afa
- **79.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9065793f439c4d97a95646ceab4175d8
- **80.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc0f871429184fc88e659ecf7987bf4a
- **80.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2dfc8e32940b4902b21c943a3b0e5bdd
- **80.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c976e800d46a40698a96d0d50db6bf5e
- **80.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c1e6019d8a99481e82e6ece55eacfe9b
- **80.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d5eba2235894fcfa246abede3d46fb2
- **80.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc2a3c5b981c4458853265df40318089
- **80.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e81b0e25d11f487aa9bec5c13115a7cb
- **80.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7a7382ffba7b4ce5a8e8f674dd8fbfe6
- **80.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37fe725f725a4450a2aa5f3c6971c99e
- **80.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7d0ffa31f548449580875fef31ba8a7c
- **81.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3932cb520871436e876df1f180c56bea
- **81.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 28a41c8926f442fa9466a87f4b8da7db
- **81.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d3e8671dc2474270a97f077df50e85b5
- **81.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a0e0e614e0c495185067b9a5cf0f460
- **81.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d7c5b02843d43d38e164921bc14fc3a
- **81.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f22cfd19a93241d9bb1d1fa1c17d581d
- **81.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf95c6345d514c439fab5b627dfb765b
- **81.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a526d1feff4a48e28842ee698dd211dd
- **81.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 722be05e0c8c4d84be9b63249168b598
- **81.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e3c63cc7b9344123a8806bfd657cf744
- **82.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ea4a5ff82fdd48e18ce3d297ef99a614
- **82.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7ca9d156d0af421993c91a807d8657ba
- **82.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4429ab66b3334b78a441b5ae45c1852f
- **82.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 656ec2b5fc73463dab3fd8724b493813
- **82.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 93dd66f2d3fe43698b0aaed13f51f652
- **82.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c8f334b954a43189fa3f3994469ec94
- **82.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89d7fb49fbc84b7693194437aeef2cc3
- **82.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 70aecbcc200b476d98513c59f9199a78
- **82.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b5531f0902c4acf925cf988cb780f88
- **82.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: abb54ca9cfd64634a80195efc00a6dbb
- **83.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 42e5e32e6b9e488fbcbe65f95760fab0
- **83.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1660; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: fb532b6815954ed4a061a6193bff8dcc
- **83.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f6ed3d1faa54dd4862578c6dfb8ed3f
- **83.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64f2012d5c2c4829a1ed52a8b48ffb34
- **83.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a82f52996264387bc2f31b574ce402e
- **83.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6f530ce2d5704a9985c8d03f31c28572
- **83.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35fcb6cd29c5430c8434f84dab0ab070
- **83.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f9ca42e44174e6e9da5de08b1a78f0b
- **83.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 774b181c8927437d9717583f92a70e5a
- **83.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1c489f762cac4e79bf182ab63300e364
- **84.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 418d60d7ec124c33a83c40caec229671
- **84.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ced9ba25124449d68cbfd602731ea981
- **84.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5f493ab7f3947a4b78e4ec9b6df0d50
- **84.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d5afc9b7bde244c99443703c64e154d2
- **84.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e71cd1e238c4999a9454ae63a86084f
- **84.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b8fdaeb5cc294213ad0d921764d9de7b
- **84.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a844bdeedfc42e68c84b9f3422f0326
- **84.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1ec0f4d4256e4dc5b2ab02847a527454
- **84.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cef5d8195bee4235963138d68b95ffc9
- **84.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc9d7495e6f344acb4cca2d1466bb189
- **85.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c57f9307107b4ef19c896e827c32a935
- **85.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7366dbbaed3048b09139ce289e173991
- **85.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8a84f9757b84c4fb0d7377b187fa29b
- **85.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f37d628baa044cdcba2df912a04b6240
- **85.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9aa79b135e72423d81203631a24b6bea
- **85.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 362e1e9ae2cc43aeb4569781edebcbad
- **85.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6626d04ed4d4ef38a71509c324cd31b
- **85.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 503fc8e1a67c495b820470ba5c0ccb30
- **85.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16b0d2e6cfc448c99a04d43313c584bf
- **85.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b4bccabfec55439b8da463e802e0f466
- **86.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f56e0297d234b7f99cb8ee430e96996
- **86.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b2a75b3896c4ceea333710c9fabd3ab
- **86.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9456003ef0054423ab116e0c457576c1
- **86.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b26800c6ec734e2ab991619e77a900e3
- **86.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d2a015440c24d92a6cd09c13d90b7ab
- **86.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 95de3c24efdd4eddb92fcffe93868ef7
- **86.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97a5ebe66f6749e88b08ba3abb5fe405
- **86.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 973322b9a16544019f855fdc9048a807
- **86.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74f4653cced0480cae79324db6e46f60
- **86.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f317227ad8fd4eacbaeb8f85d35f4c3d
- **87.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9bfa9818d70e467cad54bc73773056de
- **87.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1740; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: aa69e167b90744f0a2a96806f5e06292
- **87.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d62073d606614fe996a48233cb54d01f
- **87.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 894aeee44832441f9a18c158b4dd197a
- **87.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a74e7c6286ab492b929ff10a4c0d4c26
- **87.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cd9b1c42c81643eda4447f1f35f3159b
- **87.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e381e03afc9247beb4208fbabf0c0fcb
- **87.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b683ae36aed34208bb8e36e8026828f0
- **87.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29f3cf5359e74e15bea60dd16df7c26d
- **87.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1dafe5aecd7e4fc88f13e5c19228036a
- **88.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7949f2e098e457aa2508353f9b89e5a
- **88.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a2423f08c8047fdb113ef4bb285ae88
- **88.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 574f2ccf23774b6e8086b4ade81b222e
- **88.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 423159b596ea4ad68a9cb7345a15350c
- **88.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ccb29a43d3b4cc3859c435efd5ee33f
- **88.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 79abaa11a1464f56a8f09210e5a49585
- **88.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b39d688e1ac04e85aed0a5a127dae30d
- **88.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c815b9d7e237427387d058817a7818f4
- **88.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9c27e4503de45e9950f54798d61fd63
- **88.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a05b57b59c5e421d93a7e60383315465
- **89.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d5f419d131a4cf88f92b5fa74cacecc
- **89.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: befff02ec7df4bf1b182e09c0c9dfaea
- **89.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb535b8ed0774957bf15338fddf84ed3
- **89.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a0dfb9759034108aba4753c58129586
- **89.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 154aae714e374255b004d6925c4de516
- **89.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5f05d6d11e724f1ba3de5ce7b1b2ab39
- **89.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4db4d820c9fb4570be0872f92adafb06
- **89.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 613aaaa2f9bd4584b4d505361e4c1b33
- **89.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7d5a6f49429044ceb7699ff88fe683a0
- **89.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d5cd4f5203e3438f8d86d2feee61a2a9
- **90.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f8aa5d96aaa1464c9163001dfe5a4741
- **90.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c50d78e804041ba80a61ec984c248fc
- **90.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ad2d14ad58c47bba522d2c1c1098211
- **90.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6c2052243a744616872b01717f9aafa1
- **90.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39ba99bdca0c4079b232645e45c4a0a2
- **90.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a382b5fbf164f098aa0f52ea07b6015
- **90.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ec80c324d91424a99842cbe6a69182b
- **90.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8e62f6a2f804454a89c21aa25994f091
- **90.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 13ef558b80ba4eaf94f3a9cbe0d74533
- **90.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6f3fca31727c4befa60aef6c8305366d
- **91.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f0df7dc3438495ab205931709035233
- **91.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: beb1ddc317524ca2a82ef82d264608b9
- **91.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 98cc584c076d4bdc9ee9a18379b76685
- **91.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c6354beccb2948feafd7d4f768c19954
- **91.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 43816dcac91447188445f99bf5c6d81a
- **91.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1828; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e95209ed2b454196ad5acb89f7ae8f72
- **91.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0aa955b57dae4d4490423f55a7c6ee95
- **91.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e56ce40a21ca441e99a25acb752f7434
- **91.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d997762f10648869f666272f13bac01
- **91.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9e663c3f436b4fb298148520c4008663
- **92.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a49c6c456994b22b64e30d16f007790
- **92.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ebe5e7b75fc43f49f888ab2e44b135f
- **92.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5cee4a06b0d343338463d54254c958d6
- **92.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6008a43d12d44ddfad92598b818672bf
- **92.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 959face7e39e450e8fd158d8ab278225
- **92.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 16910e57ac924c89a52911418fc17be8
- **92.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1812d43ee6794784bcdd1ff85447729c
- **92.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ebf9685828fe46bda2e3b4edf4210619
- **92.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94eb379f593d44949d8ebb0ab0d34fa8
- **92.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 19a9dd604bbc4ae3ad12ba26825535a5
- **93.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9f05851384d94b398ab9143b5d012c79
- **93.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d651619fb6f049559ab820a9b5127c61
- **93.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f74dc72bc0149f8b6fe3de290122017
- **93.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 089b3fdd130d452782f13447a1f3692c
- **93.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 186b8cc1a7634f5bb179f22279ecf095
- **93.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 944275f3863c4227b7e1a0996ed62bdc
- **93.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18f600f888ee4c4ca30bd553a43c451d
- **93.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39009851fdf64931b385a7fdf89b0225
- **93.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b824a80cd08249a3ae0c333c132ebbf8
- **93.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ab3eed2503dd417694e4cc0321dd6006
- **94.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e64747771f8453db2dd8b43eee8c01d
- **94.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65e030afb0294c798f5c0ed793e39dc9
- **94.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 15638998307b4888bc23bb8b4299f988
- **94.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f419304769104b3a9cb618d1e3fa8306
- **94.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35e7922684fa46aca0a8003530cc32f5
- **94.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6984331772b14567b41742bddcb66024
- **94.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2499878c11fa423396519b6d074f1cde
- **94.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c9854a05ebd745da9834183b01601c9b
- **94.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 097c257bbbe0438aafd4f1321ce6e7a0
- **94.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f6fefebcc26d426f8e749ab93813662a
- **95.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0ef5997392d4e8d98d3e8ed3cf9d275
- **95.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d2e44845785f4b5d9dde71f5817a3ed5
- **95.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f0113d6715364d39b273583838ac4608
- **95.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7e0f75fd7b045efbb7678502562a187
- **95.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a6d445df5894347b268a9d1f4b1c4ba
- **95.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1908; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 87e529195cec4a18978bf6ba9ae6acb5
- **95.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e94659d3400f4736ab61c3704ad45a40
- **95.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2ab8c6e136a4f7cbfdd938b35f38c07
- **95.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d66d83ae5284c6ca72212f77c1fdf4d
- **95.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 06acafb3f90547f3a1898f5105c7ed5c
- **96.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8060b8d385fe4cceb038d0747120ffce
- **96.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e00061a162d34c3084535828495e7869
- **96.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac585bc0dcfc45c1b09e3d600625e861
- **96.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d30014d290de427aa73f3a900721d583
- **96.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a6fdad9d2d04cfa8f973b031e434847
- **96.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dbded30c0787481cac5d98aa0fe284a2
- **96.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c8b14a1fe6b40189a0a6c64917a6595
- **96.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7c2e89f58334430784c8afe195cf38df
- **96.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f09b6adbefbd410aaa9d67165cfe334a
- **96.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 56b61cd97008491a9ae0b8895c8190f2
- **97.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac5aef98926f41dc83c3ab88377d89b1
- **97.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ea55b1c49ffb4fd788ed6619788ba99c
- **97.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 956838a126b84d46a921d32cf0cec7b8
- **97.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1cb7c5c598be4ad9a481a6131da3aa6e
- **97.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d8eb3e47da64ffab2498cc22b21d229
- **97.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f9f52d92bdad4d1ab00f8243821924eb
- **97.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a72f3159fee4e58b5414018535837a8
- **97.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93ad5b9253d34acaa86ceca145294cf1
- **97.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 522c4d98d536401581e0acd48edf0d10
- **97.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f49d7d24cc0d4aa49b3f75af0b586be1
- **98.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1f7a442c2d2549659b0984fd2e11cf74
- **98.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 25cfa107c6fb454f89025869cc46c7e2
- **98.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77935c00db574bd0970dadd72495b436
- **98.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b555407124224be2ad3e5cbad183cf9a
- **98.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 717beef6b7e84bdd8a1adc7c2cc5b736
- **98.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18a498adabf545c3ae61106d0fa09cef
- **98.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a7a9703e50f4c6ea24434e72e459996
- **98.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ca13fef8cd834a2e9d8d205baeb2fcf3
- **98.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: afb4785423f244ae9901471805a35ade
- **98.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 590428162c8048bb9af57a35b1b24e74
- **99.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 27a06b04473a4d7e800f1859c663255b
- **99.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1980; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 975b552a7f8149a997753d0b207329d1
- **99.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 79288e5f735e49059267df127ef3e4ca
- **99.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3eef60cedff5455e8809b121c32fbccf
- **99.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 321b7db15645431eb63a21e19f94fa18
- **99.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6cbf8c247bca43e48dffb6763d9aaab0
- **99.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd11ffd706314112b58344e54d826252
- **99.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b56c9e79288b4fd4999488dd2e16e30e
- **99.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2acca52cac548ee86d39b4ff9f3d54f
- **99.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6efc004ebf8147f5be89d07446c6c070
- **100.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a4559cf29db2420d9c919e8dd2c4f6ad
- **100.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c34cc14f394b4d6d8e34949ab4b64dea
- **100.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d01759163e2e432695664831e8984b43
- **100.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2004; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7184db0a3016481bab5ad5c693194fad
- **100.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e31e274203d14bd99a18e04ab9729881
- **100.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a072d388fa66433495ee49aa65629b4d
- **100.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5861d2678d1443799ea75d8cb70cfe1
- **100.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5d271e02d42744ad86c59030f134bde0
- **100.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9264d0af74b24abea7056c202be6058c
- **100.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f0607ee39fa345e1862710275a3a74ee
- **101.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e69eab4b602742ecbab49a4e40b448c9
- **101.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 581bf805f27d479ca3599c6cb3790079
- **101.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de297bfef10b403aa842139f6a5c63ac
- **101.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8feb79bfbc934a52911b42c7cc2f4f13
- **101.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ce07cb2911e44d48070692aeada6d6a
- **101.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2028; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1b62ef9776874c049a500feefde0c6a4
- **101.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 218be74feac94413967df1b979777b99
- **101.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9ee82daa746495487f259cc912b55f5
- **101.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f9e1811212c34828a97d101d60e22835
- **101.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0341a31a5a244bdcbaac245548626533
- **102.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f53d80b94d844b0c971c7227bdfa3dee
- **102.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd4f2d5ca4c245878d33aa83a7c468b7
- **102.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c41cbc7309a24cbfb250ea6e4c970122
- **102.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 399d17e8b8544c639bf7943f9eaf43dc
- **102.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ed9f8868b9a40a6be32f714c4b6368a
- **102.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2426d66721cd41988a482cb78f72e322
- **102.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bcb263e278a049ba973a15e769fc105c
- **102.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2052; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 75b1dec3a39c4f0bab5ca261a7d654f6
- **102.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a3119f12d2d34941abbc41f8e9b623b0
- **102.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 42c3ee26db24473685dbb384e479fc59
- **103.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f344f172ead4c938d9e8dbd3d6e9dcc
- **103.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2060; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 998835c463d64e2a822e8c50cafec915
- **103.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9f1c75a255640dc98f63661131a5487
- **103.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f141fadb7435415d86c2c4b0b29d9e65
- **103.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f2b08af1a7d64130b2b30f3028713f04
- **103.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: eaf76d9ec5e54852a698dc4884fe36de
- **103.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 220bea2a477a429abc9c911f2a092ad5
- **103.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e52f7bfdbd54a46a093c8a666733b38
- **103.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f960af0c34dc413da87234eddae9c1d6
- **103.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2076; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 99c58f3151fb4263a9d9d029ca3b6039
- **104.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc8db58da6594d0bad021a54f88333f4
- **104.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3853e36669c541a6bb7926205b2f9c12
- **104.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a5c2893d18994ded9948ee03c55c3406
- **104.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: eba96050b63045f89a4cdafc045cd050
- **104.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 565497a6eaee4154b7312ae0a893e435
- **104.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f1454bc79dc248279a4c4135fd6e9777
- **104.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 251c240ef8b24b4f9acb8d67c857d7c9
- **104.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0dd23a6cb1bb470693423fc4e4cb8b9c
- **104.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc970a93625a4c708ade221e0d91e0bd
- **104.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff10b64e45894f20bb054d93207101cf
- **105.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77bc00ae6df34380bf1c97e4c76ad9ad
- **105.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0abf31707144457a94d6d3e99de75fd4
- **105.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4e1fdf0009bb4c7abc9488a8221f013d
- **105.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ae8e928d4c74720be27d92bcff3cf1d
- **105.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 100aa8ed8ebe4efeac006661b2b5eb7e
- **105.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f104a3810b7b49e29a73eebe57b5497d
- **105.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c148e4f66295460999560cbf457d35cc
- **105.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac8da0750f5f40fba47edd2582701b00
- **105.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30ec121d278a4b6d8932368925db3a9d
- **105.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6329a4051b9341d286e68a094ac103ee
- **106.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e30632bace8447ab564a914b30bcf92
- **106.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 091f39947aac4584b2a3cf73229409f7
- **106.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 315ee546c1e24aaf903bd6c1c7f95653
- **106.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: afdf3e6b57fa4646950c6cf4b6b604b4
- **106.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 155ad0d9f45041ee9603f64c35b0de11
- **106.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 05983276f5054a1998358c6cc63f7226
- **106.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a21964716b99478b9e582b2225942c27
- **106.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 75f98cdd0d4540d996b4b4b7d2e6b4bc
- **106.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d019616c7a4a467b9f816e691dfdc23c
- **106.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eba12e9b40a14723adce886148bda853
- **107.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 21add5a00ab0446d8082692847e237ca
- **107.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2140; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b6430dbb9c5944078d4708937c44384e
- **107.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f396f67439494d298b25a4e9e8a48ce5
- **107.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 46d8a52ee777468d80ca91a856a54e96
- **107.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a5859ff0ad48470ca5d88aad7edfaa8b
- **107.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b89e9c10f1f4482780b12fcb54f9cdbb
- **107.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d3f79482c72449af8cff708a22efe580
- **107.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1cb0735a50b341f8903083b9ca522323
- **107.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 25a90e5830a04e32801af4123ddb052d
- **107.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a1da9656e8f743e1ad4e5516261ae974
- **108.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29c236c7b4b5481092814d959f08a1b3
- **108.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43d681015dbb400c9247a6077e2af7e5
- **108.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2991e690a289475b987d28b62c355f3a
- **108.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b5d65573d67e46f3bb8e3887467c91f7
- **108.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35358a4d507a4b9c9930a20e4ee8423e
- **108.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: da75abcea4bf4652a0a4f1a21450b454
- **108.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f86099713bd348b09e4a6feab418309e
- **108.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5c01b3ec94d8464590de2e5628f7a21a
- **108.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef49c13775d045de9133a70a8c663d92
- **108.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cfba48195cc64a7fae9bf4a3d4d4e22a
- **109.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 82a0b6e9c5f54dc1b2182198cc62c295
- **109.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c7d14e2161064b9f8e40c9340aea4e0f
- **109.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ebbb22c701fd43d7a63c3ca5ac6669fd
- **109.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3befbc8ad70e4dc997dbaa682a9df2a5
- **109.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ddbc0feea6e43769293cc98d7cbadf2
- **109.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 38178fae0bce446293309c7489bcd87d
- **109.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b5519d67cbc49c09f2b8f24c7e7e456
- **109.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bab269a057b14419b2ca20dd9ace9b2f
- **109.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1af9ed8032b4444796557130711329e7
- **109.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d11593722bc74c74b7cd969fad2a6f28
- **110.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1009616cdf6e448eaecfba89505aba92
- **110.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cfe63e11832d46a5bb6c5c3a39eab180
- **110.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: feeb02de400b43d98ea4639ab414dca0
- **110.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9b649d5fc1174303829df04dd32359be
- **110.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1c823b3965584fe99ce0d6a290ed217c
- **110.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 002559693440490bbfc47091f8f70b96
- **110.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9aa15ee890e146e6850cd67efd8c135c
- **110.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3c3a44c9ea3042229207a9e4c5b9c2c8
- **110.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a69a4eee373b4cd9beadda580d9d8f49
- **110.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f1c070cef6114d1fb2a7fe8f035f8adc
- **111.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f1e0f3ad5fc64b5b8c729fd1726e8757
- **111.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cf470f76cb7d41f19c24104147208b21
- **111.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f5fa5ed81e1c4002997c5c02390ec6d5
- **111.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 38da6d0b8d1242e2827c701c5f5ce435
- **111.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a4220d7cd7c24ed7b542e1172533e55c
- **111.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2228; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f4a05e8922ac4458b523b0a7a4f75780
- **111.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cdb372d51dc64866bff8deaf1a0f72d5
- **111.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b547641aeda84a5d9c6e4c978cc4bc80
- **111.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e3736933171640c39a314125f35390fb
- **111.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ae5fa9755fe54a0b8fce4d12938822ec
- **112.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35310a5aaf1948da9b05027ddf67fc21
- **112.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 768e7166ed3642eb963a70ebece4bb9e
- **112.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c19bada2228d4a6d8914f4346b40863c
- **112.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a8dbdce9323d4836864f2a11ae56b65b
- **112.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e6e0de45d2c443282358017e7725f15
- **112.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 326697b76a5f495cae1d07ebdfad3427
- **112.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c10cc295326241878e668f7413bafcdd
- **112.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: af8908f36a3e4d6489c1af522fe0301a
- **112.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7cb1cbe5faa449abd559a92b1f1c2e0
- **112.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bac1b239c84b4ec58fb7fac82e138f03
- **113.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3db7dea4607741f097d0ab105082c33b
- **113.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 46a64fc5a7c349b1b3e43fa92ff50a01
- **113.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b649ed8594f4e9f95ab02baff2269cd
- **113.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1cc622ac13bb41b592a35a0826bc4df3
- **113.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae92814fd2e443ed9e147d88de4f135e
- **113.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e825a8f554524c9aa65a49a187533492
- **113.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe800266e65143a6860a49bd478f77a6
- **113.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ecf0163437640e8a074cdd1b40aeb82
- **113.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 634ac35ef24346298a723611fb63cb04
- **113.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a4db85c427954c3fb7ae15427a8f6ef6
- **114.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03ea63703bc44093ae11531f4455cddd
- **114.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 42e078b9907e405aaff07154986b8726
- **114.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1bce9cbd4a034011ae5f85e904ac0a51
- **114.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d325b0e3268244f1820f353a9d4cc532
- **114.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b2dc99123724f4aa3631dd2393c2a05
- **114.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd036a5c692943aaa8e4a68ac06019df
- **114.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5c525882b4ba472688401b4d3125f116
- **114.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d168553fc9944e2a823123e24bf32404
- **114.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a391c6d9f45b4e46a8791056db5c5015
- **114.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a99638d4e567490c8c9c64be39ecbc22
- **115.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ce025a85244436ea0653e76ba457352
- **115.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2300; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 93c2d15b04fb4d1aa7339e5b7abb7602
- **115.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 392c64c0462548c7999b5c746c12258c
- **115.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92b31dbf495e4810a193ade927b95cdf
- **115.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 941502988b9742fb9d34d2a3d5f42827
- **115.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fb2e98995073475cb8345bc969934e12
- **115.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d1816ac0b2c948d0ab163198b253d0ba
- **115.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5930fc9786034bceaaa181a84acc42ce
- **115.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d2ff12fa1b041b9a8871a9633e72425
- **115.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7d6d45c189e445208f16e128c04db1c5
- **116.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 34e653eda57e40b2ab1f18f8408a6109
- **116.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b340e1d732824daf9c391b19e4e4b496
- **116.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 392b539a96334b5cbb0bbb97fbab8579
- **116.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4c5cbe97914942c7ac3527f66124d16e
- **116.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 61beb571f8bf4834b42e78158ccfcd44
- **116.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 654c3e9afe2c4483806fcf1243d6fcd6
- **116.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ea2e4149d9aa49c8adf18fd0c4dfd4d4
- **116.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a9fdebd1d1b042c1868d012b338fe0be
- **116.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0fbffc0466ba47e1a1aa712c1cc21116
- **116.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0d875a30a30746ae956bf21453616c90
- **117.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 906db4fb2c8b44eabeff131cf72d057c
- **117.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3012addcf7c248069b1cec7564e6f925
- **117.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f33527d99bf6468c876afe5410b3e383
- **117.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 447a1e08397b46e49136b9649f60acaf
- **117.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f900223ec3874b57b42ab5b820973d92
- **117.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f59ff59996c14862b8673edc2edb37b4
- **117.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff820bda8cce49fd84fa62545d278766
- **117.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3cbac45043cb4dc49848b16bf295d112
- **117.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3808f45c2ca643c3b1509eab89a4e1f3
- **117.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a8496158310c472f93ecfdf4eafb7e18
- **118.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 913ab7de921c452f839b5734d9987530
- **118.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 342fc721465144e2afa75c4f88b2dfce
- **118.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8cb0ab6db20d406b98e3490c327386cf
- **118.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 20eeedb402764ab791dded5000dada0e
- **118.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9930e3a7fb354080a174297386fd33dc
- **118.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 822ae60261744899ad7b28b0a995c942
- **118.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f4ce9e1391804fc6bea4ac75e3cdf309
- **118.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 709b61d353c0427fab270f1bec615d66
- **118.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6bbff69624e34e06a1077101d50cdfe3
- **118.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d626737ac5c742c780edae71d292d2f3
- **119.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92dbcc7d6b5f4938ae3a43de9b894ce1
- **119.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2380; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 61b86f6ec79749e4b8548a85a5cd8236
- **119.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0585654e7725413688cb0d4741c7f8c4
- **119.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b061c27cd8774419b1545f5723d30abb
- **119.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1d0b908ea0d4dec96aa95742be6fb40
- **119.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 35877596fcad4c7c930192dcb68775e2
- **119.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 66a200d750114c419e0d4e9465ce1481
- **119.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5029967c50fc468993dc90952fb5a9e3
- **119.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d64f1303175422b8eae9a0924061ef3
- **119.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8915bea2b0f146329ee43a454f1017d5
- **120.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7fa427404514eee8e5b15ea5e36dfd0
- **120.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4368495ff34e420babb7c832f02340fe
- **120.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 987bfb29bc864684866328dc0d776389
- **120.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6d48d908f94c4e838f2c6b43a3dd8f16
- **120.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 08db85c06c8843f4bf75ca58299a7f44
- **120.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f4bb987dad744fab0b577c64061de69
- **120.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b4048e45328473dbc0463248dc23a47
- **120.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 46b1388075954391b93e74446a79e962
- **120.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 791e5575c2114a1aba0c20f008bfa558
- **120.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 06ce3d43a30d430aa569e41c46858568
- **121.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f36d9b2bf61497ea221388f3ac24a51
- **121.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 69c1c358dd40468d9d888d5f37222994
- **121.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62ec362f497f472c87389b9cd6a2ac66
- **121.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: abcc8aa7f0b34c548e64bc31b4db2783
- **121.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74ee489572f44acba9f999abd73d4083
- **121.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 625a56051e3649e89aec31d9d56c2fe3
- **121.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 13a6fe29b52046cea21a6e352a70d050
- **121.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6280d09dd38c41298992e9cd1cf18b7f
- **121.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e50b1f8ff8447a2970eb3021548c407
- **121.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7791712bf36a492c95e822be10c4ceff
- **122.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 61340d0048ac491c83235f55c34ec881
- **122.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 02a2457c3bfd4947b1188555c5bb5acf
- **122.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 012ed22041294490900a866c99dc4287
- **122.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: aa3bdae69e1e4b8ab130af988f6e0a2e
- **122.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 323d86b9aaf146bc84dc29cc1a04e550
- **122.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f8a3729be82c486880f8a5c3b80f29c5
- **122.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb96346aaee8422581464546fb0b0bc5
- **122.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1581c33f676b47e992a0786e7c8da6ae
- **122.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db88f5a5b04d46c0ab8c19f8da1dee4f
- **122.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8aa75c5333640ca96bf5614c52722f4
- **123.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01548b4dbed8473dafb1e59b70728079
- **123.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 05e6bf774c7f4f33827524654e1b779f
- **123.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c508dfe679804e12961d405d2b69990c
- **123.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 14e66e3cfc8e462d9565164e28c872d4
- **123.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 889eb3857df64ea587d7707d462693e6
- **123.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cf6b2b607b7d420baad588e65f91551f
- **123.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa10f48448d8464883ee52c75abbc567
- **123.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 820e045bb1b2449b8b9ed83d998beb14
- **123.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b09330351d9549f489b1d6d7a9d0d880
- **123.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d7e96bfaf4d84629af59b8d327abe8f2
- **124.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5fc1424a865645f0ae5e6b07bd6a20cb
- **124.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f735530804f54a3dbfe593293de7b62c
- **124.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 028af8e6413d4517b0f4cb413843da81
- **124.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b89e24485db74ad0b1a5862bad72535a
- **124.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39115188bed04736a89fedb9fd8dae1c
- **124.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b076c8f50714add8e0b03c713fbc35c
- **124.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45c2f0ddc613452bbe01a9c056c989ad
- **124.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 977abd8699014ab88d7c765301a562c6
- **124.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f740c53d92e54233a333e16ff7b50332
- **124.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b74122413781484c81ac00b8beb6fe19
- **125.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 165adf03edd346f1863991434ea0ba4a
- **125.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b753007fd76d4b808ad2516701264c68
- **125.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8eaee07de2ff4265adbcfc4b958842f8
- **125.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b7e845e619bd4ee293a42fb973c354ec
- **125.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89a541b5734442ccab1e897615f41547
- **125.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b1a0a34bd7164064b75c1ff82545336b
- **125.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0db8a87185364568ae5b81e0bc7071e1
- **125.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa7545b5fd6f469aaab184e467a08de0
- **125.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8448fca73424ce2a1b70e4a37b82583
- **125.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e0c8643bc6f4439da7488005cd9a9886
- **126.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 59462ffcb1144f8db5015c80c0af4000
- **126.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e1c42e229a994dfea4fe4ccee66b255b
- **126.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 290c9a1916fc4ce682d4cc2206e61fe7
- **126.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ea19b50d5c0d43f9a75777c1c7669ca8
- **126.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88b1d17cabe6406e8e476a69d856438f
- **126.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8eb5a54c9fbe4c0bacc41d0c8d2a73f4
- **126.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d0a486e22b03425985ba25003c023f5b
- **126.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8df8bf24ec44477fac9549b0fe2ab3ba
- **126.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 33be3c95687747c5b9fc8c875e7fe534
- **126.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4fdf6c8575ce441ea08391753dc4c434
- **127.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fb6caa33a34942c982378c0ffa828f50
- **127.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2540; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f3d2ceac35fc4823b2a25340a2ab5afb
- **127.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 635cb558af0e495a90ab1e3ac93f0e64
- **127.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b7615f04eb404a8ebb38f5fffd1451aa
- **127.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31b98bbc32e4463a9372adb977679dcc
- **127.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e54bc08bb0b949758f262dcfb4d12bbe
- **127.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ea27fa3918844721882d9c3aa7a752fc
- **127.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 003add526bea4eb1b4216ee43a9a2e9e
- **127.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dadf948a5cb8424a9b1bc328a94675f9
- **127.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 53092b77d19c44a0a2776ab1c1c22d41
- **128.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd83785555304b4da3dd050cc82d82eb
- **128.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 316ed487ec164e8880a11baf64fea171
- **128.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5892e0acf1254b0fb1c856c2dc48c673
- **128.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1114b71201914efd8676f6d37d3e27a7
- **128.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f8f46caafebf47e3b759dfd18d2e6712
- **128.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4bab877acf5247dbb585217fbe4d2a3f
- **128.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e7bbfe84f2d4b828bd1899bb7ce45b1
- **128.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a13b5b0b6cb249809bb3d7e4f25e078f
- **128.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db699d0cbe26485691cd967813b5fb42
- **128.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e15224724fe3428698b642299ea6d741
- **129.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fa702e05485041d687bfc2476941c2ed
- **129.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9fd72d00415a45c5ae52aa88987c8372
- **129.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f679ce8b2b7b4bc29244d33eb9eb7717
- **129.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e86d84d7be74f9c995b7549f1a27d96
- **129.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 569b4846b395416db632f2197b73d31c
- **129.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8dc6f90ea0be40ff8de456c9f2173430
- **129.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a55b5cf7c9b48afbe013c79d204896e
- **129.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e621930261ce4860b313f383504da58b
- **129.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 595032acd0464b41934cceacfdf1dab7
- **129.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a5757ee99a16412e8d9617a99e228716
- **130.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39517e6b5d804cdfb0a6a189e4716138
- **130.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f148e09d7e8b40dd853f5248dcc03344
- **130.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0e925d6c2224435b0183a0d5adfee77
- **130.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3102c90b608e4684bb08e4faac59d3a2
- **130.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 511ecd1cd6da45f8ac2f6c2b589d8f42
- **130.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e1556189b13e45ba90ec08bd1e94c0c8
- **130.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a2028795fbd479fbe082c14bf47baed
- **130.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 29a5191e24bd4b8696581dce56d078ef
- **130.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 89e8d7b45a464304bb416f3240ac34d3
- **130.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d8f399d0ec8c4164b739bb3333afc6d8
- **131.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3eaee68478743c185818c403267eca4
- **131.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f323f9e3228f4313a9d14c2d70f224e6
- **131.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a1f3796d0744ee38f4a1923489e76cf
- **131.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77814fdfca154e7ea44f909c40a8dffe
- **131.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: abf56f1d512845eabd8885f477fe70e4
- **131.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2628; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 513fa1e6e38a447eb97ffb1379be9b2e
- **131.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c58719b6e6a14f888638b2047b117418
- **131.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a603abc13e6e4920bfe929eb3db05f2d
- **131.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31cff0f8d4ec4d8ea4593b3c9c5059a1
- **131.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 20e27bda6f5b4ec0b31c81d3d79369ab
- **132.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ce205819ee2437d97269da843bcef2d
- **132.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03da670d245a4026a721dad4eb05dc90
- **132.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b490f941b2c74c298fc1f1173cc2a0a4
- **132.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 556248da328a424dae34e7af2615acbd
- **132.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c658b123107346fbb694854851878115
- **132.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2cf9dd164f2b41a1af7844777fd6d509
- **132.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b846fa91ea214aa7b73ffea5384586c4
- **132.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 864bd82f705940b2ac00d61aead8c612
- **132.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e0b15076b314838a9046732188571b7
- **132.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 498c08c86e144ddd9cfeb01bf83b3262
- **133.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29d79c186ae649f188a0d16fb218a9fe
- **133.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8cc6195a81924ab8b93c253247761d47
- **133.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4748bf111f7e48e69ed63f5e80456447
- **133.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dfe610620ca64b32b336ce818a374508
- **133.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c9e484dfa69d4d3e96c921f9ac0e9082
- **133.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0465f0efa864441da6f7f2e1e17648f4
- **133.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 905e4487341447b4b8cbacd757d8cccd
- **133.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ab3777ccfb34b628c3604051f31a58c
- **133.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e3304a2041f4640ad9955006331b750
- **133.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 22bd700e74654a0c967d45f5bc5f0955
- **134.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e1712bf5c1841f1845d25d91669fec6
- **134.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c4d9a6fa9d9846d39e9b5a9dcefec70b
- **134.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ea3191499bb45e68aab93aa3c8afe7c
- **134.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 11678f55d1f14fea833502bd955f7bc6
- **134.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 742ab4f199a2402386d03c89c5c77138
- **134.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5dd0f040bdea4eebb0b7ca8d52eceaf5
- **134.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 76c3a92ea80548c4b4b5105f0586aa28
- **134.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 852e55f98ee140fc86f8ea451a63f8f7
- **134.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20567c744ff94e5eab0a37fb5665c73f
- **134.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e711bde60ead4bc58187114dc301df07
- **135.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e9ec2158aee4bf588ac9df608e0b16d
- **135.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 7c1d816a7a8b4b3a9e2f2cf7ad4e5051
- **135.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 48c9c87bc4db421ea4c150e683c9b5d7
- **135.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b98df5bd5152437492495eab8dc160a9
- **135.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6330bb9aa5f24e7e976aa324a0b7daba
- **135.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dc6ab042c0684f74982a5895c224390a
- **135.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 89cd97a72ecc470a9fa1bfc59d4d4f76
- **135.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba593cf2a95e47c7857f5a1dcecc659e
- **135.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 511f714588c54212a702b72eb5ab4fed
- **135.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 027939c600b54231ba501be5240b90f7
- **136.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4dc3dc1c3b6545a7a0ab96d5ec836cdb
- **136.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 40f019dc860a402e8e2082aec1c9bc05
- **136.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d8bc610e43440e4a7dc80b9460aabfb
- **136.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 13a4e438d1794ade9651773eedc9bbf6
- **136.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2621c4f1069140f99dcaaf0df5884b69
- **136.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f63b8b937e0e41e393636b833a891c0c
- **136.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca19144b199a48aa8f1bd4efbbaed968
- **136.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2206030971024f73a84115d71db51ff5
- **136.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27acc32ec51442ca9f8888b27d16522a
- **136.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 48543f74ea9c4ff99f2a479fe3ced63e
- **137.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7c4bb56fcd13486588e700ac4a43e83a
- **137.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b33825ce450a4eaa92779b0a5834a024
- **137.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a64d9f1a43f4154955447a7b134b42f
- **137.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b4153ffa197d433a9adb23164d672982
- **137.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 302f936b9c97456c89b6d4fbb1b2c20d
- **137.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9c07826f131e4475a272e0b25beca5d1
- **137.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1063a525051f4daea9d2eaa1ce3859ac
- **137.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6728fed76ead4403b91a5ffc3db9848f
- **137.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aaf63a9d8124466e9d346a8ac03e7b2c
- **137.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a047dec7a292402ea598427c67bbb98a
- **138.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1710bf07f2ac40e19d794e894e2c6d43
- **138.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a2af33c0f074ed195cadc96dd3798ed
- **138.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c82707670dff4de9af3256756f1f7be9
- **138.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4c19f3c19f8641b09c689393568bbb9f
- **138.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c91627c4a40844d595c4c41ccc4afeae
- **138.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7272edc7bd2456b87d0e032c98cdc18
- **138.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a82697ed4ff841e1869b1fcf26c6009b
- **138.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 22cd489cf8254e4aa6b22376354297fd
- **138.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 707544e3d836436294a695e17c0da8a2
- **138.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 70b585b35a064aa6934891a236092af3
- **139.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ce1a4be9cad49798b80fb33b8116f1f
- **139.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2780; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 1d488939ea6d4eb2896b3f2fa91e5082
- **139.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5dba631a4ff41f8a157163baf8a0086
- **139.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 54e4c46320c74793bb4d1b566fa054f4
- **139.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24e27ff0d030480da9be1f1563c04381
- **139.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 631cec6c4b1d4ad6bcb6f1bdf86c5dcd
- **139.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a593c5e92aae413baa0f591b3a6ab343
- **139.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e275e4a9188a4fe2b58ffa0120b8827e
- **139.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c12897bd86d4575933d8d6516e50154
- **139.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9434f84ce7a645b5a5badb08189307b7
- **140.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1663720dcc54ca7b0b76d7219859d07
- **140.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9bdff749664f4d20a28336302207e17f
- **140.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48226f1fd68f4a68a914d1b4ed6d1579
- **140.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b4ac71978cc84343b81707df5879932d
- **140.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 901ec6c434b24a79b91d565591ebc851
- **140.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e9ca9b3078b441c6a68a50cc50e009fd
- **140.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9343e8cafd714f67883214cef78d120a
- **140.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 40c9f296a56a43debe87d56ce477ff70
- **140.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9c1317b8f71474a9a84bed853e918fb
- **140.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 06e94609509f4ca5b2b83d37ea6cf408
- **141.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc0b831fa08340fdad2c45453046ac7c
- **141.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d34143480e7344ccabbb38ee6bbbbc6d
- **141.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 682d77ca70c144078291d53131759502
- **141.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92bca0f89bf343039ca6700ca11364cb
- **141.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c2b170c4eec4fdeab7d4a24fe29d956
- **141.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 59a817070eb144cbb316c6a1e69ca76f
- **141.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac6aa04d2a3b4a1ea07ff2377afbcf8d
- **141.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: abf977daceaf46b69e386111b20cf6c3
- **141.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac3652ed421c40c29601680bf274c7c3
- **141.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 40497067d7334f3491459c319d199528
- **142.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ca4dc17699b94982922efdb65228c748
- **142.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce9037891f7d43c397d5a2b7b42d0bef
- **142.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a76a6b0669c434b8e909614b4bf2b63
- **142.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1b2f02728ce34a158eb9493a22722a60
- **142.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dccdc6e8fdb4458eb8db6ea4474630ff
- **142.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b6fc93089f574e4183bfc1e16cbb5abd
- **142.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75a4ac7c3f6d4c0289e5356bc6a1f18d
- **142.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 503380604d8042aebd96571407fbcb39
- **142.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 218353ef422b4f4caf6aab87031c1c5a
- **142.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7840126941934fd4939eff77edd7003f
- **143.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2288f2f5117143d485810fa06bd5ea8c
- **143.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2860; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f74be7e6e08441dd896be95cb622ea47
- **143.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3fbcfd1de6904a0b97c2ba181ad85881
- **143.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 180aada3aa1f444db22c1871062138f8
- **143.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1af503ca3d5c400f967aedd2191213c2
- **143.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 24611f74831b469dbe2d2df0ebf19440
- **143.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 751102f74f384296823778d2a62c4705
- **143.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1052c2eb46245d3b5d184cb6d30749a
- **143.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f800ef2f15f84319914a0df9f7f0011a
- **143.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d4eb806b9c6f4c90b5d5422732ac33f7
- **144.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a600f71c4fd4f749c80c8b66a014ba0
- **144.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9811f1678cb44e77ad33e9868a890e83
- **144.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a32be125b3be4012b710fcb9de586836
- **144.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0f7267541e324e05a78e0a230816049d
- **144.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7dabc80f4e5c4016a1e46262e5bc1040
- **144.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc5d1b192e264661ab30f061bc7b609e
- **144.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1515be96dce4f99b397c6bd59ab587d
- **144.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6fae82ee16f24bceaec96e971f834422
- **144.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e87a188f44f64af48668854c7e1b9f6c
- **144.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6f3b8e081b694c809bc4381c1541d0b6
- **145.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a7255023ea2a4651b81088b59153358b
- **145.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 47e8b10b78ad4429b7915235a6b348e8
- **145.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9db205649b90410b9bc4baf977c078b5
- **145.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6cbd75bb0f7740fcbd6884834709d2c7
- **145.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ea4bfddc87c549f09f8e93c5fe57fef8
- **145.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 71918d51a5734620ac7c0b36dcf84363
- **145.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 267e443aad2746cd8f8cdd5131e20b09
- **145.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7969e1f4f54b4adfabfc8179a42244e0
- **145.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa2a3894e11e4ce393865d538dc94387
- **145.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7ef375ad406c432ab8462b994e4a9507
- **146.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: baedbd447f9a406aa3b442907aca3125
- **146.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cf38cf38d1e3488599c807b0a8ab0d3d
- **146.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 72276385b28042dc899361ac886f758a
- **146.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0e91826470c04c188d7f10d70c84bc27
- **146.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 797ad932b86d4555a2d15466b3261632
- **146.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4d3fc039cb4a443cb7a510a7aba3e1e2
- **146.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e53ec04c3d54a14b354c87f7ebfbf30
- **146.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e336f5e2be894743925b10d14eb6b30b
- **146.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d973de0a7cb4c5cb6fe1f247e5ea583
- **146.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a80d368078a34680b216411b87e2d6a5
- **147.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3ffea62084df4c559a9f2dc13a733dbd
- **147.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2940; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 47c7be0e4236441592943ab11d61d344
- **147.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2861b9bd1138418d8b6f6f80b3fc5dec
- **147.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5fa78ebe1d8345b09ca76eae9b165d6a
- **147.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7f3c73ffd66246e29197d634c0f79a1d
- **147.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f0318918b98b4bf8844903d03fb41575
- **147.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a410ca49c5a04ce2a877b048f68de922
- **147.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eb60cb6f74ce418a86e553b63dab488e
- **147.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b14ee8057e524a8081476074b55c8c40
- **147.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 12bfc84758ab4be9837616b6caaa4a88
- **148.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c02d881cca9541b39ab3e699217f9d46
- **148.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eafe818398134c6da4a67bd858fa6a19
- **148.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c307400995c45f6a4c4bb58f8dd614c
- **148.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1ecb1f7075004137b731106f78038fd3
- **148.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee76ca59d7594d51af75f79de8094987
- **148.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3255f5e38b9b442e8ca223d16b153da8
- **148.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d0323ecf12f45eeb716786cca0f9467
- **148.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 49fdb975fe53434ba2b0994dace79075
- **148.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6267ffb6aff046199bf12c84b1f86bcf
- **148.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eee0ea35f4a34aada3d02e561858c570
- **149.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2406a3d8a38d47ceb083d7e5046789e8
- **149.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 040722c1d2b84b74ae92795f3e928689
- **149.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c85bfa9162740d2bfc7bbfefe33ade3
- **149.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ff9cb7f49ec41b09ec0aaf64c94a438
- **149.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c29bc55380e843e2b1878048d0a1c308
- **149.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5b02f8666bf74490a60547f8a4cb712a
- **149.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9bd9b253bbbf485e9e24beb6c26821f3
- **149.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2dc8a7e8ed134159b59e958959f5655d
- **149.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ced76ba69e26424681944298f8f177e6
- **149.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 86cacea25fe14a029b7121a28f0ee63c
- **150.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e8f56dd0cf245fdae7e7663da82645a
- **150.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5bdf2f67b53f4dc58db5c27baae7ec71
- **150.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1a25ba3bb7c433292f6929fdcae7b50
- **150.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3004; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 27fc0c88c2754b98a3d531aacc183712
- **150.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 735fc9df6ec94ed9b13f3ffeef1f6c54
- **150.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a496273f7f94eb78bde67e7c022ad0e
- **150.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e530b58083f42abbbece206108d1340
- **150.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dd7e2a16cb854f4597f545bc2f0b1180
- **150.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12c5078ceb354865a9d33bbea2ea36fd
- **150.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1524ba12c82741b0ab8fbc84dac960a8
- **151.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e21ae3d4f33f474ebb0744f815f0a314
- **151.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ab9dc8e40de640209b326616c5ef1b07
- **151.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72ce8db6dc2847999527bb6d9422e11c
- **151.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 80eca32d42e14d909bcbbdf7c926d13b
- **151.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 52987f7986b04199913fbd9c1e676e6d
- **151.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3028; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 38c624db2e7645728e4f499fa9e8939d
- **151.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d56b0a923b6e42e395b532be353f5584
- **151.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c22919b8bf1245a7a5a2b7b08e1e38b8
- **151.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92dd60a16d6e40e3a5d02072bcca36a6
- **151.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a5dd481ef7e64780bcb46b799795431c
- **152.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 96348894210a4d728a32db33a71d8b8d
- **152.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd3e920ab83b40f5941f414149b7324e
- **152.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e52f54cfe53e46349eda8824a0c236b9
- **152.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 19196e54504b40f399ca5ddb50d96e23
- **152.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6062e4d9fee4716a55797aeacdd2852
- **152.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f830f949ab694c11960a3e01c0d621e8
- **152.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71aa9b2401d048f79676c71f55953b87
- **152.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3052; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f51269e7fcec4baf921bf07053b216ab
- **152.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ba819272a1142b28d1b98cdc0d8f368
- **152.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 438987ea693f428bbda4ad6b005a3b5b
- **153.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a10c0ae5540f41a29d3c205e01cc0bc5
- **153.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c266cd1c08674f8cbe4a7f5b620951f4
- **153.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0210d0e2432f4392b1894fbe02cb43a2
- **153.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5cc9e71446ba4f80b5d33fb34e5e691f
- **153.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca34327e6e334d91994810e0fe59b3fd
- **153.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cd6c30c7fc4b46b782576d048690d1c3
- **153.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27ed120cd19147bbb63d0ee444fb5cfa
- **153.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5dab9087fe543668b6eb333eef681e1
- **153.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0cf1ccd4232419fb1b07c6a7752e379
- **153.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3076; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7eaf73c784e7469f839130d2893cd223
- **154.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e32ebd7988014a919fc70665c4ed38eb
- **154.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d4bc66f813b14bdba81d67a6a528ee32
- **154.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a22fe8d95b9b41aca1a7ea80a30e0047
- **154.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fdab5582ed144427a27eff27d1fc0c60
- **154.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0286f5691522476f9caf565093fb40c5
- **154.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c47eea072d442b69b4d85ad46366069
- **154.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 808402065027436f8a33fd41751c95b2
- **154.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e9e17b14be1e4efbb2ccade9eb331001
- **154.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 09d7c7a6e841449a82721d9e5d77d561
- **154.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d836d4a8bb349248ec9d892e515fa6c
- **155.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 70b0bb9cfa2d463eb94c277406deea87
- **155.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3100; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 4c89e0724c814bfa994126cedc52c34c
- **155.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 657079b042c54053ab28c1d53a380e8f
- **155.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: df1ff1882250456994c0a013d170e732
- **155.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d06fd1c1e3044f5285f5bdb25c447854
- **155.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fb87a70b146946798f50e07af47290e0
- **155.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 395152f35d404b9693c13f1206518761
- **155.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 04d98ca0aa1a4ddd9aa3a2d8b421397b
- **155.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 798419010a3c412888fe8cf279320439
- **155.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ad68cd6a71974149b48db4bbf127005c
- **156.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bdf72a7e303c4c6ab7e97134fd4136b2
- **156.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e1a861b212e34bd0b59f06fd82a74569
- **156.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe2120cb76a843448990aa509c2a71cb
- **156.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 983bb43b9258415da0d06921383bb4c8
- **156.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 218309ea98a348df960bc638a6706fc7
- **156.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b18c8b4cfe774543a6d44becf61e7aea
- **156.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 85504808620f4f79a15662e1cca188c6
- **156.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 641fc77cb8ab4fa38d19fe86e9dbbe26
- **156.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb1a4ff9837440f785dd3e46d8569ab0
- **156.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0458b85d344045c6ba8a5ad5d59faed7
- **157.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d572975b27ad4ff18116d85cb925edc8
- **157.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 463696c78b5643edbfc4b51d048f62a0
- **157.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69a7746e9ba04e3ba75f7bc4a36dbcf4
- **157.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1d945627d4ca476c8b816b985055296e
- **157.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8cc6e6ebd7f04b96906c0b11cf96f63f
- **157.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d1d9deb69da24e578086fba73fca016a
- **157.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 055fc9ab4cb24c689713acfb3d9ff924
- **157.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3786d146c8ea4414916128f6bf935fa3
- **157.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e9091b3b20bf4551957cb42512cdd8f5
- **157.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 518248422cb64e25bcb20479ae9d6646
- **158.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e4a937173dde43faa10d25491cf1ddb2
- **158.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f35eef1ab38949d9b404f7f878a01852
- **158.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 07c330d58def4d8eac93cf2b8a789727
- **158.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 91a131953d6a4e6ea9bcc30de38f18b7
- **158.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bce3a93d327a4f67ab5c82d8527c3e4d
- **158.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d32524e0e16f42c896eeb7c7e5aaa8d0
- **158.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9be2dc74909b45bc96abc378a141c2ef
- **158.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 94581b37c3a14033a1d098cd731d3240
- **158.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd10892095c04337bbf3c1b56c3405e1
- **158.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0ae5eb3f9ef848c3a6709be17432937b
- **159.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2729920f87848b99b7438007406b62e
- **159.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3180; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: d1f5ef7f6f1d4169b0a3e035abe11e5f
- **159.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9cc0734671f422d9154fce393b66d8b
- **159.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f97719246aac43189986096bdca78cab
- **159.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28366fa985604584bc9bd7162e33c4c2
- **159.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1142901142e04c02bd31d69b71481082
- **159.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7962abd7558841e180697506397ed93b
- **159.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a01424c6992c4a6997c8559957d5472a
- **159.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 623dd5f5a6f44e78984c5e2b9aebce4f
- **159.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f83d985f9edf45fbaa1b3e1b9b1016dd
- **160.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76397b4240d347c1a9a5dd34a516e534
- **160.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 470468ec5e654bb692b66fd57fb84bbf
- **160.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3de5f9cb23ac43eda2536ae0cc977cdb
- **160.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8a5445b05f2d44a6ace83fa71f1db50f
- **160.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 830adf98bd9d481aaac22c3a8142c9ff
- **160.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 25e731a78fe74eb1b81706674f162ea5
- **160.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 065a7dac436d472688aa05fbac46c3be
- **160.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f0e1e8a1723849cdaf5ca712f958b948
- **160.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49a48014423043abb0007b52b3f864c4
- **160.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5d96dd4c2bf14ff1b9bbed1dd0aba683
- **161.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 46e2b21f0a3446ce8ea46c567075267c
- **161.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dc4e8308b60540da9483b934854f8b75
- **161.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63dc2df320cc4d5f89ed05d7762caff7
- **161.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d88fae6000d48358bccb702e2b1a866
- **161.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d19bea47bb744fc9b70a526d0497c44e
- **161.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 06f2c7823f8c4ec5873a6135a9534c17
- **161.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a058d37292f489c81e92f42875a1d2c
- **161.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 67fe3f4f56d94264bd8f5ebb3ab51964
- **161.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0029a848302446879291b16acda75137
- **161.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4a3ff0abdf244e4fa00ebdf9c80a1014
- **162.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 905864f1df6448448cda3f96ad067066
- **162.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 49f9ce57a5ae4936a54e9145066c9047
- **162.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eac3b98b68064fc38897a2799eaadce2
- **162.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 17ec497af97f4d20a45aadcb44599f4a
- **162.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3dda30057c494c69a8600b62a060c274
- **162.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc1a5ccb5db042e2b044473200500b20
- **162.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0b73ef37a5c4e908bf38986390b64fd
- **162.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b058678030b34afba51ded657042708d
- **162.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8636448fad864413a56d8f00f7bf4147
- **162.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9b64bd7cade2470c847bbe40954250d5
- **163.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4aae77c1c14a4b35836698355f9f64eb
- **163.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3260; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 4c794415352d4d908df9d7cff89c5a58
- **163.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c5175cda97ed4411a80072ac5cc12cd0
- **163.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1d2c26d17f845f79d7a243b83decaf6
- **163.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fbfc054cf55d44f5a0e8cca8fb15c13d
- **163.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: bb5ec832168c40669891d93357402091
- **163.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 44ea7f1132074393adac2eb0c7193c7c
- **163.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f9ab246a4f2c438782a7be586dc18ac5
- **163.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 15014bcb321240edb59c980eabbad1e5
- **163.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7d392bf421c84641848e25ae3de0e0e0
- **164.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 299f3f6ce5744567a27fd6523cc29a16
- **164.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ab57f422f174a289479cfc227af7a64
- **164.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6238dd8878a457c9d0778c55712d99b
- **164.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3c7059c8b3ae47c78f056bc25a948700
- **164.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ecef04184d04b6fbf419332645297ea
- **164.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 45ab9ba31f494c3ca9983833b82b5cde
- **164.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a973712d7fa4adeb36facbd55f12313
- **164.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a495a21f7d6043b8b3fbfadbe0d96cb6
- **164.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 888a124f0d61472fba7e0a36dc195867
- **164.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4172126d0f9f49ada74ddc39bb0a0e2e
- **165.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0787727aa5dd470b86a2c10381664603
- **165.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4e2d0b6e9c574a559edac0e6d98ad194
- **165.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d67d295cd9a64e3ba76e8fbcfa71b6a5
- **165.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 064db48e2d8c4455b033ece7794927d7
- **165.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 836c3783843c4fc18b5d0d3c81881747
- **165.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: bfb9fd44023948369613d1bc20db670e
- **165.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b6a0ca7f995a4cd8a5d7c87466b5e3e0
- **165.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0b9e4270fc0a46478a34fcadd269fd78
- **165.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d4e156715a4418aad4d65b7471989fb
- **165.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 30f8f99303544db484f1eb60532bb354
- **166.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0203da6c6b694d6c8fbaa784602e98e5
- **166.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1556e69912fb4d70a82669eda10d7507
- **166.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 320ee75218114557aa5f5d03244a5d55
- **166.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 86d733a9007845a883856c0c3593bb40
- **166.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b42a89b74c346eea1118c4725731404
- **166.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 639978662c074c929a772dcca13a0c8e
- **166.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b231371e11de4fefa7e3d47d16bbcd53
- **166.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0f7dda06eeab4db7921c787274d1163d
- **166.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5fb0691f10504ce6b25c8c702621f32c
- **166.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7f6d45036cdf4a489a095877b0abd918
- **167.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e3d98ab29055466caf4368e08a73d2cb
- **167.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3340; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 90c1459d1cec4b7f80509c3f577d8af9
- **167.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 379ab539507d4192b81869c7c4aa4495
- **167.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be048ac564424c2aa6f1249fd52d407c
- **167.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30b7c9eb71fe42c98eb483edaeda0f53
- **167.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9b9080a0280f4605a6c4ba9f0fe5328b
- **167.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f232e565c4144c37b5cd347f31a6bf96
- **167.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 975fe06f1c0b4579bd362e7556299089
- **167.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6788edcbd1ce4d098d84f12ce9658534
- **167.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dab6db3ee36948719153f7bf6995456b
- **168.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74666fc0f0ee4674a664c67fda040457
- **168.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93162f674d6b47ce85b09be82681df27
- **168.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 662b2a5d6d984280895822a7cbf43912
- **168.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6df01c9fd5654735afbcf7db176f3337
- **168.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38de59b2d13e4076902b1e97c6bfa4d2
- **168.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 934adacf2bca47edbf01d64fd3f8003b
- **168.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e28b07b0405649a28853b92d5c5d09fe
- **168.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a040c7dbc38d43bd8ad2c4d6e2f8fd54
- **168.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a5a036450f24ab78eeed67961b257a0
- **168.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9690805af2c4e21943b00bf7535a45f
- **169.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f53cccb83c2e4f55a3e2326070054e9a
- **169.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 25a498b7b6c549018b6bd9162a947977
- **169.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9aae7ff9be3242ff8eb49b8b52f23b07
- **169.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 98867f46450f4b488ebdb1df08332787
- **169.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1ef5e8c61894a9e8da0d5f2c7b754ee
- **169.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b49bcb202d444014ba023958f1992bc0
- **169.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc5771deb13a46f29258dfeb62eb0663
- **169.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30458f3c600f4f2fa94741838d64e47c
- **169.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 504950273d5b4b62beb7449a05bf4808
- **169.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fccf13bdc4ed4917bd031cbc4ab48f08
- **170.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26f5515e4f7f4880972738e8e2e71945
- **170.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 37179034e28a47c0b31d9b0ed494fbcd
- **170.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94e8a8692b014e0ba937f3e30e186fc6
- **170.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ec65311ccd434735bb84fc4a6089ebfe
- **170.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d08739e45ac648808ac322c3964f297d
- **170.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9bbee570b72b4184b79667d34318e28d
- **170.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b76daa88c3b4162bcfe40dbb4df64df
- **170.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d07af8c3c3634c6d96b13ee7fb983e83
- **170.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 917bb63d2e9e401caf6227619e8c0499
- **170.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b7fca859f7ff46aea3430f5a1840f470
- **171.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d839c9c7f4214d8cb8d80b8c0e69c66c
- **171.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7db1299bb0d24220bc09e00bd6e7d0b5
- **171.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90642e29bbb149d7b55ceed9cf8ac3e2
- **171.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a0ad4c9e2eb945928d7055982b4b19ad
- **171.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7f6fdd158114453daa6639fc59a0c74f
- **171.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3428; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 5645db6d8eda4b5fa0bc401506823a80
- **171.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 00d433b69e9043559fb739362b8ac0e5
- **171.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 681d610abe174bbe806aa23270e4f83b
- **171.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe46294eb8ac41ebbf015be43189cabe
- **171.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8b8b6cf01ec546ecbede2d04b23cb09f
- **172.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3402c05821ae4ddc8af5956a0aa89021
- **172.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b822d3f34cf041f99927ebfc5ab9343d
- **172.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e43d24b4cf74b5d8008f6ca0337917e
- **172.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 058ba05688504657afbc3ebe614fccaa
- **172.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21799090d69b41f7bad0fecf702495d6
- **172.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0577e7d6f7b4473dbbf3c08115bc38c2
- **172.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f75eb31ec2f429bad0f4adbd5efb816
- **172.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 05062ac0ff5e4578966e491a9ab17597
- **172.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 752e5e0a8fb34fc9b4e771555c7a1ad3
- **172.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1c210abe3314eee88fbedc0366b7359
- **173.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be56a7049bbd4004a4be10d8e1d57dcf
- **173.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 41f19726f79c4ec7b15b6d85c900cbd9
- **173.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2500e529cde24977a2f0e9c90c545487
- **173.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 903a9d212b1540ddb6f3eced1a28e3e3
- **173.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71349cb2e9c34fc7880115ebe29ccf85
- **173.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ff6a93a592554645bef868303513bcf3
- **173.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ddc464c6cad746c79febc21b78e79390
- **173.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4d217c96bf3345e7a2ff341ba0c434fe
- **173.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0486dfc22cc84331af12051137110dab
- **173.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0dee11ef87e54338b4615c8f35c3b17c
- **174.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1fa104231e9a4ad095be07584c472d73
- **174.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1312bd8f02184a7883fddee6ee759f8d
- **174.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 931ec5ce951947fe92e82ee982711829
- **174.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ff1cae59280c4d809fee15822e2042f8
- **174.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74d8178b76514546988a6328e6e7ab1f
- **174.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb3d70c5cfd448f5b7d838bbd9ab2a0d
- **174.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86e07070edb64cf9b4d01554cbb77a15
- **174.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 113e5d66f676478d914eb24c56b7d496
- **174.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 610e31d7450b4d19a4778d656a64f6ea
- **174.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 625397ae3cab40ef92043ae60a40498a
- **175.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bf2799d9a8fa41ec9ec383dab9fa1c68
- **175.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3500; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: d4bbcc30eba84338ae16242a826f5481
- **175.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b14d09e2c98f4c118b3324815eb55989
- **175.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c0617d022124b5fb91d3f60ed1ce57d
- **175.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bec5c86f54eb4f07a796e262ebf07768
- **175.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c1c6e020f4d74d5abea0ff7f41c78f5c
- **175.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b25238483114ec5bcdb208ad2842ef3
- **175.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b40cb675218249f3b163361b890ed1fd
- **175.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b7827c916f6b4ad7baf6767f934634e0
- **175.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: be8c98073aad4f96a2b55524c359b463
- **176.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 007e3e3358c240149d21cfdec0be7b35
- **176.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 018650dfef3941649bf46e4572a2d619
- **176.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 977392a2ac444edfa432eca177590ba7
- **176.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c0bb54b0984746788a453bf6fcf9ea73
- **176.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff2cdcdb01ba4d3db56155da3ed29e49
- **176.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7a3abd0a924f44d8931160b716307485
- **176.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f66ead8b0a943c5bda9d989ccfd711c
- **176.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 70d76a0fd40548f988c9db333215d501
- **176.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9dfc6a7384574331bc6ad74488edbd7f
- **176.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca5b7c572a06427784cf997ec368a2b0
- **177.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74c09d539f5d4bc69b427efaa332364c
- **177.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4038b5bd8188443c992c8eb036b1df21
- **177.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36bc8102925742a28a2de856eedff018
- **177.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86be25c0576447e0bbef388bf2b588c0
- **177.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bba9cc44723c4608a7d19fb3d87728c3
- **177.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 30f209f77bc54d09ae49ef529d83efcf
- **177.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c050370ddcfe4435a555af104eb4358c
- **177.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 38e9a00626f74b0c96b8f58c84ba6a7a
- **177.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a4083582a354298889782a3d0916442
- **177.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b4c11ab028be4bcf93548c67ce37aab9
- **178.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78aea86cc8844fc49a2bb1a6456761d6
- **178.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a3c86f23d664353b48fbef51cbc85c0
- **178.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7bbc72024c004c0db60952cdc2df436c
- **178.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4c9a4e928d254a148eae47f89effa811
- **178.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 84dff19596784efbbb10e34d49ab652e
- **178.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce6e6689bb8c4edcb1d8810d6e24a0fa
- **178.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 26979afb5b54497eb877aa9d6b3b5ee5
- **178.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6dd1efdf21084efa812a587feea66ffe
- **178.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5bde79b7155e46809cd80a2315137564
- **178.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a51962e9d33f425584b694985e031914
- **179.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e929be4ee2343d5aae5e7d8ebaea7d0
- **179.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3580; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 64103b09c5d54d8d882d2a38e9dbbd1e
- **179.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c333210744654b23a46747f87e6afefb
- **179.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac5e71592c88466abbbdf32cdd75bbc6
- **179.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: abd67b539af043959c1dfcc4804acd2f
- **179.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: feabffb39c8d473ba6bad8d49ae8a8cb
- **179.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c94cda3e41043ee81c4e4bda4268b9c
- **179.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 94edc23b318343dc9f6e90741aeb0e17
- **179.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 999920b995ef43f6bba94213fcb900f4
- **179.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8d7543ab693f425ba6dfd1358343d52b
- **180.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b1c0a07983614416846f9822c2b586fe
- **180.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b019ae56800948368a8338e0e941d2ca
- **180.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 863788be6984492aa08bbd5ffe219633
- **180.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 03323f1956d84191972697953dc2ea6e
- **180.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ecb3ef8a850e4215b1c180d145f8b005
- **180.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e933a21bb21c4f85a49fe3128c58df57
- **180.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04dfc8a451554a23aa14ebfb13e67f1c
- **180.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3a6b4349e160491b81c8bcca4766e8e6
- **180.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 242c012556904a11bdcd56b55c43e3c2
- **180.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4da4066eb5df41b29eac91ac4e357119
- **181.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b46f3ad81cf42fd82da3c01c041ba00
- **181.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1abca1b0bd564b4abc36893b1c44781b
- **181.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f10eede01af04796aadedb755ae5d6d1
- **181.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f8f2ad6a0ae4291a697b597ba3d9df7
- **181.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 285c110915bb47169b1a8d007b4aec39
- **181.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c5eb03617dac426c94386fb4f68d5902
- **181.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8fbd8931cb04480984c2b24a61346d00
- **181.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d68fe956099d47628baf9576ef1e7456
- **181.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f2b90427cfe48fdaa1c040af4822e52
- **181.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a28f7a30ec634789a307d36e0ddbdec5
- **182.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d78f376868745298fb62d0ae8a02f31
- **182.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a068d43c428243278e0fb884d8cccc8c
- **182.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce6a71a48fcd4a65a56dfb6eed87bafe
- **182.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6519d3e388104a0386bb5496db884dd4
- **182.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4195cd0a34446a8a8581f2cd0a5d453
- **182.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eda03d5e14a349c9b966620fd959399b
- **182.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8cd7db5548ee40088a59e39387574890
- **182.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0cc06f26667e427bbadc1ac57c9ef946
- **182.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ae8c9b984abd44fb8ad43eb6ee1b5b43
- **182.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b98c23e3d2a346f496e69ee08c00d80b
- **183.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e0ae9ec477de47768b9808310917488f
- **183.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3660; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f2aa56fb863b42f8899d4a9b01bc6881
- **183.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 342bf7a26799403488d12dc163030e10
- **183.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 547f45e58a44421b9fedfd1f29c33151
- **183.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1d150ff404440edb92b93e4af6ef95a
- **183.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3ea887b749cb4457843dd313a059c820
- **183.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6666c62dbc6a40dc81aee62e1de07c84
- **183.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c0753bc635134bdea06d5e5a17a98887
- **183.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ae393e62fd049d78a08c149bad35d7b
- **183.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e7f47398f52540039bba2ad6455fd642
- **184.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 984981432ebd457ca239c09cd07d7f57
- **184.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2d845a2b4924c8f90f06988e3d1de05
- **184.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e6d36b229fb4fcca9236714324ffb3d
- **184.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d7e9671014f94adbb4d810eb90690e7d
- **184.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d39094097311483e93c299726feba498
- **184.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03a78b7a3f814d64a95e155ab166d600
- **184.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6789de5952e745259a55c4e4af3c0c02
- **184.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3dad967c00774f048fab53de1bfce7f2
- **184.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6755ae14a1924c0c8504fd4a65ccbf63
- **184.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0c25928734b4dc9aa9d0e7134a25f16
- **185.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ce7e04d7fd3401fb5bf8491c584fb40
- **185.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8f170e03277f4d3cbedc5155ca2bb078
- **185.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e79fc66e13bf4f758eeffb0cef68212f
- **185.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43a29ade336c4448860121038721747c
- **185.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1c64420258ee4b2e89265dca8c5afc0f
- **185.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 07de346905284179b26e6ca2dbce5224
- **185.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 469cc0cadc574ba99d879d8ac50a0119
- **185.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f32372de0d6e469996397f43d791be70
- **185.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6902feac592f44b99278fcc066923fc2
- **185.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4eec95c3aae34c91b395f4857330cb30
- **186.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36f7ed4aedb448619d892a04f02ac2cf
- **186.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d009b6445dc4495cb7abc269765ab1ea
- **186.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a032aae9a38e49888d9db531c4cd3bd2
- **186.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 614f1cb36a994eb683004dc8f47bbcb6
- **186.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b9e6a9eb63b34dd7842d45172b368ea4
- **186.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 996a5fb3450c405b98dd52c55c178403
- **186.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8b6e59eb3e054102b3e6f4c646ff8ad2
- **186.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6587486b328c41e49caef7b72bed82a0
- **186.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c66ff5df4b1480fb42fa9ed34114edc
- **186.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 988a218d320d4c92b31c03b220144aa4
- **187.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2c82fded9b946fb9546fa05325f4994
- **187.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3740; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 07830ced0c1d4e2d89bbf13e1c788e62
- **187.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 312a053c2f774e0286ab2ce0c3b28283
- **187.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be3dca3e925f432090204837fa1ef656
- **187.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5767b1f54aa549c9b085550a6207109c
- **187.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5f127c9680f54fd391c7d2da21aa9265
- **187.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e09d300ffa34bd68e05fbd93b17ce2e
- **187.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b93c595af754146a42c84dae7a38eb9
- **187.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 777add3c75c54fb2a82dac80f88a9dc4
- **187.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 578f211a98c7457b9442ca17ada83775
- **188.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c6bfb086b13642fb8ae94777ddbc4249
- **188.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a64e55ea7db4496871978e4442587ec
- **188.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ee63199397142bebfe5391077b1ed0f
- **188.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 465a3e72ed934201b7c5f7e19a205902
- **188.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5db4177680df4f9c9f733f61a1a3f688
- **188.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39474da44dbb49058d368eae9df51e75
- **188.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 26393cd282914c7aba86ad028b4192f6
- **188.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4b769fb601104bbca09ce43d4645219b
- **188.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62e48474f33948999ad7d2f2dc147cf1
- **188.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f81047c03eb48558dd0de45e22a0b52
- **189.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b094abd63dda4944828810f8aea4163d
- **189.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 94199115eabc4a09b939771e318e283d
- **189.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62cbfd67f0d84989adfb59bb98db41d4
- **189.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9549f79ac024fae9ffa19ee34024a14
- **189.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29c468d4cbee4426a9cdb29ab2aa3de6
- **189.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2a8dc89733f94f7e98a3171f86e7f1c8
- **189.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65eb55e674f24c1ea70ec282f0ce1580
- **189.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72fad211cb5f42888e4b4e4d154a40b3
- **189.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8498956684a845a4b17b07b0072cbc5e
- **189.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f3bda773486e4f42ae4734441726f385
- **190.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc1f9cfcea4f4d7c8b4f1b618244a2e9
- **190.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 55400b37129e474697eff14febf6bc5e
- **190.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a454493ae43442f92fd0d3dc289c3f2
- **190.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ab761b5932e94834921dc9ac53612dec
- **190.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c6a35acb8f14723b1f26e2fb719a85b
- **190.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e81ed93ff7304ed9b2c50ab488fa0490
- **190.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 56319ca2b3874a47bd7589fb2c67c07a
- **190.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a675d634c777448bae107ef0a2910db0
- **190.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0de4349409904a65a20d9b711d846567
- **190.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2a134d55b964f34a307ebd598a72fbd
- **191.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe0cf4f49fd04e42a77cdd8613cd0be8
- **191.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7e377f504d1842d8a2856bfe5cd7720f
- **191.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c165337b9dab4a5b879a57bd2b580924
- **191.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13de9c49f2c44e04bf6b2ed9dafdf7ae
- **191.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 230a531b3b914b7fa2f915669a80b596
- **191.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3828; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 659541a6f94b48d09ce3e1fbfd01e57d
- **191.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f08dc7851fb4dcc9f8f1ca1e1062b47
- **191.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 28c45358735148118776cb8fc829581c
- **191.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 746cd67694e94c8fbd58fee0a53ac8f3
- **191.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e1f61fe8c3da4c108a719149b83919a1
- **192.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e600558d22343708f1d4986b5ac6cc9
- **192.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 648ed611aac048e7bd969171af9d8b92
- **192.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e13b3c0833eb4b9bbd5d7ef684d2410b
- **192.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 799b2c6bdb78469d9a9df40f8a848338
- **192.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d464d964c2494066bb115af67fb2c996
- **192.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30d7736b734244a59688afc3b29639c7
- **192.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71c8799ce2714c8982a124007a6e97b4
- **192.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 59bcf512887f49ad960e516c52971685
- **192.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63ab085fe94b459ead93b49242908ef1
- **192.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0d8ff33556441dc9d6d993ed6d761ca
- **193.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb95c98b631e458192a324c236beae00
- **193.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f77a719cc6714833b85602dbd962f284
- **193.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 43f9d7c3de644080a458cec6fea95dc1
- **193.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7668d2959cac4ebfbd09950e66cf1214
- **193.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1394ca46f24a42ebb2c38728e1e07c31
- **193.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f451bd908f8c49f0baf27225b4ab2325
- **193.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02a2ec30eadf4a188a9240b9616050e4
- **193.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c8cb1424d11a4e1b8b15c23e7fabd0c2
- **193.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0f7fe31107d41fe9d7ac2767c018f82
- **193.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1afb1dac74224e988e8fa23310bb8528
- **194.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 384ee5e371004897b8876f6b2a6abc79
- **194.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ae1566ae27340e6ba57ecf46461c190
- **194.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 398c5523cb384567bef4b9ffb171af6b
- **194.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cf87d45c49404572b269ac8c37aae4ca
- **194.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 797cea6b13de457ba9de355ab269c468
- **194.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 83b7d53c8fd641a1b317d4da289b3de8
- **194.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97e9af2459e04dd6afb247f4a6c2bf40
- **194.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 88603bfec78f4ae38d46f1f54817d7da
- **194.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a70868484f5c4ee78acf7a16bdcb3859
- **194.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa82d289a1184407a87dcbacb8f4713d
- **195.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 000b9f9232854351af90aa3c61731c47
- **195.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3900; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 41afc2b61f00463f9d2649aca6d1b5e2
- **195.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 539ec120279f4637aba0b109d538315a
- **195.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6c7f1d30836944d9947ae59e538cdd5b
- **195.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95365331edbc46a38dd36eb270e1a405
- **195.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 52fdde0f32414fb9822508bac241d88b
- **195.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 498291c64a0447a0a190f09f66b55074
- **195.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6b34ef2f9944f448213cc46f18eca44
- **195.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f707dd3f84ba4138bd1cbf7f538bbe54
- **195.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 265bd067f0ab49a0be88a2b355cf8fbf
- **196.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d95a53ff0c94be8a329c68c109a5da1
- **196.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 79e22e0e25504f639ea9ba746d7a1fe8
- **196.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4f69e6546a8c405bae6c71e211565bf8
- **196.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b3dc1ee372a941d7be76135237fb3ffe
- **196.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f65955a35a8149c9a1b03eb0415cdabe
- **196.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad102d6eeb51417eb79e72f8bdb52d33
- **196.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e900826835dc4f3e863b21d260c05a6e
- **196.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1cede1f145d04459966189a86bd2b740
- **196.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 30a34854c83c4aac906002eac9e015d4
- **196.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3cf2fb64b36a4fbe9c75d619b6287075
- **197.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b21ee801da6d40b6aa79720aceebdf39
- **197.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7841851dd32b40f3ba6c7ba783c3dcda
- **197.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f6fa1decb0948ee8c038b4ffbc961a0
- **197.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c509b27a48ab4438b038a3472b862b1c
- **197.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 737bd79db26e4e3ba72eb6c9bbaf5a7e
- **197.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ecb73232c743408d977962bcd9ee6064
- **197.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 15b6bd160252429c9b9d4c614542ed94
- **197.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3e22875586d41af9d58e89275481fbb
- **197.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5dca354983724bff894f3dce2048ccb7
- **197.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 438a1b915c694a5abc6799048ea20467
- **198.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1504948f3d243fea5ba078b0988eb4e
- **198.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1d0738563b42459eac8b8e34e081ebc5
- **198.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c21a3c9a4ce14e2988415b300f1653d3
- **198.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6bfacb647ee14d34ab5212f67bc58ddc
- **198.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ab2e931ead642dbb789fa712395e6fe
- **198.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc71105d569c4767874253fb1a05f52e
- **198.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 327218d5568b496c8916eb6a7fcec36a
- **198.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fda646f16eff42f4a0284d0e0ecc3b69
- **198.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8580a24602b342f2ac4506c48ddb1fe3
- **198.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad2544b14bf94a268cd2a032383218ea
- **199.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 146c9c21446a49b686bbbddcaf49bb05
- **199.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3980; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 2eb3a027a545404db626e6a3ff72ca83
- **199.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27da0c2cb74c4eeaa3457181e6b5c64f
- **199.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d5189c868ba4050959833c9dad0ba44
- **199.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7417e22ced2048de9f015fc71b850c90
- **199.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0479224bb2d74685966e1ca304b0bd92
- **199.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9dd29fbb7a5647f6958460e49adfefd0
- **199.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 183b41d3277147b7a5f6febe847196eb
- **199.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5e8a01f38114f0d926fa823274bdec7
- **199.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d933a32ce2c242068eec5a0e0fc46d75
- **200.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78d633ad8cd84d3f8b9ef42a2c67ec99
- **200.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec70b72e0fca40b698ccd08a29f868e9
- **200.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c473dbd25b3643faa2dd1791ae8231b2
- **200.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4004; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 312fde673eda4236b22adb0348690d94
- **200.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f80ad388b70d436ca5a835bebae4acf5
- **200.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f9e56f8adcad43c89ed649e29ac32781
- **200.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f57a0f2331e34d7fa18b1c02c0158f4a
- **200.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ed97c1a78d874e8ba5175fd7a084612b
- **200.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e993ebf1ac744038988ac60eea7f77e9
- **200.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 95410f7cf61c4d97a6d4d7b4fcb8c2ea
- **201.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 915d9ec414cc4548bbe2743169a87d50
- **201.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1bcfd7dc272b4826ba9a8ed02df74021
- **201.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6eda2864d8114a21bfa035cd0662f5e6
- **201.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c50d1755d54400ea23ebcecca5908c9
- **201.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f37d5e23b92416e9cfb2daa3a3a572a
- **201.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4028; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d03d4913c88f4bb0ba4474e8bb089521
- **201.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4eb78a421a2747d2ab82fb26dc16404f
- **201.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ed9f68720a6041a5ad20194552e6d177
- **201.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9dd3947561bd415cae5ce482f582a9ce
- **201.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ef5e6c652c6f49a181c2e7d0d9795abc
- **202.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aef9ab4a61624c87abff5943896e00f9
- **202.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a883e8668b34a38bf91ed043bce4488
- **202.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fa024a53c5a04791ab638907369a2711
- **202.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9ed9e48801784900a0d4e8271391001d
- **202.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8de99387d03743f59e89cf974c332100
- **202.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: efe357fc1b7848439e537db58e8117e1
- **202.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b0faba7cecc4e74bb4c22b0293ea471
- **202.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4052; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d7ac2da3557c45ad83d7bc664bd3955f
- **202.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d219c67f37e434eb4d811df9429b022
- **202.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7ffa8268ed9a4c8582c26d92b6281af4
- **203.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d07f6672d33a4939afab58f07fca9165
- **203.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4060; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 24d89bb17f294a5ca066b3ccae2e6534
- **203.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 08a28b3b8a844511892f2c7afdd93c48
- **203.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c8afe11a1a51453dacf2e3499d7ed9ba
- **203.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 25cb9c537b444442a93e33c197d8c823
- **203.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0d64a8cd505c47efbfff553d109f3d48
- **203.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 45023c0cd3bb4f0db8b49d304cc3c601
- **203.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dcddb7d5729749daaa6cbe5f0ab2c738
- **203.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 424df887bb5d4ae6ad4991ffc745d70a
- **203.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4076; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8f216ceb7abc4b4898a6d651691a0ce5
- **204.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 686b294e6feb4af0b293580d447f5952
- **204.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c33e4c19c174811b1a69ae801df332c
- **204.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8eaea9e1e3544b3b8eee821706223d38
- **204.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ea1ba20a307b4db58799840f0f8db1ac
- **204.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b5b9c88a939543ea914fadf4be85cbc8
- **204.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f288f8d8919745ec8dc8e20297791a1b
- **204.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e05f057b647e4a7a81821d6facc51c5f
- **204.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 978bc1abcc1b4752a0c78ab6f3dde308
- **204.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a5083eac0cc41e4bc617ceaa2e876f3
- **204.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e09d5b41cd64580b1778c2c72d8187d
- **205.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79fbf15f23f84262afdd37f1534dd261
- **205.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f7c3aca0661a4a308389a7ce78135290
- **205.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3373bab93ad04d989a26872314499b76
- **205.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ae13354c71747a09b4b4c755eafeef7
- **205.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe671f50c695425491e759fe0eaf6aaa
- **205.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 43e499e148d74bf193269aaf8d73acb2
- **205.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1bfc59feef147baa7331e46da03877b
- **205.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf85a973a356467ba7495112f75d7ce0
- **205.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3fc1483567444aadba10ffdddaad6f12
- **205.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 10b66ef8ec1441f6a9ddc12e5b431383
- **206.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f988616fcf87462bbdc1424c91cf0071
- **206.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee19981e90774a3ab558d20942d42ce5
- **206.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb9ddac184304bf1927e974b9c7635c5
- **206.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9adab522374f4de88de7d0b5b044da28
- **206.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65dddf6da661439cbe7e3f77a27279b8
- **206.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f933441d11f84d69b30cd2c922eba03f
- **206.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 469ff7a61d8a43bb932eedbcc313fa4f
- **206.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8b265449510040228ae6611950bbe204
- **206.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51684167a7bc43d0ba9b173fa1dacd7a
- **206.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c0acb9647bb4c709e807d6a22240c9b
- **207.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d22902a5dfb4c8aa86a269d32527621
- **207.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4140; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e5e95f8ebc124ed1b23bf9dcad543c59
- **207.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0ac6405ab7b4a5d9bbbe031d3485061
- **207.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fafe1808f3b5472287fd3c484c550f55
- **207.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d6bd13e70b3441a1b9c5d7ef3a078e60
- **207.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 97fd78eec4ac452c8eac2ac016891fb8
- **207.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 91172a42c2c44eeaab00bb02d41ad19f
- **207.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: da44161e0d3f4f6685f858bd9b79cbcd
- **207.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 20338e17360146caaa479c05f2fbe3c4
- **207.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8a64e4740ed24dbab3a0233237a36b3c
- **208.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 43ac8c37d51048a3a21adcb465b11e30
- **208.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 98ebc550c50749549d374b1d60943d55
- **208.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fce87266e11c4c049b01433b91019b79
- **208.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f607ed525d2f4e63a9fed7d70e133f1c
- **208.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4df3a57687ce4cee9eb506ea4b605b78
- **208.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f60c37accaa24aa181bde475a3d8cbc5
- **208.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6430a056b7b044acb3e6ac799601dbec
- **208.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3f1bba0a6bbb4ef68601cf4d2fc5c519
- **208.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 910fff7ce68c4614872e70ec66c5808a
- **208.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0b10f8d4af594668bfa6a0969863a4e6
- **209.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 14c36dbe02244fc4bc5c9bb769f6c3a0
- **209.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 83ac1828fa3e45acb34ab2c72fb2c00f
- **209.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 47e5d5f104b54551a8cba4d6797387f2
- **209.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b76179d849614249845d9d872d750b4e
- **209.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9bb111c5aa9c40ea89efbf9f4e40d71c
- **209.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 13e68fbcbe2c4ae3bfa5b0714c4561ee
- **209.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f223a7bacc6b4185af288ac9e32587a8
- **209.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9aa54eecbfdb4681a02746aab6523905
- **209.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 59b1f00d61eb4506ab4d8a72148eae3e
- **209.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4a70d31e57364c42b648cc566917ccb0
- **210.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ea3327db72f44bf4846dc924ae17ca95
- **210.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11b1c04fbe1946b38f17968911b62719
- **210.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 99b84eef1d184fb785c3243a07c2cf9a
- **210.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 24de69589bd24425a1e6403dcd904533
- **210.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f67af26736f54be29ff7f9cb121264e4
- **210.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff8b13c2191a4950812579df320a4389
- **210.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d8f95f3ea4e34f618614807f20017d7b
- **210.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4819ee2245e84909bb6efe3d047f49c7
- **210.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 06c99518a0e04be280e25f7a1a7026f0
- **210.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 662386909cb041748ae8eee87d38f54d
- **211.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 516ffd8e55f54c2c96fe7c82e0ef0d04
- **211.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c48ecc55d83641dd9f1b428c42717e34
- **211.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1261de473a9047879af53d861035f173
- **211.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bbdd428f3f64485e81a219d0d428f346
- **211.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 121653e9af664ec0919d12204d9cd5b4
- **211.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4228; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 09a47c2764684b07ac0d1405e4c4be3a
- **211.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a5145fca7fc4468987973af3fe4bd202
- **211.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dacc8af39c654e79867617ffbd8bd1b3
- **211.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd91e6a633ca4cf8a392f969a89a882f
- **211.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f7ab6a5ff5c24e0689b393f7074c2721
- **212.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 640a34076b0b44bd820966af638ae936
- **212.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76eb5889c65b4827a06d790994b92722
- **212.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd3c36ef6e3549b28d460c61787b6d02
- **212.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1805e2c371454dfb823227ba394d548e
- **212.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a30d7c7d2dfc4ac7b683a470bda10fea
- **212.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea071bea9289445ca3873521f6e9c091
- **212.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 44eb42cc32b940ed9434e77ef02e6aae
- **212.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ea7b63cace3049c6ad944a708f564378
- **212.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af1a2c51be994b428e0686491fc65193
- **212.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e5a4e0a787e3428caae8e61ed43d6335
- **213.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c57d5ce89f9a4224af24cf1138f8fc62
- **213.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1e0553ff8c59489f9e8200c9073fcb8e
- **213.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0caf23f9374d4388b9e1e583a2e78c18
- **213.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3a4c82bedd14cc1836a57aca215fd8b
- **213.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 565cb1391e684bf6ba7d0743f471ec00
- **213.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 32f8c42c1cbd4cfab7c2f6fa21cc1cdb
- **213.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a712e459afb4b8b855e153fff93f159
- **213.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3195212071c74b028b46f3e6ee6ae8e5
- **213.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33c22f740f784ad2a480f927e85e205a
- **213.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e597ee32db8949b29ee5a5cfcd156dce
- **214.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f20ada8f2da4306abc13fe70cc66521
- **214.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35e92e78c8c74c1d86c73cfeef30fb75
- **214.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5ab9340b31d54b22b6e5555e0bfeb9c7
- **214.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4ac2ea1e73344e739772e3f0656464d2
- **214.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ea54e17002443189a5191e132eb2d3f
- **214.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2aaed8339b3441f8aef4e7ae19d894ac
- **214.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a18d0fe819e345a9b6b0ac1170af359f
- **214.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: bd2c1a0b7f5848afafcacc15af125964
- **214.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b354ac5894bc4c5d8cc4460b14ba265b
- **214.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 25d4b5f57579446c9690bb5125c4a923
- **215.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c926dc4154ed4448a31245f3726679a4
- **215.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4300; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b6f4f4280f7747bcbe4515bd11fa90c3
- **215.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 406ee2aacba34761a9880e4f67eeb4b4
- **215.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e23b458ab45442d48f5f319168d14159
- **215.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3bd419437a1f4223be7c2c4aa8bb2a6c
- **215.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6b2797791b3a4b4caa27b57dce5353cc
- **215.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c4ae2fc29bf4efd96f2880739377ac9
- **215.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f34a9a34907847dc9b7de58fb1ef88c7
- **215.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 523808ae56534b3c8d8c06bf23f7aa48
- **215.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b6cc1d371f7449d580fbb58856580cf3
- **216.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce2318b2a48c415196ba6489b3c5429e
- **216.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 525b1494637a4e4b9480099995ca47e0
- **216.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7c3d3b85d27d4db488e29a0a14ed1901
- **216.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3232180bdfdb4f128265f023abf0b7b0
- **216.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b8bcf280ee54b7c86db2b2af2bc3369
- **216.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5e0a747829845d387dab88a6857bf97
- **216.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1bf6d43b8d504df59078dbdb9ceb2708
- **216.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f5b8e73f09a546aca086ff99d977d18c
- **216.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4119251358bc49bfbcf4e0917e26b75a
- **216.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 601f021455934fbf98a18b05cbd84f00
- **217.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cf2eeafc3e4a4c9b8bc0346c934268e1
- **217.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6221105021fa4e8d830b0de08afa0673
- **217.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 599c4c6dfe31465196e9e604790d5935
- **217.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 69e7e9464b494836b319a7f2bb7131f8
- **217.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86a356fa2b434916b8a4f904ec257c02
- **217.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 28140a99ce0247369eff2d69b154dc63
- **217.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2388ab994a944f229348d2030c1c12a5
- **217.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 14ccc880e38b4942ace45956575bd404
- **217.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2611749bb7b4b1b954878543d991a87
- **217.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6d0a80a07de342f5b6e83bf87d233af1
- **218.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 45f2ba3782af47f9b9da787dcb632a73
- **218.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 164e6a61f6064c539df55751d9a4b93a
- **218.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 893bcac4f01e4ee3a768d6a55846a19f
- **218.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 59b9dfecd6f14c878e731977e7292a5e
- **218.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec52b89acf834eeaa06ee4a086bd9962
- **218.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c6388e5a6ba74fb0995453d9576507ef
- **218.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 731d29039dc34561b2b6832b45771def
- **218.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 51419868206545ad935544cc88f2f5cb
- **218.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ab859bcb55334c63bd3e0c7b50a5cc84
- **218.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca5a8a7fee554423a95985d58407dbd6
- **219.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e21694cb98bd4a71a612798822359b14
- **219.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4380; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ab1aa8ccfe064d9e987db96e5754fb80
- **219.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ddac310e90354712aad051c34c016f1e
- **219.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 41e0f5bec69b41bdb582adf48a314b34
- **219.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3a12185c3844eedad27b585e3c5d9aa
- **219.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2ab134a2602049899c1364338fb7428d
- **219.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46e4c37e07e641029c57e362d00df836
- **219.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f79e7a0d75f64ac59572f97e74d0a58e
- **219.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9280829594474cea83df0bc986c65e35
- **219.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ce4c66f12fae4d62887b5da1aebd92e2
- **220.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 122b0b4ca9df41af84dbcda931a7d47e
- **220.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cbf5ce96f67a4f4999cf816aaa17c47e
- **220.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7f9e4e30262b4527ae86374af431edce
- **220.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7c4940f79adb4914a88a4a6f4a2e0c32
- **220.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17c7952b93314bb6b4a6ee506a60a3af
- **220.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a071bdaa01954509b0abc0fe342f07af
- **220.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a659a8f9423b48d2b437bbb23438f591
- **220.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c3f7bfe9f3e74fc2a7e0835ef4a74d03
- **220.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c0a9e7aac67483db91a4f2009846ce7
- **220.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1eb30eebd96640c7a5e787bdbdbca48b
- **221.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a2f94f7d442545a3a65a33593cc34d29
- **221.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 637b11f9272a4f328bc5f2e0538fad01
- **221.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 34e0fe5a1dec4899a73a2907a21a1fae
- **221.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 700f04073dd845ca900281936907f2de
- **221.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a55748eac68e4d9d8225aeab0c7bfe69
- **221.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 398c22f9f32a4246a8f43a1eb2cd7d8d
- **221.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e184f5864fe4845867cde836b387ee5
- **221.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea35300efd5f43599329fdd2863dfe71
- **221.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 19a8de7be204460b8961ba96233c1f26
- **221.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 794391bf06b44e72bd5494b3b3bc9a30
- **222.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6d9c2f7342b54476b7f5bdf355f47395
- **222.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3f23ed5809544a48432d104c2bceb40
- **222.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5baa9371f5134b6dbb621f482c2b0d6d
- **222.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cfc11b30f0dc47099d74310cabb689e5
- **222.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2bf9e5af54824a68b7aa92925be6dfd5
- **222.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b73db0631394aaba21a4f30690236f0
- **222.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8cd927439e2c426f849153bc045faed0
- **222.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ee584952a9064d76884b6bf3e6711150
- **222.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a66f814ea59a4809b4d8a131dd1d4837
- **222.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 41561cf527b84d22a9c49ce999c55ce1
- **223.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9f1d3a845b0b493fb6fb4458766f99a7
- **223.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4460; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 947763d216394cbc9d24e69e9d68d4f2
- **223.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c65c7076bdf04a37bde5cec7a5ddbc05
- **223.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 816383f84aa2481eb54ad2cc88c87f33
- **223.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 708ceb3eee494930922062c2c02cfde6
- **223.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8703c52976904b618a26f034ac666cdd
- **223.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 972259f3cce44a6692becbf5bfc59d7f
- **223.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee5197dd5c8a4ca5bd60a7a5ca4d9cb8
- **223.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a348e03c1054307bd49965b6bee1bce
- **223.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ee502e57b2824a97bf63a167b01bcd01
- **224.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a67a9fd2c20b4e91a737dbe6b4b75c02
- **224.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 353e1517b1424f299ff81360d01aa8fa
- **224.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38ef2468abd34a9095cc26a408becaf3
- **224.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3c21a74042554dc8b1969eeb65f4919d
- **224.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 988c028a150f4fb29f12d26394133d9e
- **224.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8125469845c64f08af45cd6ef2c0525b
- **224.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 63ab00611afd41ccbc5521110692fa35
- **224.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3f4b91088be2438d864116e5806b3b8c
- **224.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f0217f0444f4399a68abfb26f13c27d
- **224.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 564c3630c92344c393b4b993d57c58b4
- **225.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe67d76ce225432f862440fe23d208c2
- **225.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1ee67468da2542a3961bd6dc3d88d2cc
- **225.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a4f4ca9248ae4daf9be751549a56bae5
- **225.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc691b4ba3084e91bf64a5be2a4ebf1f
- **225.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1838f5c02ab4106b2a4754216d8b09c
- **225.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fbcc7554a6214345b8317e721256e7e9
- **225.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 464090bd80b34ac48e97e6f37f309ede
- **225.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a50f6abd12a243f2b1b76bcfe8985f2c
- **225.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60cda5646ce242feb50fb2ff8bdbcb49
- **225.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7572122eab1c4ae9b8b8a7e6015dc83b
- **226.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6cf9fd93d0d94c098d78e3775e786808
- **226.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 638cf98cf213478092acf4937fc38edd
- **226.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 833c621b128e421c94d2e46993c21615
- **226.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 25d87b6bbc884cffb649667d58560d87
- **226.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c2caac6b850441f8e8a586ae69bc3f8
- **226.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7a3d667527fa4ef1983887aa4ba5f61f
- **226.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b45cd1e52e05458ca1cff75bb16749af
- **226.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d4c1240a9f424d5d8a3e49c73ca8be93
- **226.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 471d79f8f2c14446b7d6fb88e26c59fe
- **226.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7e811d32108249b08374798f40f6622d
- **227.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 778893907db4439187af3dd06c499d14
- **227.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4540; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 935c4098dd6b42a9be01b120ffab8333
- **227.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b3f7c8ee754443399df67ad8c5106f12
- **227.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4829ba34fdb04acc98173bca5f0f3a87
- **227.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92948885f7ed41ba9d13e7cf05a39ba2
- **227.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d63b901a3fa04819be32bb9b1ce9b7bf
- **227.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5522299cd10e4750a178f5173e8b4fab
- **227.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f1d5894575514e4db84e6d5bd5d8abc4
- **227.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4dea57c0d80646b6b1cfc45c20a8d6d4
- **227.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0e6e07bbc4ed49338d98a9fb1e23c2ca
- **228.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d35536ca16a4733b6642dd8f86db909
- **228.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65d409a2b4564cd48ecbaf4f67eb177e
- **228.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60c85136f72d46b99f83430a88dde727
- **228.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e53474eaef314a2bb7f40e253f580835
- **228.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58a39f2774f048728a8a16f3ff9c0911
- **228.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aec1058b2c9b4b9bb00d10cc1b4c547c
- **228.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a404a6a238247b3b76eba3e9e7addf5
- **228.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a1aee084361e4f918eabe76d4519349c
- **228.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4839b27a83340cf8f507adbc707c37a
- **228.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a30259f53bee4da890618b31741de024
- **229.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61a1463fb13f4273b2b1682333c9c675
- **229.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2614e67952eb40f7abc2de014316c244
- **229.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b89508a476b42d0886e00ad2cb51cdb
- **229.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: df3c3868dd1742038ad2edf8bbc8baf9
- **229.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 83f08148f727435bb72818085e9c3201
- **229.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ab1f44f3308e4850b42762ebdaadb41b
- **229.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7453e3973ab499dad2abdede6cf10fa
- **229.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 622cf9efae5e47c08c2ba3d40bb07bcf
- **229.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b7836d1d46a4b56920955227e34af05
- **229.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ac7c29b5675d49c3b6d74a8e659cf545
- **230.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f20edf8f52b4041b7db8ff0ff14181d
- **230.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e0b3979dae8749e8b3f9b38352cd5b20
- **230.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 216c0335e29a44308b1498f6df7944a4
- **230.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: abd2443c013c4a22957a7b1fb7dbb6e9
- **230.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60f40c5eae2d4676a4d909fa157acb72
- **230.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 32d0a41cab024096b8b1ae542120a556
- **230.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aef0c7fc37364b298452f3985bc1e28c
- **230.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d1407394079d403a80fa525578a5afc7
- **230.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4072ca64f76d45fbaa3e0fb90ca17eb4
- **230.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 48983a248d0a4a8fb80604c23707631f
- **231.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee26067117924ea3b79015626471bb27
- **231.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 61127c67705b46bcbc121613d65c969d
- **231.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5505234a8f214b35b7ce6f068ddc9d09
- **231.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c83ffbf7960747659c974677544a7128
- **231.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51de57749ac4412b8803c73e5033e5c0
- **231.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4628; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 3ea34a839e2b4542962556b362039f88
- **231.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 680972ce04324c40b0aab4b45e21ed4e
- **231.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a5dfda0ab7d948879109c5a03ac5e62b
- **231.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb51e0f57e964cedb0a39eb065872f91
- **231.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dfb466b65bd2406c8c08e709d87876a6
- **232.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73a7d39e41c64e7ea8e645d16459f0ba
- **232.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c695bd463b44e88b7dfd6f1b6000c93
- **232.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5397835bfc1944e6b1d998e51625add0
- **232.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 159026f87d0d4afeb2668322faa5ef33
- **232.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20f2a9df50964c7fbaf455239a474974
- **232.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd3b408612c2486cb11cd7b603341ba9
- **232.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ea01a96c7824228ad025fb10e7f23c0
- **232.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 114d318d7f8f415eaa8aed2758834a87
- **232.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 297d2944ea764a1f944c131a820e73d3
- **232.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b6a96af31de412784e808c3f21ea13f
- **233.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 252b7e33fa2e4881b73d7f6f2b33994d
- **233.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 380bca54afb64750a78c627fdfb4cd3e
- **233.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29378ad85e18433cb0922d6127341ffb
- **233.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18671f5696044b3197f3e1e1b5036fd0
- **233.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2701af598791437fb0ee895c3c0e2995
- **233.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 23630eace6ff4bbeb4ea062f2e27c558
- **233.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cba4bcf0764f4f67a6ca33a30649affd
- **233.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e7e979dacbb4d7f912849c81e80a9f4
- **233.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 688d36a03dfb4975965801fa5a49e911
- **233.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b76f9e70c69e4d42b4511312d59d0090
- **234.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74478cb082014d2a944948995229e3cc
- **234.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5bd7282a3c75475f88cda2b9eab5ac04
- **234.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8e48f7caf5a49368ec4343b01561791
- **234.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4cd1c6543ceb4fbea6cc9b4eb5312dc8
- **234.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65dcd50c789a4b98a37be1dfcf1d33ef
- **234.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 241a7a0c47c94eed93ad0d85ed5cbdbc
- **234.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dcdfb472caf347f6ba7831805a221fc4
- **234.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ede04014d55a425fb5ff84452b59ae7e
- **234.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2a6e651c3964bc8af11cde80256702d
- **234.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd73cd1a20b9410bbb80b063fe654ba2
- **235.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84e06104c09d434a85d00c621bbd2d06
- **235.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 12c6cc1feafd4a829bdcec40d280180f
- **235.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f39dfc06e054790a90e41eb25fbd5b8
- **235.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6fb975de1bda47e6afdc44018841bbc5
- **235.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0dc4ba5f1d784fe08e08ae02e81d9053
- **235.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: de982aa3c2ec4130a83b6fa4651016af
- **235.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d365b6e99594f87823561c7de217741
- **235.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba21688e1aad418d96058bf1e9b92bb6
- **235.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b917501f4e445eab43e2c07170b01b1
- **235.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 536899db6db24564ae1c89d82edecd49
- **236.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4cd4cd22645f4c5e81bf941a2812888e
- **236.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d277f20e59bf4365b15868436ffa4c6b
- **236.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 979dc4063f8244ab8e193f29b785de02
- **236.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 39e832b839f240dfbf6c985dd1895a30
- **236.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e027a7d6ad44c8793e31df8683043c8
- **236.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 501e7abffbca4cf3afb3201ae8ed64e7
- **236.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 107fedba205a4f4da2a2cf6292f9e129
- **236.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 631f3e4155aa4e39b83f6b2e094fb71a
- **236.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0fb17f78579549e6a4e2229fc62c4c6a
- **236.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f3f1bbe853524dfc848d09c1654f2ddb
- **237.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ee04a66bce6424898771db03a5cba4a
- **237.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 72292e4bda4d4cad897ffc85811d0e70
- **237.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60ecdc37a9cb4d769808596fe18035ef
- **237.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 523d4e3f53d34be9b00634415e75b8a1
- **237.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c46682e9ba1e44ccb2b8e1cdba4ab130
- **237.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3d4280a745fc4456ab37441163b0f6c2
- **237.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69d8e56d240f4b80a190e9ecae754e6b
- **237.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cf912404aac64bbeab29b2b6dfb3f3e2
- **237.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fbb4f0529710450a9781b3023ee8f53f
- **237.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d4bf1f47bbed4471b23d604e8507d696
- **238.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 216b2e4a9b004eaabb7b617a8322d27e
- **238.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d426352e68de4074b30ede335846be08
- **238.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31f27f558c4b434697c2e01760c8410e
- **238.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 26e0475a12454ffda93b0978098c951d
- **238.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 19d695107a5844339256097c17079ff3
- **238.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ad1e2c04fa647e584caaeec872d6d7c
- **238.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e392358da7940cdac9d4ad600af57ba
- **238.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 34869c240cf64f9c818ccc2790c4a35e
- **238.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8345ba5ba6ec46a5883ca18e801104ac
- **238.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e547870593174086bec431942e6a48f3
- **239.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 14e37c776848403db0b2d1b1f351449b
- **239.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4780; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 260279caa6d648feaed0be17ba6eec2c
- **239.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9155579e27434a6c901a5c18bdc2b5f7
- **239.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a7fa60ccab648b6bb16b03296c81b8f
- **239.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba6c629d340b4ea1a618c3e691c2ee61
- **239.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f4f07ef014e84badb077947018f96854
- **239.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e24b1d3279954e91b3dd5cc3f6dfffeb
- **239.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e5eb35b80dad42d5a71666a621ba21d9
- **239.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e098336afcdc4a74b8d0897a25bbd9d1
- **239.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5e1bbfe72e35443d82d62665542b9dc2
- **240.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65c1b72e8d304ab2873cfc3688f7b523
- **240.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff11185db5a6408bbed638c89f1bc1f2
- **240.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a39b97594e8041588e5df5a246863f38
- **240.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 298434f3637746a687b3f2b773bc4a1a
- **240.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c839cc09d8d4206830d96d4234a4f05
- **240.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c4c476fbcd954590a8fb8c07c17f6f5b
- **240.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9731d5d7014a474196ed9c5b6abb60d0
- **240.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b7c281d2178a43449cd11fd95e4aa191
- **240.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8facbcd23b84ae4836d35275ac9e25a
- **240.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc59af09462642ab856387d1cd0fc9fc
- **241.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d822c5f1a87b4c9cb00e34240779d135
- **241.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 584685a440444d77959abd069ff2c684
- **241.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46473c5fa3354898bb0857557d75e66f
- **241.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5c5c8ccd97640c3a3c0b5b91d0c578b
- **241.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61c547d26e1e4f7b8c51ee25c4b94e27
- **241.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 285e9115e1e74c7281bd0e891459823f
- **241.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 378a88c9ad5b4194908c5c72f96d3593
- **241.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 693be2410ef9474f9f29b281c2f6f686
- **241.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a29b9cbbf984fb187ecdb7f680e03a3
- **241.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f23a85f204e74699aaee405450a7571b
- **242.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ec36467d42846b082a13412dbcedc7e
- **242.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31db0e0c8e4a4625955fb259a3467625
- **242.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0899f6262860467dbb679d654b825768
- **242.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2afacb11575a4394a6d5fa4c0f97b948
- **242.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 366f07e13e3243f19b50f0bb57e25440
- **242.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 010ef2f5786c4893a7fdf613e4f432d9
- **242.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 029a12633d3144a489bb75a427327713
- **242.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cc3e26d39c6f47aba3d5ba15e5e38f4a
- **242.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 875fca6c39bc4bf78d35dc2fafef4962
- **242.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8703e544d24944e393a30b7e8e70d6cf
- **243.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bfbf729cd3d9422ead4329bdb620e230
- **243.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4860; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b356f12291d64a428db7ed8d16d5c27e
- **243.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a5339600d1f64118af1462585c945a9c
- **243.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ccf339a756b428aaef30ee6fd68a7a4
- **243.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8079141a911f4ba1a0370f9ecf807455
- **243.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 65b6b666296c44738d76a80bbb0b9157
- **243.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 728d110ef592420b98cad7ec8cacea06
- **243.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff7146195ea94b7fb221d830975ab7af
- **243.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bfb9384696744cc5a1fe306e96f4a35a
- **243.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 46ddf8d87330401dae30ab878be1dad6
- **244.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c323e7a7b8d34bb3bb006b0e306fd682
- **244.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 219036df441f438e93b99d11cf1d60c7
- **244.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c06ee9f2a514428f80dc85968711e0ae
- **244.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 623beaaa2c9a4a11be0bb8d9cfd19aef
- **244.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc01fc5469a9409683b0aa5799a671df
- **244.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0bca0fbee4304e42838c642546ee3649
- **244.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 27d88af5eea24d86854308783843f266
- **244.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3d0bac6b229b40c3b2ed111b6e452a70
- **244.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 22808ca3b35d4354a06ecc35bdda31d9
- **244.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 643b3f7276ef4da6a9f79a1c75fad859
- **245.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a419d8838c784c478166c023ce33df5c
- **245.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a07fec59774646049cf917dce3fb7260
- **245.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3bc18a7dcb1245d2a9a9b2d002ccd715
- **245.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa1f3917848d4358a2469f882b561064
- **245.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94324c4ab32742ab92140b60bb6c342c
- **245.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3f12d61ff28c47f6ab7d147ff66f1633
- **245.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6795456f76ce4494ad77f9a4c004afd5
- **245.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 453be6b557c8445f979fe52e9b89c4a4
- **245.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 314a466090084a0eb9555202df1a1125
- **245.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 04e07521f3924a69982b9bcd4c195c18
- **246.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 99a13a1637624ad89414a59c5ad61f41
- **246.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 91e5d562de29493db06f2685367e0c1c
- **246.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c5334f481a6a4cf98234b9c08d060785
- **246.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2ff441f9a92e4b989c141151f2ebc388
- **246.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f79eec967135470dab7f28ac66ce19dc
- **246.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7f04cfb158749c19a735e3782243087
- **246.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51fc6f9af1dd4164b53d1b939c52016c
- **246.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8cb1c03e36fe4f139e16692d52a49b52
- **246.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9eceb5704b44fc6b10fd8e3244ba35d
- **246.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 60dec1c616004896ab78c12bcf33734e
- **247.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2c68a1490424afda2a800fd779bda4f
- **247.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4940; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 8af4d4e5e52241c490f9aadce601d367
- **247.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 328dd1766f3f4136a4cabed55791f882
- **247.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7cffbc65bbfa49d4990b0ca3f85c2db1
- **247.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a410b10f31342c29d0513e5e88d87e0
- **247.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 68c9f0bea1ba43b9bbbea19c454c36d8
- **247.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 266328be36f34812831a48b746728586
- **247.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1fea9539c742406c9c1388b35b247387
- **247.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a570a93f3ec1489f9bea869190dbd532
- **247.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 50610c05cc674f5ea2e131b4fc701f5f
- **248.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ed919cd85f94133878c3d148d412169
- **248.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7d122844fe974e9681cb834cb23c2047
- **248.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f183a6ee8b5428d811cdec996309e5e
- **248.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 93be57318b9d493c9bb5cccef6cf827b
- **248.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 536ea914c9d24eeeb35f9d96ec0ae2b4
- **248.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 74e8fe5811c24cf9a869a34d77eaafe3
- **248.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce6db3cea67d49c8870efc7e919caf25
- **248.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fbef49c8142e41789a5f0a84a1d4b22d
- **248.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b68fe4919afb4d318d8a301a3e7369d2
- **248.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7c260ef72ae401d936f4d52d2dd514c
- **249.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 689ed799b7b04b6da328421cf4fe880c
- **249.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 098b48e71caf4cad84ebbbffd934df94
- **249.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed0561c3ce0047e9b72390b6f7dedeba
- **249.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 458c834030944c1f96b7cc231be10dfd
- **249.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 277e44bbb3af4d80b114a4066e133209
- **249.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c27407d0872f4b659ed8a82b694008e0
- **249.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f46d145f44804177b4474b4fd09c243e
- **249.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1530accea92f47b092c0aa6f7f3189d1
- **249.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee05531fc4074e1aa478bd960ff08988
- **249.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: bfdc7997a0f74637a1747532c2834de0
- **250.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d8625521c454234b9740f66bba5a4fe
- **250.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d34b86e6350646aea251cf638a91ef62
- **250.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64a78e5e7a534998ad5e61cd6d82ec91
- **250.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5004; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f2dfcac919b244648e3638b7c5b9caca
- **250.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 864d753ca40f44a79cd3e3e40ecd2dea
- **250.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1779f900e0941bdaa3928a9a069b176
- **250.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1df9030a23b64f4cb8a2b6704d71715a
- **250.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ff54466f9f3e4aaf8b75071a542cab9f
- **250.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 919026f7b8bb43519a31932bc88d698a
- **250.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce525b05b3564f5f989b073e51b0a5b6
- **251.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3e88d0b6dfe42ae8945ae1649ac84fd
- **251.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 140538f9fae14792ad4a24a899d6bd9e
- **251.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a7f260f389f4b88ba43e0b6d8ac1512
- **251.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f388d5a0c7448c2ac8b12d4861e9efd
- **251.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 69797dc6db394cb3af0239e4f3d0246c
- **251.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5028; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 91201df07dc943dbb570cfcadd1ccf21
- **251.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9717c4b09965441a88caa6dcbcf7f078
- **251.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3465ea0bd9442929a63b923223bd845
- **251.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b000c93d6dfb454fb67ca13f29b20826
- **251.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b7895911eca74976967d0b1803404485
- **252.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c42ee0feed44abdaf0110377c0ba214
- **252.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b19b514f08374ba49b0af9db28373836
- **252.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c10b35949dc4f1ab5f6b40a689572c4
- **252.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1cd9e0ad695b4d06af6303f98c56d163
- **252.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 269c3ee6a37e40efaaf9977f22871a2e
- **252.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 89c45c9499e54c84ab1160bb8d7022d3
- **252.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab982adee5ba4d678c2c6f43e5ce7bd9
- **252.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5052; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6bb703741d954613a52b1e7af1983f10
- **252.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa26039342ae47f1931cf268267965a7
- **252.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2db44dba1dea4620882db5c3c757ba97
- **253.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5985e4ffebf4ab79ff7529f880d3180
- **253.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3bfe5ed5742e4d7c9f4815fe1a920738
- **253.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18f0a9c9b84c4e999586905dea8ccf39
- **253.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 768fc830b1cd4424be041635001bbffe
- **253.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5f48fbb226c41de94b700e476b07f58
- **253.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8b401cfde0864f62b2785333f4b8b7f7
- **253.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21f4a9f9e5eb4edcac5d498646b2460c
- **253.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: acd87c31d50b4660a58951ba0d9c08d8
- **253.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2270c4e6ad594ce490a16c3f60ba0637
- **253.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5076; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b9f218bea5e248d391e97eb240127e58
- **254.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2fe00a40b01a4f17a546ecb7e7d9e340
- **254.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e1449fa202f74265b3ae985cc6f2a4ef
- **254.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 46bf8c80fa3b4dcca8f326758138d102
- **254.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dc117bee631b443f95501f873bcec201
- **254.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b88241c9a9640b396b22aa9386ed966
- **254.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dfbc6a5bc8f04c5f819fdc9da22d4fec
- **254.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8fb34e51979f42a9a03a3dc4d3c68e8a
- **254.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fad743f58d9e4ff1b065ec871b844181
- **254.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c8559d4f28af483eba9f26d1e13bb951
- **254.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: da0b9a0cec7f4590ac89d737f8001a18
- **255.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5599b32f86e746188d297c877143f201
- **255.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6ec98bb5411345d6b030283ec078ca98
- **255.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7690dfb4fb84cee8c1da80308471f33
- **255.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f4b4cc2452b64470905e7ef1ee046b9c
- **255.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ced89de227c4a9da23d3bc385ffe740
- **255.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 3f58981fec3641688f1e22824a1ac8a4
- **255.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51c922e036bf426da36e1ff686bc4870
- **255.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c71191a2578d45bbaf5b20c9a2195690
- **255.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78d53f31f54d4d61bad0dab7efdaf6b4
- **255.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 781d82db6e024035915eb9ff60d15291
- **256.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 048bfd0b65f1441d98a1328331b43ba7
- **256.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 20c2cd81712145be83e179a15a88d8ec
- **256.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ef63561f3d74f0fa34cd8ce1e5a5fd1
- **256.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 02c9266dac684c4c98df2bb3d5e8dbf1
- **256.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 96b61111ea43461ab4de7b017df09155
- **256.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a5c3f1d8b1c432d869511b6c7e5c39f
- **256.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 46e546f392b64af38b74e56a764b0c46
- **256.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c01efd3983414c758ee3da4dba0ed519
- **256.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b63d46706ff4a28a894f17f79c034a7
- **256.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c7e3741ee8344478dde4bbd99b690d1
- **257.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79ec31c35f5d4f2ea395990b4c3296d3
- **257.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 15c8699d8c874b62bb8d0e0b085f119c
- **257.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 906dd195c8324fa99d1dc8c3de9a3dfd
- **257.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e163cd23b5f4551a2680e477d751a7b
- **257.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 83d9eabf299f46ba86e196a6afff3de5
- **257.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3188d7e9f3d7471da304a6148eb781e5
- **257.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c4f125298d24fd8bb809dd584983fcb
- **257.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4ccd5e7642c54989a0b4ff8549980530
- **257.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd7210fcb4bb4593a45e1cafd1e1d330
- **257.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 69db247b22c04343ad695c23f0f46227
- **258.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57470eb4e5c04688a621102cb5b464a5
- **258.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c6f001539f9453e94147999707f7570
- **258.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0a95a83811048c79e2ac7add3774c14
- **258.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8b2218cd5c4d4ca7b9d8be06a9f4cc35
- **258.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac39ed65f7784ca2bbf10ad3f0adf268
- **258.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b85c300f79d24cf9a04dd1c7f0cb5215
- **258.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5cb0b0bec8a547d7b74d50f56bfb93b8
- **258.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0aa43d4d5e774540b9183b9a44c1847f
- **258.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6dc6a8376d974284a29cdd8b8a39ea49
- **258.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fa141a0d21274050a961cef792cdf9c9
- **259.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a07b3ed649a648d9acdbfa241a5fdc2a
- **259.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 7401a22a25a7401c857698e2f03b5c13
- **259.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f0ef2d385704ef3a5e453c3c0ef5e5b
- **259.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 08793d9172f5435aa8f20e63ca010876
- **259.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 903127c9fbbd447eb0620d13b2a6eaf1
- **259.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cf255e7b7f1c4cdd88e4e9bd613e9923
- **259.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 42fa2c858ab84f8389ef7822c5697724
- **259.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e406968d91bd496189cd7aecc4371376
- **259.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ecedab7ced034f4e8832928092f34d63
- **259.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 68b30f2e5cb7423cbfac52b4db5ee622
- **260.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: caa9e9fc37bd4dc88d09c9a96cc0e3cd
- **260.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4490e8555d75425798b0e1b743b85c14
- **260.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 27ca0f14d157413ca8e808cbb0385fa2
- **260.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b77baebe4d234badab454183d48d09ee
- **260.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc5ada7e11c446f4bef8f9886adeafa1
- **260.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7358bd0afe5c44f3a6bc56a6a636e3a6
- **260.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64e030ae9ff54b9895629e98e4d40ec6
- **260.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 13d4d29672b1495186564f42c5cb9a1e
- **260.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 960ba355bfe34ef98fede898c6deb35a
- **260.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e3eea1c27e8f46c3ab1dfd0f0c0264c4
- **261.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3696cc5d2bde4cc6a1fd2479c6f74ee7
- **261.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7af2c8a36b124f8a9aa5a29519c7f20b
- **261.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b4b774f86bb64e60ab71ae509c04513d
- **261.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 59b8e054e5a14613a6ed168e8985078e
- **261.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 707c2b6ff9c9488da5660ab8e9a10c7b
- **261.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d5ab8276391445eeb5c5fd2735c20890
- **261.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 600d1675f94145c794c29335d3d6b180
- **261.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c8e28bdc3bc45deb0c7c01a05bb14e0
- **261.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c39e3ae9b89485da1ed7576b496036b
- **261.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c5d968e0edd94fcfb27ea0dffd080166
- **262.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b670058c5754b90ad04a62b05059648
- **262.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bac94b02a4f242b29c4d2142c9cd3407
- **262.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 480a35add38643a78c4a7443f66ae382
- **262.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f06720f5aa4a4b63b799e4280ae64c31
- **262.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 068c668d4dc243f2aca695db1960a68c
- **262.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9b0afa20d5ec417fbe2571b93f9dfd25
- **262.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9437052df0c9478fbd7bb2719c6c4bcd
- **262.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a3efbe2972fd4326a6cb7e6caacf6b7d
- **262.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d753860fec7a4ff6a4d8465dbe2db603
- **262.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eab141ebce964dc4800e35da85f66ba1
- **263.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 419a9fc630d043dfb8baef11a9f2dc2f
- **263.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5260; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: bae5053c806c46a78c64bbff24c40563
- **263.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12852266f20a4161b4c4f2f333cebd6a
- **263.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0c64bf0cafb4af0a1ebbeb33196e113
- **263.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3260565b6954a92b2e1d1c15ce5a66e
- **263.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 53379703c64f4b3597d18f365a891211
- **263.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4fb95d452998454c92237fae63e44bf6
- **263.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a74a02b860742cd90cd41133cfd0113
- **263.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74853d0671fb4287b55c38396e32a452
- **263.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c0ac909377c64912ba51c607e612a2c3
- **264.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12b27d812f754112a7283598a1e103b2
- **264.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2eabaf3abd7548268e091cafe5615c5c
- **264.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 19ae35a032ab48fe84c62a3083a5e414
- **264.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 153da5aeea094391b5fedc2a34eb6af0
- **264.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8654661f45d64ceb9cb1e1f8e844b935
- **264.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 98dabb90075144328f752b67f9d6d3e0
- **264.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 183a75d07a5e4b1fa1a220a828102ed4
- **264.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7fd868ac9d8949d7bdfd219de42e65a5
- **264.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0e0c3fcab22421fae508f5e665e90cd
- **264.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee9db8acd0774b17a630a2c40c8df495
- **265.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 698737e8f06948ba87b0b97f942b2968
- **265.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 54b51a1f8b714c0fb9447066cb6b4f5a
- **265.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8eb9f8bb7adf4f5ca230894a7fce2fe3
- **265.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6befcad6270942fe8d11ddd18bf09307
- **265.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 87ba4ee58dae438cabaeb44ddcc96986
- **265.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 693e81c21f334567b3ea70a0723a5517
- **265.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 122c94167ade44af8d6f170848728078
- **265.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 52aaadc61bf4457991a8a7a56dc3dd02
- **265.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 407d0c72db6f43a79659978dd971eca6
- **265.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6b6bc0f3800c46de98a51f41eda85f7e
- **266.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f740720bcfde415aa84a578271400e90
- **266.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 792f724d06f8469d966f127e09b556f7
- **266.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d755844d0ee8489181f3d191b10d23a8
- **266.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 69f4a1e75cb641a7850667ec6594cb98
- **266.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b500fab04634466385a84bebc3beb3dc
- **266.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dba015cdf29d461cb581cedf12891a53
- **266.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a42dd421bb2849e6a6b7aa205f42ec50
- **266.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 55b755de49d54153844f9262c095feb0
- **266.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd29680ab7354fcdb1cf4447a5f78bf1
- **266.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e5f72e9105e6463997cb4f37d95547b5
- **267.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84f475b753244c38aa840fdcff92853e
- **267.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5340; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 78711792ff4544a39bc9935cf95471ba
- **267.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 534313ae14014552ae71274142db34c5
- **267.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c805ed473add400c9aa78a88f4a218c4
- **267.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2865cba2562145e5ba7f11bcc87f65c9
- **267.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ff9d51a5777f4de7baf4317806a65b10
- **267.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9479a092afdb4d65ad63a72ff2fbce60
- **267.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b91d71cc46f44e21a7ab0697a0ff6b4d
- **267.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 82e55d7503a540ae84e1fe7931b8ce5c
- **267.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c4e7c878d3224bf59f0055008b10892d
- **268.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3fb24ce4ee764aa39c32ecdf9c11b9d4
- **268.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 41e7943ba5c8479a9ca536137f0d0023
- **268.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1975f332ff694b8daf2542a1b88814bd
- **268.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f810700b90f044aeb6e61aa8c2e41d8f
- **268.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 05bd3107a78b40f39418632ef7e6f1fe
- **268.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 80d5a6879337436f9894ab440d015870
- **268.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 36be90853c824d8689a8a41932113def
- **268.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4798eaf8ee544de3b13759fffd416ec0
- **268.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed4a905c52b4466ea459278df1d5c00c
- **268.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b05a9995c1cc4dd28b18f2622bf8531d
- **269.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49b4e39d5cef44f199c9733debd6ba57
- **269.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dcc9e7d5374e430f9bb9a0968080153b
- **269.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fdd1d31836134379abcdb1a46850ba93
- **269.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a73ad0822428424c9eeadd6b603e3da1
- **269.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 17b89becab3044369a8ebdf71f572a4c
- **269.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dae606696374438ca24579fac56c75b7
- **269.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3910cbc6537049519924f4ef4db61f06
- **269.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 85274387da44486ab72fcbe51d232483
- **269.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2742c40db0a74bea871ea7f890da1d12
- **269.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3814727fe0a44636b6616fad2cb96988
- **270.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7413c732de77495f94e73a532aa27c36
- **270.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0988ec57cfd94357a15ca2680ab77412
- **270.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2bffe5b1c0c74f68bcfaf4de63fcfa83
- **270.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 49b51e4005e14329be35fbc621c4248a
- **270.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9ace83cc8db4db78e2894a40afc26ec
- **270.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f73692e4ccd5432e87c75cbb40f4c7f7
- **270.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6a551f37a254000b04a867a8901b5e5
- **270.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1acf1508f584483596f218a7ab5b759d
- **270.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: deb14c5c5db84a7393637c1b781c88ae
- **270.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c793c2aa8db4114b21cca81b0c83c25
- **271.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec1a5c295d0a4bb89a6ec9f80e6096c5
- **271.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d59ebeda7d0d46238d917d664e5e7cb8
- **271.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 44cc29581c614cd9bfc1cac47709917c
- **271.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 49ae2a23e02c436ea0cc389eb9296f44
- **271.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b14ae2c219cd4ca8b7819981e5d3e620
- **271.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5428; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 95edde9cff704fa18b34e4a6a91d574b
- **271.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b616a2d4ee845d08414e93b6cabb6a7
- **271.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 730d2be393b44fdda11fe77655fb5d40
- **271.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de5e6395fb034752b5060c2d4b7b8923
- **271.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9e941207fd1b4e189b6668428ca88b83
- **272.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c255bccca6d94eabbc89b24ecb94df62
- **272.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b430c90d4a27418ba574d1e8440ce6c1
- **272.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2eae804915054e569e024c2e39a79470
- **272.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e6df09893ff940e6808a05e56664a370
- **272.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56db336d20bd4bd1b8dbb73bc555c88c
- **272.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76f56bd1eab746868aeeffb9a9c9deff
- **272.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8cbae22f230c4395b56ed2fd76b179f4
- **272.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4cb0e58527164701a1c5705e435d986f
- **272.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: adbdcdd2575249248a17816bc11dea5f
- **272.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 36af057eb56b4a79b9fcce878d8c985c
- **273.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef0c6cb609a84aebb2a8a81963cda4cc
- **273.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ad536a0a31864ad1b1372b7516bc8259
- **273.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ef697f5131e4ef1b90e578377e7ee24
- **273.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: db30cf0176fc486fafec7c0c331d29d2
- **273.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 864248b5c3004916a7d654527fe75661
- **273.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 03ecce4bca10439fbfbb0b23fedab528
- **273.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce905a1f5b7f45089706118f219cb036
- **273.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92e63df335fa4d73bb7399ac21739b70
- **273.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94fca3379d9547b48f58a27c5c837f0f
- **273.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5e4201783472491daf2c795fb4447c3f
- **274.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27eb198beaf2458da6bda41b24667644
- **274.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b0e133098d8f4cf7ae7208b876ed4755
- **274.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01af58af2442468f872a62e10e2932e3
- **274.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d352ab14bf32461996d0f85616ce0e1e
- **274.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54a00d61ead84c90a16b6a05631a4ea6
- **274.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1f87ca8fa284e17a0d657d53850840c
- **274.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d6a3ac0edd1a4ccda2027258e1e29585
- **274.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3af9e0fa72494bb5974f11892729b980
- **274.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb5726dfb1234262a755b1fc71249ab4
- **274.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 337bcad839be4f388c1c297dd90038b7
- **275.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6273ec5b79f45f88cf58a9cf47a541d
- **275.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5500; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f290b189beb7490cb8c4dba658b2abcf
- **275.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd4d7bbec3534dbc97af0ea57d462ce0
- **275.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d05e52fa4fe2448d9f430d815d5c8ccb
- **275.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe81df2bd89249ef965c693dba9616fb
- **275.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5a3b0c659b1c4fa1be035673cd364443
- **275.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4a389d25a734ef8b776198b2529b7a5
- **275.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6205f44ba916452f8199668653755f8c
- **275.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6983f8144de344249e1690af6daa9ec4
- **275.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 317fe35d4d354644bb78d3a85ec3916e
- **276.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ebfc84e4c9d74394ad39cd62bed79c9c
- **276.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dd4b2dab49a948c59d692556869fe19f
- **276.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4eeb7a10b68d4a519a390cc48ff32b21
- **276.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4a381423322b44d1978e93bc9eea9f0a
- **276.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6bae52a4a34c45aea09e83bf73123605
- **276.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72de78ffbdf94a2a9004ec9c890f9df2
- **276.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e6ecf2203e74915a4974b7dc8a6d3ee
- **276.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: bc3c01e841db46aaa4fb6626212415fa
- **276.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a95cb682be94ab6bd1f82cdc6b20337
- **276.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1320973ca9142d680c9fb13b8a46301
- **277.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1f2f02f5c2149b3ad4c0a01f3f1fa8f
- **277.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c22c9311f553447bbdbb95d176cd4a26
- **277.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 354f8e1de3c64a9b84644368477875d8
- **277.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76b2da9dadba4d67aae1c43e94255a8e
- **277.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94988d125afd4dacb9f05b8e3e58a571
- **277.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c2a33b42e80640b6a9c38d41148ed0d1
- **277.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8515797e327845a79a905216e785ec8e
- **277.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2abe24d9c57c470ea9485bfc25b9998e
- **277.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e54a68753284e92bf954bd26d17f43e
- **277.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1ec74975181c41f2a9bc4ed3be37d5c5
- **278.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f56fbc3d63cb43d2b2afae831c062eb6
- **278.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 155674a4d26c4b7f9266d804d9562a50
- **278.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16553050251341d298d411551670d06d
- **278.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b2204d64d48a4aab9b262a362a0e18ca
- **278.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1dd1f2684608404bad5561ce0cfe3b19
- **278.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 047a3403afc5436e8d4f501b51d732c3
- **278.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c482eaa534a940ea8866411a8800644c
- **278.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 77f4e1800e404dd0a988fd429fba5852
- **278.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d70ba17906a44975b8fadb1fd3ec0cef
- **278.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f0131effd95d4752b770a73f5e193503
- **279.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bd4b902637664ac19d67a950f921ee24
- **279.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5580; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: da4c83c50d5941319fccf0215afa1a9f
- **279.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c0f7dbc995124f2f85d1da0dd426fc26
- **279.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 428ef8e4c8804aa198cd57764975719c
- **279.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ee347cab2a0408bb35ee95e004b0707
- **279.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c5ed3c05ba80487294e53989aadf545a
- **279.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 97ac988e94df4e8db1ab0cc6c42488d9
- **279.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 08d230679d2740248ea30ccf972cd304
- **279.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9407e2c0169640b2b7b480d2a44c65cb
- **279.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c8277e6e63fe41a89aa4f9f2a8d06c2e
- **280.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6786e32e94f445cb339f74f4c7b5597
- **280.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7b368ccd5fe148d58d9be06fca86c7ac
- **280.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c13717994f504b0b8a34a62e6300501b
- **280.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 75368f1d13bb4fe78a91823143ad8eea
- **280.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e297401ce4ce40169b67ebb1e572a567
- **280.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 62094576eccc4a0a9c03b1a218b343d9
- **280.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d1a415a6cf845feb44c708a7e2458ee
- **280.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 456ac12b59644d82a2f1d779734a2a1a
- **280.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a6a53f76d3634a3c8e1790c5dddce380
- **280.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b7aaa14f86e4fe7a4881d30e6adc70e
- **281.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dbefa986a1ee480f89c84b316e61b408
- **281.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: bc89baa92c394d019a4e2c295f154495
- **281.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c8204738c5334fa490a253b91e1e46c8
- **281.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 99dcf11f6faa4f2eb21ccfe4fb084c02
- **281.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0497754d9c834ec48fdf0273ae7b0ac6
- **281.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b94c2bd0466f457da65fc5f1628059ed
- **281.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2105dd8bdd54a2e91ad40b7a4010de3
- **281.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f76abeca149416a911cc7b228665784
- **281.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bf07682a2aed46988bb3c2a8f05645ed
- **281.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dd9760c45be74523b25ae20233e2ec9d
- **282.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 199b42e50bd7411f9a922cc30b4f7ea4
- **282.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1c8f3a6b05524f2ca9ca49b704f32690
- **282.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 66bec0611e704c4f9f14aaada7cf2f8a
- **282.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f479df3be963414193a8009dc7d3c2b1
- **282.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c8e300c8deed4514b78eba6b2b707e8c
- **282.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dfd0a444e1d14dcf90dfbb854b97894b
- **282.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 666cc5616fc54a87a4ebc349b0c5fb18
- **282.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 88ad7be0297e4db5b7716ae9a9ec7ee1
- **282.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a9957f7145d45a6a621c50fd7cbe55e
- **282.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0dc1c1abb59e424ead464acccb7c0c6f
- **283.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0965add653c4bbb8d2ebc98b845f9c1
- **283.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 55a0ec73731e4022a6bd1c1f94fd5a3a
- **283.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65dc06d6501a429fbd91440bf740fd39
- **283.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5294694410cf445d818b24c7b5d36c0f
- **283.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2fe6fa569fd4b858b4eb10837e3e594
- **283.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1da625160056446a8986475195d65d7b
- **283.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2aed3c0162e46fd9b756d17276dca7c
- **283.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e8ab5a009e794a36ad0cc6c1c35577dc
- **283.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 848a48b2df274607aebebe6ae9ea4e42
- **283.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4facdc3edb99401480aa8baf063ce4a0
- **284.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6fbdb1963de4ea3928fd6f81e14d588
- **284.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e7fda3b8818d4ef5ba189758ea0ece6b
- **284.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89a53f59ff3a4fc3bb8f790e12428931
- **284.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c935996db5c3492f9aae97c14849dd8e
- **284.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7af5a25750344f67985db15f3f12a924
- **284.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 274457a7d16848af881e3c7cecd63d29
- **284.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd4d1c3e924444dcb1c274fb64e7dea2
- **284.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0cc16de5157941c7860fe61fd7bff2c4
- **284.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 826599bfc7104ab293128239975531d2
- **284.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 004ba97f48834395a36c3726286b41c4
- **285.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bd1e98549571497c947843ec62a1f8fd
- **285.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fd36e80b15f549e4a58101288bf0cf46
- **285.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b02eb8f0b85541b998123aac4ca902ba
- **285.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e0682e6e56d042d786d03c7a9c206bc0
- **285.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac6359bf1c784db39c16a10a7a2a39fa
- **285.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f6a89713cfec4d41878523967b49294a
- **285.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65c5b043b38c41e5ad86c6c07571cd29
- **285.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 378753c63774430ab68b9c75cbf70704
- **285.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5c50a068fbb45819401602501201998
- **285.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8b384b36dcc7409d8e15cebf6916bd47
- **286.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 04fe5b79a1334914ab3c3079bd53ee94
- **286.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b2ea9fea8bc0409580fddeb8c5e15ba3
- **286.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 594d754e28b940e7817874b9e01997ae
- **286.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ee080b6f5d8c41448bf09f84185b6f2c
- **286.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35e0845fb05a4ed99cd291e93980734a
- **286.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 915e8ba639a04840b0e969b5df639355
- **286.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d30e7e205e1457b8a7fbc1b5406087d
- **286.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d3fda406c32648e2a232d959c5267c31
- **286.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c5a12d046f4406b86140100611705af
- **286.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b248c046777640188a80466ab856867f
- **287.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a4a8ed5b0a649418a63d572214b170e
- **287.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5740; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: aa53bac84bca4befa771ea4f781be4a3
- **287.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 33eb7a42449b4bbe906e51621c9444e6
- **287.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 46195979b50e4b0d99a644791a9de739
- **287.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 163ef0ff211c4569ba138bf16b43301e
- **287.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e8144fd4d48e4836bac7af02ed4a987c
- **287.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6132524dc7324047aa52259b02a7d91f
- **287.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 32c1830918614bf99a8ead37951a77e6
- **287.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 80c6fb6f5dea42d881b7c13ded6638bb
- **287.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 37e77f406951485d93f3067ac91ea514
- **288.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1662a1cbff254360bfbb215890ea6f92
- **288.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eae20a33c22445bd9553d8669bb21a00
- **288.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cae67e0e458741b996067e898a202c40
- **288.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: acd5169b9db14194b07ecdd8234f20c8
- **288.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5234e369b1684af9bbf9cb24f1df3096
- **288.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e36bc17860ea4c9ab52ee8bd280e0c8b
- **288.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 182c3ac64799484dbe6641f41af80a97
- **288.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b001cfe6e55e4d47bb9b60bd037f0e2a
- **288.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 870414aac1264cc3ab660a292d6be6fe
- **288.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44e0d54d5552443eaceab1a746e588f8
- **289.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2275d82b8d549179d262a645d8328b5
- **289.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 922b2e7fbabb4c6cbae98f5a99d82f29
- **289.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4aae715cc272418c9f42861f6100c3ef
- **289.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 27cf63494279496fb4583a39b7c6fe57
- **289.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 70cc93862ac74e0aa2a67ff14b1a26d4
- **289.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8bbe845a74344450b1148ceebd35c945
- **289.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ecaae509e9e4689b4ab29840bbac671
- **289.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c8a70f3e1834429fb768ab91488e7bd0
- **289.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e165cc16e7a4b588265705ece83e9f2
- **289.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 30f2839e5eff4c4997d09cb2c1a2b167
- **290.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5cd71e825a84d109125825f3e5eb144
- **290.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47f5cf67517e4adb995a0ba19406a4bb
- **290.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24020e608de9426897f0f5bfcf8e7898
- **290.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 471e39c1915b4000b050c7cd24cbcf40
- **290.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c33139930974f3e81add37662539267
- **290.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af36bfec2d454c0490792e09eae72938
- **290.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 67351bb74c8c4ed5b2e0e09e45f1762e
- **290.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7b4a24993bb64fa9b2a145be6f95de68
- **290.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40906dd8adc940e8844ffdadf408bd6e
- **290.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7493be717ee24c668ba5a2ec9e2de5a4
- **291.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3c92880f0c243ef93b77f46ca8e2364
- **291.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 130a1043bb0943c78678fbe0d603509a
- **291.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 886919af9965438ca7fea974fc1a39d1
- **291.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b54fc4e33b24230aaab3be947280eb9
- **291.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4498bfa5f81842d4b5fa53463d6f1179
- **291.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5828; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 23cf42ade3784ed7914e5c58ae2a9cd5
- **291.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38b74055c4b04c7384f78906c76d9e5e
- **291.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d66e35e077644274a77dbc05adc715ee
- **291.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b09f8f97e5d14db3acdf651cc522ca84
- **291.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5aa879f21c8045e282306a45735a828a
- **292.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2bd7d1725990489293dd658ccf03fa5f
- **292.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 711fc991b1cb4efbbe0ddaf21213d830
- **292.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31203a7e22484611acab2052c8c01c6c
- **292.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7f3c48a7e4bf479c920dbc9311c15fdf
- **292.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4693311a686940ecb74d6afccf0e2ebb
- **292.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3f565105f904d76a94882f44829b345
- **292.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a785bde1bf248c08062d5d81aa63b9a
- **292.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7d9e0febb20a47d79b24c4ebbc20c955
- **292.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e43c24236ca940e9b204c9d922e23255
- **292.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7478daf5d0548079356dc0def54edb7
- **293.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12a950627b56482886ca30763cbd030f
- **293.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 94736e32d83546bb93811b0dcdc710fe
- **293.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af9125f4d70d4f50b35bb74391e4919c
- **293.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b3fcb8994394c4294660a6ff64dc045
- **293.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cfb1b8b3ebab442e8285ef4951db5a6e
- **293.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9e19820a552647bbb808e8f4694e5173
- **293.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc81951f18c347c49fba078688f69ff6
- **293.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8643b4aa55614086b8e69caf102e73ed
- **293.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c61d5be487f49c9989458802b151571
- **293.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 86ee623b39a04fe6919fcaf94bafb1de
- **294.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 685d39d76e76456aa9276e923df0e587
- **294.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c2bf1e36a3d4652a393bf3905a77b93
- **294.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 65e9d2104d994292ad86cfc124bb2645
- **294.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 82a4be54dddd47f9b4dea7bb47fea702
- **294.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11925c40589d4c1dbbc5b968f8cb0baa
- **294.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d27ec5a726724573af7ef2085f1bf054
- **294.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6032073f49b3405388f20e25330e0bd7
- **294.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: db2dab6bf632451fbb8be0c1ebfd317d
- **294.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f6d52d3eabe4b8eab53e6512f17122d
- **294.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6e58942ec9e4302af7e806c6109c0af
- **295.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f61aa889b8174c4da3c29f1c83c7f5d0
- **295.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a74ae3972ec646e1acfe2a7b33f3c21a
- **295.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed466fee3a9c4626a4280f252f62f75f
- **295.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b6817ff237947148c53db89e7b0e3fc
- **295.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d44b58065654cb4b41d28cb9992a14b
- **295.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5908; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ebbd1f35ea414f97bce336722d3010d3
- **295.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff1c10f5170d4cb9b2d54c99ebad6d03
- **295.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 56b302c6c7574588b8d114f10383db01
- **295.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84be0df8ecad4874a106a306154723f0
- **295.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d82ab9a3e2bf4c47b8ffd13684d13c10
- **296.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1dfa415ebf9b4912b3facb87655cebce
- **296.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fb45d1a51df14eb5a16cc90afdfda70a
- **296.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a007d6a59b1b4f4f9351563268e5e7da
- **296.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1c1a90871e834b158a726d62c0c9670b
- **296.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0cd2d7bb49314621bcd8d11ec2177d1e
- **296.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c59aec7b524141bca9befa9fd5731edb
- **296.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a28a293c679b48358de1715e64aac25a
- **296.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 95b0eea92ca94806be7f37c9ebda161b
- **296.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4ac101962c34eb6a23afc9c0c853d0c
- **296.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 999f9be3d2194f50a0cb2fa26e791e8f
- **297.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 98b9747e8d0e4913ab368a8e119c82f7
- **297.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1293730d0d504a34b2b0abef6dcc2ee0
- **297.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f517e7615d544a89a48a4e5796945a9e
- **297.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b33a6d2967041b4ac649f38b6599060
- **297.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c86dd4b64fa744478dfa09fe5154cc5c
- **297.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0df6aae2d42949099483da958b13a69f
- **297.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8130295fc4054d19b43d94824b6074d4
- **297.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f73ea050bbe341c7a6099b62307371f8
- **297.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b30dc8a75af34174a4bbf4be3d7cca7f
- **297.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a3b0d143690f4961aba8e8fd0a452cd2
- **298.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 22f51a3d442f464c81f51f110b4b177e
- **298.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9726ffc597174cb7aba8b62c856f8ca7
- **298.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6df7967a2144ec1a08fe6ead9683cde
- **298.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6d6ac554f7ce465c94b59a872a1ca1ec
- **298.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 91fbda02366c4d5d89af0d3bb88aa1d6
- **298.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c53b320e9e5460fbbd739e9424502df
- **298.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4863803117894c7bab42ba04f94285e6
- **298.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 24ff444698144270beed37b061f0c5c5
- **298.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3caef6bb87c4ef5bcb5132ad55c85f5
- **298.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7e503331103b4112be80f41d1a12b13f
- **299.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88f9c4e1ddb243a9af7fc7580db7d957
- **299.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 32ea590bed2d4e60af62ad87e694d904
- **299.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a6bdbb7e7241454b876b32a8b04e79b6
- **299.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a874545ad654265bbdf0ea981184858
- **299.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74bcc583712c4b3ba2488533f76e67c2
- **299.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5988; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 2d235723cc91457d965328c4f08bc791
- **299.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60de10a996804d579f077eceb57dde44
- **299.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d98ee359c354fcab75258f8bb4ba3cf
- **299.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 44e51776dfcb4530ba9a307c6db64fa3
- **299.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 58e2e4d56f9040a49102e2068af3dbe5
- **300.06s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 30bedb7869b3435ca6020373eeacf4b1
- **300.06s | G4** Inputs released during interruption; refs: 71b58772407246649757fdc3a9ac74b7

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 2; Not applicable: 6; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 3, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 3, "timed_out": 1}

Classification freshness: `current`; classification duration: `125.53s`; investigation duration this resume: `529.143s`; cumulative investigation duration: `529.142s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1154.179s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V889-01 | incomplete | incomplete | 80.769 | 200.0 |  |
| V889-01-gap | timed_out | timed_out | 200.542 | 200.0 | TimeoutError: investigation exceeded 200.0s wall-clock budget |
| V889-04 | incomplete | incomplete | 188.832 | 200.0 |  |
| asteroid_capitalist:visual_quality_not_assessed | incomplete | incomplete | 58.999 | 200.0 |  |

Codex reported 4 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


