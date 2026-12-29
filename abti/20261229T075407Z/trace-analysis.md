# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "gcastarter", "benchmark_version": "V4.5.12-GCA-Starter", "duration_override_s": null, "duration_s_per_game": 300.0, "games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "headless": true, "model": "qwen4-35b-a3b-compact", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "20261229T075407Z_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.05487438202447005, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.05487438202447005, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V4.5.11-GCA-Starter"}, {"classification": "historical_context", "compatible": false, "reference": "V3.3.121-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 29353, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 8683, "http_requests": 21, "model_calls": 21, "prompt_tokens": 170964}, "bytes_written": 10062108, "dropped": 0, "dropped_essential": 0, "events": 9050, "finalized": true, "flush_complete": true, "flush_duration_s": 8.194404654204845e-05, "instrumentation_overhead_s": 0.6544038811698556, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.21013261331245303, "total_instrumentation_overhead_s": 0.6544038811698556, "trace_bytes": 10062108, "trace_writer": {"bytes_written": 10062108, "dropped": 0, "dropped_essential": 0, "events": 9050, "flush_complete": true, "flush_duration_s": 8.194404654204845e-05, "instrumentation_overhead_s": 0.6544038811698556, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.21013261331245303, "total_instrumentation_overhead_s": 0.6544038811698556, "trace_bytes": 10062108, "write_errors": 0, "writer_busy_s": 1.0480038155801594, "writer_terminated": true, "written": 9050}, "write_errors": 0, "writer_busy_s": 1.0480038155801594, "writer_terminated": true, "written": 9050}, {"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 10171, "http_requests": 29, "model_calls": 29, "prompt_tokens": 146573}, "bytes_written": 8732550, "dropped": 0, "dropped_essential": 0, "events": 4376, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00025407783687114716, "instrumentation_overhead_s": 0.643783921841532, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.16824435349553823, "total_instrumentation_overhead_s": 0.643783921841532, "trace_bytes": 8732550, "trace_writer": {"bytes_written": 8732550, "dropped": 0, "dropped_essential": 0, "events": 4376, "flush_complete": true, "flush_duration_s": 0.00025407783687114716, "instrumentation_overhead_s": 0.643783921841532, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.16824435349553823, "total_instrumentation_overhead_s": 0.643783921841532, "trace_bytes": 8732550, "write_errors": 0, "writer_busy_s": 1.0193649160210043, "writer_terminated": true, "written": 4376}, "write_errors": 0, "writer_busy_s": 1.0193649160210043, "writer_terminated": true, "written": 4376}, {"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 26675, "http_requests": 29, "model_calls": 29, "prompt_tokens": 235633}, "bytes_written": 5413922, "dropped": 0, "dropped_essential": 0, "events": 5726, "finalized": true, "flush_complete": true, "flush_duration_s": 8.861604146659374e-05, "instrumentation_overhead_s": 0.5246014576405287, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.14626376749947667, "total_instrumentation_overhead_s": 0.5246014576405287, "trace_bytes": 5413922, "trace_writer": {"bytes_written": 5413922, "dropped": 0, "dropped_essential": 0, "events": 5726, "flush_complete": true, "flush_duration_s": 8.861604146659374e-05, "instrumentation_overhead_s": 0.5246014576405287, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.14626376749947667, "total_instrumentation_overhead_s": 0.5246014576405287, "trace_bytes": 5413922, "write_errors": 0, "writer_busy_s": 1.1269139719661325, "writer_terminated": true, "written": 5726}, "write_errors": 0, "writer_busy_s": 1.1269139719661325, "writer_terminated": true, "written": 5726}, {"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 12540, "http_requests": 50, "model_calls": 50, "prompt_tokens": 104405}, "bytes_written": 8913768, "dropped": 0, "dropped_essential": 0, "events": 9230, "finalized": true, "flush_complete": true, "flush_duration_s": 7.115397602319717e-05, "instrumentation_overhead_s": 0.39901311532594264, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 8, "saturation": 0, "serialization_s": 0.16370542324148118, "total_instrumentation_overhead_s": 0.39901311532594264, "trace_bytes": 8913768, "trace_writer": {"bytes_written": 8913768, "dropped": 0, "dropped_essential": 0, "events": 9230, "flush_complete": true, "flush_duration_s": 7.115397602319717e-05, "instrumentation_overhead_s": 0.39901311532594264, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 8, "saturation": 0, "serialization_s": 0.16370542324148118, "total_instrumentation_overhead_s": 0.39901311532594264, "trace_bytes": 8913768, "write_errors": 0, "writer_busy_s": 0.64840491511859, "writer_terminated": true, "written": 9230}, "write_errors": 0, "writer_busy_s": 0.64840491511859, "writer_terminated": true, "written": 9230}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4807, "mean_s": 0.059781, "p95_s": 0.0842, "threshold_s": 0.5}`

### R-02 — Decision latency: WARNING
Expected: Decision latency stays within the configured threshold.
Observed: 108 latency samples are invalid or exceed 2.000s.
Value: `{"count": 2130, "mean_s": 0.44214136987769354, "p95_s": 2.382960716029629, "threshold_s": 2.0}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ccf0db35ce23416ab7b3685203af820c` at `17.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `629eed4fa64341ad97c0ef8af1d439b9` at `20.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `64c1c6c65c5f49d4851e4fc789a55dac` at `22.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5a32a05f62bb41c1adbb537273aa66a3` at `24.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4daf6cdc5e9549e1a46f7acf8b0753a3` at `26.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9421b76633e34df59fbc8ad0c040cada` at `29.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1c14f12f299040079d575a77e29230a3` at `32.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d1d1f1ffd3954a979c7b392d1f09f485` at `34.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cbd5cb15d02c4a599a61f3ee448d7e87` at `37.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2f7361d4744b46b0a2c6a6e419f683de` at `39.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `910ea83794614b019c407768563b4d13` at `41.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `524c877b85ff4768aa3d4a3b8aef16b8` at `44.4s`.

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4807, "mean_s": 0.127953, "p95_s": 0.2336, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 1075, "trace_errors": 1075}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `1832774cc3a443d988f6485f6a51a72d` at `19.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `06fda578c1584f6e988b2ead0c86efc2` at `19.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `4a9f28bcf34e4aafb9035800d0888f1e` at `20.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f8af7aad6aae425191ddc08df5fa1789` at `20.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d77bd4cbac3d41849be52936bf4f158b` at `21.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `ccfd44385af84b9db4d468fe6f847b60` at `22.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `47cdfa0c8a264973a717889f0d99081c` at `22.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `47cbea29954a44948b4e8a0ee648a95c` at `23.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `512ac41f4a354fe5985208b559201fd5` at `23.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `dab0d35f23834b5baddfb06bc0ebfa4d` at `24.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `c53c387ee65040f7982607d1f6065a64` at `25.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `4d66f5b539e64f97870459d24fa1f2ec` at `25.6s`.

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure or response parsing failure occurred during gameplay.
Value: `{"actual_timeouts": 0, "completed_requests": 129, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 129, "successful_responses": 129, "valid_empty_actions": 0, "valid_empty_requests": 0}`
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `3bb184d019e64adb872a80e9c3ca53c6` at `299.6s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 129, "responses": 130, "unmatched": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 855, "lifecycle_owner_samples": 855, "lifecycle_samples": 855, "recovery": null}, "blarglike": {"decision_count": 199, "lifecycle_owner_samples": 199, "lifecycle_samples": 199, "recovery": null}, "cavebots": {"decision_count": 393, "lifecycle_owner_samples": 393, "lifecycle_samples": 393, "recovery": null}, "off_line": {"decision_count": 683, "lifecycle_owner_samples": 683, "lifecycle_samples": 683, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 5, "samples": [{"completed_actions": 445, "delta": -46, "effective_actions": 399, "game": "asteroid_capitalist", "issue": "effective action total differs from traced completed actions"}, {"completed_actions": 445, "game": "asteroid_capitalist", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 409}, {"completed_actions": 48, "delta": -1, "effective_actions": 47, "game": "blarglike", "issue": "effective action total differs from traced completed actions"}, {"completed_actions": 228, "delta": -81, "effective_actions": 147, "game": "cavebots", "issue": "effective action total differs from traced completed actions"}, {"completed_actions": 228, "game": "cavebots", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 165}]}, "asteroid_capitalist": {"completed_actions": 445, "completed_execution_ids": {"count": 399, "samples": ["000911aa4fd545b593c7210c58efb611", "0025f6758b754675a620315e670ec3b1", "00707b8ab9d142a89c4fae22e4ce5cd1", "00d795d739044cb695dda84f30590058", "0116666c67134ed8aaf306289249c27b"]}, "completed_programs": 399, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 409, "cpu_suppressed_by_lifecycle": 409, "dispatched_actions": 409, "effective_actions": 399, "effective_minus_traced_completed": -46, "physical_execution_ids": {"count": 409, "samples": ["000911aa4fd545b593c7210c58efb611", "0025f6758b754675a620315e670ec3b1", "00707b8ab9d142a89c4fae22e4ce5cd1", "00d795d739044cb695dda84f30590058", "0116666c67134ed8aaf306289249c27b"]}, "physical_inputs": 503, "selected_action_decisions": 409, "selected_decisions": 855, "selected_execution_ids": {"count": 409, "samples": ["000911aa4fd545b593c7210c58efb611", "0025f6758b754675a620315e670ec3b1", "00707b8ab9d142a89c4fae22e4ce5cd1", "00d795d739044cb695dda84f30590058", "0116666c67134ed8aaf306289249c27b"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}, "blarglike": {"completed_actions": 48, "completed_execution_ids": {"count": 47, "samples": ["03bddd62122c445abd68ffd4540632e6", "0703ea84c24c4bee9168056745c364e6", "0c8a8376bb2348079291e5e9f4d3fc34", "0ec59700a5be4622a4c73b76d8062aba", "172981f4616b4f718653cba3aff7b87a"]}, "completed_programs": 47, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 151, "cpu_suppressed_by_lifecycle": 151, "dispatched_actions": 151, "effective_actions": 47, "effective_minus_traced_completed": -1, "physical_execution_ids": {"count": 151, "samples": ["00100b01e8ca4738b3b8378a3c61359f", "02026adc27a44909aca07987da0af876", "02a4320b71f947da9caa21976d3ce0b8", "03341f1775b345e1a9dfeacd90adbe88", "03517974b29d44bca485584c2e6fde67"]}, "physical_inputs": 151, "selected_action_decisions": 151, "selected_decisions": 199, "selected_execution_ids": {"count": 151, "samples": ["00100b01e8ca4738b3b8378a3c61359f", "02026adc27a44909aca07987da0af876", "02a4320b71f947da9caa21976d3ce0b8", "03341f1775b345e1a9dfeacd90adbe88", "03517974b29d44bca485584c2e6fde67"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}, "cavebots": {"completed_actions": 228, "completed_execution_ids": {"count": 147, "samples": ["010ca4f318374231bbc72ac39ec6c49b", "02a43d0a32b749a78bf06ccb1df16752", "02e8c0d24cb943619d549541f3f54d97", "034d945b535c4ac48ac8eec48d7ed6b9", "07dc966d7a8c4499827c7065b12e39e6"]}, "completed_programs": 147, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 165, "cpu_suppressed_by_lifecycle": 165, "dispatched_actions": 165, "effective_actions": 147, "effective_minus_traced_completed": -81, "physical_execution_ids": {"count": 165, "samples": ["010ca4f318374231bbc72ac39ec6c49b", "0111667b3ebe41bc9083c4b7a40f1f72", "02a43d0a32b749a78bf06ccb1df16752", "02e8c0d24cb943619d549541f3f54d97", "034d945b535c4ac48ac8eec48d7ed6b9"]}, "physical_inputs": 238, "selected_action_decisions": 165, "selected_decisions": 393, "selected_execution_ids": {"count": 165, "samples": ["010ca4f318374231bbc72ac39ec6c49b", "0111667b3ebe41bc9083c4b7a40f1f72", "02a43d0a32b749a78bf06ccb1df16752", "02e8c0d24cb943619d549541f3f54d97", "034d945b535c4ac48ac8eec48d7ed6b9"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}, "off_line": {"completed_actions": 341, "completed_execution_ids": {"count": 341, "samples": ["013469a0661041318b9b325165717a4e", "021becca54e54fc0a5a00d7117cc3625", "02b6c78db3ed49e5994b4875f378d628", "03585a85862643f28416afb73e44eed0", "038a63c0b231439bb0d39aeb453c2f2d"]}, "completed_programs": 341, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 342, "cpu_suppressed_by_lifecycle": 342, "dispatched_actions": 341, "effective_actions": 341, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 341, "samples": ["013469a0661041318b9b325165717a4e", "021becca54e54fc0a5a00d7117cc3625", "02b6c78db3ed49e5994b4875f378d628", "03585a85862643f28416afb73e44eed0", "038a63c0b231439bb0d39aeb453c2f2d"]}, "physical_inputs": 485, "selected_action_decisions": 342, "selected_decisions": 683, "selected_execution_ids": {"count": 342, "samples": ["013469a0661041318b9b325165717a4e", "021becca54e54fc0a5a00d7117cc3625", "02b6c78db3ed49e5994b4875f378d628", "03585a85862643f28416afb73e44eed0", "038a63c0b231439bb0d39aeb453c2f2d"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 934, "started": 1046}, "terminal_executions": 934}`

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
Value: `{"deadline_comparisons": 0, "games": {"asteroid_capitalist": {"count": 21, "median_s": 4.59527886309661, "p95_s": 6.90805206191726}, "blarglike": {"count": 29, "median_s": 3.938578537898138, "p95_s": 5.718603489222005}, "cavebots": {"count": 29, "median_s": 6.903873645002022, "p95_s": 9.133026804076508}, "off_line": {"count": 50, "median_s": 1.3507339869393036, "p95_s": 2.1850830391049385}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.000/298.000s=1.000 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.200/299.200s=1.000 > 0.500 (uncertainty branch); off_line: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.59999999999997, "observed_s": 299.59999999999997}, "blarglike": {"fraction": 1.0, "lifecycle_s": 298.0, "observed_s": 298.0}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.2, "observed_s": 299.2}, "off_line": {"fraction": 1.0, "lifecycle_s": 299.6, "observed_s": 299.6}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.59999999999997, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 298.0, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.2, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"20261229T075407Z_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261229T075407Z_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261229T075407Z_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261229T075407Z_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 2130 | 95.887 | 0.44214136987769354 / 2.382960716029629 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 130 | 5.852 | 3.798975779855436 / 8.29700766899623 | 129 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 130 (100.0%) |

Physical execution owners (from confirmed action feedback): {"gamescaling": 132}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 855 | 0.1815846327409061 / 0.4156940069515258 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 21 | 4.74727514464896 / 6.90805206191726 | 21 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 21 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/21 | 0.0% | no accepted, applicable guidance influence record (21) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 108 | 0 / 0 | 59 | 0 | 0.0 | 0 |
| 30.0–60.0 | 51 | 0 / 0 | 39 | 0 | 0.0 | 0 |
| 60.0–90.0 | 94 | 0 / 0 | 51 | 0 | 0.0 | 0 |
| 90.0–120.0 | 139 | 0 / 0 | 73 | 0 | 0.0 | 0 |
| 120.0–150.0 | 81 | 0 / 0 | 46 | 0 | 0.0 | 0 |
| 150.0–180.0 | 104 | 0 / 0 | 57 | 0 | 0.0 | 0 |
| 180.0–210.0 | 50 | 0 / 0 | 38 | 0 | 0.0 | 0 |
| 210.0–240.0 | 96 | 0 / 0 | 53 | 0 | 0.0 | 0 |
| 240.0–270.0 | 82 | 0 / 0 | 49 | 0 | 10.0 | 0 |
| 270.0–300.0 | 50 | 0 / 0 | 38 | 0 | 0.0 | 0 |
| 300.0–301.136859848164 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `2bf1d838379b4366a431092f29b3d857` |
| 1.4 | 0 | 0 | 0.0 | 0 | `d64fcf76ed1343b1b4f18451eb938aa9` |
| 2.8 | 0 | 0 | 0.0 | 0 | `5691bcd9e6394532aa4eb28b99d3951f` |
| 3.8 | 0 | 0 | 0.0 | 0 | `e206d858927b41278e90798d3b16da74` |
| 4.8 | 0 | 0 | 0.0 | 0 | `382717d1adf94e9baf8dbfedb3e9b393` |
| 5.8 | 0 | 0 | 0.0 | 0 | `6390ba697cff43aa886bb084a9fda385` |
| 6.8 | 0 | 0 | 0.0 | 0 | `6a3c52d7fd7f4f9c92cb648fc3c56ed8` |
| 7.8 | 0 | 0 | 0.0 | 0 | `71cea2fab5a04ff18995b63b831d0289` |
| 8.8 | 0 | 0 | 0.0 | 0 | `c855e064b1ec4623b3a699fc35a05c71` |
| 9.8 | 0 | 0 | 0.0 | 0 | `4f323c7a8dac4a4c814e887b0573cf9c` |
| 10.8 | 0 | 0 | 0.0 | 0 | `70529e6ba9314cb3aae988af7c2b021a` |
| 11.8 | 0 | 0 | 0.0 | 0 | `cab9e3d5dea6417c9e643f97de490333` |
| 12.8 | 0 | 0 | 0.0 | 0 | `e232c309a2d24942b40079bfee1a048f` |
| 13.8 | 0 | 0 | 0.0 | 0 | `7b604b88bb8345628c27ae4021a0ed15` |
| 14.8 | 0 | 0 | 0.0 | 0 | `beeb34fa1b6f430e803f4b1e1aeb2a6f` |
| 15.8 | 0 | 0 | 0.0 | 0 | `4f0f2900845245f0b6b4aa0d6ec9f2fc` |
| 16.8 | 0 | 0 | 0.0 | 0 | `91c58f5f21fe4158be21b225e7bdb80c` |
| 17.8 | 0 | 0 | 0.0 | 0 | `4fcd101859034fdb96d0b309c38f0fac` |
| 19.0 | 0 | 0 | 0.0 | 0 | `81c883726abd43fdbde609b4631bfd48` |
| 20.6 | 0 | 0 | 0.0 | 0 | `75046753f4304948a2ba33af9223f593` |
| 22.0 | 0 | 0 | 0.0 | 0 | `a34eaa2d21f64f80a9c91b526770a9cd` |
| 23.6 | 0 | 0 | 0.0 | 0 | `eddd3d159f4343028f28ee5befa119fd` |
| 25.0 | 0 | 0 | 0.0 | 0 | `ed47b9ca46614b9b9a599a19fa39b5bf` |
| 26.6 | 0 | 0 | 0.0 | 0 | `3638cf26b2e0490aaa947e271a5652de` |
| 28.0 | 0 | 0 | 0.0 | 0 | `e53a9991e5ba4854975ad1e3f9c2df92` |
| 29.6 | 0 | 0 | 0.0 | 0 | `37b6a0234a4849f8ab3fde5e46a4a77a` |
| 31.0 | 0 | 0 | 0.0 | 0 | `63629e13e8ed4dd6b0e037391980451a` |
| 32.6 | 0 | 0 | 0.0 | 0 | `441aaf0d2b37424f980319b4bd7fa846` |
| 34.4 | 0 | 0 | 0.0 | 0 | `97fe947fdd144aebadea6af219d2e226` |
| 36.0 | 0 | 0 | 0.0 | 0 | `f0ad2e871b38423f855d328fff5985b5` |
| 37.4 | 0 | 0 | 0.0 | 0 | `f1190a2ba0604cbd89732d27019b4265` |
| 39.0 | 0 | 0 | 0.0 | 0 | `975797cc78a24452a731fe74f024ba6a` |
| 40.4 | 0 | 0 | 0.0 | 0 | `bd2a285fa24642c8991375cd70d96929` |
| 42.0 | 0 | 0 | 0.0 | 0 | `2769ec03677b44178189eab6924feb8d` |
| 43.4 | 0 | 0 | 0.0 | 0 | `535d34a2ae6e46e69b712da54f9ec069` |
| 45.0 | 0 | 0 | 0.0 | 0 | `df661082b3804a38acaa43749f081d61` |
| 46.4 | 0 | 0 | 0.0 | 0 | `ac0d90923eff4435a4864dc232d468e0` |
| 48.0 | 0 | 0 | 0.0 | 0 | `e1cb6ffd9ad945eba683eb2daebe3f8d` |
| 49.4 | 0 | 0 | 0.0 | 0 | `265fedcb5a924cc68e7188b41bdce81e` |
| 51.0 | 0 | 0 | 0.0 | 0 | `2c6b3422f13d4548a8420f519550f282` |
| 52.4 | 0 | 0 | 0.0 | 0 | `af73c0fcca894f10b2f9d8081862f034` |
| 54.0 | 0 | 0 | 0.0 | 0 | `d63b0709897e4e4b94c50876f179cfa9` |
| 55.4 | 0 | 0 | 0.0 | 0 | `182a2f6b4a654ff88d121b3190ff7c57` |
| 57.0 | 0 | 0 | 0.0 | 0 | `082e97ac703c4fe5a629cfbe3ad5371c` |
| 58.4 | 0 | 0 | 0.0 | 0 | `8fb24773bf8a4ff9b6e94639fc5a34bc` |
| 60.0 | 0 | 0 | 0.0 | 0 | `765f0fc7f9f24e6bb459abc8440a5db6` |
| 61.4 | 0 | 0 | 0.0 | 0 | `d0ac41d52e564fa180f3ffa45399a1eb` |
| 63.0 | 0 | 0 | 0.0 | 0 | `6e00cbaccbc74099a0fb91b6711315ee` |
| 64.8 | 0 | 0 | 0.0 | 0 | `80cb132a4cde4d0da9cd3d771b27313b` |
| 66.2 | 0 | 0 | 0.0 | 0 | `7ca27431978f4dd79a149a40f785d5e0` |
| 67.8 | 0 | 0 | 0.0 | 0 | `88d7ec97255b4af1b863c42752a3e20f` |
| 69.2 | 0 | 0 | 0.0 | 0 | `2f9adef63623492796fcb71b872c1cec` |
| 70.8 | 0 | 0 | 0.0 | 0 | `24b9f901ca5d4a818bcb15afd4d0811a` |
| 72.2 | 0 | 0 | 0.0 | 0 | `23975a8128fe4f42b0023ededd761f49` |
| 73.8 | 0 | 0 | 0.0 | 0 | `3b7e43b5956e4d7183ef2e0b50c2dfba` |
| 75.6 | 0 | 0 | 0.0 | 0 | `594524cbecee4c35a00fbdac54e5951a` |
| 77.2 | 0 | 0 | 0.0 | 0 | `491f1e1d233b477fa5ddd5d7f3d390e6` |
| 78.2 | 0 | 0 | 0.0 | 0 | `ba33419b1d8d4f79b9db3d139c1d719e` |
| 79.2 | 0 | 0 | 0.0 | 0 | `447945b695dc4d2ca979ed14ed750fa5` |
| 80.2 | 0 | 0 | 0.0 | 0 | `5168cbdc5a9247a1a618fae00d8c3802` |
| 81.2 | 0 | 0 | 0.0 | 0 | `a8b46416a1664934afcc400c65472b60` |
| 82.2 | 0 | 0 | 0.0 | 0 | `d29c40b207b9411ea30ff915dcce65e6` |
| 83.2 | 0 | 0 | 0.0 | 0 | `8640abcc5c994e61ac9543d8f493d2be` |
| 84.2 | 0 | 0 | 0.0 | 0 | `4aa684e5944f4ea5a2fee5a5e14b5639` |
| 85.2 | 0 | 0 | 0.0 | 0 | `efeff986960f410299c8f91678280423` |
| 86.2 | 0 | 0 | 0.0 | 0 | `7dddd4c72d0f46d3bfa5f321ced06f78` |
| 87.2 | 0 | 0 | 0.0 | 0 | `81d424f136cf4e85b1e475e7ada16b20` |
| 88.2 | 0 | 0 | 0.0 | 0 | `d4c69b46225b4dc1aba1ac2c5b3dda4e` |
| 89.2 | 0 | 0 | 0.0 | 0 | `e1ee1f6d1f1d406f8de6e414a0a333ad` |
| 90.2 | 0 | 0 | 0.0 | 0 | `444e118ef56d4549be0c16f03cfe432f` |
| 91.2 | 0 | 0 | 0.0 | 0 | `9ae13f10f5e04fee9d132825fd9cef4b` |
| 92.2 | 0 | 0 | 0.0 | 0 | `f89e80dd1bed40cfa141b66e3d50c02f` |
| 93.2 | 0 | 0 | 0.0 | 0 | `53eefbd9677845279a1fe3dae529e6af` |
| 94.2 | 0 | 0 | 0.0 | 0 | `f41951ecc9964f4ba07a1904e721eeed` |
| 95.2 | 0 | 0 | 0.0 | 0 | `b092f650612446d8b46bfc581fba54dd` |
| 96.2 | 0 | 0 | 0.0 | 0 | `2b55e55b27c44ce892233a053a7aefb0` |
| 97.2 | 0 | 0 | 0.0 | 0 | `591729888f994637aa58bee013e0c96d` |
| 98.2 | 0 | 0 | 0.0 | 0 | `4639bb299ab14e1ebb427966127ef64b` |
| 99.2 | 0 | 0 | 0.0 | 0 | `fd5eec83369b4296bac89e7134eb015d` |
| 100.2 | 0 | 0 | 0.0 | 0 | `b91b3bd9a22246469686936ee37e0740` |
| 101.2 | 0 | 0 | 0.0 | 0 | `c00fc087903c4bc0a201e0d9c5ed6036` |
| 102.2 | 0 | 0 | 0.0 | 0 | `d8e5538224584a11a8fdb8bd521082df` |
| 103.2 | 0 | 0 | 0.0 | 0 | `45ecf8ff407c4befa9ddd0e56351aa7f` |
| 104.2 | 0 | 0 | 0.0 | 0 | `025e63b856c648c4851128a0f7f0147b` |
| 105.2 | 0 | 0 | 0.0 | 0 | `5fc1cc19528a41b0a91e9451fc7a1ee8` |
| 106.2 | 0 | 0 | 0.0 | 0 | `ad4be11a505d4b5a9099d22fb02ca3fc` |
| 107.2 | 0 | 0 | 0.0 | 0 | `6447e8468b7141879e05c9e700eb32f4` |
| 108.2 | 0 | 0 | 0.0 | 0 | `502680151a7c491ca60b744d9c2e0481` |
| 109.2 | 0 | 0 | 0.0 | 0 | `f69933f2e446465a85439740c96835ea` |
| 110.2 | 0 | 0 | 0.0 | 0 | `1d11df70b7f44a9b80727b34a97dace4` |
| 111.2 | 0 | 0 | 0.0 | 0 | `cb9a7d4180f3499bba2fd71462850e7c` |
| 112.2 | 0 | 0 | 0.0 | 0 | `8698d127e6e34e9c8360447a94a90958` |
| 113.2 | 0 | 0 | 0.0 | 0 | `7e6a5aee9ea8436094bcc973fb624084` |
| 114.2 | 0 | 0 | 0.0 | 0 | `da35fda735b045a095b7325a915d593f` |
| 115.2 | 0 | 0 | 0.0 | 0 | `14f325bf43944ee0bfbc17980554c1af` |
| 116.2 | 0 | 0 | 0.0 | 0 | `f4511f734ff54dc78de11fd195a3f5cd` |
| 117.4 | 0 | 0 | 0.0 | 0 | `0354b7f574c842c4a406c8fe02677016` |
| 119.0 | 0 | 0 | 0.0 | 0 | `c756471485234ed5a6ee699b1755337d` |
| 120.4 | 0 | 0 | 0.0 | 0 | `ffdbba7eff334cfca435134301ce5883` |
| 122.0 | 0 | 0 | 0.0 | 0 | `8b9a282361e34a7e901051d82f2370a5` |
| 123.4 | 0 | 0 | 0.0 | 0 | `30939e58c29a4ac39b6d1443eb185914` |
| 125.0 | 10 | 10 | 0.001736111111111111 | 10 | `8b5a0820fdf048c48f7ebbbf32b52091` |
| 126.4 | 10 | 10 | 0.001736111111111111 | 0 | `31192811e33e4684b0d0250d5386aba1` |
| 128.0 | 10 | 10 | 0.001736111111111111 | 0 | `3d58fbfbd659455f8bb49e5acf22f85c` |
| 129.4 | 10 | 10 | 0.001736111111111111 | 0 | `6b0c4eb9294b4a1a8165b5299f50a215` |
| 131.0 | 10 | 10 | 0.001736111111111111 | 0 | `7d7d7dde2e594e8680210da08d49ec67` |
| 132.4 | 10 | 10 | 0.001736111111111111 | 0 | `32c12f4108334edc86ea37cc6d309692` |
| 134.0 | 10 | 10 | 0.001736111111111111 | 0 | `6fe1e26ea9b1480a92964d9c77db6968` |
| 135.4 | 10 | 10 | 0.001736111111111111 | 0 | `40f8b8b9f83940b18392cc5753b6e679` |
| 137.0 | 10 | 10 | 0.001736111111111111 | 0 | `cb5e0cc2a35f49ad872bb17b9b2273c6` |
| 138.4 | 10 | 10 | 0.001736111111111111 | 0 | `23b52b84c4f14abf90f1102550d15917` |
| 140.0 | 10 | 10 | 0.001736111111111111 | 0 | `2d69b4875fb54631ba576668756a29ee` |
| 141.4 | 0 | 10 | 0.001736111111111111 | -10 | `a37c9348719e4c3b95a9b960f76242ae` |
| 142.4 | 0 | 10 | 0.001736111111111111 | 0 | `1e4626d8a81346e58aefec562dc81c5a` |
| 143.4 | 0 | 10 | 0.001736111111111111 | 0 | `6dc85aa55bef4e5eb7409fc3467e307e` |
| 144.4 | 0 | 10 | 0.001736111111111111 | 0 | `bc06f6dba6454368ba8f778473b375ce` |
| 145.4 | 0 | 10 | 0.001736111111111111 | 0 | `8940bb372c654244b75b247d62812e0a` |
| 146.4 | 0 | 10 | 0.001736111111111111 | 0 | `442aa88743704373ab7168482bbb02d1` |
| 147.4 | 0 | 10 | 0.001736111111111111 | 0 | `e64dd545cee74c2f97c1ed804afc682a` |
| 148.4 | 0 | 10 | 0.001736111111111111 | 0 | `1f44d7d1c2c748c8835f712e50aee8a5` |
| 149.4 | 0 | 10 | 0.001736111111111111 | 0 | `0782b9b67352493684b275e931e1c603` |
| 150.4 | 0 | 10 | 0.001736111111111111 | 0 | `8fc89db5d2f0444aad696805069e06df` |
| 151.4 | 0 | 10 | 0.001736111111111111 | 0 | `0c92421d85da4179962a4de2a7ca5840` |
| 152.4 | 0 | 10 | 0.001736111111111111 | 0 | `c29c25e25dc64a048cdeb0946760cc97` |
| 153.4 | 0 | 10 | 0.001736111111111111 | 0 | `ae09bed9f1bd4c60a8c5bcce9451cce0` |
| 154.4 | 0 | 10 | 0.001736111111111111 | 0 | `99f0a6dadd864f91be9d59edc58cda36` |
| 155.4 | 0 | 10 | 0.001736111111111111 | 0 | `cc5eec5e561d48768f24575883b6e205` |
| 156.4 | 0 | 10 | 0.001736111111111111 | 0 | `3c53864ce82245f1894302518bafeba1` |
| 157.4 | 0 | 10 | 0.001736111111111111 | 0 | `11c50c79bec0420aa2639f809c3a8e04` |
| 158.4 | 0 | 10 | 0.001736111111111111 | 0 | `59737c18e3df42edb8429e301c07fb2a` |
| 159.4 | 0 | 10 | 0.001736111111111111 | 0 | `702f8db19d8d4522a1c55fd11f161591` |
| 160.4 | 0 | 10 | 0.001736111111111111 | 0 | `02f8a32462ed433ba5638d24abc7a4dc` |
| 161.4 | 0 | 10 | 0.001736111111111111 | 0 | `f339e54e34b94230b9056a751120e2ba` |
| 162.4 | 0 | 10 | 0.001736111111111111 | 0 | `767f4cc15799402098a5cf88b5495e04` |
| 163.4 | 0 | 10 | 0.001736111111111111 | 0 | `abb07c04b1e147b89a52f924e680979c` |
| 164.4 | 0 | 10 | 0.001736111111111111 | 0 | `b06d5b960df74ac88a4607c3eb2030a9` |
| 165.4 | 0 | 10 | 0.001736111111111111 | 0 | `aff03d3430044ddc9948e7ae0a3d8c27` |
| 166.4 | 0 | 10 | 0.001736111111111111 | 0 | `290a4ddff6c6437d942b04d26fb4913c` |
| 168.0 | 0 | 10 | 0.001736111111111111 | 0 | `0d9114195d6a4b7dabea9e5fd56acc62` |
| 169.4 | 0 | 10 | 0.001736111111111111 | 0 | `7ff8e3c8a80f43a0983cf42476027bdb` |
| 171.0 | 0 | 10 | 0.001736111111111111 | 0 | `bfbe9888c8604ceebf119e7f75b376d5` |
| 172.4 | 0 | 10 | 0.001736111111111111 | 0 | `f32f17af12494fc4b234c21d8bc31a73` |
| 174.0 | 0 | 10 | 0.001736111111111111 | 0 | `f982db79697640e281afe68c7f1c2b1f` |
| 175.4 | 0 | 10 | 0.001736111111111111 | 0 | `92101752ac414844bf52f4aa9bce4556` |
| 177.0 | 0 | 10 | 0.001736111111111111 | 0 | `c659eaaee35740a791ba1f11d25b763a` |
| 178.4 | 0 | 10 | 0.001736111111111111 | 0 | `110795fb68c8404cbdad7f0c2efe5351` |
| 180.0 | 0 | 10 | 0.001736111111111111 | 0 | `3fa0c1242a734ccd958a6920e4ea294e` |
| 181.4 | 0 | 10 | 0.001736111111111111 | 0 | `62ddbb97e406405b97f445d96a2e94c6` |
| 183.0 | 0 | 10 | 0.001736111111111111 | 0 | `47cc1713258a476a9c3eb0cb92a6fb80` |
| 184.4 | 0 | 10 | 0.001736111111111111 | 0 | `44a82ad5947e43d0824fcf054956eeaf` |
| 186.0 | 0 | 10 | 0.001736111111111111 | 0 | `d61292d33ae7428597a1d0aca74b9e51` |
| 187.6 | 0 | 10 | 0.001736111111111111 | 0 | `5ecf3f40884e4fcf8a49e032771b295a` |
| 189.0 | 0 | 10 | 0.001736111111111111 | 0 | `d034b69a3d924ef58888f0daf18657ec` |
| 190.6 | 0 | 10 | 0.001736111111111111 | 0 | `cc56c1f1f2f742feb9a67c1b707a316a` |
| 192.0 | 0 | 10 | 0.001736111111111111 | 0 | `ac82837ee8fb40db8844e0e48edc40e6` |
| 193.6 | 0 | 10 | 0.001736111111111111 | 0 | `713c30311f1742469cd7b394606aa1f1` |
| 195.0 | 0 | 10 | 0.001736111111111111 | 0 | `d889cc80b34f40baa4cd3c95486050b2` |
| 196.6 | 0 | 10 | 0.001736111111111111 | 0 | `c8273a8a1d2e4ae880186b2852a94db6` |
| 198.0 | 0 | 10 | 0.001736111111111111 | 0 | `7fa001751c2c45369c0922075bdedbd3` |
| 199.6 | 0 | 10 | 0.001736111111111111 | 0 | `e9f3b16293a14c43ac4823e46e71d5a0` |
| 201.0 | 0 | 10 | 0.001736111111111111 | 0 | `6c38e03bb8514136be5da32caf67d3eb` |
| 202.6 | 0 | 10 | 0.001736111111111111 | 0 | `206ce442c2654c31b08c29ab5ffbc892` |
| 204.0 | 0 | 10 | 0.001736111111111111 | 0 | `642d748f26f74dfb88a308bf12b6ace2` |
| 205.6 | 0 | 10 | 0.001736111111111111 | 0 | `a41f9353f1584c7ebe9f878499fb5e2c` |
| 207.0 | 0 | 10 | 0.001736111111111111 | 0 | `8b737d35605044d2a8f40da1fb9561a0` |
| 208.6 | 0 | 10 | 0.001736111111111111 | 0 | `17bab4ac46e24743852c844c5c2a76a3` |
| 210.0 | 0 | 10 | 0.001736111111111111 | 0 | `9bdcc14a3b464b9bb70d54bfedfc0c7a` |
| 211.6 | 0 | 10 | 0.001736111111111111 | 0 | `9836ea33fd6d42ea98fbbf50162871ed` |
| 213.0 | 0 | 10 | 0.001736111111111111 | 0 | `49130dc579f04bc69c24a6ed0c386a0b` |
| 214.6 | 0 | 10 | 0.001736111111111111 | 0 | `e2b7e28373084a909ad4d8053148280b` |
| 216.0 | 0 | 10 | 0.001736111111111111 | 0 | `752cbc99f537444488387e30859582bf` |
| 217.6 | 0 | 10 | 0.001736111111111111 | 0 | `921d8bdf0f564872a7d977024a120173` |
| 219.0 | 0 | 10 | 0.001736111111111111 | 0 | `bd38df2c14e3451db102f1b9b99ebdf3` |
| 220.6 | 0 | 10 | 0.001736111111111111 | 0 | `7653f39a400a4f669fa5ef4922f5b3b4` |
| 222.0 | 0 | 10 | 0.001736111111111111 | 0 | `ae720b5d384d46f587ae390dd70e6a85` |
| 224.2 | 0 | 10 | 0.001736111111111111 | 0 | `23c72aab83c24dc6865531b0fa26cf39` |
| 225.8 | 0 | 10 | 0.001736111111111111 | 0 | `d010fb54cee3442ebb7512fdeb87488b` |
| 226.8 | 0 | 10 | 0.001736111111111111 | 0 | `d904b927c0ca4127947c7e7daf4edff8` |
| 227.8 | 0 | 10 | 0.001736111111111111 | 0 | `c06a511aed384805a9e48c4f95015c57` |
| 228.8 | 0 | 10 | 0.001736111111111111 | 0 | `3f89ff8f8d254daa817011cf50fdde7f` |
| 229.8 | 0 | 10 | 0.001736111111111111 | 0 | `b85b52c278a54b0f8c6f55ff7f840dda` |
| 230.8 | 0 | 10 | 0.001736111111111111 | 0 | `2f513a42631a4c4baec1be492a366755` |
| 231.8 | 0 | 10 | 0.001736111111111111 | 0 | `36d4ac8cd6b44be0828b3dd80f7891ea` |
| 232.8 | 0 | 10 | 0.001736111111111111 | 0 | `d228ac53bb464da9a7697d0c76ed0fac` |
| 233.8 | 0 | 10 | 0.001736111111111111 | 0 | `4dc0ddc70bfd4dc6a3333921014bba81` |
| 234.8 | 0 | 10 | 0.001736111111111111 | 0 | `52a0e2f11a874a0abe11db2ac3c3bdd1` |
| 235.8 | 0 | 10 | 0.001736111111111111 | 0 | `7e08ad54dd7f4ff8abf7356f3c8a3321` |
| 236.8 | 0 | 10 | 0.001736111111111111 | 0 | `6871f53c3b42442eb7a85381e857b7ef` |
| 237.8 | 0 | 10 | 0.001736111111111111 | 0 | `eeb037799fa24c0f8963f627e5a5844d` |
| 238.8 | 0 | 10 | 0.001736111111111111 | 0 | `e90fe22208bb49c38716249baf31b419` |
| 239.8 | 0 | 10 | 0.001736111111111111 | 0 | `bdaa84f45af14e1aa26e2f04f92bd291` |
| 240.8 | 0 | 10 | 0.001736111111111111 | 0 | `24e9e5e195b2476fa79c2334bc17d750` |
| 241.8 | 0 | 10 | 0.001736111111111111 | 0 | `a42d9ba5c9ce4d8990fc3124cdd26467` |
| 242.8 | 0 | 10 | 0.001736111111111111 | 0 | `92d377b5987f43469c349f56b8a88ac0` |
| 243.8 | 0 | 10 | 0.001736111111111111 | 0 | `75884b9c686d4a5d940ca7b7ff6127b6` |
| 244.8 | 0 | 10 | 0.001736111111111111 | 0 | `5677def90412479bb980cb923c546f24` |
| 245.8 | 0 | 10 | 0.001736111111111111 | 0 | `95593fc60b63459db6af3125f9d1fd8f` |
| 246.8 | 0 | 10 | 0.001736111111111111 | 0 | `b6208a3546974f8eaf781febbe81424f` |
| 247.8 | 0 | 10 | 0.001736111111111111 | 0 | `8aa2f486fde64ba687e8c60058f3c2bd` |
| 248.8 | 0 | 10 | 0.001736111111111111 | 0 | `3521a24306694a4c84c2c0606535481f` |
| 249.8 | 0 | 10 | 0.001736111111111111 | 0 | `ead6b2370ba145bfb5a99373f1be7f3c` |
| 251.2 | 0 | 10 | 0.001736111111111111 | 0 | `ca97b24e514f455e9ec657ba034c8c65` |
| 252.8 | 0 | 10 | 0.001736111111111111 | 0 | `f184f24958dd45b59f85083451e0851c` |
| 254.2 | 10 | 10 | 0.001736111111111111 | 10 | `f9f10564d79a43e598f2771c0e5fadd2` |
| 255.8 | 10 | 10 | 0.001736111111111111 | 0 | `b6cf1166adb242b3b01c5054c5b6f5cc` |
| 257.2 | 10 | 10 | 0.001736111111111111 | 0 | `b1596fce98a143d9838e3df1511b5e68` |
| 258.8 | 10 | 10 | 0.001736111111111111 | 0 | `891ee4be6a244878bcdea581adb2c3e4` |
| 260.2 | 10 | 10 | 0.001736111111111111 | 0 | `86fd809e05f2429d8423e995b17281d1` |
| 261.8 | 10 | 10 | 0.001736111111111111 | 0 | `461bd34c3f6942a8a51cbcd00618d325` |
| 263.2 | 10 | 10 | 0.001736111111111111 | 0 | `b7d7c396f94a4deda490ae5249763e3b` |
| 264.8 | 10 | 10 | 0.001736111111111111 | 0 | `f27ee13d3f40491ea9ad1f2bde150670` |
| 266.2 | 10 | 10 | 0.001736111111111111 | 0 | `ba0923e626c845b7a25560545724ed9b` |
| 268.0 | 10 | 10 | 0.001736111111111111 | 0 | `4ee2f9bbbf1b459d89d4c00339a4290f` |
| 269.4 | 10 | 10 | 0.001736111111111111 | 0 | `beca1b2a1bd74fed93cccc3e6498a5fd` |
| 271.0 | 10 | 10 | 0.001736111111111111 | 0 | `7788939600d745a0be8088daf25ce1b6` |
| 272.4 | 10 | 10 | 0.001736111111111111 | 0 | `f21a337224d94c48bfa0f8ae02aba028` |
| 274.0 | 10 | 10 | 0.001736111111111111 | 0 | `3e9394b40ac54baeb539d77b89c036e5` |
| 275.4 | 10 | 10 | 0.001736111111111111 | 0 | `9590f229be604b65a247a18f3375316b` |
| 277.0 | 10 | 10 | 0.001736111111111111 | 0 | `c86a26d24dc34fbdbd18d8365d9a9bd6` |
| 278.4 | 10 | 10 | 0.001736111111111111 | 0 | `2c02ad6dacaf4cfa86e513f412f77677` |
| 280.0 | 10 | 10 | 0.001736111111111111 | 0 | `66da8be39b2f4b5ba7259537e53f8173` |
| 281.4 | 10 | 10 | 0.001736111111111111 | 0 | `5c1b37770acc4f69a3fb743456856ad8` |
| 283.0 | 10 | 10 | 0.001736111111111111 | 0 | `a30d3780562440d0a06bd7d6911c34c2` |
| 284.4 | 10 | 10 | 0.001736111111111111 | 0 | `4cad07b4d9b444cd8a8bf7448163c9f3` |
| 286.0 | 10 | 10 | 0.001736111111111111 | 0 | `7d34160880d34e6d9baf85aa16d32efe` |
| 287.4 | 10 | 10 | 0.001736111111111111 | 0 | `9491acc9adb3429b957e73209664725e` |
| 289.0 | 10 | 10 | 0.001736111111111111 | 0 | `87dc7050dfd447938bf3b7915524675d` |
| 290.4 | 10 | 10 | 0.001736111111111111 | 0 | `d2c6792f821f45bb89287e2458d5b82d` |
| 292.0 | 10 | 10 | 0.001736111111111111 | 0 | `49cb4995f923455f8748bbaad11aa288` |
| 293.4 | 10 | 10 | 0.001736111111111111 | 0 | `4fa691f5b08e415fb1f729555d057653` |
| 295.0 | 10 | 10 | 0.001736111111111111 | 0 | `a07276cad5474a33bc8d7c78364b4968` |
| 296.4 | 10 | 10 | 0.001736111111111111 | 0 | `4856f02cde844e9491402a8efe91b825` |
| 298.0 | 10 | 10 | 0.001736111111111111 | 0 | `9b4ad7d75f4947c28c2386830be29fbc` |
| 299.4 | 10 | 10 | 0.001736111111111111 | 0 | `5b3f4aa5d9f341198fa7f4ea6e0dc058` |
| 300.0 | 10 | 10 | 0.001736111111111111 | 0 | `744b8df8cf7b4e6b8ccafe91f9f26707` |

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
- **Strategic LLM:** insufficient_outcome_evidence=21

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 199 | 1.7698191153681158 / 3.833386044949293 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 29 | 4.104825954169741 / 5.718603489222005 | 29 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 29 (100.0%) |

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
| 0.0–30.0 | 83 | 0 / 0 | 43 | 0 | 1.0 | 0 |
| 30.0–60.0 | 12 | 0 / 0 | 13 | 0 | 0.0 | 0 |
| 60.0–90.0 | 17 | 0 / 0 | 12 | 0 | 0.0 | 0 |
| 90.0–120.0 | 12 | 0 / 0 | 12 | 0 | 0.0 | 0 |
| 120.0–150.0 | 12 | 0 / 0 | 12 | 0 | 0.0 | 0 |
| 150.0–180.0 | 11 | 0 / 0 | 11 | 0 | 0.0 | 0 |
| 180.0–210.0 | 17 | 0 / 0 | 13 | 0 | 0.0 | 0 |
| 210.0–240.0 | 12 | 0 / 0 | 12 | 0 | 0.0 | 0 |
| 240.0–270.0 | 12 | 0 / 0 | 12 | 0 | 0.0 | 0 |
| 270.0–300.0 | 11 | 0 / 0 | 11 | 0 | 0.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–390.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 390.0–402.6048263879493 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `f327bb78ca4f4e87980d3a617e715ece` |
| 1.2 | 0 | 0 | 0.0 | 0 | `0c10768522c4454f8df17ff52fe62222` |
| 2.2 | 1 | 1 | 0.0 | 1 | `aeb1a787c34a496a99cdc9585e6eb1d0` |
| 3.2 | 1 | 1 | 0.0 | 0 | `374b123e37c64241af0e148bdfbc1da8` |
| 4.2 | 1 | 1 | 0.0 | 0 | `ebb6807e85b64a9298a623efeaa95d00` |
| 5.2 | 1 | 1 | 0.0 | 0 | `91765e541ac045ef8bc8c6138fbe9ee2` |
| 6.2 | 1 | 1 | 0.0 | 0 | `247bf26c03c74adb82dc66e0c3d23b17` |
| 7.2 | 1 | 1 | 0.0 | 0 | `ae8557aa6ed749dda6b4dab2810529b8` |
| 8.2 | 1 | 1 | 0.0 | 0 | `b5147b0e870041be953ea155065106dc` |
| 9.2 | 1 | 1 | 0.0 | 0 | `c440be69806f46e28dfda4d28f0db142` |
| 10.2 | 1 | 1 | 0.0 | 0 | `e34b5fdac0404437a0480dcc9ad54167` |
| 11.2 | 1 | 1 | 0.0 | 0 | `5b6bf05b8f9f4909b3fba5ea179ba239` |
| 12.2 | 1 | 1 | 0.0 | 0 | `698534007a9c4126bf9159b862d71ff8` |
| 13.2 | 1 | 1 | 0.0 | 0 | `1012c39908c34c359e759fbe7023113a` |
| 14.2 | 1 | 1 | 0.0 | 0 | `497dd16cf979430384367a17bab883c5` |
| 15.2 | 1 | 1 | 0.0 | 0 | `7d56d417609e42d19df48fdef081e76a` |
| 16.4 | 1 | 1 | 0.0 | 0 | `6e4d76c184404e69a56f0e897814b880` |
| 17.4 | 1 | 1 | 0.0 | 0 | `e2f6b97daf824bd7b2585318948131e2` |
| 18.8 | 1 | 1 | 0.0 | 0 | `74cffc32047a4f6c964e67023f62bfa5` |
| 19.8 | 1 | 1 | 0.0 | 0 | `52b1d1875ec446ecaa9a3e89f5c2994f` |
| 21.0 | 1 | 1 | 0.0 | 0 | `7ec7d1b2267a4ad88a862c082f6780e0` |
| 22.0 | 1 | 1 | 0.0 | 0 | `7a2b0d0529114386a1642037534f420b` |
| 23.4 | 1 | 1 | 0.0 | 0 | `6772b9420a914e6299c0be41582188c0` |
| 24.4 | 1 | 1 | 0.0 | 0 | `7db6e47b243742b4874ad2a77fa3e3f2` |
| 25.6 | 1 | 1 | 0.0 | 0 | `9cd4e8be19d049c38d001729322f47ea` |
| 26.6 | 1 | 1 | 0.0 | 0 | `11bfb5c97ec24fe09779318b0f75d0b3` |
| 28.0 | 1 | 1 | 0.0 | 0 | `a716658c5f484a1182509d8933bc879d` |
| 29.0 | 1 | 1 | 0.0 | 0 | `11ca45357f244cda9e6d2f8bae7082c6` |
| 30.0 | 1 | 1 | 0.0 | 0 | `2cf1df68c26f4087b13a9df97a6cf594` |
| 31.2 | 1 | 1 | 0.0 | 0 | `4e6b2f04d29b444f9c54601ae0294b9f` |
| 32.2 | 1 | 1 | 0.0 | 0 | `ce365d02bb9442289e16624c86b2c782` |
| 33.6 | 1 | 1 | 0.0 | 0 | `5dde994c80114cab9b3c57c776ae33cc` |
| 34.6 | 1 | 1 | 0.0 | 0 | `bfdbe50ebd70443baf50d8254fe960c1` |
| 35.8 | 1 | 1 | 0.0 | 0 | `634708ebfbcd47cdad3051f0af5cf542` |
| 36.8 | 1 | 1 | 0.0 | 0 | `1953c671eaee423abff5c51c771015e0` |
| 38.2 | 1 | 1 | 0.0 | 0 | `eb6168eab04b4cd2a5446c8b4359c9b0` |
| 39.2 | 1 | 1 | 0.0 | 0 | `4e1c5c9867eb452283cfb912ef17bc83` |
| 40.4 | 1 | 1 | 0.0 | 0 | `c09977107aeb4e94ac76f13a8b86b781` |
| 41.4 | 1 | 1 | 0.0 | 0 | `281b88c91d0c436286ac7daf2f4fbce1` |
| 42.8 | 1 | 1 | 0.0 | 0 | `e290f7b08ce44715806a1e62dc5561ea` |
| 43.8 | 1 | 1 | 0.0 | 0 | `f7fcc1f0f633499986a5874667aaa362` |
| 45.0 | 1 | 1 | 0.0 | 0 | `bb57bcede5d74ce3bcfcf51f6e1b76e7` |
| 46.0 | 1 | 1 | 0.0 | 0 | `63acd7a0917f4c7ca02b1c5bcd327812` |
| 47.0 | 1 | 1 | 0.0 | 0 | `4e3de0cec16a41709c51fb0d53845f67` |
| 48.2 | 1 | 1 | 0.0 | 0 | `7f21616b00174479a07e357f04de7564` |
| 49.2 | 1 | 1 | 0.0 | 0 | `6b1239e63d7347e79a43b688370d1617` |
| 50.6 | 1 | 1 | 0.0 | 0 | `5f61f41ccbe6419db4929c72501cd0fc` |
| 51.6 | 1 | 1 | 0.0 | 0 | `b5cfb64765694cf4b767af0be17cfc79` |
| 52.8 | 1 | 1 | 0.0 | 0 | `c654245798ba4b709507bf38b66e155f` |
| 53.8 | 1 | 1 | 0.0 | 0 | `0f93815138b841ea9f2696521ec00716` |
| 55.2 | 1 | 1 | 0.0 | 0 | `211aeebd2ce944b29ce325bcdddcf874` |
| 56.2 | 1 | 1 | 0.0 | 0 | `041691e836414091ad2a0bb83b3ddc97` |
| 57.4 | 1 | 1 | 0.0 | 0 | `4f02a6abdb2d4908856d6826c9efd6c1` |
| 58.4 | 1 | 1 | 0.0 | 0 | `f254790febca4db0bc56da27c504265f` |
| 59.4 | 1 | 1 | 0.0 | 0 | `1c31ac22607147b7a877f9baaf1afdd9` |
| 60.8 | 1 | 1 | 0.0 | 0 | `1ca60e2571874a708d5aea7943af8bdb` |
| 61.8 | 1 | 1 | 0.0 | 0 | `c21b44f723394ce1955e03418a7d703b` |
| 62.8 | 0 | 1 | 0.0 | -1 | `60db1bc5f1ce487eb25e6a4416419cd6` |
| 64.2 | 1 | 1 | 0.0 | 1 | `107da877241b44aba40b11c705f8f9bf` |
| 65.6 | 1 | 1 | 0.0 | 0 | `093b511e4f89436286a72ab78f456205` |
| 66.6 | 1 | 1 | 0.0 | 0 | `acbc6c873e8845e88be38c29b2de55b6` |
| 67.6 | 1 | 1 | 0.0 | 0 | `412d95a73ff14f70aeb2e7e4e8266ba3` |
| 68.8 | 1 | 1 | 0.0 | 0 | `3fab44e8634f4d49832ca49a13f3f01d` |
| 69.8 | 1 | 1 | 0.0 | 0 | `3773740bfa444a598d4209da78d9a6ac` |
| 71.2 | 1 | 1 | 0.0 | 0 | `d2089b5a85ca4a17872652305922af12` |
| 72.2 | 1 | 1 | 0.0 | 0 | `e6ccf451501a408ea85ec9122fe7955d` |
| 73.4 | 1 | 1 | 0.0 | 0 | `49aef2e0f7114874addbdd682c035996` |
| 74.4 | 1 | 1 | 0.0 | 0 | `b72eed39b1d14d1c8df59fc39b96de1c` |
| 75.8 | 1 | 1 | 0.0 | 0 | `555e48382c724eba8a10c426d9626b4f` |
| 76.8 | 1 | 1 | 0.0 | 0 | `8568739fe875415184869794bacb54fe` |
| 78.0 | 1 | 1 | 0.0 | 0 | `c0bb86edad024626a67e1830d552aca2` |
| 79.0 | 1 | 1 | 0.0 | 0 | `d0bebd81df234357829619a0c4fbd121` |
| 80.0 | 1 | 1 | 0.0 | 0 | `701bc1fa5815448491f6bf59f3d08a43` |
| 81.4 | 1 | 1 | 0.0 | 0 | `13fc249a865f4cf8b6b53fbd09048586` |
| 82.4 | 1 | 1 | 0.0 | 0 | `5ed802458a1342c5884bc4d061a74722` |
| 83.6 | 1 | 1 | 0.0 | 0 | `04d8e96b5d08402bb23b9aa6f917d510` |
| 84.6 | 1 | 1 | 0.0 | 0 | `60b518f67b0f4a2398c9ca149a389119` |
| 86.0 | 1 | 1 | 0.0 | 0 | `03d190b6bea6474c8a12697461b8a71c` |
| 87.0 | 1 | 1 | 0.0 | 0 | `d948e4d813d74c8d8a471b139898efee` |
| 88.2 | 1 | 1 | 0.0 | 0 | `228f740209a241e0bc0addf6c0fccf20` |
| 89.2 | 1 | 1 | 0.0 | 0 | `3f15430d2ed24867a54b7820f68f5edf` |
| 90.2 | 1 | 1 | 0.0 | 0 | `1b30ced787fa4b09a44fe2a66e056dd5` |
| 91.4 | 1 | 1 | 0.0 | 0 | `58ebab18ba3b48a4a64e7ac3b0b53862` |
| 92.4 | 1 | 1 | 0.0 | 0 | `8a4a9aadc5e842b9b18f09cd4a02452d` |
| 93.8 | 1 | 1 | 0.0 | 0 | `38c26d6870244f47873b9cfe7d802957` |
| 94.8 | 1 | 1 | 0.0 | 0 | `67064114cfad47d891a367ec7ceaac8f` |
| 96.0 | 1 | 1 | 0.0 | 0 | `dfec994b0b154707aa737eda8039d954` |
| 97.0 | 1 | 1 | 0.0 | 0 | `ce75dcb75f2e4972bbf5b63ca69e8f71` |
| 98.4 | 1 | 1 | 0.0 | 0 | `beb38678fe6545bf965fb0f1cdc4fd6b` |
| 99.4 | 1 | 1 | 0.0 | 0 | `d89e92c3269440ab9e5a729e359172e5` |
| 100.6 | 1 | 1 | 0.0 | 0 | `097e0c09459f4e848ff722d010e7edf4` |
| 101.6 | 1 | 1 | 0.0 | 0 | `7117475cd3d547c09017e613c3fce5ee` |
| 102.8 | 1 | 1 | 0.0 | 0 | `c86cb35e13f34960b5a2098a75d4543a` |
| 104.0 | 1 | 1 | 0.0 | 0 | `70079ff592e04b1d9bd747d4a9e3a8af` |
| 105.0 | 1 | 1 | 0.0 | 0 | `152e60c29ed0404ebf3eb396ce80b689` |
| 106.2 | 1 | 1 | 0.0 | 0 | `79999889af63474290576fbf69c84223` |
| 107.2 | 1 | 1 | 0.0 | 0 | `61b4a6f0bbaa49819a4c874c9e4aadd1` |
| 108.6 | 1 | 1 | 0.0 | 0 | `58780935d71543d3b1d61bfe4b8035cd` |
| 109.6 | 1 | 1 | 0.0 | 0 | `73a9d70b7c1d491a9817f49df40a4ebd` |
| 110.6 | 1 | 1 | 0.0 | 0 | `0ed031d8bdd84ed98163bed7da6c452b` |
| 111.8 | 1 | 1 | 0.0 | 0 | `b430155042ad47dbb50455f0ff9ad994` |
| 112.8 | 1 | 1 | 0.0 | 0 | `00ed6b9b8d504fe082add90a3f7b879a` |
| 114.2 | 1 | 1 | 0.0 | 0 | `34c9ed397e9c43659abcc383f095a537` |
| 115.2 | 1 | 1 | 0.0 | 0 | `d0a52d823d674f8c9c1304db4841b0a6` |
| 116.4 | 1 | 1 | 0.0 | 0 | `0cc8928d7c5e4e9f9b784a02b024a7b4` |
| 117.4 | 1 | 1 | 0.0 | 0 | `3e1297852ce846fbb6d05a7d5a47d278` |
| 118.6 | 1 | 1 | 0.0 | 0 | `d8be6b258de84959b07bcf0a1f89bd90` |
| 119.6 | 1 | 1 | 0.0 | 0 | `550b19d53a2840caa2fba527dac1e134` |
| 120.6 | 1 | 1 | 0.0 | 0 | `cd8db07b36d546608bdd54b8912c3c2b` |
| 122.0 | 1 | 1 | 0.0 | 0 | `f3045f94c47d420f86da7ea23d7c81e0` |
| 123.0 | 1 | 1 | 0.0 | 0 | `59d81f312c87484db2c7edcab223c43e` |
| 124.2 | 1 | 1 | 0.0 | 0 | `69284da0ee5d4e91a6da101755efee6f` |
| 125.2 | 1 | 1 | 0.0 | 0 | `b8170bcf2dc84d6db68f99e9bd8c05ed` |
| 126.6 | 1 | 1 | 0.0 | 0 | `4f39f0019102442ba96f0cbf2fe162f9` |
| 127.6 | 1 | 1 | 0.0 | 0 | `15623b32f60443419ebbaee3002040db` |
| 128.6 | 1 | 1 | 0.0 | 0 | `9d7079931a8c426cabe45e09ce06dd8b` |
| 129.8 | 1 | 1 | 0.0 | 0 | `4f4177326ad44f2c9f29ae04e4d5306c` |
| 130.8 | 1 | 1 | 0.0 | 0 | `503795389084419281acb648f1fbccb1` |
| 132.2 | 1 | 1 | 0.0 | 0 | `c5008b289e5f414e872be9ac7f44af9b` |
| 133.2 | 1 | 1 | 0.0 | 0 | `f278eeb8e27d47adba7a65ff1fa4b8c4` |
| 134.4 | 1 | 1 | 0.0 | 0 | `90b1b85f28784d4f93065ca057f1889f` |
| 135.4 | 1 | 1 | 0.0 | 0 | `74110b8200b94a25867474e68ba713e3` |
| 136.8 | 1 | 1 | 0.0 | 0 | `5275261d84bf4bfe93339c65164dac0e` |
| 137.8 | 1 | 1 | 0.0 | 0 | `463950b9eee145b28a70a27ad535d197` |
| 138.8 | 1 | 1 | 0.0 | 0 | `5e1bfcf5b7f6494c9c85e641f92cb029` |
| 140.0 | 1 | 1 | 0.0 | 0 | `e2d17fe408294edda68575d698a82cc0` |
| 141.0 | 1 | 1 | 0.0 | 0 | `9eedf19c48c440548c5f62c2541e5aeb` |
| 142.4 | 1 | 1 | 0.0 | 0 | `8c8dd0898a4d42948bb9f4421dc08e0b` |
| 143.4 | 1 | 1 | 0.0 | 0 | `5e9bca310fcc4b7a90ad18f8bdfdbf07` |
| 144.6 | 1 | 1 | 0.0 | 0 | `6bc6a3f39faf417a9bed2ee35d9ac62f` |
| 145.6 | 1 | 1 | 0.0 | 0 | `7c885099bf374defbdecf1d14fea8282` |
| 147.0 | 1 | 1 | 0.0 | 0 | `d508fae1ea954804ae77bd2ad1a1763b` |
| 148.0 | 1 | 1 | 0.0 | 0 | `fb9fccbaabda486e92d3b4f9749840db` |
| 149.0 | 1 | 1 | 0.0 | 0 | `581fdc238f674ac4ad09e0b216f90ec5` |
| 150.2 | 1 | 1 | 0.0 | 0 | `323c0a3497d04263b8483a1b6a31c7e8` |
| 151.2 | 1 | 1 | 0.0 | 0 | `3e17396eac4c44df9f7d64f3be6104bf` |
| 152.6 | 1 | 1 | 0.0 | 0 | `112e6a88bad64d5a8909155ee525213f` |
| 153.6 | 1 | 1 | 0.0 | 0 | `45d9424c2ba14fcd9a5fcb0fd5b5659c` |
| 154.8 | 1 | 1 | 0.0 | 0 | `be9b23dad9334ec08eb1c9b4da0b9acc` |
| 155.8 | 1 | 1 | 0.0 | 0 | `b465128f044347d59b856fdfcaaf11aa` |
| 157.2 | 1 | 1 | 0.0 | 0 | `d1c31589cd1846d8b8133dfd5e1d72d2` |
| 158.2 | 1 | 1 | 0.0 | 0 | `ce5a0ac038d64a5785fde93d792c7121` |
| 159.2 | 1 | 1 | 0.0 | 0 | `a5500fb8d8284b87af746070f69a98ba` |
| 160.4 | 1 | 1 | 0.0 | 0 | `b2ee6554ba2747e4b0e5a9807e46a636` |
| 161.4 | 1 | 1 | 0.0 | 0 | `36c6e1d0caa94e758200a16f119fab5a` |
| 162.6 | 1 | 1 | 0.0 | 0 | `9d292fe34d1d46109e161c4d00a51890` |
| 163.6 | 1 | 1 | 0.0 | 0 | `17f5f596a75241e6adcd13b8ffce2371` |
| 164.6 | 1 | 1 | 0.0 | 0 | `efd5f673242241909a20194019008f05` |
| 166.0 | 1 | 1 | 0.0 | 0 | `3c4f1201060441bbb2d5c84ff04a8451` |
| 167.0 | 1 | 1 | 0.0 | 0 | `30bd50582bf04450a8bc1837708a3b78` |
| 168.2 | 1 | 1 | 0.0 | 0 | `5a364abff7c242959cc5d4b637ab44ee` |
| 169.2 | 1 | 1 | 0.0 | 0 | `3cfcf378cac24edfa14ba7a106dd7c66` |
| 170.6 | 1 | 1 | 0.0 | 0 | `fd64d884a4874f1ea824c40fd7387821` |
| 171.6 | 1 | 1 | 0.0 | 0 | `4bd5454051fb4eb1b91e3e3a4067fa53` |
| 172.6 | 1 | 1 | 0.0 | 0 | `ed49b2a0f8de4fd2b08c7d23c5c65c29` |
| 173.8 | 1 | 1 | 0.0 | 0 | `f6de651f9c594f64be794567a5a50791` |
| 174.8 | 1 | 1 | 0.0 | 0 | `d6b0870ffee74cb4a772ec0547f95d09` |
| 176.2 | 1 | 1 | 0.0 | 0 | `14e5339f98e5464fbd9cff73bfcfc332` |
| 177.2 | 1 | 1 | 0.0 | 0 | `314db79d6b244a308b2f3fde5946a30d` |
| 178.6 | 1 | 1 | 0.0 | 0 | `6fe40f50edd74004be327ea52567c720` |
| 179.6 | 1 | 1 | 0.0 | 0 | `e83f1813c8494d82a12f8aed443281dc` |
| 180.6 | 1 | 1 | 0.0 | 0 | `0bc7e356bcba4e50b57f858a5fc7646e` |
| 181.8 | 1 | 1 | 0.0 | 0 | `2a5c68a9c5e3482a8c80c71b1e40882b` |
| 182.8 | 1 | 1 | 0.0 | 0 | `6f08c24301b64977ae609ec147246900` |
| 184.0 | 1 | 1 | 0.0 | 0 | `7ab22f42bc5f4a7f8b42d4d939f920d1` |
| 185.0 | 1 | 1 | 0.0 | 0 | `706ed4e87b38401583fcdee5fb4df4bd` |
| 186.2 | 1 | 1 | 0.0 | 0 | `0f46e45a9a37408d85e8cb626627c56f` |
| 187.4 | 1 | 1 | 0.0 | 0 | `416d0ae4853a4f179130a046c43f3290` |
| 188.4 | 1 | 1 | 0.0 | 0 | `966d3d23cbc944e299343e7320dbcfae` |
| 189.6 | 1 | 1 | 0.0 | 0 | `6aa1a4e931774dfba473309cfe0e3d4e` |
| 190.6 | 1 | 1 | 0.0 | 0 | `db89855ed3b4450192362ea9525c8503` |
| 191.6 | 1 | 1 | 0.0 | 0 | `52c742230c9d449aa019108838ba5da3` |
| 192.8 | 1 | 1 | 0.0 | 0 | `dbf79657f50640d28e7a9d3c9d98905d` |
| 193.8 | 1 | 1 | 0.0 | 0 | `0121035a33b1426896200f3bfeca67cd` |
| 195.2 | 1 | 1 | 0.0 | 0 | `0f42a81c691d45788fe9f8f8014cd291` |
| 196.2 | 1 | 1 | 0.0 | 0 | `baf18ffe387c423591443c8ef80b7b2f` |
| 197.4 | 1 | 1 | 0.0 | 0 | `26cba281b1eb4e878a4d9b2d5041c4b3` |
| 198.4 | 1 | 1 | 0.0 | 0 | `2836fd0aff844f42becc801ac9ec3cb3` |
| 199.4 | 1 | 1 | 0.0 | 0 | `d42c1f9122dc427cbaf2faa7ce06754b` |
| 200.8 | 0 | 1 | 0.0 | -1 | `2b8c99847e8e4dd2960f188b7d0c9385` |
| 202.0 | 1 | 1 | 0.0 | 1 | `7fb33581ffbc44c99613bcd8f7c88a74` |
| 203.4 | 1 | 1 | 0.0 | 0 | `bde7f7e00cbc400d97ee517e5ba8b44a` |
| 204.6 | 1 | 1 | 0.0 | 0 | `a786e7b736ec41019deb72f9862a3820` |
| 205.6 | 1 | 1 | 0.0 | 0 | `9cd130b60ffc4c1185199c697d504027` |
| 207.0 | 1 | 1 | 0.0 | 0 | `80a12d153eaf44c5bd6cfe2ad86d0dfc` |
| 208.0 | 1 | 1 | 0.0 | 0 | `cb19105004f84f3c9b94b3aa49786e04` |
| 209.2 | 1 | 1 | 0.0 | 0 | `d46bf7cceeff4d088f6b03087c8cf658` |
| 210.2 | 1 | 1 | 0.0 | 0 | `f8280cba8e9d4c329a026b34b2b58f5b` |
| 211.4 | 1 | 1 | 0.0 | 0 | `f33b74d6c7f04328aaf6fe2736142878` |
| 212.6 | 1 | 1 | 0.0 | 0 | `f7309918daff47bbab4c25851b3e73e9` |
| 213.6 | 1 | 1 | 0.0 | 0 | `c1d212a4ebf141b0a803c5878a52eae5` |
| 214.8 | 1 | 1 | 0.0 | 0 | `bde81ea75c1c4d63863314881a6ee48f` |
| 215.8 | 1 | 1 | 0.0 | 0 | `8357d329992446eaa507f59af56dbf65` |
| 217.0 | 1 | 1 | 0.0 | 0 | `edd80c0be2a74fcead579f2d554214d0` |
| 218.0 | 1 | 1 | 0.0 | 0 | `1ef54caca6124d23ac4a2a6c0fcdf7d0` |
| 219.2 | 1 | 1 | 0.0 | 0 | `8de7f3e6d3d24c71ad79c59d9b8ee0c8` |
| 220.2 | 1 | 1 | 0.0 | 0 | `428294ce5b3d4993b53947303660d7a5` |
| 221.2 | 1 | 1 | 0.0 | 0 | `aa66c3d49533423abe1e05f25d7489fd` |
| 222.6 | 1 | 1 | 0.0 | 0 | `2ecb055aeeb44de19f7a5fd6e7555109` |
| 223.6 | 1 | 1 | 0.0 | 0 | `15b24ee5ba59457f9e3f400beebdc401` |
| 224.8 | 1 | 1 | 0.0 | 0 | `0c73be12241f48fea807f20b790089c1` |
| 225.8 | 1 | 1 | 0.0 | 0 | `724ab490e8284aeaa117b769345d4cca` |
| 227.0 | 1 | 1 | 0.0 | 0 | `c225f3cc9aec483d9873f4925dd03abc` |
| 228.0 | 1 | 1 | 0.0 | 0 | `0fa2374f001d4aa3afd85f2b87a8f571` |
| 229.2 | 1 | 1 | 0.0 | 0 | `07662eebfe3e4f2e95ea22def975d7aa` |
| 230.4 | 1 | 1 | 0.0 | 0 | `d9144ebaabf44f169d4360958e7119dd` |
| 231.4 | 1 | 1 | 0.0 | 0 | `00ffcc0f51654a8fa888a1bb38d1f588` |
| 232.6 | 1 | 1 | 0.0 | 0 | `c1af5ce04dfe46bfa198d8a422f39b96` |
| 233.6 | 1 | 1 | 0.0 | 0 | `0cbd0718071841239b52b855708e43b8` |
| 235.0 | 1 | 1 | 0.0 | 0 | `bbf9c0fff8ea438cba17f8e15189f1d7` |
| 236.0 | 1 | 1 | 0.0 | 0 | `d241d2f92049404b9d9e3bee0e49e108` |
| 237.2 | 1 | 1 | 0.0 | 0 | `cfc5c1981c50483283d344949ed6b5f4` |
| 238.2 | 1 | 1 | 0.0 | 0 | `e778703e82f94b2fa3cfae6108f6ff01` |
| 239.4 | 1 | 1 | 0.0 | 0 | `647e5fbf6ef1420fa02f5c3dd5f0f4f8` |
| 240.6 | 1 | 1 | 0.0 | 0 | `c42a22974d5b4a1987f4862c4ab182b5` |
| 241.6 | 1 | 1 | 0.0 | 0 | `ff86680cfef44c0782258ef419d1963d` |
| 242.8 | 1 | 1 | 0.0 | 0 | `b332875289d6433eb7ae3eaa72719253` |
| 243.8 | 1 | 1 | 0.0 | 0 | `8b7914b0582f4de59a6872184e789f36` |
| 245.4 | 1 | 1 | 0.0 | 0 | `4beed70e67a340de96330234036a7dbd` |
| 246.4 | 1 | 1 | 0.0 | 0 | `b5e7bd3cec2f43f5aefeca740b15b2dc` |
| 247.6 | 1 | 1 | 0.0 | 0 | `55e88fa3a4614102a2192b3f315f36cd` |
| 248.6 | 1 | 1 | 0.0 | 0 | `aa43897994174747b99104cbe3890cbd` |
| 250.0 | 1 | 1 | 0.0 | 0 | `2935b6de799145949a1e723c140dc8fa` |
| 251.0 | 1 | 1 | 0.0 | 0 | `9cceddf363b64c3790c63139cfbe1cd5` |
| 252.0 | 1 | 1 | 0.0 | 0 | `15a61516585f498591d1d54eb7119d6b` |
| 253.2 | 1 | 1 | 0.0 | 0 | `22dbf804e5ff4dbe8992d3858093beb6` |
| 254.2 | 1 | 1 | 0.0 | 0 | `23673aa6ec8c4ec1b7aa28ace256c8ea` |
| 255.6 | 1 | 1 | 0.0 | 0 | `28d52f113d834333a3cad952bcbb3595` |
| 256.6 | 1 | 1 | 0.0 | 0 | `7df70c0c1e604161beb9311f5fb119a5` |
| 257.8 | 1 | 1 | 0.0 | 0 | `9bc62ad8a9f3405cbe7c8366022b7bed` |
| 258.8 | 1 | 1 | 0.0 | 0 | `caf8415c571a4e6e8a580bb7ec3c50b1` |
| 260.2 | 1 | 1 | 0.0 | 0 | `5796819b57094f17b89c8015dc9038d6` |
| 261.2 | 1 | 1 | 0.0 | 0 | `3cf7797bef264216b052e4c8f10a1e5a` |
| 262.4 | 1 | 1 | 0.0 | 0 | `7422ad7d1fd24dac988842f4012b92a4` |
| 263.4 | 1 | 1 | 0.0 | 0 | `83873742d44e4edf86a4d3ad44cad9d5` |
| 264.6 | 1 | 1 | 0.0 | 0 | `481902fd30d24cb68683ab7455c49a01` |
| 265.8 | 1 | 1 | 0.0 | 0 | `5e468157dcf84f718c2274c2dbc231ff` |
| 266.8 | 1 | 1 | 0.0 | 0 | `20bce08e6b714692ac894b4f41c293da` |
| 268.0 | 1 | 1 | 0.0 | 0 | `338a38396268466ba2a5f03560cb08ce` |
| 269.0 | 1 | 1 | 0.0 | 0 | `4c23045230974171ae685ec8efbdfcd3` |
| 270.4 | 1 | 1 | 0.0 | 0 | `570327fc38bc43528eec3ec93f8393ae` |
| 271.4 | 1 | 1 | 0.0 | 0 | `fa528aa318df4cf493770b01a396cf75` |
| 272.6 | 1 | 1 | 0.0 | 0 | `1af10e56a99d423b9aa613fc6a98a091` |
| 273.6 | 1 | 1 | 0.0 | 0 | `ad78cc9817d04a8fa9d52a8fec718611` |
| 274.8 | 1 | 1 | 0.0 | 0 | `59d7f337d77d4df18d866d7930e79bcf` |
| 276.0 | 1 | 1 | 0.0 | 0 | `97cd6002f4044bf7864c7f1f64640522` |
| 277.0 | 1 | 1 | 0.0 | 0 | `e1427dcd3924426d9de6b0c1517bb093` |
| 278.2 | 1 | 1 | 0.0 | 0 | `5fe9cecff90a41b486a6cd1d2e88ad68` |
| 279.2 | 1 | 1 | 0.0 | 0 | `2d8f2e798ce84911a0eba5edb6acef8d` |
| 280.6 | 1 | 1 | 0.0 | 0 | `941cd05777494193ac377fa8587acf01` |
| 281.6 | 1 | 1 | 0.0 | 0 | `5edfc17f014747d6b3163a3381f3dd64` |
| 282.8 | 1 | 1 | 0.0 | 0 | `0a06300cbe0342408442aac67b3c3775` |
| 283.8 | 1 | 1 | 0.0 | 0 | `6a330de55219459fa4c9a3456280929d` |
| 284.8 | 1 | 1 | 0.0 | 0 | `3aa84d8f04034793aa5089d7458de42d` |
| 286.2 | 1 | 1 | 0.0 | 0 | `82f6d3559faf4d7c8e9b68462b60ef3b` |
| 287.2 | 1 | 1 | 0.0 | 0 | `fd295382379743619ca476ba1360a9be` |
| 288.4 | 1 | 1 | 0.0 | 0 | `bbd379c0423344d5bea7d2f853c51856` |
| 289.4 | 1 | 1 | 0.0 | 0 | `73bd883ea6dc429fba01831ae0ffb931` |
| 290.6 | 1 | 1 | 0.0 | 0 | `2e1a54db29394d1f95833c53235a62b8` |
| 291.8 | 1 | 1 | 0.0 | 0 | `39f0bbb2544d4456be9ed6e59074175c` |
| 292.8 | 1 | 1 | 0.0 | 0 | `a8f14fb7920e440084130b6e4d816385` |
| 294.0 | 1 | 1 | 0.0 | 0 | `4aefd1865c6a4c15885901a943c7bbe3` |
| 295.0 | 1 | 1 | 0.0 | 0 | `4f398b1392cd4e80a21c850b9d06db8d` |
| 296.4 | 1 | 1 | 0.0 | 0 | `93b307a8595d4c66922ee0921683777d` |
| 297.4 | 1 | 1 | 0.0 | 0 | `5185893f2f1546498127deeff94446b1` |
| 298.4 | 1 | 1 | 0.0 | 0 | `eefeb909399648afb8c7fc0f7a87bec9` |
| 299.6 | 1 | 1 | 0.0 | 0 | `371deeccb58b419aaa6a7b6477d60c8c` |
| 300.0 | 1 | 1 | 0.0 | 0 | `66107db1067b4b72bb6aac9819010065` |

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
| CPU | 393 | 0.6354867171131207 / 1.307865171926096 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 30 | 6.755061133820885 / 9.133026804076508 | 29 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 30 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/30 | 0.0% | no accepted, applicable guidance influence record (30) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 105 | 0 / 0 | 41 | 0 | 29.0 | 0 |
| 30.0–60.0 | 32 | 0 / 0 | 24 | 0 | 30.0 | 0 |
| 60.0–90.0 | 24 | 0 / 0 | 20 | 0 | 31.0 | 0 |
| 90.0–120.0 | 42 | 0 / 0 | 21 | 0 | -69.0 | 0 |
| 120.0–150.0 | 25 | 0 / 0 | 21 | 0 | 30.0 | 0 |
| 150.0–180.0 | 27 | 0 / 0 | 20 | 0 | 30.0 | 0 |
| 180.0–210.0 | 58 | 0 / 0 | 31 | 0 | -68.0 | 0 |
| 210.0–240.0 | 25 | 0 / 0 | 18 | 0 | 30.0 | 0 |
| 240.0–270.0 | 29 | 0 / 0 | 21 | 0 | 31.0 | 0 |
| 270.0–300.0 | 26 | 0 / 0 | 21 | 0 | 31.0 | 0 |
| 300.0–328.7183051528409 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `7963cd176b504340b58b32a85db2fc39` |
| 1.2 | 1 | 1 | 0.0016666666666666668 | 1 | `c51b305818ac4910af485fd61d4f9cfa` |
| 2.2 | 2 | 2 | 0.0033333333333333335 | 1 | `72f78c6ebc3e450c999e6ff69dc9ea26` |
| 3.2 | 3 | 3 | 0.005 | 1 | `b6f81503ec6846319a7e823abc5f53ed` |
| 4.2 | 4 | 4 | 0.006666666666666667 | 1 | `923c3a06f75b4599b043c7649d72bc62` |
| 5.2 | 5 | 5 | 0.008333333333333333 | 1 | `756dab0891114f2baa55e5a3a20a0080` |
| 6.2 | 6 | 6 | 0.01 | 1 | `59ce9896cc514f848343555daffd49f6` |
| 7.2 | 7 | 7 | 0.011666666666666667 | 1 | `20a0a819248e43bfb23995d24f31d417` |
| 8.2 | 8 | 8 | 0.013333333333333334 | 1 | `9726ef5f8d854f8b9432c0fd687a2351` |
| 9.2 | 9 | 9 | 0.015 | 1 | `1a6023f9db4047e4904767c16b9e9ba6` |
| 10.2 | 10 | 10 | 0.016666666666666666 | 1 | `bcd57188eff74351947a5a26da47db45` |
| 11.2 | 11 | 11 | 0.018333333333333333 | 1 | `403d9f3cc05a4f5bb4d3017079391281` |
| 12.2 | 12 | 12 | 0.02 | 1 | `8619130febba4e809e21489d01a2c4f4` |
| 13.2 | 13 | 13 | 0.021666666666666667 | 1 | `f93968c5690043b59a65d652f4c94ab0` |
| 14.2 | 14 | 14 | 0.023333333333333334 | 1 | `1c91a38613bb43daa3f40925a361c5fc` |
| 15.2 | 15 | 15 | 0.025 | 1 | `acbff1ecd782438bafa525a7f6ed1863` |
| 16.2 | 16 | 16 | 0.02666666666666667 | 1 | `cfecc2334eb041c69874c3e3be2cdd77` |
| 17.2 | 17 | 17 | 0.028333333333333332 | 1 | `9a3194198d8d488dbae6733191d818af` |
| 18.8 | 18 | 18 | 0.03 | 1 | `062c78da7f6f4062b94683abb969e7c3` |
| 20.2 | 20 | 20 | 0.03333333333333333 | 2 | `7cf9ce137327441a9ce8ec3e0988b91e` |
| 21.8 | 21 | 21 | 0.035 | 1 | `7bb2162341aa4fd6ae21828f5c83793d` |
| 23.2 | 23 | 23 | 0.03833333333333333 | 2 | `01514bec03de4c68ba4a4231eb8d52e4` |
| 24.8 | 24 | 24 | 0.04 | 1 | `5717396269d24922b85a25dcc5d711ac` |
| 26.2 | 26 | 26 | 0.043333333333333335 | 2 | `0851bd9b3bbd4bbcbc7db052f0cf7728` |
| 27.8 | 27 | 27 | 0.045 | 1 | `79574b3f0aba4d6fb62e38ce8ff93b7e` |
| 29.2 | 29 | 29 | 0.04833333333333333 | 2 | `2b1a789b800a48c3846fc0ff557329fd` |
| 30.6 | 30 | 30 | 0.05 | 1 | `4cb4ae3db3e44b54add5e22ff9bb8cdf` |
| 32.0 | 32 | 32 | 0.05333333333333334 | 2 | `cba593b74563496c8e3ec5302d0c62b5` |
| 33.4 | 33 | 33 | 0.055 | 1 | `44c4fecbe46146bb813fa704582de24f` |
| 34.8 | 34 | 34 | 0.056666666666666664 | 1 | `677c8966a65843e79203ee1647dcea30` |
| 36.0 | 36 | 36 | 0.06 | 2 | `b055ea5832d84c7fa5fd2c2a55196cd1` |
| 37.4 | 37 | 37 | 0.06166666666666667 | 1 | `a3a306b471cd4963b5d9be47385719df` |
| 38.6 | 38 | 38 | 0.06333333333333334 | 1 | `5d766fd97d914b108faff49bbd4a0db7` |
| 40.0 | 40 | 40 | 0.06666666666666667 | 2 | `6297818bfd384706b44ffe4f84433fce` |
| 41.4 | 41 | 41 | 0.06833333333333333 | 1 | `f2c03c43e7f9475ebf27aefd3bc3d4aa` |
| 42.8 | 43 | 43 | 0.07166666666666667 | 2 | `ba62ec1cc6af4ad8b7bb97ca225678db` |
| 44.4 | 44 | 44 | 0.07333333333333333 | 1 | `01cf30a67e4d4242ad52f289971a0fb7` |
| 45.6 | 45 | 45 | 0.075 | 1 | `547c03fc91d140f6b11e7c0dc7ff0f34` |
| 47.0 | 47 | 47 | 0.07833333333333334 | 2 | `fe036dcd3fa14f1988ed727a37ff4b3c` |
| 48.2 | 48 | 48 | 0.08 | 1 | `f7775846e0c74d6c9ffc071e602eb331` |
| 49.4 | 49 | 49 | 0.08166666666666667 | 1 | `72dd3ad4d7be404caa06c1defaf3fd6a` |
| 50.6 | 50 | 50 | 0.08333333333333333 | 1 | `d664ddc2d5b4498083515519711d9e93` |
| 51.8 | 51 | 51 | 0.085 | 1 | `73a7aa47e8094dfebd295d6472a7bc1e` |
| 53.0 | 53 | 53 | 0.08833333333333333 | 2 | `d20ef42333e54f578531f87c72b32558` |
| 54.2 | 54 | 54 | 0.09 | 1 | `eaf01c65ac4542eeaaa2b924f8b998fe` |
| 55.4 | 55 | 55 | 0.09166666666666666 | 1 | `d02656d651c249e6bfd3eb8c978a273d` |
| 56.6 | 56 | 56 | 0.09333333333333334 | 1 | `8b4fc3f9bbb945ac8f951c77fb7b9d8b` |
| 57.8 | 57 | 57 | 0.095 | 1 | `a77d4c63bfbb40f2a9b871d5293a4f49` |
| 59.0 | 59 | 59 | 0.09833333333333333 | 2 | `23882ab0c34a4a328ca97074966ad72f` |
| 60.2 | 60 | 60 | 0.1 | 1 | `1ee0450695884d19b0eec31364ffd8df` |
| 61.6 | 61 | 61 | 0.10166666666666667 | 1 | `12f9d57eb7894e72b44d3fecf7c49694` |
| 62.8 | 62 | 62 | 0.10333333333333333 | 1 | `264d6bfcc84244738b5d8b3e793fa4d2` |
| 64.0 | 64 | 64 | 0.10666666666666667 | 2 | `ab65087b9f3b4b89a4b9da532c21dd81` |
| 65.2 | 65 | 65 | 0.10833333333333334 | 1 | `eda6fd911299435f85544927790e4d6c` |
| 66.4 | 66 | 66 | 0.11 | 1 | `14f0f87146a1425c9bd5ca035da1a0f3` |
| 67.4 | 67 | 67 | 0.11166666666666666 | 1 | `c3783028394644f4bce15d5cef958823` |
| 68.6 | 68 | 68 | 0.11333333333333333 | 1 | `23f4a35ffd8340d698d5e0bafdad45d6` |
| 69.8 | 69 | 69 | 0.115 | 1 | `5fa59fa3140c4f1abea86112060c06cb` |
| 70.8 | 70 | 70 | 0.11666666666666667 | 1 | `f868f2d14cfc4efeb2fe104d7c98fcad` |
| 72.0 | 72 | 72 | 0.12 | 2 | `a4fa5fbb357147a4b46e2c0fb4488287` |
| 73.2 | 73 | 73 | 0.12166666666666667 | 1 | `8155141c400346c9a3f7627f96da156e` |
| 74.4 | 74 | 74 | 0.12333333333333334 | 1 | `32c47cda2f534c8ba7e1c599e2ca8279` |
| 75.6 | 75 | 75 | 0.125 | 1 | `6b95037d1a804bc184cdfec609a634a2` |
| 76.8 | 77 | 77 | 0.12833333333333333 | 2 | `b115071d62d54a71959e3867b30739f1` |
| 78.0 | 78 | 78 | 0.13 | 1 | `956128b525334c96a6f1c1e8c5f489e5` |
| 79.2 | 79 | 79 | 0.13166666666666665 | 1 | `ccbfd8e43f2743d689c670182b3484d4` |
| 80.4 | 80 | 80 | 0.13333333333333333 | 1 | `b19c72c76f7849c395bc5f1a4d194c58` |
| 81.6 | 81 | 81 | 0.135 | 1 | `6c15e18d12f74ea3a56dd966bb50bdbf` |
| 82.8 | 82 | 82 | 0.13666666666666666 | 1 | `1b3cc64b5c0940eab31ab3effa46bc20` |
| 84.0 | 84 | 84 | 0.14 | 2 | `44efc8183c4c40e496a21ecc2671f04b` |
| 85.2 | 85 | 85 | 0.14166666666666666 | 1 | `26697c48bb1a44a7ba55c4bc4265b119` |
| 86.2 | 86 | 86 | 0.14333333333333334 | 1 | `b569a3a0531841d8af3784cf35c337e3` |
| 87.4 | 87 | 87 | 0.145 | 1 | `97138cbc113d4116b014b80291f39fa6` |
| 88.6 | 88 | 88 | 0.14666666666666667 | 1 | `1ac636208cee41f78df9084aad6af10c` |
| 89.8 | 90 | 90 | 0.15 | 2 | `7b9d9f29de3641918d6ba53f1b719ff4` |
| 91.0 | 90 | 90 | 0.15 | 0 | `953f6133e8094dcc92a8781101bc6e97` |
| 92.2 | 90 | 90 | 0.15 | 0 | `4f64f48a614f4440914ade59215f5074` |
| 93.6 | 90 | 90 | 0.15 | 0 | `26d202ebdcae48228972620e60faae31` |
| 94.8 | 90 | 90 | 0.15 | 0 | `f1e86c233c834fcaa5e87c2e59d3454e` |
| 96.0 | 90 | 90 | 0.15 | 0 | `81ceca7b08c64196b5f3d56149d985a3` |
| 97.0 | 90 | 90 | 0.15 | 0 | `41b44582f99543d9b5670c4a922d57af` |
| 98.0 | 90 | 90 | 0.15 | 0 | `8f09e0d5276146d38bc1fdedc05e3117` |
| 99.0 | 0 | 90 | 0.15 | -90 | `52d5d6f85f094ab4ae3dd50cbf4ae13d` |
| 100.0 | 1 | 90 | 0.15 | 1 | `f755dcd0154a4d28b7fd85cc9e5efeb1` |
| 101.4 | 3 | 90 | 0.15 | 2 | `ba12f6fe863d4c7b83aacb0d9d858b3c` |
| 102.6 | 4 | 90 | 0.15 | 1 | `a0a462df004246889ede8e78f66ede1e` |
| 103.8 | 5 | 90 | 0.15 | 1 | `92384dc12d2043228b394807726ea43b` |
| 105.0 | 6 | 90 | 0.15 | 1 | `0211e352480e454d9bb8849dfa82045b` |
| 106.2 | 8 | 90 | 0.15 | 2 | `3138bbc9e5224271acd288bcb9f494ed` |
| 107.4 | 9 | 90 | 0.15 | 1 | `c507161c3d28421eb319f99baf8d05c8` |
| 108.6 | 10 | 90 | 0.15 | 1 | `1e668144d38f43909f3ee3790eaa9e15` |
| 109.8 | 11 | 90 | 0.15 | 1 | `f6b89b6088564c39996ef60c76bf5015` |
| 111.0 | 12 | 90 | 0.15 | 1 | `17e544feb3584eefa75a8669b5364f74` |
| 112.2 | 13 | 90 | 0.15 | 1 | `d2568690d1ac4484a48a5cb507509f3f` |
| 113.4 | 15 | 90 | 0.15 | 2 | `270f59cfacf74003a79c07c6feca534f` |
| 114.6 | 16 | 90 | 0.15 | 1 | `d7976b7d4070467cb2b239a99876c2a9` |
| 115.8 | 17 | 90 | 0.15 | 1 | `ffc2f45845ad4a3798a09735ebf85b31` |
| 117.0 | 18 | 90 | 0.15 | 1 | `49d239bb2f884ac3b90a7fe32266729b` |
| 118.2 | 19 | 90 | 0.15 | 1 | `f3770117732d4e519dd23dab7cd4d363` |
| 119.4 | 21 | 90 | 0.15 | 2 | `9095ef75cf00428d95e32be5c0d2c900` |
| 120.8 | 22 | 90 | 0.15 | 1 | `da67a41645ee4cb2aa9c261576f164fe` |
| 122.0 | 23 | 90 | 0.15 | 1 | `fded2c5c10074a859ba4e47c073f8f6b` |
| 123.2 | 24 | 90 | 0.15 | 1 | `7cb1a7e5162f4e2e86f04f4f5a941d3f` |
| 124.4 | 26 | 90 | 0.15 | 2 | `db050467a3ec4643a08e0912c2d2277e` |
| 125.6 | 27 | 90 | 0.15 | 1 | `e277a5dc9cea42aa905ddd1446626fde` |
| 126.8 | 28 | 90 | 0.15 | 1 | `1f4979b9f63445bd88038ae0a013d398` |
| 127.8 | 29 | 90 | 0.15 | 1 | `c0e2b74af6574a6f9670d78f5486fc74` |
| 129.0 | 30 | 90 | 0.15 | 1 | `9572040bf16a460ea3eab29cfbd4c6bd` |
| 130.2 | 31 | 90 | 0.15 | 1 | `1ba5bb49744a4e8ca33bff72b76b810c` |
| 131.4 | 33 | 90 | 0.15 | 2 | `3754b7bbd3bc42c793d7ff7e9f118ec2` |
| 132.6 | 34 | 90 | 0.15 | 1 | `653fd8a6e3534553bf99616b3291ab48` |
| 133.8 | 35 | 90 | 0.15 | 1 | `bed0cffb48404a348d9a03110567dea7` |
| 135.0 | 36 | 90 | 0.15 | 1 | `89f2c8c9f9a34bfba449a904d76bb1c9` |
| 136.2 | 38 | 90 | 0.15 | 2 | `d44be4cfc6c54cc2911e15508a0ec6e4` |
| 137.6 | 39 | 90 | 0.15 | 1 | `b02e8494cffd432baecb61f492315208` |
| 138.8 | 40 | 90 | 0.15 | 1 | `f2d7e28dd4df4cfc8e26fc1177026da8` |
| 140.0 | 41 | 90 | 0.15 | 1 | `65b131a00600470b951de7e533f56159` |
| 141.2 | 42 | 90 | 0.15 | 1 | `33569c6c13f34bb6ae037e732dde1652` |
| 142.4 | 44 | 90 | 0.15 | 2 | `0ac76c9d21ff4109a37e92ff026c2a70` |
| 143.6 | 45 | 90 | 0.15 | 1 | `13574eb7cbbd4a9cbe51fa63a3f416cd` |
| 144.6 | 46 | 90 | 0.15 | 1 | `07572cf5052a465f97c0c5e03eb45e1d` |
| 145.8 | 47 | 90 | 0.15 | 1 | `52abb64c94124bc78078049d586192d4` |
| 147.0 | 48 | 90 | 0.15 | 1 | `3a4d272ba7644a6d98056894375c9927` |
| 148.2 | 49 | 90 | 0.15 | 1 | `a8a2b5dc5650433281a5cc9e8a245f09` |
| 149.4 | 51 | 90 | 0.15 | 2 | `672d496894e740ff95d3004d64289a1a` |
| 150.6 | 52 | 90 | 0.15 | 1 | `a5c70340091f4f6e9105b1575d1952bb` |
| 152.0 | 53 | 90 | 0.15 | 1 | `fdfaa08d81c947d4a5a1efde12c667dd` |
| 153.2 | 54 | 90 | 0.15 | 1 | `4f5032e85ff143dbae39e3f0ae4fd8bc` |
| 154.4 | 56 | 90 | 0.15 | 2 | `76d607d3a02c4f2691945b540dd54e42` |
| 155.6 | 57 | 90 | 0.15 | 1 | `78b813a46e2c4037a0ae64f6a1d27be3` |
| 156.8 | 58 | 90 | 0.15 | 1 | `dc79a4be7e1f4376b4c61f7c1bcf1ca5` |
| 158.0 | 59 | 90 | 0.15 | 1 | `d71162e7defa4f3593094808c3e0eb81` |
| 159.2 | 60 | 90 | 0.15 | 1 | `cf88f4e35bcf46728140aa9cee18b41e` |
| 160.4 | 62 | 90 | 0.15 | 2 | `aca4faa5f82b444a9105ec64a35e19e2` |
| 161.6 | 63 | 90 | 0.15 | 1 | `7331af8eab584be896ff5e30c15c98f3` |
| 162.8 | 64 | 90 | 0.15 | 1 | `15d4474d7baf4b43abb949555ab47651` |
| 164.0 | 65 | 90 | 0.15 | 1 | `9afa7ab43ac8483b9eb53af536933c37` |
| 165.2 | 67 | 90 | 0.15 | 2 | `585b650dd9f84445a2b1ad2478944766` |
| 166.4 | 68 | 90 | 0.15 | 1 | `62c8e9fcfd494e138aeaf8f86b8b9eb2` |
| 167.6 | 69 | 90 | 0.15 | 1 | `644eedb0472b4d04bb95e4c24b359296` |
| 169.0 | 70 | 90 | 0.15 | 1 | `0227a46117b34c78a2bd2f2a74a05a3d` |
| 170.2 | 71 | 90 | 0.15 | 1 | `ec297511ff454acfbf7e246de1c02339` |
| 171.4 | 73 | 90 | 0.15 | 2 | `76892ca1fea545c98e3845ccd1160ba4` |
| 172.6 | 74 | 90 | 0.15 | 1 | `6bf9920c036d4cfea46edf92e14fb506` |
| 173.8 | 75 | 90 | 0.15 | 1 | `c4865b6a9a4f4f4e92f265263deea3ab` |
| 175.2 | 76 | 90 | 0.15 | 1 | `33dc5659e4f34ff19e7ea1000b59c5ce` |
| 176.4 | 78 | 90 | 0.15 | 2 | `90c784d51d5848d7bf9c9b15edee606c` |
| 177.6 | 79 | 90 | 0.15 | 1 | `283d19d7b21e4b9c93fc16f57d7d26c2` |
| 178.6 | 80 | 90 | 0.15 | 1 | `f66d1a776e89428aaef528d066c0784f` |
| 179.8 | 81 | 90 | 0.15 | 1 | `69ed4b6b9f164052be5d344fd6e88f70` |
| 181.2 | 83 | 90 | 0.15 | 2 | `09aa74f6498e4661bf7875e381733825` |
| 182.6 | 84 | 90 | 0.15 | 1 | `54b7a3fad610467b8fb5cf5df4dce9e1` |
| 184.2 | 85 | 90 | 0.15 | 1 | `b6184a79b7dd4affa73c386dd1bbe45b` |
| 185.4 | 87 | 90 | 0.15 | 2 | `5b50747b1dd043888cbba4427babb678` |
| 186.8 | 88 | 90 | 0.15 | 1 | `9c6b4749e21644af86b9a9fe6af65db6` |
| 188.2 | 89 | 90 | 0.15 | 1 | `80509be2b26e44ba88b62d125bd18cf4` |
| 189.6 | 89 | 90 | 0.15 | 0 | `f72dc27aded14d8f864a63b3f123f51b` |
| 191.0 | 89 | 90 | 0.15 | 0 | `c8f1973d60684e00bcf84a04626481be` |
| 192.2 | 89 | 90 | 0.15 | 0 | `fe51439d9fc8483886cd67ccef8ed4b9` |
| 193.6 | 89 | 90 | 0.15 | 0 | `1e3e44b054b44deda1eff86402cb7d08` |
| 194.8 | 89 | 90 | 0.15 | 0 | `d02eb4a3332448eb94c49f360e28835d` |
| 196.0 | 89 | 90 | 0.15 | 0 | `565f547027b24236b2ea47fc63683b5c` |
| 197.0 | 0 | 90 | 0.15 | -89 | `43fb20b0a537429ea266a3b9a0de0833` |
| 198.0 | 1 | 90 | 0.15 | 1 | `1d51afcf49e64b7ba0d39623576e08af` |
| 199.0 | 2 | 90 | 0.15 | 1 | `c26f9b8524d54610978dbc100fa10342` |
| 200.4 | 4 | 90 | 0.15 | 2 | `b6db2d7cccb044368951acc11a510788` |
| 201.8 | 5 | 90 | 0.15 | 1 | `b1c3cfafa3a849019d419c698387cadf` |
| 203.0 | 7 | 90 | 0.15 | 2 | `1f67c77c5c3b4e34b8f765b7708e2699` |
| 204.4 | 8 | 90 | 0.15 | 1 | `d711105dd7e646c7ad3bf20bea1a5078` |
| 205.8 | 9 | 90 | 0.15 | 1 | `8fb20edb1dff40709ddb46ec0f7f1df7` |
| 207.0 | 10 | 90 | 0.15 | 1 | `b542a8861f234daf96999ba36bb81e23` |
| 208.2 | 12 | 90 | 0.15 | 2 | `dd0a159ee9a74435a4d998eaba339edb` |
| 209.2 | 13 | 90 | 0.15 | 1 | `e8e8d98907254895b96279511cfd5f11` |
| 210.4 | 14 | 90 | 0.15 | 1 | `9f67be1abf6c49378c0f21a9992f8ed3` |
| 211.6 | 15 | 90 | 0.15 | 1 | `85f8b7a6a9324ad08018b30f4a9e74d6` |
| 212.8 | 16 | 90 | 0.15 | 1 | `f14dae3955ed4b16bc6fc083184e3b97` |
| 214.0 | 17 | 90 | 0.15 | 1 | `264d6b0de46c4b6298b14f07dfab88d3` |
| 215.2 | 19 | 90 | 0.15 | 2 | `536b35c18b9745fa8ea002d9a00e6db2` |
| 216.4 | 20 | 90 | 0.15 | 1 | `31088591c4394248bc3fdb1ba2eae56c` |
| 217.6 | 21 | 90 | 0.15 | 1 | `63ffc16005f449bd883003aa476ce1b5` |
| 218.8 | 22 | 90 | 0.15 | 1 | `b17c404f2ead4e01ab195f76b0dbfb86` |
| 220.0 | 23 | 90 | 0.15 | 1 | `381a85b843ac4672af86790c596dfaae` |
| 221.2 | 25 | 90 | 0.15 | 2 | `2daf64eff3314ea89075d9a9caf718b0` |
| 222.4 | 26 | 90 | 0.15 | 1 | `61e5e6d0b61c4e8c95ce872239e17b14` |
| 223.6 | 27 | 90 | 0.15 | 1 | `915957f5bd9c4a62a668694076a1750c` |
| 224.8 | 28 | 90 | 0.15 | 1 | `54400221ae66422f9f9002fd16c0ecf5` |
| 226.0 | 30 | 90 | 0.15 | 2 | `81ad8017639c423dbf12d5927d770600` |
| 227.2 | 31 | 90 | 0.15 | 1 | `7b599d1b7afc4664b1faec6f288388a7` |
| 228.4 | 32 | 90 | 0.15 | 1 | `cc2765af747d4cd6bfaa8bf421ff6487` |
| 229.6 | 33 | 90 | 0.15 | 1 | `8d33c77c49cf4045abc16336653f0035` |
| 230.8 | 34 | 90 | 0.15 | 1 | `5682d343f4304e39b562743ed39d422e` |
| 232.0 | 35 | 90 | 0.15 | 1 | `ec69db711ca04977bf52f3d3de91d2f8` |
| 233.2 | 37 | 90 | 0.15 | 2 | `44043bbaec964379a83317b853dd9774` |
| 234.4 | 38 | 90 | 0.15 | 1 | `5c1db08805bc4b3e94f2f310f6f39ed2` |
| 235.6 | 39 | 90 | 0.15 | 1 | `7d5393262ce241f4aa8aad4cc8942b3e` |
| 236.8 | 40 | 90 | 0.15 | 1 | `5546474a6ec44079be9b23039f3b1c7f` |
| 238.0 | 41 | 90 | 0.15 | 1 | `b380f3ecad4441ed947d44a13693037f` |
| 239.2 | 43 | 90 | 0.15 | 2 | `58b2b9c06ddb470f8037ec2988e8986f` |
| 240.4 | 44 | 90 | 0.15 | 1 | `fecd2c5af3484aadb9a6e945b411fd43` |
| 241.8 | 45 | 90 | 0.15 | 1 | `937b0b0dd6ea4c109e3fc58ed1aa617d` |
| 243.0 | 46 | 90 | 0.15 | 1 | `c5dc13cb0387422789b2c7e088d044e4` |
| 244.2 | 48 | 90 | 0.15 | 2 | `05be79405e984613ae2c445104d22fb8` |
| 245.4 | 49 | 90 | 0.15 | 1 | `bcd9f7c55adf45338637291f41b54997` |
| 246.6 | 50 | 90 | 0.15 | 1 | `8b7848cd73df4191be8f5e6feed18d82` |
| 247.8 | 51 | 90 | 0.15 | 1 | `1db69ce57b8d4e14bf6bf7868fbb5dc6` |
| 249.0 | 52 | 90 | 0.15 | 1 | `c89559d225a340aab318d32b1c816ecd` |
| 250.2 | 54 | 90 | 0.15 | 2 | `399873c65a754a0c9771676ec89216d8` |
| 251.4 | 55 | 90 | 0.15 | 1 | `a2deca003ace45c58f937b698521b43e` |
| 252.8 | 56 | 90 | 0.15 | 1 | `30b01c02b6614870bfc5a2530a22d77b` |
| 254.0 | 58 | 90 | 0.15 | 2 | `48b7b82f7d314779890c2817b122c07c` |
| 255.4 | 59 | 90 | 0.15 | 1 | `4391e464ef1b45b2abbf8d72761e0879` |
| 256.6 | 60 | 90 | 0.15 | 1 | `d7d15d193d5945e3baede181df07025e` |
| 258.0 | 61 | 90 | 0.15 | 1 | `cdffa145799e4ebb8e6c2ee7a695cc1b` |
| 259.2 | 63 | 90 | 0.15 | 2 | `b9bd13b9446b43cb94c7f30f2860d55b` |
| 260.4 | 64 | 90 | 0.15 | 1 | `8d5076acd737498cb82678d3acff9e7f` |
| 261.6 | 65 | 90 | 0.15 | 1 | `5d74034f375742369c08245a44cec93e` |
| 262.8 | 66 | 90 | 0.15 | 1 | `6761ed4ae0f74b9cac8db9e17f112c9e` |
| 264.0 | 67 | 90 | 0.15 | 1 | `a6d69bb607484f4bba633d21cde8a399` |
| 265.2 | 69 | 90 | 0.15 | 2 | `cf5d77fe749c41659f2ab4b549f694ae` |
| 266.4 | 70 | 90 | 0.15 | 1 | `df8309b3ab2443318fb05a158024a4ad` |
| 267.6 | 71 | 90 | 0.15 | 1 | `2a6bbac809f94317b6717c893d66e4b4` |
| 268.8 | 72 | 90 | 0.15 | 1 | `c7044dc6f8fa46b0a917e24c8eb31307` |
| 270.0 | 74 | 90 | 0.15 | 2 | `55efbc4697e64217a600fdefd0eae091` |
| 271.4 | 75 | 90 | 0.15 | 1 | `77ea4645ba4143a0b05d7bc2701f0508` |
| 272.6 | 76 | 90 | 0.15 | 1 | `727872ecc2a24c78ad71e3f7a71aec2d` |
| 273.8 | 77 | 90 | 0.15 | 1 | `a2b3473ceffb43fc8b59d69017beb7e4` |
| 275.0 | 78 | 90 | 0.15 | 1 | `a40c6f8c02d7447194f06669873ef6b3` |
| 276.2 | 80 | 90 | 0.15 | 2 | `d15567c67e3647a683a19f745aad4fdb` |
| 277.4 | 81 | 90 | 0.15 | 1 | `c12508ea3fd54760b26dc5b08cb8a82d` |
| 278.6 | 82 | 90 | 0.15 | 1 | `b084c02778914325919d3082020c54ec` |
| 279.8 | 83 | 90 | 0.15 | 1 | `0df59d43750f432d8949bb042b91d628` |
| 281.0 | 84 | 90 | 0.15 | 1 | `e416bcaa4c1b454b8afbf49d32ec722d` |
| 282.2 | 86 | 90 | 0.15 | 2 | `e180113f542448fe81c064165c7e59ba` |
| 283.4 | 87 | 90 | 0.15 | 1 | `d553f1bdba864471b6200b9242e1d985` |
| 284.6 | 88 | 90 | 0.15 | 1 | `33412920de694f19a308a3d2bafc5b27` |
| 285.8 | 89 | 90 | 0.15 | 1 | `555a4760b4334e8c84831f3f8ac253b9` |
| 287.0 | 90 | 90 | 0.15 | 1 | `8de456027870427b874608b2156447cf` |
| 288.2 | 92 | 92 | 0.15333333333333332 | 2 | `bed1fd6185ef468f9df04b9be4da1474` |
| 289.4 | 93 | 93 | 0.155 | 1 | `0be359fcf714410896cb4c2d3af9fe13` |
| 290.8 | 94 | 94 | 0.15666666666666668 | 1 | `033d47769d9c476c938d8673612af80e` |
| 292.0 | 95 | 95 | 0.15833333333333333 | 1 | `e44d500150854db7bbdf51e90c943edc` |
| 293.2 | 97 | 97 | 0.16166666666666665 | 2 | `2b45ac2895c448c4b334c24ca40b2e47` |
| 294.4 | 98 | 98 | 0.16333333333333333 | 1 | `493cd00ee7914a9b814c34a1501c02be` |
| 295.6 | 99 | 99 | 0.165 | 1 | `e2f772dbbd7d4960aef4fe432b8a9b6b` |
| 296.8 | 100 | 100 | 0.16666666666666666 | 1 | `66979d7ba5b34acd98126d11369d25d1` |
| 298.0 | 101 | 101 | 0.16833333333333333 | 1 | `3e2b50502cfe47549a00ac187f0a43b4` |
| 299.2 | 103 | 103 | 0.17166666666666666 | 2 | `5c1ed434d87c47b48e9e47af0b263dff` |
| 300.0 | 103 | 103 | 0.17166666666666666 | 0 | `4985b7f49ab841bdac8b4c10daf6b609` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | 3bb184d019e64adb872a80e9c3ca53c6 |

### Component failure categories

- **CPU:** no explicit component failure classification
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** insufficient_outcome_evidence=30

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 683 | 0.2702283646592988 / 0.4253632801119238 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 50 | 1.508767440239899 / 2.1850830391049385 | 50 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 50 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/50 | 0.0% | no accepted, applicable guidance influence record (50) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 137 | 0 / 0 | 99 | 0 | 5.0 | 0 |
| 30.0–60.0 | 113 | 0 / 0 | 82 | 0 | 5.0 | 0 |
| 60.0–90.0 | 80 | 0 / 0 | 57 | 0 | 9.0 | 0 |
| 90.0–120.0 | 53 | 0 / 0 | 37 | 0 | -5.0 | 0 |
| 120.0–150.0 | 50 | 0 / 0 | 34 | 0 | -12.0 | 0 |
| 150.0–180.0 | 50 | 0 / 0 | 36 | 0 | 0.0 | 0 |
| 180.0–210.0 | 50 | 0 / 0 | 35 | 0 | 29.0 | 0 |
| 210.0–240.0 | 50 | 0 / 0 | 35 | 0 | -21.0 | 0 |
| 240.0–270.0 | 50 | 0 / 0 | 35 | 0 | 0.0 | 0 |
| 270.0–300.0 | 50 | 0 / 0 | 35 | 0 | 7.0 | 0 |
| 300.0–300.355226989137 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `938180bb801640d2a0cd512fcd667ce4` |
| 1.2 | 2 | 2 | 0.002560819462227913 | 2 | `06ab85d481c448429e16cc8c749918e9` |
| 2.2 | 6 | 6 | 0.0076824583866837385 | 4 | `fab8ce20f6e54ee888c4d7acc4a86efd` |
| 3.2 | 10 | 10 | 0.012804097311139564 | 4 | `0b296543edc347ce9448af767e49fb2b` |
| 4.2 | 16 | 16 | 0.020486555697823303 | 6 | `00b263a423eb44ec82fa9aac8239421a` |
| 5.2 | 16 | 16 | 0.020486555697823303 | 0 | `b9c25d1ff7e94b69a8306c6b5cfa4485` |
| 6.2 | 2 | 16 | 0.020486555697823303 | -14 | `60269ccb4608477cb227dc8980cfef37` |
| 7.2 | 8 | 16 | 0.020486555697823303 | 6 | `2d20a7871c37439aa88cc3a5b4402dbc` |
| 8.2 | 12 | 16 | 0.020486555697823303 | 4 | `e051003083424eaba6e4084f3c78ed7e` |
| 9.2 | 16 | 16 | 0.020486555697823303 | 4 | `fb9fdd95266644dfbf3ce2cb222bebe3` |
| 10.2 | 16 | 16 | 0.020486555697823303 | 0 | `f62cd41fa7f143f1bf117b35deccde5c` |
| 11.2 | 3 | 16 | 0.020486555697823303 | -13 | `888f6a2d46254ee0b65854df41ce3588` |
| 12.2 | 6 | 16 | 0.020486555697823303 | 3 | `8a7ad95c1bdd48049d278347ca0f0f2f` |
| 13.2 | 10 | 16 | 0.020486555697823303 | 4 | `2e09b03e9aa7418cb6e7071766aa6039` |
| 14.6 | 11 | 16 | 0.020486555697823303 | 1 | `0c5442ee6ed847a997c8efbf59613d3f` |
| 15.8 | 2 | 16 | 0.020486555697823303 | -9 | `ab8ec11e02ed45538d4cd96a9e0d689e` |
| 16.8 | 4 | 16 | 0.020486555697823303 | 2 | `0fa99a5b6fc1407796929dea80f44e66` |
| 17.8 | 4 | 16 | 0.020486555697823303 | 0 | `96b277fabb624415a20885b9897f9681` |
| 19.2 | 4 | 16 | 0.020486555697823303 | 0 | `9c0414008e9a4ff6acbcfa441f96cf53` |
| 20.2 | 5 | 16 | 0.020486555697823303 | 1 | `af81f047d04d4e43a93ea348e1d91aaf` |
| 21.2 | 11 | 16 | 0.020486555697823303 | 6 | `af86f019b42f45beb63cdb9d8bebeed4` |
| 22.2 | 17 | 17 | 0.02176696542893726 | 6 | `612a0bea4e384c96966f128fad23be7c` |
| 23.2 | 18 | 18 | 0.023047375160051217 | 1 | `bf69d3a42e3148729511721a110ceb14` |
| 24.2 | 19 | 19 | 0.024327784891165175 | 1 | `7dadc6f8d76b4e5f91381beda140e8f2` |
| 25.2 | 21 | 21 | 0.026888604353393086 | 2 | `9a403f7cce9c41daba45aeea85ff6d52` |
| 26.6 | 2 | 21 | 0.026888604353393086 | -19 | `d5d91a2eea3f4fa5bebddf84bd71778d` |
| 27.6 | 5 | 21 | 0.026888604353393086 | 3 | `dc40d707f2c84c799382662a2354945d` |
| 28.6 | 5 | 21 | 0.026888604353393086 | 0 | `12f1b7bc2faf43eaaf436fedbeca5951` |
| 30.0 | 5 | 21 | 0.026888604353393086 | 0 | `e97b6518eaa34ae09ceb28d3e3a19eb8` |
| 31.0 | 2 | 21 | 0.026888604353393086 | -3 | `19ef3a64a02c46c98c8aac56f8be0778` |
| 32.2 | 5 | 21 | 0.026888604353393086 | 3 | `e9e7d77284ef494597fb3c17b5bf59fa` |
| 33.2 | 8 | 21 | 0.026888604353393086 | 3 | `606fff19aba74ab38339720df8eac4fe` |
| 34.6 | 1 | 21 | 0.026888604353393086 | -7 | `f604f1d00f0f47b094d33d1c844d62b3` |
| 35.8 | 2 | 21 | 0.026888604353393086 | 1 | `d4d2cbd1cb14444b9a103d8fff50ee19` |
| 36.8 | 4 | 21 | 0.026888604353393086 | 2 | `e04e429ffe7d403cb15e7672de2807cf` |
| 38.4 | 4 | 21 | 0.026888604353393086 | 0 | `d9b6e1d22ff343d18992abb09a1b87ba` |
| 39.6 | 4 | 21 | 0.026888604353393086 | 0 | `fb965f27c0f94ac9891ac9fdb389b395` |
| 40.8 | 5 | 21 | 0.026888604353393086 | 1 | `07fd59506af0439ab5ebe8819f049f5d` |
| 41.8 | 5 | 21 | 0.026888604353393086 | 0 | `a51cda2206874f0da037be9b24293eff` |
| 42.8 | 5 | 21 | 0.026888604353393086 | 0 | `ddfbb49d74254e498ad3c031fcef19ee` |
| 43.8 | 5 | 21 | 0.026888604353393086 | 0 | `cec56a3326124b649380da0fcc94556b` |
| 45.0 | 4 | 21 | 0.026888604353393086 | -1 | `0ee031b73bd5474fba7e573561d61f41` |
| 46.6 | 13 | 21 | 0.026888604353393086 | 9 | `253f9e7c47654aa7abae95909868e6ab` |
| 47.6 | 16 | 21 | 0.026888604353393086 | 3 | `894a1ce9c4ca4da1b77bda002f49df4b` |
| 48.6 | 19 | 21 | 0.026888604353393086 | 3 | `a49346b3be6e4128a76b539df3da3f5e` |
| 49.6 | 23 | 23 | 0.029449423815621 | 4 | `7c36bfc605874d1b9e597d700a300af3` |
| 50.6 | 29 | 29 | 0.03713188220230474 | 6 | `a6638bc7ae1540e8af179d7dc7ab4007` |
| 51.6 | 30 | 30 | 0.03841229193341869 | 1 | `4e5979f058324cf69fab5328d750b352` |
| 53.0 | 30 | 30 | 0.03841229193341869 | 0 | `d1c11c16bc5945caaf25f4c00357e351` |
| 54.2 | 7 | 30 | 0.03841229193341869 | -23 | `37fa47727bb841d5ba374fc12b8a38fc` |
| 55.6 | 12 | 30 | 0.03841229193341869 | 5 | `cd8dc7f702ec4b72b90db4b6a6c2d3e1` |
| 56.8 | 13 | 30 | 0.03841229193341869 | 1 | `5a80b7cdde7d4a8486b92d8223a3e839` |
| 58.0 | 3 | 30 | 0.03841229193341869 | -10 | `5164799473b64018be0030fdbbfbd29e` |
| 59.4 | 10 | 30 | 0.03841229193341869 | 7 | `2c8881ae54f3473d80b153bf93ef157b` |
| 60.4 | 16 | 30 | 0.03841229193341869 | 6 | `a90d0e30e7fa488ca5c4f9810032e6c9` |
| 61.8 | 17 | 30 | 0.03841229193341869 | 1 | `f8cd4e81b93047eba56a136790f3afd4` |
| 63.0 | 1 | 30 | 0.03841229193341869 | -16 | `2d660cc3d6e04d6db08aa206132db17f` |
| 64.4 | 10 | 30 | 0.03841229193341869 | 9 | `48b4824b7f3f44838eab970c62ffdf59` |
| 65.6 | 16 | 30 | 0.03841229193341869 | 6 | `5dbabac9def34ae2ac2d2d12df67535a` |
| 66.6 | 19 | 30 | 0.03841229193341869 | 3 | `a0dda810934644ffb0e23674206a4656` |
| 67.6 | 21 | 30 | 0.03841229193341869 | 2 | `d163e2ff6daf422c92576293a3b0249d` |
| 69.0 | 21 | 30 | 0.03841229193341869 | 0 | `f0b817e58b9b4bdca66fb38ff6555141` |
| 70.2 | 5 | 30 | 0.03841229193341869 | -16 | `7184ed79b2794744aebc152a4430fad0` |
| 71.6 | 15 | 30 | 0.03841229193341869 | 10 | `248bb034528a4111b6d0950ccf845149` |
| 72.8 | 18 | 30 | 0.03841229193341869 | 3 | `baebfdb7e09b443a8ccd39fc6bd41254` |
| 74.0 | 1 | 30 | 0.03841229193341869 | -17 | `a88eeba6900042eca8e9d21cdb936e0a` |
| 75.4 | 10 | 30 | 0.03841229193341869 | 9 | `5aa5ec1a62204e8281e0fcfcb8d39c68` |
| 77.0 | 16 | 30 | 0.03841229193341869 | 6 | `aa7a45b78b2444acab1acc469b60c98a` |
| 79.0 | 21 | 30 | 0.03841229193341869 | 5 | `a198f4a2805148ecbfa8ffda34b1c212` |
| 80.2 | 4 | 30 | 0.03841229193341869 | -17 | `d33b5d19b72b4de28d87cbb6e5912220` |
| 81.6 | 14 | 30 | 0.03841229193341869 | 10 | `5a99ab3875664e0eaf82369e96e4d17c` |
| 83.4 | 23 | 30 | 0.03841229193341869 | 9 | `233a69fc94d4486cbc3ce5247794814d` |
| 85.2 | 23 | 30 | 0.03841229193341869 | 0 | `00ea5a6ee6d348ab969802d09b597425` |
| 86.6 | 7 | 30 | 0.03841229193341869 | -16 | `ea2750bbea9f484698e52d76a4edf923` |
| 88.2 | 15 | 30 | 0.03841229193341869 | 8 | `771426d0aa954200a57d056ef052141a` |
| 89.6 | 19 | 30 | 0.03841229193341869 | 4 | `0326427dcd854f88a8178fe0c5a73299` |
| 91.2 | 19 | 30 | 0.03841229193341869 | 0 | `17936c4258b642d5b52f2c1ff8934fd3` |
| 93.0 | 7 | 30 | 0.03841229193341869 | -12 | `3681a6747ef3440089b11c89acc99870` |
| 94.6 | 12 | 30 | 0.03841229193341869 | 5 | `ba03cfacbf574306833fdb764e8b0395` |
| 96.0 | 12 | 30 | 0.03841229193341869 | 0 | `ca43b6758b54469881d6f0a69cf41961` |
| 97.6 | 12 | 30 | 0.03841229193341869 | 0 | `5f68963863a44b9fb62b9d4e535c00e0` |
| 99.0 | 8 | 30 | 0.03841229193341869 | -4 | `2bd8ea0df95b46669fc95f84f6476b29` |
| 100.4 | 17 | 30 | 0.03841229193341869 | 9 | `e21b7819d0184a0d822d83565b779d12` |
| 102.0 | 19 | 30 | 0.03841229193341869 | 2 | `4d68c985e02a4595a0bbba14e44f4527` |
| 103.4 | 19 | 30 | 0.03841229193341869 | 0 | `cf245cb9c5354ba48d74de516a949569` |
| 105.0 | 4 | 30 | 0.03841229193341869 | -15 | `e737106055954e4384d81c47a94c3725` |
| 106.6 | 13 | 30 | 0.03841229193341869 | 9 | `e1d2aef0263441e69d9c7d5c34f0e73e` |
| 108.0 | 13 | 30 | 0.03841229193341869 | 0 | `55b40058ffe34c32b466e8bd7c9b4234` |
| 109.6 | 13 | 30 | 0.03841229193341869 | 0 | `38c26bfbc667458099a30d87e968f088` |
| 111.0 | 5 | 30 | 0.03841229193341869 | -8 | `3bc0df2b6cbc4cd68ba34f59212fe9f7` |
| 112.6 | 7 | 30 | 0.03841229193341869 | 2 | `9400772f7ea7421ca781156cf6601b17` |
| 114.0 | 7 | 30 | 0.03841229193341869 | 0 | `9f0e2e622aab4cdd9abf0fda17c78a95` |
| 115.6 | 3 | 30 | 0.03841229193341869 | -4 | `97b541a0faa944b0b2550802545a9b13` |
| 117.0 | 13 | 30 | 0.03841229193341869 | 10 | `3d83b5d12d2b4d9abbf26e8e6ec4ac96` |
| 118.6 | 14 | 30 | 0.03841229193341869 | 1 | `faa3deacd14c4d069eef717fc094db34` |
| 120.0 | 14 | 30 | 0.03841229193341869 | 0 | `77071d203c9042fca8ad458cffc64f20` |
| 121.6 | 3 | 30 | 0.03841229193341869 | -11 | `4bd724c9a32d485cbad2b7d932ea6ff0` |
| 123.0 | 7 | 30 | 0.03841229193341869 | 4 | `7191a118aa1442d28fab4921714e6de6` |
| 124.6 | 7 | 30 | 0.03841229193341869 | 0 | `a32e6df36f2443d48c52c9ce2be1d8cf` |
| 126.0 | 7 | 30 | 0.03841229193341869 | 0 | `0b0d8a95068d43bba6c7326271e5e0b2` |
| 127.6 | 3 | 30 | 0.03841229193341869 | -4 | `d4ede8e0054c4e1ba40ac0ebb8e44b91` |
| 129.0 | 13 | 30 | 0.03841229193341869 | 10 | `d650eb3e957e4e1fae3c850c154344b2` |
| 130.6 | 14 | 30 | 0.03841229193341869 | 1 | `9e088f25624d484f86ca817eb2366821` |
| 132.0 | 14 | 30 | 0.03841229193341869 | 0 | `5e147b4cac2c483ca852217563d28b1b` |
| 133.6 | 3 | 30 | 0.03841229193341869 | -11 | `3a8ec5baf31b44a3b37e092e0a39ac66` |
| 135.0 | 7 | 30 | 0.03841229193341869 | 4 | `869a5cb95ad64f379b1d4d9114127baf` |
| 136.6 | 7 | 30 | 0.03841229193341869 | 0 | `350af132eb214936a6f86316141dc792` |
| 138.0 | 7 | 30 | 0.03841229193341869 | 0 | `f83d5ad08fa74b2b8582438bf55ca2f6` |
| 139.6 | 3 | 30 | 0.03841229193341869 | -4 | `35ad261868ef4488bd8d0d80fc26dfd7` |
| 141.0 | 13 | 30 | 0.03841229193341869 | 10 | `16c40237e1374e728527fb9d9c1a0345` |
| 142.6 | 14 | 30 | 0.03841229193341869 | 1 | `4bd9d321f0fb494691ecbc8433b4b824` |
| 144.0 | 14 | 30 | 0.03841229193341869 | 0 | `da85c90c8cfc4035bcf7f5d39647fd2e` |
| 145.6 | 3 | 30 | 0.03841229193341869 | -11 | `3c3bc09f2fa04b3a87409eaba5b59d65` |
| 147.0 | 7 | 30 | 0.03841229193341869 | 4 | `6a410f6ceb5b42bcb989af71ad8f2908` |
| 148.6 | 7 | 30 | 0.03841229193341869 | 0 | `982a64ed8c6a4ccf86628f03ffba9217` |
| 150.0 | 2 | 30 | 0.03841229193341869 | -5 | `b8d64a16c69143318be9a066b2939db3` |
| 151.6 | 7 | 30 | 0.03841229193341869 | 5 | `33b4ba600a1d468d8c291355894efaa8` |
| 153.0 | 7 | 30 | 0.03841229193341869 | 0 | `f32425fbbbab470b950a5a5f8da759b4` |
| 154.6 | 7 | 30 | 0.03841229193341869 | 0 | `c7d8a731e78d4382a0fdf89cd10fb4f0` |
| 156.0 | 2 | 30 | 0.03841229193341869 | -5 | `5d61489f80b54318b66eea92e5e523ad` |
| 157.6 | 7 | 30 | 0.03841229193341869 | 5 | `dfd7e08e6b0b4b6e9e0f95f55728f19e` |
| 159.0 | 7 | 30 | 0.03841229193341869 | 0 | `3e367c20737446f3ad19da969a4ba97d` |
| 160.6 | 7 | 30 | 0.03841229193341869 | 0 | `786f91e4eda94bdba8261f8d070922f9` |
| 162.0 | 2 | 30 | 0.03841229193341869 | -5 | `5b58363d93604f778beeb3a3290f02bb` |
| 163.6 | 7 | 30 | 0.03841229193341869 | 5 | `14189e184da94ef1853e99569fbe6b48` |
| 165.0 | 7 | 30 | 0.03841229193341869 | 0 | `cb34a695619e49ed85c91c0fa70e8cb0` |
| 166.6 | 7 | 30 | 0.03841229193341869 | 0 | `2a52d6d42529416d9b40e3add5c747a7` |
| 168.0 | 2 | 30 | 0.03841229193341869 | -5 | `e6257e1ae6054420a9ea3ee371f09d9d` |
| 169.6 | 10 | 30 | 0.03841229193341869 | 8 | `1bfaebac15b5489fb21379ad2dc9d438` |
| 171.0 | 20 | 30 | 0.03841229193341869 | 10 | `52689c30dae14a1ba1adbc072a59a908` |
| 172.6 | 21 | 30 | 0.03841229193341869 | 1 | `7b1c4241b0ef4cd39014fbf897f5433c` |
| 174.0 | 21 | 30 | 0.03841229193341869 | 0 | `833358097bb547a79d7e4d8c8280a18b` |
| 175.6 | 3 | 30 | 0.03841229193341869 | -18 | `7e973b2ba6764115a0af41afef63100d` |
| 177.0 | 7 | 30 | 0.03841229193341869 | 4 | `298c644316b54d988915a355c3a0e855` |
| 178.6 | 7 | 30 | 0.03841229193341869 | 0 | `7f2851789cf54e73b6ac06a47ea4b8ec` |
| 180.0 | 7 | 30 | 0.03841229193341869 | 0 | `10a81a2d775d49e4bab92347354e8160` |
| 181.6 | 3 | 30 | 0.03841229193341869 | -4 | `c0022925fc6046399cb7bb5b70e5eee7` |
| 183.0 | 7 | 30 | 0.03841229193341869 | 4 | `3c937d2379654fb9a65e9d54a2cfdbdb` |
| 184.6 | 7 | 30 | 0.03841229193341869 | 0 | `ebaeaaed2b824be3bc880d65d76ee1dc` |
| 186.0 | 2 | 30 | 0.03841229193341869 | -5 | `c33c0715c0ba435bb69501f3b32fff7e` |
| 187.6 | 7 | 30 | 0.03841229193341869 | 5 | `90cdf13074e348cd9deb70818bb5cbed` |
| 189.0 | 7 | 30 | 0.03841229193341869 | 0 | `37fb271ef3b9447ea06eb8ed53bedc8c` |
| 190.6 | 7 | 30 | 0.03841229193341869 | 0 | `2fada2dbc6c4412485e38936823df204` |
| 192.0 | 2 | 30 | 0.03841229193341869 | -5 | `cda23436314944fea97f5145ac3e4049` |
| 193.6 | 7 | 30 | 0.03841229193341869 | 5 | `c1ebd71b4d78437c959273705ee8a9e3` |
| 195.0 | 7 | 30 | 0.03841229193341869 | 0 | `17ba5c69c588444d8fde420cfaae16e6` |
| 196.6 | 7 | 30 | 0.03841229193341869 | 0 | `2ad548410b564f7985da25bb204c4d28` |
| 198.0 | 2 | 30 | 0.03841229193341869 | -5 | `a79487bb37d74a42be57411aa9ece4e6` |
| 199.6 | 7 | 30 | 0.03841229193341869 | 5 | `da9101f7ff1d4bd9bbae31661e5758c7` |
| 201.0 | 7 | 30 | 0.03841229193341869 | 0 | `553e9dc363314d3b8330f24f951674fb` |
| 202.6 | 7 | 30 | 0.03841229193341869 | 0 | `214d9b21e2c6476caa4404c2c5c7970e` |
| 204.0 | 2 | 30 | 0.03841229193341869 | -5 | `ef2623cf7cc44859ac8a307adcc02c01` |
| 205.6 | 10 | 30 | 0.03841229193341869 | 8 | `9aa8a3a4797b4541a1402c7c7d00cc1f` |
| 207.0 | 20 | 30 | 0.03841229193341869 | 10 | `b154efe090fb41989ed7b768bb5bbfd3` |
| 208.6 | 28 | 30 | 0.03841229193341869 | 8 | `b19d1cb6e29745dfaa5cf6ae5163f91a` |
| 210.0 | 36 | 36 | 0.046094750320102434 | 8 | `2910324563e84713a057be5a795d3af3` |
| 211.6 | 36 | 36 | 0.046094750320102434 | 0 | `862412bacfb14928bcf9f69d38c3a3df` |
| 213.0 | 36 | 36 | 0.046094750320102434 | 0 | `b23348cfed464fd3acdf730af14a8d24` |
| 214.6 | 36 | 36 | 0.046094750320102434 | 0 | `0f929969f3b643559d54c6ad07ec1eb9` |
| 216.0 | 7 | 36 | 0.046094750320102434 | -29 | `d74246afc9c9472091ff061036fa01d0` |
| 217.6 | 7 | 36 | 0.046094750320102434 | 0 | `0c25f55300084b2d98cb64f4a46a5f27` |
| 219.0 | 7 | 36 | 0.046094750320102434 | 0 | `b3b0e85583b642ea8afff0351961c469` |
| 220.6 | 7 | 36 | 0.046094750320102434 | 0 | `8b3c1c8c2dc34a23b337944e734da7f5` |
| 222.0 | 7 | 36 | 0.046094750320102434 | 0 | `455af49a24ba4500beff673592b568c3` |
| 223.6 | 7 | 36 | 0.046094750320102434 | 0 | `e73b5451553248e4bae1146e0944d778` |
| 225.0 | 7 | 36 | 0.046094750320102434 | 0 | `52d963256ad94c34adb46d92a1e24e74` |
| 226.6 | 7 | 36 | 0.046094750320102434 | 0 | `2fd5cee08d9743c3827800396f887a97` |
| 228.0 | 7 | 36 | 0.046094750320102434 | 0 | `adb4ee7ce43a40158f4c535d70c91618` |
| 229.6 | 7 | 36 | 0.046094750320102434 | 0 | `b7aca1f090f34d45a573c7a65b000545` |
| 231.0 | 7 | 36 | 0.046094750320102434 | 0 | `19824db4755848a994e345cd0bc8865e` |
| 232.6 | 7 | 36 | 0.046094750320102434 | 0 | `a912bca4e2e44ced9da5829e976635e3` |
| 234.0 | 7 | 36 | 0.046094750320102434 | 0 | `ff4fc2fc0e164353a74495072ead765c` |
| 235.6 | 7 | 36 | 0.046094750320102434 | 0 | `f6ce1834e9184ead8079f8917db8de8c` |
| 237.0 | 7 | 36 | 0.046094750320102434 | 0 | `a1a65276602b413eb6f6c55412cf94fe` |
| 238.6 | 7 | 36 | 0.046094750320102434 | 0 | `4273c433f35d474eafc5c6a25940e161` |
| 240.0 | 7 | 36 | 0.046094750320102434 | 0 | `696510a8cb9c4a218aafa7ec5a553f4d` |
| 241.6 | 7 | 36 | 0.046094750320102434 | 0 | `ff956fe9925c4bac981c0d46944e9275` |
| 243.0 | 7 | 36 | 0.046094750320102434 | 0 | `ffdf91870d9a48769663eec8292b36c5` |
| 244.6 | 7 | 36 | 0.046094750320102434 | 0 | `81b9d1bcf66e4c3188948c8ee47a337c` |
| 246.0 | 7 | 36 | 0.046094750320102434 | 0 | `515274ee9de14e19b0d72f7a430fe30b` |
| 247.6 | 7 | 36 | 0.046094750320102434 | 0 | `a608d875fb1a4563a203f29053790fe9` |
| 249.0 | 7 | 36 | 0.046094750320102434 | 0 | `36ed7e6936ec495b9d72d083af8e342e` |
| 250.6 | 7 | 36 | 0.046094750320102434 | 0 | `9a389665f85f4830bd86e0fe305d0dcf` |
| 252.0 | 7 | 36 | 0.046094750320102434 | 0 | `cc4e167e39774ab5bd5c9c8f0762f690` |
| 253.6 | 7 | 36 | 0.046094750320102434 | 0 | `a79452de79da4bceb888fba4df7d7de5` |
| 255.0 | 7 | 36 | 0.046094750320102434 | 0 | `6f39fffbd4154e7389993b95472dbb86` |
| 256.6 | 7 | 36 | 0.046094750320102434 | 0 | `976d314c96e249be8dd1b5950a2373e7` |
| 258.0 | 7 | 36 | 0.046094750320102434 | 0 | `a5b3a815ecf94bbeabebdb6373c6c491` |
| 259.6 | 7 | 36 | 0.046094750320102434 | 0 | `1a6222c45f414c0e94363536da9baa7c` |
| 261.0 | 7 | 36 | 0.046094750320102434 | 0 | `012f7c8e92bd4df5bba8dbb44f16b0c7` |
| 262.6 | 7 | 36 | 0.046094750320102434 | 0 | `dbb39b11c76641a3bfb645b8ef3c8cd7` |
| 264.0 | 7 | 36 | 0.046094750320102434 | 0 | `7bab7bf0e8db43b69d455c336a02fe5f` |
| 265.6 | 7 | 36 | 0.046094750320102434 | 0 | `72e105dd3c344b92b9b588c9e7b2502c` |
| 267.0 | 7 | 36 | 0.046094750320102434 | 0 | `0f6005db002240b58fa2ee62b0ed886f` |
| 268.6 | 7 | 36 | 0.046094750320102434 | 0 | `4dee64dc27174751b0de0a004c2d71cc` |
| 270.0 | 7 | 36 | 0.046094750320102434 | 0 | `5a1fb19cb8cb4d31ad7dd592c1daa72b` |
| 271.6 | 7 | 36 | 0.046094750320102434 | 0 | `22afb57d669c481abe59c6159c3e9516` |
| 273.0 | 7 | 36 | 0.046094750320102434 | 0 | `5ff4794e8ea84bf8a18693e71ef880fa` |
| 274.6 | 7 | 36 | 0.046094750320102434 | 0 | `31328b5151814f87b59ac95738fc79a9` |
| 276.0 | 7 | 36 | 0.046094750320102434 | 0 | `6cef3961fb1b4647b0874da95ca66714` |
| 277.6 | 7 | 36 | 0.046094750320102434 | 0 | `a931373b89244b5ca115d348b0c5f0f9` |
| 279.0 | 7 | 36 | 0.046094750320102434 | 0 | `1b7c8fdf367345079da51c88d81cdabb` |
| 280.6 | 7 | 36 | 0.046094750320102434 | 0 | `e84e926cfcbb4964bba3207a9437a17c` |
| 282.0 | 7 | 36 | 0.046094750320102434 | 0 | `b5fa7457b0364e689aa0e99dab38fe09` |
| 283.6 | 7 | 36 | 0.046094750320102434 | 0 | `963e8b9c8c59455eac753488e031618c` |
| 285.0 | 5 | 36 | 0.046094750320102434 | -2 | `c848e36a36b34ca7967a1c9f458ed1d6` |
| 286.6 | 7 | 36 | 0.046094750320102434 | 2 | `83a42b3a6ec34b7d9a9ae0398f692f8a` |
| 288.0 | 7 | 36 | 0.046094750320102434 | 0 | `432c07967e9a459e9302b25cfdd71f60` |
| 289.6 | 3 | 36 | 0.046094750320102434 | -4 | `8d7005e7ab3348629d12420a3ebf130e` |
| 291.0 | 7 | 36 | 0.046094750320102434 | 4 | `b7d9a672a100414fbf9a4970844de2b4` |
| 292.6 | 7 | 36 | 0.046094750320102434 | 0 | `76444b131bb244cf93fa56a56955a817` |
| 294.0 | 7 | 36 | 0.046094750320102434 | 0 | `36ca02e6fab14d81b968bf4d823b62fa` |
| 295.6 | 3 | 36 | 0.046094750320102434 | -4 | `709b85d726af40e0b8fddf812884d5fe` |
| 297.0 | 13 | 36 | 0.046094750320102434 | 10 | `296da902bfe84f76b99b7c3141191837` |
| 298.6 | 14 | 36 | 0.046094750320102434 | 1 | `3b1b7b9b85864458b51f7afa6d670f72` |
| 300.0 | 14 | 36 | 0.046094750320102434 | 0 | `ccf3d67358e4451584224bf41189a0ec` |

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
- **Strategic LLM:** insufficient_outcome_evidence=50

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
| asteroid_capitalist | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| blarglike | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| cavebots | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| off_line | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 818 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 182 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 324 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 683 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=818.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=182.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=324.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=683.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — 20261229T075407Z_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f467d3315a9d4fcd82a08fb22181c133
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3734095b30e841048939b8bece7169bf
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51f7e1729d104f42b2f2520672cb3397
- **0.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:8; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 373acf4e39f141bb80de05c752789948
- **0.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9967d353af334dd2a7c6540a583e53cf
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4ed97a265c16439fac2e0e5ae235e7b2
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bca33da42476462787e8807cf69eb881
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cebac1be5c3548a3bc903fdf730b7a41
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7bb8a3896d134a0eaff1fc87f0995540
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 9c2144ecbc7340d6a0d720abe4ac4704
- **1.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9bb1d32ded544b5fbc96b5c4af513005
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:28; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 601b8bea0e5c483a9ad6484a937f3857
- **1.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a7b5f190e8643978ee86a0fbba76995
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:32; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: a85f0d8f01194a029799c4cad1e0b5df
- **2.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: e3c402bcdafb479ba76c613e5872b801
- **2.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 4a35d2e8b201428aa4a92a2436c02fa0
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:40; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 3.0s; refs: be3b0bbf488645d29019ae8bc150b4c3, d76d3cd5d0544f60910692a44faa62e6, 121ef3ef44cc49bda222e14d28d49e91, +2 trace refs
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c56bb39fadf43fa8ca063af6939fca3
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1995744ea73446968ea3e480c7282420
- **3.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 69926facc055494c8c6bfdc12546f24d
- **3.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c095b4a0dc124873ad45ceb207735d4b
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:68; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a396cf3090b64f6889c31aa3840f5ef7
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7b6deb6301247a4a15f0b7d08d742a3
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 08c934e594ac456d9ea9a863c91a32ec
- **3.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e34352b588064249857896423184e7a2
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:76; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 94b567dbea9640218dda67a4f271fa61
- **4.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc4efbac5e174948ad50b74bfad2901a
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: c41bf26ac3b34d179e9eef5623db24bf
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 730b8d0d7baf408d82b113161d85f20b
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:84; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac819c5627b4473ea6213967f9707d56
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ccc0442e57b41fa961d5019e8b9429a
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: ec6f929a1fe6421bbe30a3074c7d511e
- **4.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f2c004da141408dbe4bd676b11f7678
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:92; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64df8cbba228489eb0ddeabe278e8466
- **4.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b42a659c99de41a0ac4194615ddd0820
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: dc8a0e5f68dc4c678f75ba705c85ca0e
- **5.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bf563899b54147bdbe52362fc8c17092
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4cd699d5a6c54b58a257f6afc88abc0a
- **5.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38525ea7de0946729e5d06d49c3b6bac
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 3edba77b58394ca08ab4d4085e5330bf
- **5.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9b8bbd1dd1f4573b6632e53aac3143d
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 22fadb0bb93f46998929bf8957938632
- **5.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6727c8d4f90845288364f367dca084a5
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 85d56ce7304948a1963979f0183c3410
- **5.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a41669dd11c4856b83cbd9ce244d38b
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 55666d6f46de4f6db8efa6f6f9648d55
- **6.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f71da003e2f4adea81a8ce611490a39
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: ecfd4f2f05224d61be4e7786ec7fdff9
- **6.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3e8aa32564a4467974e963894bca739
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3f1fadd2b9494d41afbc92f332caa4fb
- **6.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca26246a48254026b117ca7039d16895
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "a"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 98001187b98b4e8e9e8f95e3c5ad5efc
- **6.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9c3bb3a145c400aabb1b87fff29988c
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea894648fc2b49e490447d1336af9eb5
- **6.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 528d1faf41ab4549a12f01efaf3c4c2e
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "d"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 8072f56a9f2b4102bcdeb29ef6bf8ade
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ebc94f22e79487cad5883aea0cdf3c3
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1dcf7f1819724e75868faa2eff2a6acf
- **7.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d8bc19e91324edebc7f462664fdf034
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: cd3cc88edcf54b34a16e12705effee39
- **7.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76fcf50fd8ea4ba3b7a98039a2ca7152
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e520ffdcb394c92b897c3b58b877d4a
- **7.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bdd2be72553b41748a90bd49d6fee9a4
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "s"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 3a13150966aa496f9752e7ef4e276992
- **7.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2714883d9d0e495a8c14912398153d45
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7f8b8a0d11e4dddb30a370f13e665c8
- **8.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1bc61e75ebb040ee873e8f135c191a4d
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "w"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 58747a5963cc44f793fad94e1af1749b
- **8.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6e9fa98d39d4b65a8f85b7e59b01955
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 55555718265f409a9d794bd3f54f297b
- **8.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 27ef3aaa40864531aaaa412466ae3242
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 8ba5cb15467c41b3b9f098f630a158aa
- **8.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 880145c45242466dae4c8987826a9d9f
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92a65aa16e484587aa187bcd2f2df5b3
- **8.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a17f9c08689b484b8312a9f011776102
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "s"]}, {"buttons": [], "duration_ms": 0; visual=unclear; refs: c2eac4f7fd484009be135489ba6cfc89
- **9.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 15c5a348196c4f33a9cac9eec77e5c5d
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ab643ada0f65401d904fc1302d3d0edc
- **9.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3ac411747cf941a5b6ac8d70ad00cf8a
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "w"]}, {"buttons": [], "duration_ms": 0; visual=unclear; refs: a7dcabdb2320491ab551b42ce2deb4f6
- **9.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd5fa13979e3467d927fa41b950eb655
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 33ef74d5e2634f1ba697ff495154db2f
- **9.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2cda080f8c6e4c939577eacec80faf36
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp", "a"]}, {"buttons": [], "duration_ms": 0, "; visual=unclear; refs: 83872f0fe09f4a52855ee353d9275296
- **9.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4bdfe01b457431986c65a94290bcca5
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1ec76fed7e9145aebd80ea58b3873c84
- **10.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a32da4d5488743439732a4d0563ca21f
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp", "d"]}, {"buttons": [], "duration_ms": 0, "; visual=unclear; refs: ff9c1879d120487ca748bc216665e517
- **10.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c0dd606aef7a4e1f8133e56e11118f8e
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93112d1527704d5880dabc822da27679
- **10.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a369e2f66f6d44119472ac52500138de
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a", "s"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: f8950dfd0b7149ccb6c73e4146f2da06
- **10.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f772c85c6ca846319b6284af995c4a18
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 388476b969724ae3bc5d9ac5c5301468
- **10.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bbe425959f804b3e83c8bafd418f2107
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a", "w"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: fce0a09f887f4a49a78b86076f5b9932
- **11.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62e6366a0e5049a4a27464129cf41306
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e22ec2bb339340789ba15fed639235d8
- **11.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 10367e3be05b4025a1a500bedb6d59e8
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d", "s"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: a30a893bcaf749218159e8d3d47f92a9
- **11.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c71480f1e89f40149f22fde149aca9e2
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:228; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b6c1713ed1b04a12b7f6358ed258f47f
- **11.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 819b5d99911a4e9bab0cd9e8a2e50486
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d", "w"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: 1ef5460310f34077aeed078a06d03340
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7636d53188ce4a7b86af36b2d741eeba
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0807073a998b40b4b24c2a492e1b3c4e
- **12.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 854c129068e6484fb23fe84738a22848
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:240; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 200, "y2": 200}, "tool": "drag"}; visual=unclear; refs: 16ac93eaba9c4a5c9544ebd0b1020d39
- **12.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 200}; refs: 3926aa1b1c114b7a9063fa4bdcade94a
- **12.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 9b8f18d0abf34f6f98da7861aecedc67
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:244; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 13.4s; refs: 9d802d5c39964900b4da08f04e29aa40, 4da7a3e269514c2f9141fec3e89b56e5, 46e2aecb23b64aef80a738d76c3fc92c, +4 trace refs
- **12.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 19ef611c30e84fe788a9b1b51ff5a673
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:272; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 400, "y2": 400}, "tool": "drag"}; visual=unclear; refs: 265d4e70b462476ab99dfe5609a9121d
- **13.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 400}; refs: 16d859fd62a24336ad57c81ebdbb1503
- **13.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 98597c74248e4aad863b444af23a71ec
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:276; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 15.0s; refs: 5ecadaa5bc714a38891a3ae5799d5f1b, f40ffc0e57db4da8b7ca869a0721c306, 31fe98447b4d471682861df650bda203, +4 trace refs
- **14.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec2626c3d83642d7bad6530d6d31460a
- **15.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:304; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 600, "y2": 600}, "tool": "drag"}; visual=unclear; refs: 8cb727f26ddf43feaeddcbffd407c8a8
- **15.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 600}; refs: 7472a8a8c9d8499a8fb380a97ec369f6
- **15.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 8101b7f55aa14848a77d045efd26f655
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:308; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 16.6s; refs: c4d0e21ca1ad457d8cef5e9cfdf2bd5a, 2464ed1c288f4cb0a28a8e0eb1d69c85, ef9b09ddbe9047f9845c02cb33fcb8a6, +4 trace refs
- **15.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78ff14a9136d4c8d9932323c512a8847
- **16.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:336; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; refs: 3a1f58b522f64212865a0e4e8dc71b88
- **17.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 625}; refs: d941cbe0a5d34e1a83e5aeb711f7a68d
- **17.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 7a794ca8c57942d0867a6e8cf51ddc8f
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:340; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 18.2s; refs: 49f82a917de84520a3f5e19901c3a54a, 3aa5a213e37c4f80b1872c59f364463d, a0c71df2d85d45879c8392b3e7db680b, +4 trace refs
- **17.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2662ab95ffe4030a9181ad7725e1fa9
- **18.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:368; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 800, "y2": 800}, "tool": "drag"}; visual=unclear; refs: 2ceaf9796f004208b165940ffb9d2646
- **18.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 800}; refs: f1d926a636284ffab3a90d8cbeed9294
- **18.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 065fe0b32ea049dda95382b7eb819ccb
- **18.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:372; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 20.0s; refs: 093deeeccd7941feb32938f0f3d2a677, 98e6ca15d928446f99b6b137945bca19, 155f6a4c2fe14f819140c580dcdfb2ad
- **19.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a0f62f015d945448bbb2547c07a39a1
- **20.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 09280710e90f41cb8d459c0ae0f32500
- **20.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 000b26788d89432ba7cecf2409116f1d
- **20.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a177ccf441f54ad9b860655cbcc36f49
- **21.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dfb2fb42148f46fc89eea99b7ffbea87
- **21.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ed6de7391b884bb2a1f702b9ad842ef6
- **21.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 13b1dcc00c0849e7bc6e25d31fa8c474
- **22.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 208543e4a4714caab74517e114b45752
- **22.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 083b7ff5046448a9b264e32e38ad6f49
- **22.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb9bca282030460dbf88ad748046ef3d
- **22.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5b42ed534cad4700bc07bab660d8466a
- **23.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: c3f331df8063427b833d3eb43cfb2024
- **23.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b5cd7d3b67fd48c5b95f46a9b10bfbe2
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac42b08a93504d769a47ef6123ddf044
- **23.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c977ee61fe9b4a898e1a0f122d09f09a
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ec54145bc1446fea41abf696318850f
- **24.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4f2f2c0d9c5f48d3aab2c8f5ca8486f7
- **24.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3539578149de412a9e6ec644999ef1ea
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5750b85630ae4a4887dbf87ab5ce6f76
- **24.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a808adbce6d4ab2ba78f1c3e1d858f2
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2254ec630a474773a4f5baaac0e1692e
- **25.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 751dc5434ec04bb793e18f97396cb150
- **25.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 98e3c930fbbf4bac8b00f2dc524a5b8e
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3199af1ddd8941c2afe2c5dd7cb32b29
- **26.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 666f3bdafe7b4ac699ed4af296eac7ce
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b76ef6249ebb4db48d77c23261c14812
- **26.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b16c4909173440178e46fc847cbfcf84
- **26.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d1e21786837c4c28a2e998ff8db1ff61
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bf80df0a9e414bca8308c642317e0438
- **27.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aab20d90a63c439093516ec80e1335bd
- **27.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e02c6d6a51dc40a7a650493efd5c1d08
- **27.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 01ef98c5e63846b1895c1d73630ec05f
- **28.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d852685bd8d24a3e8ccb904c7334fe44
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5fcf6359a2ca4b049f718baeebf717f1
- **28.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 778dab3aa3d147b78bbd90caa22c468c
- **28.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 72f0fba51ac649c985163ce857395a1f
- **29.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: aca0c26294c44ab89d1478b41c5509bf
- **29.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: beddef215e77473eb5c201bfd555eb6b
- **29.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f554d51434524996ab95c247ff7d3481
- **29.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6c5eeaaa70b54af3b4e91a307c255df1
- **29.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0079a0f09164a448bd55bc012ef52ba
- **30.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 393a7d11a6414a0f93d0b7b01fc0a1e1
- **30.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: be2af3c1b1fb4456b07531b6e345a069
- **30.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d23ca1c5c14f4f1c80635e188f6a41e4
- **30.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13622dd5375445b2abb79ab1f16b5209
- **31.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b63cd58fde6424d9ce4df8c851ac221
- **31.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c8e02859938542c4a3c01c588026d586
- **31.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 550af0791b874a1fb1de17b5c24818e3
- **31.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a61546c201a4012bdf8e5101dcb220e
- **32.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aea92d96f6b14f1d8b2f35ff2c416633
- **32.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eb611d1de8ed455dbfca645681eeb7be
- **32.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5d045581cd9442cb94107c61c613d8f1
- **32.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 64f965965b29498693884c013b628b0c
- **32.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3299160198004ff390339e872db93b81
- **32.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb1e27c67e85432d9efef185146b8684
- **33.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6ea84822c6d14931a90a68eed9203348
- **33.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 7b4a38cbaac4480ab823f899b20709bc
- **33.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1070aefbbee488e91a8b4d10d71cdcf
- **33.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 078b18bcd917471988deb3eebbd41ff1
- **33.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc6ee00d0eb14a4fb665cf40ffd1be20
- **34.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 762b666082a84d96bbacec050a56ff24
- **34.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 812664f0d2974d68a3641fa485f39802
- **34.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7cc80c88060c478db508faa1e89a7490
- **34.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 169494d7a38244369a94ea2703270892
- **35.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa151123b22c48298a5baa5da1ce52ba
- **35.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c6614867447242cf8c0f7e1db8a27edf
- **35.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c4aed4665cf34491b0b972e65ad05a60
- **35.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cbe3eb7f091c4df4a2961b4fa8ee2c7f
- **36.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a5f72b1c404e45888f5005c476747c2e
- **36.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b8ad84a46f44c6facbd3e6c41269584
- **36.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: bdefb981cb2d442fb4a6f132f5e61e89
- **36.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6139568fa1604b458fa97c2fe6b5d1c3
- **36.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5bb9177957c64bd2a414560f414c8756
- **37.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7a5a1395166428bac27227d92c4e53e
- **37.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97fcbdeff4cf4c229de786e51250097f
- **37.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: de449b2c127c4c89beed017754bbb826
- **38.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8d18005ccf974593bf88e11c974c0fd6
- **38.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f492cabbb31489f913ef4aae26470d0
- **38.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6465935e01140288efb752b35e92fef
- **38.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 103fc2ec8a7244748ca1590dec0eae68
- **39.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 00ab62c81114419ca187cc674b9356ce
- **39.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9a6531eb5f5a41feb8f17b984fccc944
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 697470a0e82a4fe9ae63ae04681c7e44
- **39.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8be68477003a4ff0b7f83080d4980e51
- **39.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f4b7a1eec1574fc2a14006a2c6386d8e
- **40.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 1b8c772a7b5b4de4afa0fc12762cbee8
- **40.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: efb0d06257dd4c69a417cc43bbf3bdcd
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a6dbb323df04a75be6d04bef3a5a294
- **40.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 735dc125b3104ed8a306ca4f9058ec08
- **41.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ebd0b3be85fe492fb69d02d2eea07a00
- **41.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 072aceeb47cd411992de5655583470c1
- **41.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0ca9f7151d204111b1f05af72c10649e
- **41.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c8149a9e933c476e8e2ddb3ae7a6a575
- **42.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 240ec43f55db4720808f6d6ef2bcd7ea
- **42.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: db9d477b2c134a048846496954ba9bc6
- **42.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f98d18cd10394175b38212c1b2eec6af
- **42.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1606f9a83cbf49c2beec599eebff5a77
- **42.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 731c3669ebf84dc3ba8951c37e41ad9e
- **43.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f34334c7d3f46eba1d60426ade4d0d7
- **43.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 10a772a831e1480e8070d4b6674415ed
- **43.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f45a8aa3600449ce802c7bf06a70263a
- **44.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3ba14f440c154356bd3001fe4ff2aa1b
- **44.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6df5b3e433b4233b1549f79d814b90c
- **44.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a74a77adf17e48ef8f4f91cf825e9d8f
- **44.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 899185a968934da68b5ff35e65b3501a
- **45.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 667cf4fae5f54323b2d7db9a2d5531b5
- **45.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4a1c55c28dca4b8b911a2b5033999feb
- **45.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36079601976a47629eca12de995bd672
- **45.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43b95320df6c4ef5bed2919fb4d20dc3
- **45.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e61bb71a674c4baeb55ccd2d05e4101a
- **46.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ba2d1af986324b46a2446368a8fd44f8
- **46.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 184752bb5d594c23a2cf692192d08ae0
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6b40aadafe54c7fa15a14bb4c61fe1d
- **46.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eaed1e77c77c41be88b9cfbeebc21f42
- **47.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eae56295c781439c91550f2f46081d3b
- **47.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f604bdd2860d48879a1935a4f621b064
- **47.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 54cca1cff4a8428ca5b8af893f3f6e30
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c8460ac7a4b4029b4da5cdb7189a27f
- **48.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 40c2d4c29eca4513bf3791e791877e17
- **48.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6ac89167344b43458958767d04bfb3c9
- **48.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d70cae56c1534583b5a4b3d7fe82cb0e
- **48.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 442939a5994545908cbceff72da723d5
- **48.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95b334da74024041806fc758447c35a7
- **49.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 700e003d2f6248bd9cc7378ae1859322
- **49.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 53649250933b467cabc5ece170770453
- **49.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 336b3467c968402bbad9ee50ea773f0b
- **50.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e0216352838748d9ab16cb376b7b6584
- **50.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36de0e7d73b34e7b8cae6b882b988ebe
- **50.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ab0afa08cda84dbeb13c797edd855b81
- **50.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1994946ac96a438986614a99a4e95b1f
- **51.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7c75257e638b41b8ba39dae0601f5196
- **51.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e023e44003b647a59bedbaa550755582
- **51.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc8294b917bd42d5aa01d66ec5381f68
- **51.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9f9fb83f38644267b39f6f42524fc6ac
- **51.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2651826aa2454d4fa88d288ba0721c70
- **52.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7c1dd646c5a04c3eb9511fa9809cf50e
- **52.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 66407340a5a740729eb7b517facdfe29
- **52.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: da263ef70e9a498884ee4e89ab49fa66
- **52.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 04130c3fc0f24df6b21c2c3334fa68df
- **53.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fcebcc3365e94419834b5749ef4bc072
- **53.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 1d69efdec59e481f9676ac758d2bcfc3
- **53.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bfaffab205af45e7b04f5896f6712b6f
- **53.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f56e95ea4b7441e385e47b3df1d13492
- **54.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 144995aa26ba45109d8f154377f47950
- **54.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47e96a27d46a40faa7f4e5a12238b923
- **54.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: de024f89ac01495180802bf0da051889
- **54.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e5c969b9ec0e4822a0c629eab121d63b
- **54.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba8cc6676ecb450789cc1879e21a884a
- **55.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be942f67015545f4bf424ae59e4b87a1
- **55.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 980c6b094ebd4cfbaa33984b046aae88
- **55.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a9356b378255425f924e17752bebc63b
- **56.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 90a5dced4c2d4954a631082b711633dc
- **56.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed0661014d5248a6b34538cc8cb628d4
- **56.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 32de15159d1445c39ddceceff2e43b15
- **56.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9750b4f9349740689e1e8168000e3ef3
- **57.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: b177f1abaa9144279e090c80370f1e09
- **57.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5122b4520c8843fa9992ddc2da6d5145
- **57.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7b9915a86464b7a8e22d8166fb9f34d
- **57.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b9265954bc8435db1f5b8e539e2163e
- **57.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df8b9c74e78d4158bbb83b2e8c73aca1
- **58.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: e34e0e5693c64adfa9f8f83cc30b78fe
- **58.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3aa633688ede45ee8b11a3b45d2ab81b
- **58.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d169648db474f8b8fe6c618e4450e19
- **58.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 56a15233b34b42e8b9758bfdf95dcbcb
- **59.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d54fd60a6c4c4d15918ddce34cdc09c7
- **59.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 451903de04754e148d43065311ca3a1a
- **59.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 724d2e8c0de94f32a2f52deaacd3bef1
- **59.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 632d7c46b3be477a9dce68ade7ad3a65
- **60.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b7fd7f22d684b35a16182d3aff08ed3
- **60.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58254255045b42e1840aeb6dfce6a8ee
- **60.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 64436f68e27143d788e05272663ac323
- **60.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a214b2374c6e4496ab3fb9e79bcb55f9
- **60.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f9ef67cfdc67410bb0c4ad386c2e2ed7
- **61.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef9641a59ce248859101aa81fbf21c1a
- **61.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 690553775a8e4411b46a978330f4555a
- **61.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 753159859ef84b26864392273b1edc8d
- **62.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fefe142fe8354fdf95afe1e2d77ab294
- **62.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8583948abb644045b578f3d96a0fc986
- **62.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ce39d6820be42aaa8f7f5191a75132c
- **62.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d64ed2aed8a24f41a5f4f5cfc06a3bd7
- **62.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 48b0283fe118496ba9d80bd55c46ad47
- **63.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ce2fbfea3db140ca96c62059d8117f68
- **63.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc7f75e51d56428fa95b9a27936d9137
- **63.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4fd5f4975d194a269832e0ae746d0fa4
- **63.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ce3235326944bc483e3ca6376efa187
- **63.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2c4e2cd6ac3b49b39626fea02a541da0
- **64.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4ec08a2a15104fdc8c6de02d667df69a
- **64.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 561dc7bb8ac54301b1583e33e938ba09
- **64.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eef79635a69548e89713e37e9d1a49cc
- **64.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: edef8e63be8a44af82a29f7b36e2edb7
- **64.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1296; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c2b9904b65f143ff8f1ff6e74245d99a
- **65.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d5d35dc06a0347929ba699c1af8fa3a8
- **65.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c2fd87eec4d445481d71e1cc88b73a9
- **65.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b8086bead52446b8b613316a2642065b
- **65.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e4254a08305c4b9fac82c2212659091d
- **66.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f83aadafa6ff469784695974aa5091f4
- **66.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d876f9ef921d4e21bd50c7fce2df20f8
- **66.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b7e2aa57243482d8fa96cfb6fe7ed73
- **66.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe891a50cf6e4478bd599e20a4897c09
- **66.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48572f555eb1450eb447717ad5b26eb8
- **67.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1344; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: bae37ff6b34d414389f3b58abb6ff37f
- **67.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c2fb4c8d5ace48e881a0efe9d58e0fd1
- **67.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eef0cafa15054b28886f1c1dcecb1bd0
- **67.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 46445f27b9374ce4b70db97da31fc21e
- **68.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d6ce0470b024457adab341d54cd0b03
- **68.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1368; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 57c1dc26ab21404fb0cf520ece8bfa36
- **68.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c8c669cf2a1e4917860d3970795bf07d
- **68.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fe225f91dac433a833b1768f36d8059
- **69.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f84d2b309eb48f19e50f31309ac64d5
- **69.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc129da03c1a44ec9265376e36840c8f
- **69.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1392; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: bfd84c52a3be4430a3201c8bc8d69d16
- **69.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7d5c97e9825040fa80aacd1b1406c352
- **69.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f8a4f6ec1114c1ca0ebf229a34d7dda
- **70.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c63651e3b6884c42a9b085a586353331
- **70.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ad786133729409b9fa718bd77df9838
- **70.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1416; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ab6f8557be914aa88981418771ef6496
- **71.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 81b9ac7f94404e7893c61cf7bd67df36
- **71.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d09f8162207642ea9768d57ac417fdc1
- **71.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c14c529db4544ba8299459994e455e2
- **71.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc62a35098474471a0b3ff9cc11cd3a5
- **72.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 22928b9eeb9a49498be9a0903f588ab3
- **72.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1e06747a7c984ee5bbba4232d8d4ae9d
- **72.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1cf8672687d84eb2a64f650ddeec2fd5
- **72.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13b6b5f630764eb282cb4dfe07c87e5e
- **72.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4afff7f3cd3f4dab8ea9372f0525f2fb
- **73.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1464; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4e25021a3f6f410c95d1c98743e3ccf8
- **73.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ef7cd8cb2fb4431ebe67d84aaa4b6452
- **73.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bbce110eb4da497b845364cb67abda54
- **74.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e56bfad4593742e49441094f5cb8d18f
- **74.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b2c9bcd6e9548b59bfee8a4f3588319
- **75.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 677602d7e8f247d48f47dad739209f57
- **75.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b1ccd0a0728348bcbb2072a56d5d3205
- **75.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc23db9d392a4552b642b18620f5566b
- **75.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 14c3df760ad44291b659d0f42e5b124f
- **76.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 622bbbcf5d4741c99115750275e2bbd6
- **76.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1520; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: b3a09e37ba704120a691d0fd960de58f
- **76.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: cd2cde877e294fd191717b28d4d009e5
- **76.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 63961d3ad0004d5697e351306b121977
- **76.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1536; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 77.4s; refs: 8d0dc3fe87604a68aeb80e3998d4d908, af83fd984a3f4fef8916258a318b4a90, cbdb90d93ad2476cad3ea35ee5b02fe4, +1 trace refs
- **77.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4f332e76bd334a72891f779e232ce1ce
- **77.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1552; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f8fba630eb994a8399865ac843ffe0b6
- **77.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c7d07c1322d949fc955118f4b8baf42d
- **77.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ad5a3609cd444f3781ec740695dbcef2
- **77.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c61340dd9c7b462e8bc31195871866ae
- **78.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91bf3f7362604a1d843bf3129e692ddb
- **78.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1560; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1ed446b826d241fd8fe297dff6aa401a
- **78.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac2c64963a0e4f4c985ba3219d447097
- **78.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f3c58a6423fd4ff6a4699f4fcd55ebe7
- **78.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dcf05e6addec473ea3c999fa7452736d
- **78.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1568; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8d17722584ec44b1baf4c412480be383
- **78.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f495bafc75694952a1455f18b70f8ab7
- **78.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac90c37050a54a3e9d3c71043f5d1e0b
- **78.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 93f4ca3582f54fda8d1be8cc7fc075dd
- **78.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1576; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: eb2aa9e56e9a4559b67db75ee73bcb5c
- **79.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 325404a3a6a14b4d8f46ab40563d2373
- **79.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1580; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47e5b37492a348beaa24cfce9cfe7c4a
- **79.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92b3b10ee7464a1f81d2574db079130a
- **79.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 61828e0ebd7b44209c6a2255b29af73b
- **79.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0dc4c31136a341bfa7af28991933de86
- **79.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e1e056f7fc8b48ee8851cc0f8fdf68e5
- **79.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c910f48a6d0749e496981e760add86e9
- **79.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1592; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e83c45bfbb274429905f09980ede3cbb
- **79.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 102fe70588d34956b1cc3c6fed5ffdbb
- **79.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 463873909d394af0812bce6ab90c5dd9
- **80.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 46393869f7124b44b1b381ce99fa37f2
- **80.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bc037c4bb99e4b04a7f91e95fe96a0fe
- **80.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 379e0f81f9c1454892fc8db8dee042a7
- **80.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3eb926bda8c407e81c941a4078e92a1
- **80.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 947a68d983304ccf8fddbd954046789d
- **80.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c57289e937174f6ca49c4b8494499e90
- **80.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: acaaa0733e444796b480a7554ed89adf
- **80.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9bbfdcff7db34a5ca99cf02d0abddda2
- **80.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae928c6c5272447a8005ff2cb459e524
- **80.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1616; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a2d162c819ad4a0ca0aa957a4f4cedd7
- **81.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d367d96ae1ae4a93bb1e4b66a91e34cd
- **81.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9bf127fd93ce48a7bd3f0f9c7819a45d
- **81.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3e4cc10c66a40cbbb29d6288ec5cdc0
- **81.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1624; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 17c66de9e89142fdba6a6372e0ea771d
- **81.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c2a470bdc5041deaaa6f229391eaa6c
- **81.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 07b6f493ad8c4dac87a901cf29e0d275
- **81.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0594da7792a74059a8d8fbea0f241d73
- **81.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1632; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bb11d75e408549628198c7ec10399055
- **81.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d5cffc2678f74e6386a9e8b0f12476ce
- **81.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c5900017a2e45328fa085a993a0b3b1
- **82.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 531426e01ed44e1dad3357b52a345c23
- **82.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 872d0f2c11b04c3cb5ef0a694a6d24ab
- **82.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 655589b5984e41abb6188c95e054436c
- **82.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b2d7e69e8a70479b92fc0b4303c009bf
- **82.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 683236b2f117419595c8ea2f57f20129
- **82.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8f746cc9c16b482c9b111bf4a22cb9d1
- **82.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7246f74627949cca6512aa4dfad04c1
- **82.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba6ad1a64f40449da66eaae629add3b1
- **82.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 72231f7426b1403fb34b6ad4ccd64a0f
- **82.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 97f72438ce2142838642eaa214845e81
- **83.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ecb7015fdc7443a9834a422f554ca659
- **83.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc575bad8b2e4104963c413d7a434c24
- **83.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec7a1e2f78754a39a6a7e28f2504cfff
- **83.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1664; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2ae9035071624b8abd84e78a1b7b615e
- **83.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 028edc130b3347ebafeb3110959994dc
- **83.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bcca5800abbe46f0b982730f58fbccc5
- **83.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e82f8736cfe84190afeabe99edd1a62f
- **83.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1672; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ace76d5fc18943d5a8e9fa31259d45c1
- **83.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0f8e36226924cb4875bbeb25af7417d
- **83.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 670f23a536254602a162fc27ccea79c0
- **84.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c1ba17857154f9ba8c504881e5f9fb5
- **84.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1680; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cd0cb16383ee48b0baf2842f9ed486ba
- **84.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fd5fd7c66a644c4ac807818f02e29a6
- **84.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a283ec1182d471ba052b20e6e9aabcb
- **84.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f05bbb805929470d99d6f47f55b3beef
- **84.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1688; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 81cb10b5ab44405db1d290877d0f71b0
- **84.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee7bbee7602b4edd9791a0f35785f4bc
- **84.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 62d1f524588c430c91518b81d495eff8
- **84.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dfd2c289bb21406b928f00f00ccab36c
- **84.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1696; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b0511202958f4c0daf3a5c36c35ecb02
- **85.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cbce328f2d794926a31a6d10bc3553c3
- **85.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1029ecaa72a4cb0b2d63d39b903ad14
- **85.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a50cec05edda4fbb9a8a903f498e9335
- **85.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1704; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2abe6efd66464c7ab581458eac6f4cc5
- **85.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d26833c626184c65ab3851979938281c
- **85.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1708; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 94fc06038cd040a4878129313f09b81f
- **85.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 848be80c28ff4e36852f98b828dc6ef0
- **85.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1712; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 825016bbd34343a9a6e0184c0810dcff
- **85.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1efd85196e524ec5a23ac3618a313066
- **85.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76f1cedaf62348dfae225cbe15b71275
- **86.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f09f12088054327a2c0f38a8e5b2a25
- **86.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: afc8e8049a6946fb901be698a35fd911
- **86.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ccece0660e2406b99ef4cf29654bf70
- **86.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1724; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e539d90a89744678912b45b39c72fe28
- **86.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 421b0666492c4743b235639da856fd2e
- **86.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1728; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: afbd1e6e11a14bac9cdd921d96cafc9f
- **86.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f296462fe294128a38afb19098c286a
- **86.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1732; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75c7a579e87b4c319f4ece630cade131
- **86.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28c197f13d99406abce84a9da1236bd0
- **86.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1736; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5e2cc226fe794821bcd612bef1ecbfb4
- **87.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 428d6c47782f40efa9b93a24c3603aa1
- **87.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc20080c1892445ea422aff7eea6b595
- **87.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 572787785eda478784f880f61b36d54c
- **87.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1744; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 125015a1104a4a169c1910b4edf308e5
- **87.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 519f5b9cfcb74a538f4a3cb2f302bfbe
- **87.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75a218bdab0c4697af8e28c8100ac6ec
- **87.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0f7c6a6c9dd45e0b77719049f6941c8
- **87.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fd3e73ab6eea4fb2bf755c631100c576
- **87.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fab82cb96a6b443898e9423f45c4e658
- **87.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1756; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c999318031354d4abe8f7aa3fbcab145
- **88.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bf8e6b1940ed473b8d3d34dc05461e9a
- **88.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0517dc026e3e490f97c4385e94f4a478
- **88.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9fb5c067511a43a9a3e0a0349d15cd39
- **88.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eebecb4faa87402cae0e74d007710500
- **88.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 53db49265a97493a9d5c6c0bcf0af34d
- **88.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a15f3b0f1cf94773a9ca40f90324ae6f
- **88.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9bfb6429ea9b46a5b38af3d46d01d3e2
- **88.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 83dbda083ed9462c90a08ab56e0ab40c
- **88.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b9643ff7b5649b18e9020e70f0a63bb
- **88.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8b4f7b871ddc4607876aee3639ad2e87
- **89.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3383c61c3c6c4b3ca6fcafc64b8b1436
- **89.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1780; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 866bda1edaf64ffba5ce1a21f90a3106
- **89.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b2c1f8db91484310a7c5598641ce0106
- **89.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1784; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 08ca0168667e4223b53377ec7977cb3b
- **89.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67d35aefc96a49a3b10f77501dd50dbc
- **89.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2398314cb4cb4c05b003e6c48abd3b7f
- **89.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ea58174102f4809a57cd7ca37656697
- **89.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a36096e9224a44e1b850eddc2f485170
- **89.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5cce22c70f3846f2bc0cd1c92e6e3591
- **89.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3d08df0d0adc4763bacb23e6e3cf6acb
- **90.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ab70f5a6c324cd485e65160448dfb92
- **90.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1800; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a9b760c5f95a4aa7b3925a72eccdd894
- **90.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d6507c44df8c471c8e69758ddba05ed4
- **90.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1804; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 36f9697e57f84e3da81fd827f1dec4ae
- **90.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 69d2fe527fe549acb2922ce732126d06
- **90.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1808; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a660dc456f5944e9afc72ca531b40125
- **90.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 620c6903f0b243f1a0bd0448d806c15a
- **90.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1812; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 184de86fdd124adbb19fb8acdc8a8cd0
- **90.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de1d73902b9e4797bb5f4385ec1bca03
- **90.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1816; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cf43e29adc4c44f79bc063bc280fcaf4
- **91.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 972ef6d8b8e34051a4fcd50946edfcec
- **91.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1820; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ad8547513b74a4d861847af14445436
- **91.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 57aa002012374847b277b5c1f4d27300
- **91.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1824; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2153eec41aa449fb8cdb50e7aeb04426
- **91.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9879b60d9dce4f898b6e789f61d900bc
- **91.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1828; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 439e2a27b1794bffad6688874ff0cf9a
- **91.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41ca5a652bdb41ee97bbe6671e9eeb06
- **91.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1832; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 01ec1c41b6b440c8adcb9b8f16775ecb
- **91.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4e08a3607994ed6ab4eefe9c61b3354
- **91.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1836; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1445f96f556943929d2c4527a00502d8
- **92.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d77fa4702cd949bda75d27564dec56a8
- **92.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1840; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3cdf74474c414ad8901039a55126d0da
- **92.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 66f75885d2a64abc892201ca8fff31a0
- **92.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9cc97bec63b4dd7a01f3a0536e0ba49
- **92.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c4a0d777747a40358bc0a6af624df9d9
- **92.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1848; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: afd75b391ee94525b773eb1c3ca0c893
- **92.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bbfdee1696f64773827fd3b7752514b1
- **92.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 084544f9fd3e4446935a2e1100ff4d6d
- **92.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30709e5c68e640d8b151f066a1ce2da3
- **92.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1856; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e0f267374829469289c7c2f8551e5c8b
- **93.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d18248f8fce34ba2956fea64b10cfd03
- **93.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f93699b9705e4e8d93dd265d33e4d37c
- **93.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af3556dfade249f0897529be6a47cb14
- **93.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1864; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 73553cd5985f4951a848c2211c34581e
- **93.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ae7e77444c5b422fa82f833dd92a5364
- **93.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b32114262db248278200bdcb05d25845
- **93.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ba611c0dfca4d9490a3ecae00a258c8
- **93.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1872; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d17fe0241c2a4af4ac7c7b3f66411f7b
- **93.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: deaa842e3b974bf89c4ffb1d6bd3efec
- **93.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1876; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f0d418cce1a9402e9f25ee4f798a5a8d
- **94.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1bdaa699ac04a779cd31d063c4cdd03
- **94.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: abf1974dcedc475c9cc0004ad01f9469
- **94.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 951c3a0b5ac340f0b33af98da1c01e97
- **94.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 17cf334d4b6042f0aab3821ef4b46500
- **94.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40c2ee0414e1453ea0b86067d6409e3e
- **94.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1888; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5e23fcaae5e54fa08e1a59ce048fcdc2
- **94.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f170f945a67c4616b4dc34e3556ac8fa
- **94.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e8c443a184940abb345288d77925ea0
- **94.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6002a2b913c7483cbbb21e50d93c58f4
- **94.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5b908294065248d4a8edf670c9cf2157
- **95.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f1661a6898243f3954b2fe325c84812
- **95.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1900; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f46ed904af64581ae27df0d92133f06
- **95.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cf2ba88729fb4b258f3a3721baf88137
- **95.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 842a065bc7b841858cef7d0aad5344a9
- **95.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b8bbf39187884d5d8706f81bfcc5edd2
- **95.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 202f87dba18948c9b6a1ecd1b87aac3c
- **95.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bfd1cceb547d427b8736c54fdd687ce6
- **95.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1912; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c8605014a09b44f6a91499541f49d302
- **95.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 886f3d0dbbdf422494d639e866662f81
- **95.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 80ece9d177254ed68feafc764f5dc00f
- **96.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 647d51590f4b4927aba0d3a055ab9046
- **96.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1920; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ee106808d68343bd8b36f482ce162086
- **96.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ecf1b77cac194704a30a0a17ffc2dab0
- **96.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 388303e56ec7435dabe403c1cb2c1253
- **96.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3cfb966906064360a6a4733fed976375
- **96.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1928; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ba7d483d719d4a398f7fcc21f832beb1
- **96.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b50e08fa89c470b960a9433ae7ba526
- **96.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fee4a1b18bfd428da7ea240b3c8927ec
- **96.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d25b8204374b4ab48947e0c852eb598e
- **96.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1936; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 41b7279ac5a94105ac83a498f60b1b9d
- **97.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c5742068030742089a3195e9d27e322f
- **97.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1b95c2558c04c81a056e127ef9e56cd
- **97.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c32f52159ab4d36844246725b274265
- **97.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1944; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 84359cf60c3a44afb99e59904698e4ab
- **97.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 921c34d8cf7543d298fe3151fdc49c8d
- **97.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7f65b91b02844fb2a8cc50fbbd2926f0
- **97.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a5e47732abf4a7e9b3bf61bd2cad483
- **97.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1952; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 201bb7addedd4d05b0059ba89f78dfe5
- **97.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f02d2fe115ac40f998be04c78a231876
- **97.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ddbac1ce48ae4dba8a9b8087afeb83e3
- **98.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e00043e2099e48c3abda19b9b82b8033
- **98.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1960; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0f02b21422ed43c78f6e074d911b969b
- **98.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f68a2739e0d244b1b646ed6a1f0120e1
- **98.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1964; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8c508c7d20d47b086d2e5e6bbb843bb
- **98.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7cc45e230dd6483880c7c1b74b081abb
- **98.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1968; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 744c4124953441e5a058144fb33e03c3
- **98.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf71ef1dc822400a81583d0547683699
- **98.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1972; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ffba6346e7be4656a1fa812aeaf0f9d9
- **98.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0322dc3073d845aa9581ee4c25f1cde2
- **98.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1976; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b3471c4c7e3c4e9792159a648296ae07
- **99.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b19f332801cb40628a417a3f9c86b9de
- **99.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35024cc5a56e435bbb892179fb026a1a
- **99.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 05b62aa477644cbcbfe427aa930b4f79
- **99.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1984; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a03a1e46540544688d4c6ddd644782e7
- **99.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d8dd2a2b98bf461da41f23e0cf718570
- **99.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1988; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d869bfb0f9940489b9a3675fff23a87
- **99.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94ddf074b94f49d19159c943686bd10c
- **99.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 65e126ce9efb41e9b60d985cee39d7a5
- **99.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37669226cb704ca094ec58358d073398
- **99.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 713873513e66404982031fcea7c8b445
- **100.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d8dd73044ff4c7ab59877a948b69104
- **100.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2000; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 15c2d3b0a8754f039c568d1f9e8195f3
- **100.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e4e1d7c4946a4f8e8df046f9aca6195f
- **100.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 554ad57f373d4b3b916d16fd573a8546
- **100.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e519d1710b344caa187c16be414bf3f
- **100.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2008; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: eb72b5fc6ec4421c9c7d2547942386e5
- **100.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ca19e16d38934bfc8ed1e1b3ade412ba
- **100.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2012; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a5f7e636e944e42b0f890292fcaec6b
- **100.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 204a6d226c94421ea9ebd1817cf6626e
- **100.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5379454bebd9473e85ffea84bf34dc2d
- **101.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bfa1b9cd7aa743dfb69166f62da83235
- **101.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2020; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9aa69109a5049bc9a0f4f620dc7de99
- **101.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7aa94c08e4b54c0bb2fd3722cc796065
- **101.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2024; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 550b95145e854680af46beabdd7f7b57
- **101.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aaebf44ce642425d9cd59177857be95f
- **101.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47c0a112416c44eaa80c2c6607658297
- **101.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ea5ed99f8e8643a89687bd43a4a8d75f
- **101.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fb963886f95741d89f1abc620050e199
- **101.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e866b5f636a476988d226b05ad65308
- **101.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2036; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2eae2abc0d1b4d19beb5caca5861397a
- **102.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0ef9f969fba4207a061bb2759a06985
- **102.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2040; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ead5014531664025af83706e54ee0fd6
- **102.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 86c5f0771ecb4aedae372b7a259693a7
- **102.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 901daeb0119c414f804db110186aabb7
- **102.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de41871d7f754417b25cb12e6bc3182e
- **102.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2048; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 086e3369571a49159c7e277cc2c919d2
- **102.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ccaf7f115004018b70debb39efdf4dd
- **102.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9689a6f0a0d243e28dcdc88c4bada4b1
- **102.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d21968c63094676940eef1b53cd9c95
- **102.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2056; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 422948badeb749839361bdf6fd0b51e6
- **103.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac08c62780c84c55b0b4e59a743461f9
- **103.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2a27faa7fd346b2a0bc120135e9e783
- **103.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e36e50c92e874883914b3ad46ef85bba
- **103.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2064; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 82703a344a0b49cc87d960bb830e3498
- **103.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12ab3dabec9a46ea99122157d1f32ba3
- **103.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4749e858cae4455da14106ab189b1172
- **103.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 150654eee2ad42458bf8d2a886062c0a
- **103.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2072; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4455c5f3c2734a1585cda2db3424c926
- **103.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e082141693fc4bc880a904f71eedd95d
- **103.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eb5a2c91257340bdb0f8d81387f2220e
- **104.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da28680a89144717b7d307a6d4f4c0b8
- **104.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7ccbeafe68634324986bbdb730db21a3
- **104.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 416baf87e33b4233ac7ad8d9a415e3d7
- **104.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2084; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 982d3f636869431b84cb78534e1ba242
- **104.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da053cdf25f845bda8d0eb534c43588f
- **104.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2088; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4f167f3a4deb4d57a29387d65a45fa7c
- **104.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b1072ec337234bd290cf5f20680dc768
- **104.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e39db024d8d4764a6dadea731faa5dc
- **104.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c348b10faeb4a449b9bb17535fc8ffe
- **104.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2096; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4ca31e2fe1d54a3181737be5a7837e49
- **105.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e08a4e832cc4178a67f0e7325d857c7
- **105.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f6d2fe06bdea4cce8478c13e6f08f49a
- **105.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77b62d26c8724c2cafeaa1d17e88f92c
- **105.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 21816e6c3c7c4655b37a2c220b8bf76f
- **105.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 805200a93b9b41859f7e31f38fe7a1b2
- **105.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09b2b4da547443a4aa73da0e2b974537
- **105.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b1fc46f683d470996cb0e16532bc18b
- **105.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2112; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7713ca67c60341aa9b7713afed7adcfb
- **105.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 053facbf454b4310af7e7923ca62bc1e
- **105.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6492d89972b148cbbcbb85bf555c0712
- **106.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b3e1528771041d48098b6e54a5635be
- **106.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2120; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 41c06f46d6d849f88d3fea1bb504c539
- **106.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 360e634842474251ba35483007f31fec
- **106.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c66b79c419a7439c8231f769daf8f002
- **106.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8982ae793e034e0ba0cfda440cc7a668
- **106.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2128; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 44cb2b240bd34c66b39ef7f3c6d15322
- **106.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a6f93ec932e4af5839288a2104e534e
- **106.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eb44ac1181eb45d380dea7e9f28e5c8b
- **106.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7335052b94064ef1b1ec7ef32e8d626a
- **106.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2136; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d4755aada2e94ef4b2d0d47828f5f73d
- **107.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c992b95c3ba94c4681ed466614130ed7
- **107.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 21cf8755b9f64c1fa412e9f5d6446de6
- **107.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a8d503593454073908abfb7a90500e8
- **107.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2144; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 20dcda645aee4eb3ad5423fde826f005
- **107.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eda49d897dc549f99bbaa681bb2aa717
- **107.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd3d6a9c151e4f35909212906d1593de
- **107.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f35091a4b8cb43a48ac470d4498372b6
- **107.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2152; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ed450da15af442a885e703241cbf4f27
- **107.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 79950a530a57425a908dd6c6545901f7
- **107.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a4d61dc5fc464faabc37a52e11a5301a
- **108.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e225191d0c1467d9b31633a8549fca3
- **108.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2160; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c41a0fa474164147be233d46bc23dc23
- **108.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 34bb6e68e011415ca4cab7a35b086412
- **108.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9690c55c17234be894bcf169e6c66253
- **108.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: feb8717971994e91ab162a8b1b9d2d8d
- **108.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7a3a396b785f445ca2fad4552ad51a28
- **108.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e34790783954717a3b5bfd19df14ad5
- **108.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 447fee13bc864160b60ead3a0c1aab49
- **108.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9825eb7b15ef42b6953b034024fd6576
- **108.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2176; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3a2f2d261ec544beb83611773ca3bc09
- **109.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eba8282a405145caa9103c435a337de2
- **109.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 101a503af8b64c47b8b028c74c923d63
- **109.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a7f004f2e5945859620a54f0e09e459
- **109.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2184; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5a3fb0a05430430f9a52fc38e5db1e38
- **109.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d37d6aa087748a9a24a15f13f636320
- **109.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a669fd9b6cab4e62981e323f5ec600a0
- **109.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d2486ea744e49a0b35ea8d7f4396698
- **109.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2192; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d41ebc0d73884b818d92545881db0b6a
- **109.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb146d396f2a4d2486114dfa51e43fb2
- **109.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b9c0341336a41cf8ab8c5037ca33487
- **110.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 497b1237374245b9a417cb4b17225f48
- **110.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2200; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e16fc7b521b444acb141237438bc5bd4
- **110.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36cc35e4b80d41df8b19f5b26fe0483d
- **110.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b01770b4edc49eebc1175aac8fd940d
- **110.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1474ec71791749ddbbd76e65512da639
- **110.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2208; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 89cf4779157e46aca4d4ee7cc586f405
- **110.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d4d9c649aeb47968e572057345385cd
- **110.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 735137aa1e4e41e994689233b198b372
- **110.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6955048e7f1f4ab0b54cd71a67ba8ef8
- **110.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2216; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f61d5f1ab264457198aaa6b23c0a2e51
- **111.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c7209f6faf942618e9c1dd7f2ef3697
- **111.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a41919188e9349c697033e1c944e341c
- **111.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 087ff937aae14ef097fa8e4cf09244e7
- **111.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2224; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5b631c51cf96438a8fd371a28650ca85
- **111.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f2c774de4e104e0fa08a20a8189c87cb
- **111.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2228; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5268f3e63f154b52916968f8f2a3dc59
- **111.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9fb6b4c69f114609989bcb49528b94f6
- **111.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2232; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 921c8a985e154fa7afedb32b89120f11
- **111.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ffe76f8cabc4c019fc8ac105cdfe54f
- **111.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f8bd915264894c48ab612c46f2daf849
- **112.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d46ded8c485b4619ac34c11a62269c8b
- **112.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2240; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4a597386105b4fb4924d5e624273b79a
- **112.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3f50a6687774a5486bdb95027840813
- **112.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0507f158011c4f26b0502b5ec7bfb8f6
- **112.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64b84eb4941c40c8a67c034cbdd6b18a
- **112.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2248; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 555a4fba54f241cfbad77202e0fe6d96
- **112.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 422e3aa9853a4eaca7a7b28415689330
- **112.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a785a565e564b6b945623616befdedb
- **112.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa39b16a3b95421a88107793e6ecec6f
- **112.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 13cb7c45697a466ca866b64384c372aa
- **113.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 752c12987ec54f19903218165346671d
- **113.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f7dd2dfcaf745dda3dc6b8da8c6c661
- **113.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16610ea7c9724b57a923ff71dd1e4b68
- **113.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2264; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2e6d80bdc7a949ada3ade5e230d83811
- **113.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a165ee1700bd46cf9462ba244ec4559e
- **113.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b20114253374bdba67f82b78b547166
- **113.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f33cd8f573504ea49daee9e1d4afe273
- **113.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1d0291358ee7475b8bee09055baf6414
- **113.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 616c8fac74fe46cf9a03e743f7ef4cb9
- **113.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e14b87e17bd24261b719e92eedbd13fc
- **114.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d92f68594304435a9bcfa03a30e554d
- **114.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2280; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f3882c01cffc4f8a9b47f8fe7e693b63
- **114.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f83c2c6c17f468384ba2eeb9cb42636
- **114.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f7a6eb5234546b384f10c6784e427fa
- **114.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 70c7840221a0432096bb926d72be4d6b
- **114.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2288; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 20449476731e4c4fbdd82c5565e6ec19
- **114.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74b529408048405cb351b12bad3f6279
- **114.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 101b134b2bf4417d901e670304fc90e1
- **114.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 782235eb74204860b74a168f456863eb
- **114.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2296; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f2ff9764971a4c8ea23311d87575d17e
- **115.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 241b89426fd24fae93c0f05d893aa789
- **115.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bea25a2c155940299a9d9d2b52379934
- **115.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: baa205401b344ab28cbe29641888e5b7
- **115.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2304; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4770898f76e345cdaf33cb98e68f9e56
- **115.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 227e0cfca68540fa81806e0c9290a432
- **115.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af35735e1ec84947bce2c79fab0952ae
- **115.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb64afd89b484d09aa64269a376ab278
- **115.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2312; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0ed0b8612daf41a6a75ca366129b69ee
- **115.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c809e0231b2144b6a751dd0eb26c915a
- **115.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7bc7d8e7bcf44bd68d97a41132da0f34
- **116.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b394ca88d0f343989c9ebbd312e1fe5b
- **116.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2320; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c21d5b22ec104ee5b5b94732b7f34039
- **116.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87ccbb937cc9446c846279f703f207a4
- **116.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ed4dd0b3544e444086148f7f9e177668
- **116.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d1e37c2852a4d5f8e9e9781195124b2
- **116.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2328; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 311a4d3ab13946d4b5aa8b8c265b42cc
- **116.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 43f2d5c63cd64316a80015bad625e319
- **116.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de21eb352fe44f0db02851d5ef7fc4cf
- **116.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3684efa873e449219a3d9d6ff46a742a
- **117.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2344; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ee39dbea3c8c4432b01601bc23bd257a
- **117.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 32ff35beed4d4a308f04048df19ff538
- **117.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aca74bb509d54720982bce87ffa9ed9b
- **118.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ccf165344234b288cf5ceeac6b60ff9
- **118.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2368; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 7b59ae6d932a4d50b4031763855365f5
- **118.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d83c2352160a440298fedc669f285b8e
- **118.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67c0894cec894c84a62c4ee024723a54
- **119.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9dcd6bcad294129a7542aaf3f3e0293
- **119.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ad8138b688c4f2a839f9a573eefd56b
- **119.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2392; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: bf3d8aa2fb0d46c4b103309b69e3699d
- **119.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f2dc75a026e745b5882297cfe1dcbd43
- **119.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f37ebc2d01484efe9f36464b5fb4d3cb
- **120.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c2709b2f6a9949ff8640e09863b24f59
- **120.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ff374fd670b44b5295f0a94143b181b6
- **120.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2416; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6740a55eb55140bc87a9ee11d08dd6fa
- **121.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f41d7f17d76d4b6f9a765648e4a1e4e0
- **121.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3f16a90902c4b918aa3324ea35a90e4
- **121.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f2e3da0aee5491080ff7274bd40f905
- **121.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fbe0032f8d09442cbd1c065933978fe4
- **122.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2440; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 293fc6616a0b40a4bccf00c59b6d386d
- **122.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1a4d084d3b4642a3816a1e5ff11685ac
- **122.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3319d452144b46dc9e5e80086c1bd6c4
- **122.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b76ba6af63324e4e83f7a62812e8e1a1
- **122.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a7c9ccddc3e7422cbe70b04304e6cdb1
- **123.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2464; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 9d9c8ebdbb0844f79be345d93361382e
- **123.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: acdf2433f3cd4b7aaf6af028dba9c094
- **123.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6604593d94b84cf8bd5697d18d2bfc3d
- **123.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 24284e1714da4a8fa10158b513af0a21
- **124.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ada1a25453fc45bcbba6561e4908ec49
- **124.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2488; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 697ed3b6f5f843859656cfde12060f19
- **124.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 17872047c76d42ab9098820532408d58
- **124.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d5a0fcfc5d02409faaed4c7004f09348
- **125.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af44e20714fc43acbf6cbee168b9c328
- **125.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b374d5f61f6140d9ac00bf6c4e468416
- **125.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2512; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f41186b3e7a24533aabd06b43e5e8035
- **125.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2ef67e29e9da41c189fa8ded2cc547ae
- **125.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dd00f05aa6b24c15ba923f3b220746b2
- **126.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8fd470c1a094635b3fc420c7cddd5de
- **126.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d10843cbc0648cea6d4c65f35a63223
- **126.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2536; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9a4cb86439c04c3ca5492af7ef5ec725
- **127.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fee1f35aaa744980b6b2eef46e452f34
- **127.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a5cfdcb446c4af4961029cc25b8aec1
- **127.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cacd28af4fb74b66bc190a76c34c3f6c
- **127.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a256e8e0465145ad8f36d14685ea4c10
- **128.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2560; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: d1446b0d142446dbb7711bed47a68fe3
- **128.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ce22177482794ae79e24b8acb4430354
- **128.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 866c97fb9ba644babd14aa2087479e7f
- **128.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e2b5bae3c784f8b90792aba8e3fb205
- **128.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e668053649564ff8a25c4ae18258bb99
- **129.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2584; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 4c1857bff80e434ea6e9d63b32ad8739
- **129.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: dba603c1d4f3421e9ec2ec9947f5f8d8
- **129.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2493a793906a420fb399d8f131bd634f
- **129.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dce9c52b9fe64df5b53550328d672692
- **130.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 350183b2436d488bac0967c9638a201d
- **130.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2608; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 67c4111a8bce43e8a30bb04f2fca77da
- **130.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8ca5c3b8346641929ce43a442d7ccd63
- **130.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e89665b78e5444608821fb545647d33c
- **131.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e53b91721d5f434697e88dbcace15a27
- **131.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08b088145ec144c986c62431b634c6e6
- **131.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4fb2e39204f24094b29482eab9ee9274
- **131.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f6057d1d04dc45339420dc760bd01607
- **131.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 051b687b39b644f893095f7f1bbe50de
- **132.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e1cac0ece5f495094b87c173e8d0e26
- **132.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe8c419c0548444cb30f9c3d83fbb7fa
- **132.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2656; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: e31aaee8c8764453ba480008c5584ad6
- **133.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0d8dc275f59d435aa24dce3f9c014399
- **133.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c0150547ba8a473b9d7dd3f67d261c25
- **133.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 701efbed6bc9448892ad7f1e8ac6471a
- **133.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d38c96c462854a8b8cc04ddce4a5afc5
- **134.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2680; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4b3d543a2eb3442991d6b84ebae4190d
- **134.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4a78541d88824365b5bec7b2d87b2fb7
- **134.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f0bbb069381d4f82bbf4f4c893574cd5
- **134.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a31fe6a6c4654209b0d7ca49c009f164
- **134.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e1c484def874f26a22a33d09101912e
- **135.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2704; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d1d1763b7bab4ce89ac5648eb2042db9
- **135.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 74f4ce5f8ccf4a729d71075bd1dc3f51
- **135.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4aa059a5c8ff4448a88f0c242b3bf738
- **135.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f05b1fdfc40d44509b06fa3b47c73d4b
- **136.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d7a85de6c884ec58f4c324673503301
- **136.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2728; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: beab8a48c4e34bc5ad2f74ac1885e46c
- **136.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cb7fa36ff7f245dcb077d5b9d7c9055b
- **136.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 269a22d341864eeb9e1a1970a45765cb
- **137.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9b253218e624db19d664440498faa57
- **137.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c7bd30f9aca34e8fac6d70731f7a2127
- **137.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2752; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 4e3632f78f1840d5a983cdadd0d55043
- **137.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c8eae6613e94448abbed116ac6fc0503
- **137.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 992b059d187f40cda32d31f4d9ec2d64
- **138.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6fe2d7153d0f458e8fb332a04f43f0eb
- **138.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 195773350ac84c4f9ea88bfa11c83fbe
- **138.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2776; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1e49fa62a55b4cd996ae3a54821655b3
- **139.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2dff64ff73c94d56b5139cf75de53aa7
- **139.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 810ebb561261499fb47c19c0755d0a60
- **139.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 180fd2004d654fdbabaab42d3c073c3c
- **139.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3acc7f8148749a29b327d25ab76f774
- **140.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2800; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: e3b199b8df1643cdb5f1b040e57a1015
- **140.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: 7a97e8b39ed640088eba78d0bad4029b
- **140.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: d565b373d7df4b96a15feea54d18729f
- **140.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2804; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 141.0s; refs: d88a5d57533b44638ea6c4542b6760bf, 1fe48c18ea4946899780c799ec72d15f, 832745e17cc14ba0b6fa7ae6227d46f4
- **140.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cedc52ef259746a08620621d47e0d35b
- **141.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2824; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dc16b6421a124c3a86097cbf4d662d42
- **141.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4ff6970992224f819019ea2fd5903f2a
- **141.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bac665fa423e402fb633f31393d9484e
- **141.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2828; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 10208eb827394d90abc7e9b80b05237b
- **141.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac7af98f6fe1423b81064f20469b391a
- **141.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2832; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e9e98c7427194730bcee92622ab75daa
- **141.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d08c5b467b2443cb471711090856688
- **141.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2836; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f3298ab20b8f4277bf11b39c0625dc24
- **142.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ed997db40ce4a58a0cf0a2c50f49541
- **142.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2840; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7c6f32eb814c41b8bfb32c17bcc9bfb7
- **142.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b4426f6720954af6a86020da52e16a47
- **142.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 45ac1d9f55214959ac2b3891b8679b85
- **142.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49b56644a70742eeb75a300d818d9225
- **142.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2848; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 127359c0f246428f8f2f8f2dad9557b5
- **142.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d8892ea0407d4b95a5481abff35e2650
- **142.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9272df9fce184341bc6beadd278a65a4
- **142.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b98d7b56bba34a849af8b442f958cb49
- **142.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2856; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 234dadafdb8044bd9c8141fd3d5290b4
- **143.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 04a796af4b46413399464a8cbe021662
- **143.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 520f90637ac144eabe286fd986b070df
- **143.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d84dc8a164643db8e8032976cf497fc
- **143.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2864; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0f284b03746445b08294839683d5afbc
- **143.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82479e283654491b864b9b18d6c28695
- **143.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8baf987b793c4f5cb0028c29800b380a
- **143.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f2594861e53948249948ed0bb13e30a4
- **143.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2872; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bae52ebbd0d4460ca4a32d8e47449fac
- **143.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 717e63c584cf49d89ea93297c3c07ca8
- **143.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2876; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf757c68215d4349bfec6616e5acaa43
- **144.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ad6404c86e1c48cbbb14c1b3fe1c1d75
- **144.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2880; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 363a928ea4c44b088fad4be87ea40167
- **144.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dbf8e38ba1c642b6896491e349ae2caa
- **144.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e0a923924ca4a27bc2fbb6c79a49dcf
- **144.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3faf7c86ff1044b6b111f5b094b9bcae
- **144.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2888; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0a49b82b565b4b5ca128b1eb2b02de18
- **144.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1099721fd67b4b7497176ed466d341c5
- **144.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93766a97973842d5be7769144fd58dbd
- **144.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31a34185af4b45b88d7bc219aacbda55
- **144.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2896; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cc7c61a6cbe74d93ad40b263f80ba4c7
- **145.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e722a4473dec41bb9431b50c36e205aa
- **145.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2900; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a148d54ec134885ade87f8a3e4b3dce
- **145.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e78294f0b4347e997a8663693dd326c
- **145.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2904; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fdbb37b631a24a3685d53f8c65d9a7c5
- **145.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4721c372f6b48aeaa54e46ef9364b1b
- **145.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e75f31f58474e9fb47adc2aeae7dc04
- **145.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96299090ae444cd1815ea9000a853757
- **145.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2912; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 14a800a0e7a24d498c3f224f48d1ceb3
- **145.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1cd9b3d111384609bb047d7ff9b1ae26
- **145.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bada1ef616a5447280ab4d5d27fd9d57
- **146.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9676fab6ec7441f6884744c03fca4727
- **146.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2920; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f27aa54934c940f8b62963f3510ae7fe
- **146.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5999b0a43caa4f3eb0a6a6b6175b06f6
- **146.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3427cf6d303d4459909a888aee0c877f
- **146.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 865b858f7abb48028d1f0a52fe231352
- **146.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2928; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 27536a9389b74735ad395034aebcb3e3
- **146.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 77f81a043e89460f870bce410069e9e4
- **146.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 294699c66269484781383550311870c5
- **146.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 05ee4f3c2a8f4c209b91eb3f0b119ff3
- **146.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2936; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 43ab0e40d269408cbd70d89ec752aea7
- **147.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d68ec38a39146e3accb5c1ddb57c63e
- **147.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1c3afe63e6ed434fac3da947d18154e7
- **147.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1a96af1abc148c8a39472b02bf5b87f
- **147.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2944; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8b601072625d4719b2cd067c1b0ef732
- **147.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b86944ea19954a9dafd021056fccb492
- **147.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6268ca450f34b4882c792116da98dd6
- **147.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e2ea1c9537a4ca0869f4db7141fb63a
- **147.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2952; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 33d010deec17486ba9c98db4528977e8
- **147.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 739a6c03d6574d8c91a5a5d549f9185d
- **147.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09bff9f9e64c4f4e9485806c1dd8ba3c
- **148.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3e69206d44f441fd96dc71f29751db04
- **148.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2960; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 339a302e9d684133ae24ba2a567f544b
- **148.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee5dc970aafb4823b295f1ead4b22360
- **148.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2964; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f3170880723f443fbeb10e21a6dddf3e
- **148.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bf659edfe43445ec8ba08a03e1289b00
- **148.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2968; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e052c1a9994f476ba08e0c4990a5204e
- **148.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5202001ba41f42ea8f96976826646f0e
- **148.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2972; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f69c62b9956648f8a4272e345ad6781e
- **148.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d57a78f94689475f9f745dc97f190244
- **148.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2976; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d1d3cabfbd284884a9eb9d50d1d07179
- **149.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 24dedd09f0244b719af57618ea02d90b
- **149.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 929d5530add9474583234cd0bb7a1829
- **149.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aff24cec48dc4030adae336049c40ba5
- **149.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2984; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1f7de970ffe74ecc8d69c565aec615db
- **149.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 837bbb58fbd74601bff4889b3cbdfe8b
- **149.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2988; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43a9db57a8284d05b6707200fa701479
- **149.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 70052baa3b79489fb380b9b731936c22
- **149.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2992; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 471c69fce37347c8b9b5aa319d9da144
- **149.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38e4c0fb5ecc4a94a40fd1bbae77846f
- **149.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a589cf25b674767ada02175b271edd3
- **150.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 757e4479ed7b4abca7124f4f068c90b4
- **150.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3000; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9f6d7947f8c345c59b3c39ba7356dc19
- **150.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e955619b0de4e55ae9c4ad8c94fb875
- **150.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bb269038eecb46268b6b507f2b9ebb0c
- **150.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61aafbc9eab04201b84ad8744309e431
- **150.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3008; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 723f4c18cfe84df29d0b8fffb1d0ee25
- **150.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 487b72fbd10a43388ae15bcad855edd0
- **150.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3012; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ede217413f4b4fffbac1be0b5ad4fb1a
- **150.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9082a0574a84f2196cf63435f4cadc9
- **150.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3016; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 23e59dfd7ec14e4a8c98000a2cc05c39
- **151.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56430bd0936b40c98e4a3e80adaa1513
- **151.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3020; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b130cee4a37245b495595f60fc9b5498
- **151.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a51d688b1124f789c251201e20bcc5e
- **151.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3024; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 17265e19421a42329096f0ca826b5cf4
- **151.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb856e6583894a35810272fdc7723162
- **151.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bb541291ead6407b83c8ed80f2f020f6
- **151.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c4a03e98d65541aab778017c9c96896d
- **151.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3032; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f0754700b1ec468fbfa97049fbe90785
- **151.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 075b7a2091e44ff89f88c0db140fe6cf
- **151.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3036; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a2cc7a79ac64865983fa98415934ec1
- **152.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f15f37799d7a4d8d9c1c2c794c93466f
- **152.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3040; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 80f31b95a66e46b88b5b488c96135065
- **152.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 93453851dff5461784defa54bcb4aeb6
- **152.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d295b5bb5314d3f851f017b60e75420
- **152.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd937df7e3e74faea39ca507dff1ff0c
- **152.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3048; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dc9b3d9bf62c4bbea60ef990756bee43
- **152.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c85db814fa1b4a59a7d11b945f438371
- **152.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d238834961bf46428a76c2cc72e42684
- **152.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f0f73f14c514b26a379baf76d6f66c2
- **152.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3056; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cbcc911317af4b7e8fddaabe0901e1c4
- **153.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d1d0ab86d06e4271bee6f9dcc9ce9696
- **153.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b8f8881dcfaf4522a8fed7853b2edd2c
- **153.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0c6da8e04b84e7bb5c9936fe1bc8a98
- **153.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3064; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ae82d2bbedde4d1095c84fc6cfb78561
- **153.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2484908138a4431db25800c4e7b39955
- **153.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 866b14f5b75b49aea527a366dc376332
- **153.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9015af0bcbd64341b312334d27ec84bf
- **153.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3072; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c03ee96ebc1a41f4a4ce3a9d9cb6f4cb
- **153.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 42a64689c9124a778bdc9388745ae6ce
- **153.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b66d40f0f2274053a0ca467f687493c4
- **154.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a68d97ac6ed443daf62ea7e8a29ac40
- **154.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3080; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ac4f0ac8411443039fa30588e15b8b87
- **154.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0120a8d1806248bfab114485393c44a9
- **154.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3084; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 73bd71757f5c471288df9383df58549b
- **154.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8647627e0d1a4a4295978df81c2e34da
- **154.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e2e59d8f206c4f01b1869753f588f0cc
- **154.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa00833a5a0f4af0809ef7998084bcc8
- **154.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53ffcc5ea106472585337081f50402df
- **154.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6bab016dbc3a4cb794ace4402e99e0c6
- **154.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3096; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2acec29bd12145268d5247a1aca8cbd6
- **155.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc5964e25b284fbeab314b2db08b410e
- **155.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a2987ec3d2d458caeee6b83ec74ebdf
- **155.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f56396acfda343b28ef5ee0ce46d0d74
- **155.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3104; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c675e74f2fa14aeebc9945838c68c2e3
- **155.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5344595bf2ff4656bfac8b8f0e4a86ce
- **155.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 067af73da3f84e12a5c755b5f9c57390
- **155.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ddbb442884740288f0547e21c73ab32
- **155.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3112; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f56075759c704b7c82e5aec32291ca8e
- **155.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e291b83dfc89489caf22cf03d4087cd0
- **155.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f5d44aeb839c462da6a7dc7d12a4b752
- **156.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e5e4457fda44772bb6cacec0813b5d6
- **156.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3120; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 725a600ce2264c34b91be7525da50349
- **156.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 286c0b8059424c8781d49ba5dd1b499e
- **156.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 07e0775d271f482a80a9995837240cdc
- **156.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 06cd226104244a559d550d890db93d55
- **156.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3128; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 03f7513fb41e4a4d9af70e4eb0be6e73
- **156.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bbcc0a7f88a1452dafaf653ae4203669
- **156.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4db0548ef11047d78b118dd9e30398dc
- **156.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 632fad615b5341f6afcaa481a14a6b6e
- **156.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3136; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f3e7b2cadd0642a78622b947349114dd
- **157.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: afd89dcc6e1149b0a083834e07cd990b
- **157.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 06f87d284e7d44bfaf6d2137d4fbd114
- **157.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a860827b196a46209806d11612c1990c
- **157.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3144; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 72938cee648b4cefa5827b2e24224bb1
- **157.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1675a1d92209457583685df9f963a6e4
- **157.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31991746197f40d8b161d6890573a5d0
- **157.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 100ab2f6354a48feaa8c6a13981a35b9
- **157.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3152; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 74a9b3a63c1a4c6bbbf1e164b7735ea1
- **157.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c5068f3b140497188d3ee192e73aff6
- **157.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a57706e3f44e4f51b7cc51e7366db562
- **158.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3705b6c6d5df400ba9e14683f0374692
- **158.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 25740ecd551443fa971bd0e506c7310c
- **158.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b3fbf831ba454fff907f0ad944a7ffcd
- **158.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4dbc5577f82c48a5989e7475321bca3d
- **158.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6153127adc174b11af3c260080c4344e
- **158.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3168; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ad09e1c01f734c96a3ce3d80a941cf87
- **158.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ddc523692c94bfaa0fca2020b16d23b
- **158.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7668464988d0404eb9901ef178d893d2
- **158.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a8d93340304f4c42adc967265d7d4dce
- **158.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3176; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 921be62415ac437f9144565c9ee89c87
- **159.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0843e5b88524f7db817d7db3396f2e9
- **159.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 826eb47229ed4c6a887abe2bd0f90ef0
- **159.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5c67463c6c8341f387520a735bcae867
- **159.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3184; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fa86b2c4342b4597b3a8034d0a2e2554
- **159.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e2a2aebe6bd64f169579f50e31fc965a
- **159.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9e15b347c3041ec8e221ba4d50b266a
- **159.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2fd51a7021c44c06bac9110407e2fac5
- **159.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3192; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d55e14ad7e9b4ac69bde6dcea7ff2372
- **159.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ab62f073b25487bad3fa36570d4f1a9
- **159.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a61b947d7e7b44e9af269fce10df2eda
- **160.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: efffdbc8180746caa9db6ad5bdfe5d27
- **160.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3200; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 14ae914c9cdd4b8da50ebdd22ade0874
- **160.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0fae98b51e7148389aefc2b129b4eee5
- **160.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a7d50d154244615a2a99d13ea88e21c
- **160.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e83fe6654834ad28eaa6c312296813a
- **160.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3208; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c4429398f4b14246983564f7bb2bb038
- **160.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0120504d10ae402a8a7eeebf0e911498
- **160.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b8cdc40c19e494d8751160141ac4076
- **160.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bde82f13094d40e199cc401b0c2eafa2
- **160.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3216; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 28637e23dff048d48a9be3d3de40ad2a
- **161.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11290e420fc547e89f9eeb80b6a673f3
- **161.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7d26c3a300db4cdeb2f59b4d93a52e71
- **161.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8459c9f8401245869ad00a3282f48674
- **161.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3224; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3f0e04dbd65240d0a262e211305dfffb
- **161.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e765a23711d4bb7a78fbf6f3c607141
- **161.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3228; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47e8afd18fb842d59c1aa7bc646c7f16
- **161.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bf8ef21e52f74bf58941bc96a4e6b06f
- **161.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3232; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c28402263e174500b109314d9c91ed0d
- **161.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50209666e09f405b8d7439870627db27
- **161.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 16eccef3cf7b458689a3755d4cf416aa
- **162.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 11cc23ce59884c6f89f8b15d6eb2b4e5
- **162.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3240; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 499892e1e022452785cbfd7b16eecb5a
- **162.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 25243f6f860f4336b19ec35f038e9831
- **162.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 455488a491fb4ccbaa21dec7b8752a37
- **162.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f2cd83d0c544305b3d7953ccdcdbd03
- **162.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3248; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: af8569e26c0f4c36b31f509acfc7d32b
- **162.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ca4d012ad23a456fa1940c7497883c5a
- **162.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4ac7699563e24ef38fbab5c2065ce7a3
- **162.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be56b1fea03f4ab49bfec7e1c9d18656
- **162.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3256; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 59dfda906c564650b14a0ac5f788194a
- **163.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1014ea6b64a4dbc94c0bbaf1043917f
- **163.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 012739cc5aba42bdb796570111101a2e
- **163.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f6036f5c50a49d581a0a3796a7be30a
- **163.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3264; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e6077bad327e4f3f86a9262cbf2a065a
- **163.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ad5f4505bb3d4f1fba17bcf4aba741c4
- **163.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a82d2f48dbc9486480be4b8e5928126e
- **163.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3e8a7bc5ada44c3f9ef60d0f9487ca48
- **163.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3272; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 48aaf3c40a75427995a1d38e36b3cc61
- **163.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fbc373615e24430095edcb4f29b56a6b
- **163.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf955aa46c174d1c9fa4792701d07c85
- **164.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fbb1c3b6451743238aef8968a689ccc6
- **164.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3280; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 26041f77491f4065a55ab87e29c8289f
- **164.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 43d632bfaae24be880826a84f83da8e1
- **164.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 78fdc4275adb4e1bbe8d8de507b1e826
- **164.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 25d47321a4744ec88104fa5b94841b7a
- **164.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3288; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8cb6f90bb3da4ce08455debcf7330919
- **164.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72c830d2c4e14d2784bc23ce64dd1b9b
- **164.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6703952d3f574d1485293b93f2de8a46
- **164.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae6590e8752d41748d7d8348902dfeed
- **164.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3296; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e2d31464afbe4b0482eac96edc398808
- **165.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7922d896f9104259a9d9c49707d3106c
- **165.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0d50e56f171a4e8d8d46f7d171253f46
- **165.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fee858b175ea4d12a360fb97adfd16e3
- **165.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3304; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d6b2a0a9b2b34a02a124d1c22d152d6d
- **165.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1a3eb9197f14a0885008d09a9c133e3
- **165.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e18b2466b4a4619bc8a67e5653a0cf3
- **165.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fb7d59eba49146a5979feb516e2cfc95
- **165.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3312; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fda42807d7bd4a8f913cb0a5a011e7ee
- **165.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 191bf75b766344ee81f7b04cff072b97
- **165.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a094eb8ce9f40c495ea004b0a112ddc
- **166.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7d9d368051eb4c6bb7daba898802d969
- **166.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3320; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0c8a48bd3d124ed78a4d09268c581f6f
- **166.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3bf9eef599247eaa2ab07ae5455b06a
- **166.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c071c7e1c17f41dbb00543f70cfa8162
- **166.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e97640ee54645a199c8a5cbb9c6b110
- **166.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3336; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 962fcf90ce284c2aafbbce25a67778a0
- **167.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef0b961aecd146bcad0d284223c5d87c
- **167.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af57a045da5d4b4d84e3aee22f4712cd
- **167.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86262206101e484cae19833ee61ec78b
- **168.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3360; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 09c81e89aa5d42b1a64eb2937f25229f
- **168.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 51657e6474c649f6b89122ec1600bb3d
- **168.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bad35b226bbf4fa48bf19c13bdb28eeb
- **168.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3372; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 394c0cfa464247ddb709b0243cbe6b38
- **168.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eafbee2373a74f978b998228bdbba6f9
- **169.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3384; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ec01c8a7ad6641f89bfef172d405b73d
- **169.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 645b8e2ec1364a65a44e69332014043b
- **169.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c6bf75247f414d6cb60ca159571f4f3a
- **169.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a27b7bcedcb4373b6572b7431946970
- **170.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d68e0f4417244d09696de06f93f8098
- **170.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3408; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 39f7326e5bfd46ac9f6402db1aaacfe0
- **170.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 88be1f75b522422d9d1e98dbe81109cb
- **170.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 814761d27ea6412ca8ccd4f843709cbe
- **171.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 821bd86db017408197b9a7e5c1c8f3ca
- **171.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ede1431454114178ad0cc5488efea5a9
- **171.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3432; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: fbba4c866fe3458aa3608addc743dd8b
- **171.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0d96fdddd86e444a8563cd2de9b50f69
- **171.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8d1cf8f90794750b125c5dee6644837
- **172.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9aaffbd79ced43fa9ba771449f97cf58
- **172.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 710b291f825f4beaa5c44eb3b107c220
- **172.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3456; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: ad846754cc674263a36e6442d0d8ceca
- **173.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 727837f339604a1989519359a4bb81fe
- **173.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4fddcc8c30f64f699e72990f80a4f3bc
- **173.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ebf89a17ad114ed7b3f209a063f475e6
- **173.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e86e3433bf748c8aa1f1f94742c5f92
- **174.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3480; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e0e23c2f527d42b4a88b978640900149
- **174.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 042180ba4111441287cdfbb5cfb8d10f
- **174.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ec77c7dc33e4e14a2b8e9ee1a6d9f10
- **174.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 235d2c321c5a46ffb8f30ea943ad94b9
- **174.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1072020f3dc04e05aab37060b056ba81
- **175.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3504; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a4ea7bc609ff408c9dda0f87fd84a61f
- **175.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3ad74a7b3a0143d3ac244f18d2798375
- **175.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6cbf050b7c3e40deb0b10c3537960f7e
- **175.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ff67ef66112491696e63c9417e6b690
- **176.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7c862caa5dd4c92ad6589eac786544f
- **176.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3528; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 96b11dd5eba344a68ebf6b614ebe1d48
- **176.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 154accf9b6174106b0d73f8f95282b2a
- **176.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e873ffd5edb4ebe89a81be220c38611
- **177.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e30b232b1b7d425cb5e5f3b2068c4a0a
- **177.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a2bd658af3246039fb54e86e24c77ee
- **177.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3552; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a9ddf3b06cf64121aa838314ee6e3b15
- **177.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6e8160f77f6346dc82918ccd7faf97be
- **177.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ddba70a7ab1645a0969a6b4655570063
- **178.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 147bfd9f8aed4860a1da1d2d230d968e
- **178.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4737b4505d7a4cdea60ab0fe576532d7
- **178.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3576; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 39ae3f99dbb24456901e72f3c07ff943
- **179.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0d7197b8ea904a729daed279cde36043
- **179.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4012062cb88945ae821e0e2674f83b38
- **179.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d5add9ab7714de19239b328ce297fb2
- **179.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c47d4cadea504d7eadb0babc5a5df75b
- **180.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3600; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 8bf47e7766b740bb8f10db4957672598
- **180.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a15f35a6f66a4b488b93f8f067c59f5a
- **180.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a09a33251fc442d0849eb317071a229a
- **180.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ddc2d46675564a7f9575e69abff25ad5
- **180.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cf81d8c68fda448e879b67f1a60aea0f
- **181.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3624; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 97cabf66f62c4f2fa016f29bced75535
- **181.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 811368e604b140d2ab61304a0bbe9d0a
- **181.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60f0447505ba449ca3ad2930607bde59
- **181.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f4cad306c9894b98a2c26cf58ce5592b
- **182.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4adb58ef27274e74af8ef33793bc219b
- **182.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3648; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: c0fc526c47694a0cac9e66f200e41df1
- **182.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d29b103164fe486d8d0933bf70b6b0c0
- **182.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f732c0b84e249af82b01237ea1b10f9
- **183.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 403a039c582a481d95f6b8e89e70d23b
- **183.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cedbc8b0b5394756b1d999c08996a44e
- **183.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3672; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c913e4ee578e44daa60000e580f1ff59
- **183.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f4cd69eb0fef479c9cfd91a6b8df1f5b
- **183.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a57a8d35a4648bab0e52662e30c6f9d
- **184.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a421f9fbdcaa49e69a602b2feda48559
- **184.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 87a2e8d48cf347a7a2350e91f46aa860
- **184.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3696; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 06cd69deb6ba4f98b21526fbfaae14d5
- **185.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1594fbb0cadc401088e489477c238b1e
- **185.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9b9faa28b4e4c6b879cd31814929364
- **185.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a8e34a5a0184ba285164e09b5714db0
- **186.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6bec0839bbe47d0ad42dbd219bcbea5
- **186.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3728; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 72505fe37a574a10b1272ccb3864aa75
- **186.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7299988e96dc4c858b6dcef4c8890853
- **186.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62030090996842348dd510934ab73350
- **187.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f576bb335650476e8da485972cade39c
- **187.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f41b590016674ff69f94d6dfa88b8aed
- **187.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3752; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0ace5ea3351b4286836fa7451c0631e1
- **187.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c8a3c2285e15438896584a726a252c2d
- **187.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d1980f8422844d2a9c17dd5285c05f6
- **188.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 00c2a626ca604c82b44cef5e1f03d191
- **188.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fcc628ab0cc54e2fb454d6f7d71e4e7d
- **188.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3776; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c98277e1928647a48aff761d5dbac77e
- **189.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9dfaf7f5cd5349858a0b3ca68cd65ea6
- **189.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f2eac5f7be6541a99026da1f4c0fe4b2
- **189.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0ffeb9e033e64d479b2bebc1fe2d78f9
- **189.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2dbd4a1eaa5407d8541bf0793108bfe
- **190.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3800; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0f8100b88fa745598ccc7de7ce0a97a6
- **190.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 51eb285c789543f39cf6f3af46421ae4
- **190.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a21610b46ad24358839b8a14dfc49ff1
- **190.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3812; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc85b69c612d4192a1f1bdc0fe6f9fce
- **190.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a0083b7943894f5abf6ffa178bb5a2a3
- **191.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3824; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: a13ebe412b3b455582880e0eec6cc45a
- **191.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c20243c7f0634d2291eb78ac5e61fa08
- **191.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f1b69fcf581439b851924de6e2540b4
- **191.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3836; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c49fc51167274632986aa903c9c5de1c
- **192.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d5db385f27de469187d29f3dc5c16c98
- **192.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3848; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6685772073f84e808bcf8dd550a94ece
- **192.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ab2da5b9483a4100acdaeb828285ac5d
- **192.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 151cdb1acd244cf0a3416c24fd026464
- **193.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9bf8f4fb7ab8429ea2976280c960ad70
- **193.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 03f82d3df0564b2ca4c8f468f3bf3fb5
- **193.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3872; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 31f8b6d7a41542549efa9929655b7731
- **193.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7fa77fae3a9d4bd7957a91dc9646d57e
- **193.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a157544df96447fdbb985c3c77961e9c
- **194.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 982203e0c8bf455ebd0194681b1e0d73
- **194.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d06ac3bfe9141cbb3b49ca24e1e432a
- **194.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3896; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 66400fe6f1444d49a8d9c4cc6347889d
- **195.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7f002e27259d4983ba1417e641ff1ad0
- **195.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1d45bed4fee4027aabce6acad005332
- **195.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec242fe523ba405c87cc6b0788d6a7aa
- **195.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47bacf864d094fa188a0b750879e4c13
- **196.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3920; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 34480c5fcfeb44718fa27f17ddd6e1f3
- **196.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fdebc6e5ae3948dea7b18b255a845da2
- **196.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 86ca99e83aac42e990af959ec38a195c
- **196.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e0bfd128ae764e69bfa11d960dde2aeb
- **196.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 571a5cc16863427caa308808e4025f31
- **197.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3944; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9552caa12884449c91fe4be0371f139c
- **197.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8ed0de41f6d94313bd6dcd4b4a391f2e
- **197.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ac83d26cded481c995924ae72a891fa
- **197.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 009afc09fd8a46bc9a0e31d6f5b0922e
- **198.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d85ecf33f814c11b5713564ebf71923
- **198.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3968; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: eb11c9620156419e952c466e652754e0
- **198.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4bb35f47eaa74ff185379baba6307978
- **198.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eecfc76f14004875acb5bebefb0cbd9c
- **199.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7a13c469ae14bca8187f05a3af6b74c
- **199.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e4675dc582c41b29fd65ae0f07585d5
- **199.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3992; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 95fa803290364d6e8d466d1d666b510f
- **199.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e33fce6694824bdcbb874d439496e3ab
- **199.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 85aa23f9d3cc4081be6dbe53e883d070
- **200.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a9f5232b4364d929e069f8ed4d117ee
- **200.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d217a26a7d84896ab6beca0ae1bb0b3
- **200.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4016; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 683d28924cc146539463d8c13c396b86
- **201.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: feb0f45ad44247d09d137bb28fc8f3ef
- **201.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 568f6d160e91430c95e9707e0d44bdb9
- **201.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f352df7977a7473fa32d8a4fdca8c1b2
- **201.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 53cc2fec6b214bf69deb4bd0e4b7086d
- **202.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4040; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 94faac315fef4144a310052a27deb4c9
- **202.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 140693e957094f3ea9b03263f068ca72
- **202.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8146278d42314d1bac746c66f12f832b
- **202.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8cedd8e58a5748f2a6bb69d2081602ac
- **202.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6079ed703c34cd4a458e8ee28ca3cfa
- **203.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4064; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c774a4fd65c949a0b3d7babb1dd3f476
- **203.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c25ec9728c8241fb83987382cccfcbcf
- **203.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e347934ad954796995215e5fa8143bc
- **203.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13920e5a90604250ae71fef6688b5f26
- **204.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ed63ae0bd9524004ac33707accaf671d
- **204.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4088; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 3a935fce6b60448c90c764242810b6b5
- **204.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 052e221a196a4ab3a43e9f9e55146494
- **204.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e693987126140e7a878165d17123808
- **205.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 82e85b64ede74888995d44a00462b31b
- **205.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3fac5a46f8d34210a9bd8f97b3fac9f0
- **205.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4112; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f639ae3915e74290bc18a339bb69c7be
- **205.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 31c2035a99cf494f82beace06a38538b
- **205.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ab455a4c9d041fa823815b6d441f2ee
- **206.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 87aff7280330493881b12566ff3db919
- **206.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cbbf2e7433844274a7d13daf5c151fa5
- **206.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 458dd5145edd48d3956e45af705db7b9
- **207.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0354d15f37e843e7a1b50fd462de70dc
- **207.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d1a5bd8232524e22b81b11a3779a7da0
- **207.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ab1db3dc9a6d457fb583bf7ac936dc45
- **207.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b988f6cd5cf443749eb1b24167470c92
- **208.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4160; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: dab5f9fb73d94b148264a63d837da126
- **208.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 78ef26f8b2ac4e9c8e31e027c63aeab5
- **208.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 630f5ecd1b6b45dc816555e3cdabc529
- **208.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec2c424807be4311b432c22bba93168e
- **208.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5aee9eb299a04360b68b669947f42158
- **209.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 99be214e18de4f3e84fdb00127f7288d
- **209.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a9d869d1d33946fbb906c6e706c6908c
- **209.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82ad487a33f346ccb5264c63270d70a4
- **209.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd40464eb5684db4a9b03955c0e87274
- **210.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3ee33ee9fa04ccdb3f36fd863aab0cf
- **210.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: bea3382336344c3f86af61c2574def49
- **210.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 10ace5f4b936497b9285ec6c8eed04bb
- **210.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b223548c23414c7d9162988914181985
- **211.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 62f13fb3eb784f258d7964631d91107d
- **211.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84f446007a6e48389a980c306afb1ef2
- **211.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4232; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5d997c634b3c40a3bce537d73207c6ca
- **211.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 050833b0f14048c99a31514a0faf92cc
- **211.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6572fafb52ac4b718bd866a4f7ccaf63
- **212.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b33b3cebd6af407489d3fa95f8dee88b
- **212.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e256f13b23994dc8bf714c2d866eb8e6
- **212.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b76d3450474442f98d9d4ad0e9f080a0
- **213.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 872be4bc16b54fcda9ac834277e38c90
- **213.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5cd9b54640144c2ca421a46db54a6fb9
- **213.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc70c894eb4f457bb3232aa1a2bfb457
- **213.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3d32f0a861d4b5fb8aa1048d42b798f
- **214.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4280; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: cfef5bc540a04cad82538e593e67b850
- **214.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4333d65a47764c70833753e91ab5cdf3
- **214.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 844290b9665a484a9f1cd5472ecf916e
- **214.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd62cd432f0d4a91957c02c840b40c59
- **214.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b401be8b3ef4181b69c9ba0a7529471
- **215.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4304; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 9f00de8a7f49428ca16c801a5ca90f15
- **215.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0e35226f4e814b639c9d7e791611fe28
- **215.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a4a1a61a86a847ca9ecc8cfe85cf735d
- **215.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f86587f4eaa140139a66301bff6ee1f6
- **216.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 81ee98baba2248168c28ac20cd07046e
- **216.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4328; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 66cc64d25a6346d1be4e3ed510f58987
- **216.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 651bea18509a4015857f93ba680d7ea0
- **216.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 07328adeebc24ec08723d84acb0311d3
- **217.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 789b5e6a0dba45928d915e2ebe6d3520
- **217.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffcfefe90d614fcdba23a43e266c8df8
- **217.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4352; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: bc925ad834774f83abbc59d0e32154c5
- **217.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bdd0e830f46a443ba38f2039ac49b848
- **217.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60df266e75ad4db4aa4ac73abacf45d7
- **218.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03d126930a2142f4a611576fbc0fda9d
- **218.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e7a5f1c169db42ab816297ab779f9250
- **218.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4376; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: f3fee2c135464514b4b39b6748a5fd2d
- **219.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bdacf9c6112348968dee8382fb586840
- **219.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 240dfc1fc26e474a99c3977ef18e2ff7
- **219.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7227f9a0bdbc4f95aced1a847ffd3ea2
- **219.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ac0cbda4d2c4233a52feff9c360548c
- **220.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4400; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ac92a6d3fead472a8ebfc8508eb94b7c
- **220.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fe4bf86784f84a06ba1e99b2b8060382
- **220.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a1ba887b72fc45e5b39376436eb0fe6c
- **220.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4412; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 733c395687ae4f589c670efc93b2e7fc
- **220.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec53d85f5a2a4223ad6be50f52044752
- **221.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4424; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d19ab29675ae408dba60e13a9aa34df0
- **221.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f00cb61dcf9142ad80f94c8c5fa9b87d
- **221.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 23809323a87649c08a263bf6dda620ba
- **221.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4436; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f95d31b1bf44c258b00cfc11b2c33ba
- **222.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7ed9ff0b04f482a8791a6baf27685ae
- **223.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f6ccaf86a52148ce8c284708092dbd7d
- **223.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 063e8cb513cd4b269ba11f9cf2691ca2
- **223.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37936e39374a4812ac7bded906133a74
- **224.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6222dba7d90b4cfbaa71b6e1fc6f2b58
- **224.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 077f59bd60444d108c0f33631f9c12c4
- **224.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4496; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: a13560b1b64e4f70afea8d3abb8234c4
- **225.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: 5e7ab5184a0a494b9f545663a55c02f2
- **225.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 0aac0609dfe14175839d35cba934f2ad
- **225.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4500; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 225.8s; refs: e3f0ff3689b6484ebd2616f3aba86224, d6a364d9eb51429b92f6c6d6f8bbcfb4, 748c5b22219f4dc786518de471fb2bc6
- **225.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f78a010f1c3446aa975217dc5337869
- **226.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4520; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0f12492f501c4f3b9b8202c8cbf25587
- **226.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7ce3887b34f34e0fb6166ffc916b29e4
- **226.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e55107b5e7f466295b6a524c2fe5e86
- **226.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 466ec6e852644cfd80a4b60cf76ec853
- **226.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: db7ad70062874dbd9ff69eb892c365a2
- **226.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4528; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5e4db8eca7754780b4dc2a4ebb63b331
- **226.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a59b5086ed249a88b6b7c30dbe95d1e
- **226.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fb977f6958e4482197a4b6689647637b
- **226.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3550ad8fc74c42f6a896d44ecc5e4a20
- **226.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4536; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 286619f5465849f78e377a73aa9d2ccc
- **227.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a44f51b34d04a649ee0bfe6b179b2be
- **227.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bae9511854de4df5a2cd748758c65e41
- **227.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 44a3c432c9f34125bc71e0c0b03a7345
- **227.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4544; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d5f7ae19f6de4d1bb5371fc1e644c3bd
- **227.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2eb89779bf749b89bb6e6d1c85bd6a4
- **227.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1f6013e5499d4320b517f822911e503a
- **227.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e72632db6cb49709871385dec56b04c
- **227.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4552; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dec809b4f6f54b46ac47e169bbf17f9a
- **227.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e633b259eb8a4efb9d3d4e1097e765fc
- **227.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 874fceb5bf684a978024e93e23e4c665
- **228.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ab3a94346f341a0a0619bedcb110ddf
- **228.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4560; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9157d5ace28f47c38d215a8ca16db068
- **228.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 752e477bc8054f67ab1151a30712b100
- **228.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca759d93aa0c4b02954a5065c472389a
- **228.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 008ab8501c5e4cb0b363aafa5033bab9
- **228.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4568; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 244119c9f1e4493798d30b5417ca2c7e
- **228.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9728761c260940c09711658e37e73b2a
- **228.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 440daba284d44049ab98fa6996ae0c18
- **228.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e4a31522dc1b49f2b2d15527e85fe910
- **228.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4576; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bf1b6ab443bd46c5a65b97180e25b3af
- **229.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7edf7ab9d4d45079e01291eabe1c7b4
- **229.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4580; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a7530f4bfd54ba9925436020506fd17
- **229.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ed0cf034a7054b109777a649ed35eb29
- **229.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4584; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ccb2097be25143149b2801ce0e6653a0
- **229.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11598f1b63704637bc31f2a49ef8701a
- **229.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03ecb9e81d73463fadc6d100021331f0
- **229.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b517ed706cd46ee94893744936667cb
- **229.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4592; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9e1b103648924b4cbe6198f56433965a
- **229.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 730aaf432fa44ffa9596396858895b95
- **229.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a848be1ccfc423894211b2b6bd374eb
- **230.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 533e556b574349e4916c5e5539c208e4
- **230.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4600; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7f36b03bacba4087a81ca995fbd8fa2e
- **230.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5b616ef621804bc8aa4f9222b630598c
- **230.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 45fa50dbe5a24eb58901cce27ab20dc8
- **230.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0fa668c604a4f08a7c0b9a686a394a8
- **230.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4608; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9349bf376e824a22acfb7d24e4711e7f
- **230.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 75dd0713415f4bd8a48adcb8481c3e2c
- **230.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ffa2e73553454831a94254b733928b6b
- **230.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c8286b73bbc4f879556c6239b14e2aa
- **230.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4616; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 50b139565f9d4c7eb1503589543c777b
- **231.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37f7b0c6e63f488b829093526b0540a0
- **231.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8307d1c52ad045edb2a5885224798cd5
- **231.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e3ce35f6cb8b467cab4e7c82269a9684
- **231.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4624; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f70b7a91c4df41afb08d07e29d53e938
- **231.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 053d610c9609430989f08c3f85a58770
- **231.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c2de4a86a63a4990a7936d834002a6e8
- **231.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eac0f24f55bc4c2fb4be0546c97f8547
- **231.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4632; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 615b8f8809b64a3795b259e7f0a59d82
- **231.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f67b19cca4a5403db5c1758baa01b19a
- **231.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d6cd248025874507b1d4c4a144e08d3e
- **232.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9f56651fa47f4e2bacd367ffd4139fac
- **232.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4640; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4aba5743511f4f5bb631813442f67a07
- **232.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5381e3f0a4ea4c30a9fd72c62f6651e1
- **232.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5654d6b9ba37400f9b50001775eb6566
- **232.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a307a473cc854f17ad67ac5650b0a9d4
- **232.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4648; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2e9f50f1f5314b9e85771b42fce3dc4a
- **232.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 55a805eda3214f0b87da09816be2cde2
- **232.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 628b7b0a5cb244d5b381c6407871a303
- **232.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1aeb674d8cb4befa01690c5cf009988
- **232.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4656; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6d6ea6243e4e4dcab02ca44d6497d92c
- **233.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c7cf7af54294811874ea3b63e922c65
- **233.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 12ec2f46f01b44cc96157fd2c2619004
- **233.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e87981330624e69b6cbdd4679581190
- **233.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4664; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c2aaee5582b84455b99b4b43719009e6
- **233.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bdbabedac55940a7bc36ec7242cbaaaa
- **233.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e098b3bdb7f44ada846f593ca91155c1
- **233.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7d0765030b104d078cc6241d90ab3a95
- **233.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4672; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 42b26ddd4afc4baf8355c411123e5f40
- **233.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b2743bfeef343a7b90124ab779b2627
- **233.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd27f2f2c2004e9493e23a4e479eac28
- **234.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75c5906ad0774df4b3204274ac268cf9
- **234.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4680; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5fcbf219d7ce4f85b335cbe1022d213c
- **234.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 989553ca77cf4955806aad19fedec208
- **234.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cf1981c9eba7468bbdcac98f48026b92
- **234.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b4dce9c1f84648f388be48c32bde6c04
- **234.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4688; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 356f8c62a7dc40dfbcb821044f07592a
- **234.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 75421860342a42948acc67fdbae0a138
- **234.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8dbfb231ab644f0da84f5643d5dddb66
- **234.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18de6f8f604d4ad6bda36dea2c30da04
- **234.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4696; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: eec4fdd4be074e518f1a2c9b75eddc13
- **235.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d17d78ecb7f488d83fd1501d33a3a55
- **235.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 642d3a539f9c4542b4322a0dd3a33c1c
- **235.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5292ffd1819c43be99e0ffa65f11d0df
- **235.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4704; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 59654cf3459a4d51ab67450234ba0504
- **235.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c1eb950d38e4996ac06e7f2b4168707
- **235.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4708; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f8c26a9f4704a7aa9393dd4a1f34e18
- **235.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d2986d8127d400781f358286a7f5453
- **235.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4712; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f03b338cd8be4e81bd73fe58d34383c2
- **235.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2038c87814848019e2923378e7da985
- **235.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8474b213f1c64ce3b4d8aec4b402de91
- **236.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: afd697d22ba140c0bf989ee25bbf69c0
- **236.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4720; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f3e0cdd8d04849a091c1ac0217e37e6a
- **236.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 342a38cb2c4b4ab6811cc8c5d9bc1d8e
- **236.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4724; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8fc7c27cac574ca6bea327f9c0dde324
- **236.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8fe2a0a4f0f3413dac460d66948fc927
- **236.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4728; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b7a462a312ab424281d94bab592b831d
- **236.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16f2aad8e0c54d389d48a17a06def812
- **236.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4732; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 29f2df3571564da0af7da43e5f5720f3
- **236.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6c0ecfd99044576ba3a024755bfd7d4
- **236.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4736; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0f750a082b25477aa7b4eab308d2e4c9
- **237.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b23176bb5b2e4669b7a523e2c9475fb9
- **237.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5d00ebec0e7c495286542725967e4144
- **237.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ecbbd352dcd747c58ddf570360926887
- **237.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4744; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4ace783a5f3d4e79bd1c8ba675637a63
- **237.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b94b7b0260204f0896332eb1ff7086d5
- **237.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7b03e106ae6f43fe80c8e687cb0ebb00
- **237.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e649bcacc704fe08ace308ffaa7308f
- **237.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4752; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 440d16f17682409fa325c72f88c40419
- **237.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7581324cc2ed4d0b8f37c28afa23f208
- **237.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4756; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6c3c332d6f74e64b190ee438cdc97d5
- **238.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b01552cb5c842a8893f0f18b83d7f79
- **238.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4760; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f761a575ab2043d19a7424efbd7a1d47
- **238.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 917cb96e9771485790ad5520bb7bcbfd
- **238.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 005fcaff5be04dc1a3338c5cdc685afd
- **238.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2bb10fe78d4749dcb7cf659eebd339e1
- **238.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4768; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9520631e91db40989a894eaa3406ff17
- **238.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62aeae00ba6041ea85cfa0e4a0d559d3
- **238.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b3166c9285e4699812068029e055035
- **238.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb76c310770d4a2a94a53c3a2e68440e
- **238.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4776; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cca236a80bba424f9b82fed7f95fa8ff
- **239.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 755b05a02fb745e68a9efd1098d80aa0
- **239.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4780; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f12349e09e634f2f9c3619d7b73245ff
- **239.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da02cdca6a974e04b7865719b8c3a010
- **239.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4784; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 91f34a951b8c4c69b0cde516da390b36
- **239.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 239714f9d09c49ebb0705b4613afd42e
- **239.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d6b0a63a8dd44871afdf791fd17f8849
- **239.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e0285cb4a2141728be7b9e49654fa61
- **239.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4792; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 663e5cefafb448bfa08f8a3b61ec6898
- **239.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ccf5d1a100a4bb886fb04e770ed504c
- **239.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 89fa3fb278d64f61a51cd92562d49af5
- **240.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 39e3a5ff4dc84364ae841be4595259bd
- **240.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4800; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 220df4f24c0d4e74a3b6ba64f129967b
- **240.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e230f5298424434bd55443cf6318160
- **240.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4804; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03e53d59d7c94432868c9d271264c152
- **240.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d808f2ab421e42079512033012a69b8d
- **240.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4808; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: da307e8a280d4f41b386bf86348d4537
- **240.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eecde51d347a4540a0ec78f743dbf130
- **240.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4812; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34b52772f87a459dae67b847553c66fe
- **240.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58c47106c9ca4d3a912aa830498632cd
- **240.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4816; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c792babed7ab44e1b015c340170d9ec0
- **241.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b7a15bfceb44b2fbbead2235f4236f1
- **241.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4820; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a7d27ba9ef764c44a4f257fff9b82958
- **241.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 13aca4b2066d43a98d55655f0366ac62
- **241.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4824; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ba08e1feb5f74495a72115f076a6a368
- **241.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a7db8b565b64df89f71b428f0673e07
- **241.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4828; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc860f8656d444759c3e37fb8770dba1
- **241.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc9fa26fd61e4318971f5b8033b71263
- **241.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4832; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 39da0305aa9e4b2abf8f98ebb6e58542
- **241.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9088e1a182e34c17a31371cdf5f9cb0d
- **241.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4836; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 96bad1c0ceeb4a959c9a48f089612aa8
- **242.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5b713e7f84524619a31c260ea78c5c54
- **242.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4840; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bafce6222d6142fbbcbb91239b2e2c99
- **242.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7da53300bbe446e0b7c60014f54d86f4
- **242.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e9bc26d2d2aa4c0fb3022ee1e069cf81
- **242.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 886d57fbdb9c47f8a558cbaaeaa70a42
- **242.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4848; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 99ad118a072d46538068700aed40a382
- **242.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c871da7aca84d8a93efc00e4599a94b
- **242.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4804a31c9ed742ce85069f01cb4a72ef
- **242.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d8fbd7ea40564f71a87e0a19eee788b5
- **242.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4856; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0f09fcab7e0f4c1aa0754e1ba315a6b9
- **243.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e5f929c225f4879869393ab43d70791
- **243.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c7f3f1be6284b39b73c60c1a78660bf
- **243.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 76f9f27254ad436a973fb09a9a10a4cc
- **243.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4864; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 51fc421c4eef42738576e00cd642df37
- **243.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e8fa4b4632f94e84a6e7a24b4c8d9aea
- **243.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b7650c6e2f06451d991b63ee3e9922ef
- **243.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e8c950e77414b909af8279d09791308
- **243.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4872; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c9612be49ba34a3c882ae716356c6394
- **243.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aedfe2debdc645fa933b85fd369d0921
- **243.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4876; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 704d14c926b8498d8162be4c8357ee77
- **244.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35cbd708d8714fe3941e62d2087053e8
- **244.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4880; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 656f6d46bcbb4078ac4c954a94647fba
- **244.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7469f6261a5a41dfa577dc8de856bf13
- **244.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 976386c88c5e4d6fbd36e0ab3c43dac7
- **244.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e91e17a392b44b24bf954798a781aed4
- **244.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4888; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c0916238aa4248629214b8e58d8fdb52
- **244.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 903b06f0b9dd492da488f3fcaa44f1c6
- **244.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d66ed806b8cf432c9de62269bf4cfcf1
- **244.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7cf91d4fec064b138e749437e7e3c6f6
- **244.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4896; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f3033d1c90774605bf5a053a2855cd92
- **245.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d04cc03ea95f4f229c42002b9b64a098
- **245.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4900; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d609b0624f3d480dbd59327c63ec4800
- **245.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc3e318a9d6f41dda45b10ac99d90d9d
- **245.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4904; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9a80173eba23481cba14e094a14c86be
- **245.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ec51592fa37430da3aa70302dc78b1f
- **245.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3fefabf981514a3a9d9c37ebc78c8162
- **245.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95ada77da7a24e98b01cafadb1dfa75f
- **245.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4912; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 048f977d02e24ee89ba5e528efdb19dd
- **245.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01279af6050a4c2082e82272d845ce29
- **245.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a7ab41d4ab84ee4b2edba479f6a926c
- **246.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71b3d62781514751be99ea68c892bdf3
- **246.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4920; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a177de171c6648afbe3e834b3e847970
- **246.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5eff80bacc27426a9c14eb82ff8b2e49
- **246.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 14bbc2f9df254807b9b086481e4236e6
- **246.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 424d989f0bab4cfbb10b47cfa6c4a6a8
- **246.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4928; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 14c5bdf463144086bbb3aac8838a0daf
- **246.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7848b4886e5542bca579bd7085880d9f
- **246.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0058bfac4efb435ea024d535f4cd01da
- **246.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ff971ba863a49239a68ca9ae466a2c0
- **246.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4936; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 521fb26eca264e8896bc367dae9b640d
- **247.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c5bc6480ca6a4147b7b814abcbc58252
- **247.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc92fed0df494bd3a7c2948aad734f5f
- **247.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b25daa14cba34739b5a5a22ae81fcf71
- **247.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4944; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b021ebf4a3e643379ce58e6ade41af5d
- **247.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 310eb44f85f74275806febaafcf6fab2
- **247.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 00fd5d5b0ae644a28ea31c2188064a01
- **247.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ff9dd4a1db1f4440b86d3062ae1f8df2
- **247.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4952; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fa07f54ed65b4ca4a5be64aef7f9cadc
- **247.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe587df4874e43369dcc695bc7d295b9
- **247.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a0e3c9d383274dd9946f3ce8423dcb24
- **248.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6bb52ff95b04ff4a59ece9bb5a72c77
- **248.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4960; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9751599ee0e24f529432f2c79e19ba33
- **248.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8f8b9927a68f42ab94dcb008c1b39b74
- **248.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4964; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8da5e6957e6343688aeb65467cb4cd97
- **248.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 086ce2c4dfe24affbe537ca567da2375
- **248.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4968; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b195a442e6064c2fb682ab8ab5bbd612
- **248.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a314101a56344fab4a092758b865421
- **248.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4972; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d22e62419bac46759a0144c984488812
- **248.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9be5dc910679476491f515c9e7449b3f
- **248.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4976; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c8ca1e36a43541388c9faf97cb4b8e9d
- **249.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b71f700ab5fd4c72881ca5ac66fe8326
- **249.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 90430375a08d4210b8f50b3a6487cc3f
- **249.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ddb7ea36452d4dc5b10a817ccaff3d97
- **249.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4984; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7e988f84126947bba7387fd2ba389198
- **249.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14dd17dfdbca48518d36e4783d0fdb8f
- **249.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4988; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef5725d858a34ce98259c2ccd7d44a93
- **249.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5514bac68f1746b383c3351aa061802d
- **249.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4992; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 34f8d3de691446c0b4328f76bf29c860
- **249.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dbc9b336556541a6bf3c132e2c309628
- **249.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8dc4fa1308d44651bbeda0da30213774
- **250.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6257fd29406941cbb43633346b31e3eb
- **250.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5008; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4f9aebb7fbd34fe39853c7bf9b2514de
- **250.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67e34d98df414ce3bd1515f85be978d9
- **251.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5020; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 29565d5e431648beae3955e389c3401f
- **251.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08c2764180a14e868c044ed6877e6945
- **251.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5032; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3501d0fc057f4408b95f365c14f79de4
- **251.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 294a5277a6ea4fb6872b5b8ca8e423cc
- **251.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c75be6272b247e3ba2c6366ccaf84d9
- **252.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3525ba3e25264407a5ebd6036465520f
- **252.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba077a78e3aa481ebbb14de68d803021
- **252.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5056; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 2b5e7a24ffb04b08b74bde7c27ff24d3
- **253.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f405a67edef749408644bba1316cd74c
- **253.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1937c3bec03a4a8aa6d75f8d9ef9f00d
- **253.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1dd6300a67b2474abadd95d11516a165
- **253.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96c8589e68524f05bfb1da839f0c526e
- **254.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5080; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: a2b96f2d15cf4b18830c12ef595136f9
- **254.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7d824f6449bf4a6d8fe2d2f718812e85
- **254.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db132e1f991042d2a28ee6e63ea83581
- **254.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cf6c66ec4bc04ecbb95893ef15a90597
- **254.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d31c45fd4ab41b4b8fc0361b669eac6
- **255.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5104; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2295730b78b349bfb35e325d1e6381c0
- **255.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7f63df7e26a14afebab57d70316ab2fd
- **255.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0118b5c765404dd69923a34caf8dbea9
- **255.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f98a0e9d7dce454e9877e4b87e0d1cdf
- **256.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9e2ca800fea49028a3b690fa5a20d96
- **256.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 9574c8b7e97f42e899112c7d809a82f7
- **256.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a74269c061dc467f8f75b309aa33705c
- **256.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7700ebb6b57544ce843ecfde6e791c7b
- **257.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75a7468cd6ec4138b9d5b2f0f3a791c5
- **257.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24ae6dabfdcd4ea1bec7a26e3adb60a7
- **257.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5152; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c8d6f5196a5d46daada9f1525fd91b50
- **257.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0fd7c56f18e742feb0b0debec8f7c5c2
- **257.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2ddf0be657040dfaec4eb5729b83025
- **258.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7d0897532e0840d4aa0b0f0e023f7493
- **258.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 68480ea138b84d5aabfd153984bb5acd
- **258.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5176; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d9a29cbd52af4cbda9c6c44c5fc5e343
- **259.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e807cc7d1eaf4107b265044c135f167d
- **259.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82217ebd59e6410faa7ceea498280b4b
- **259.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1970450cc8b34496836f1f25ad8e4178
- **259.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b7b83532db84498098347aded4c1d903
- **260.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5200; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f206110e571d40b0b6e806641c353034
- **260.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7f99900c54a14632917e8b17ee98afdd
- **260.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec161816aeae46da95bbfa5445a98ffe
- **260.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f6e3bca8e9c4add91eaa58c7c61ceec
- **260.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32f6be9ce8614ce38e50458fb943145a
- **261.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5224; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 4446a9e7a0074a45acf59ca65ba16d11
- **261.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0726650a41bd455fbce2cd58d64806f4
- **261.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de3618f297d2411fa732691799be27de
- **261.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 437ba2a67eab428cbfe3b6313f3bf102
- **262.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 570f9bc3f6eb4049867ac966459a38de
- **262.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5248; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: a76589fe9d10442ab98f04752975f9b3
- **262.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 484d8c954d574695948b76fc89852f75
- **262.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 378a779a7bbf4c43a156bfd033138a87
- **263.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a924a2dd44ab4587979e121f1c6f1bbd
- **263.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c334e3c649134b5a8a66a75955566f58
- **263.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5272; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 05bbcea731334d958b4d2798b31b81af
- **263.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 590e53d491ee46c69982704ff56fc4c9
- **263.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f14fa101837f44a48a3a22fb77bc4833
- **264.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f2cee4e875ca4908b3d67c6d723d758d
- **264.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d8b5d80b5b2478f8ecff638a23eeb83
- **264.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5296; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bf15814e0b0b45b4945ff42f4e5fa1e3
- **265.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f913f79997564439a14c3ab9795271e6
- **265.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 33e6394ba7f440efa60963dccd1faf72
- **265.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53d089b8d0e647bba2a3d6b963a4c2b4
- **265.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b2f5561ec9864b8385adc974e6888ed8
- **266.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 8c95a60448974838a5156d29c4b3f372
- **266.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 62fd250430cf49219700ef7f40f283ea
- **266.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c95732c3ac44f9c8bd8054ae093569d
- **266.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 497f4ae868c943feab76630c61405d61
- **266.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a9188e1353f455b82affde3098d21c6
- **268.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5360; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 55374a83e71241a392cefc7b830300f1
- **268.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c199bfb252e5492fa9e9feaeeacdb70f
- **268.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2274a8c4a4454841bf485ca1c58e8a5b
- **268.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5372; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ab00fe0f720a487ea5f720bde97ddad6
- **268.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bdca6fed0dce433692d897f01fdd7864
- **269.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5384; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 13f83044b3d44a229ecd5c30597bb7d4
- **269.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 33a62959cdbe44a9bff9ff310eea117e
- **269.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9692ea52a0e34bbcb996de4dd4c515f5
- **269.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 351842618eeb4ea9b9c90d5b5796c96b
- **270.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96ccdf7387e342bda75528e95fd446d4
- **270.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5408; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 5ecdb719425a4303a7ac35c84332cd06
- **270.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9e55ae29ef96415baf5c91d248a6875a
- **270.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9887774a222343cd9fc05dc7450f7bcf
- **271.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc618c675cbe40cc936415afebb79043
- **271.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d6a6540854074ba5986d6f95fc009f76
- **271.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5432; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: e9e04bafe8db4d06bc50b09d7b8da2c1
- **271.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7b6797dba29b4d8d8df7a05b34d972bd
- **271.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f8fb4db7e23402aaf01ea64c66ce6aa
- **272.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4da2beb287e549269548aed2891ac7a4
- **272.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d75996bdd124aaf9345dcd6cb3dfea2
- **272.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5456; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7772decebbe6469e80ebade45e0c12e0
- **273.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d1b2c9c217d4440788c4f7b018e8a7d2
- **273.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee95fc7308e24ae68c2b9ad3a8e11487
- **273.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1d7b34a7c9554558b3360b1fc56c9a3e
- **273.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a0954cd7f5b74aa582d898dcbb3cd4f0
- **274.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5480; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 00c57b29a21745c1a814379d1718c17d
- **274.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5f490c31238742faaa0340f87160eed5
- **274.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 04cdb96091de4dae825e37d487dc60ff
- **274.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4106960b2bca43c9ac5366d7a0d74d9b
- **274.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6291e4470c34142a22a9dabd20fc6e4
- **275.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5504; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4b73965835064e7ba02f7928ef73b634
- **275.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0d6ec6ec00de4c6b85681d204b6bc9a6
- **275.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f822261cc699480898126d0cc1e38e71
- **275.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e630923a65534ad99493a4e93b76a063
- **276.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8bc3df34f3b0432c8843007bbf162a4d
- **276.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5528; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4f852b2f597f451b96862e373f0479c4
- **276.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6ffcca646d304e76a85c0da34761d0aa
- **276.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9490f5c3d6034ccd8df473369aa80453
- **277.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c4711dd8d7e42c59d8f6d0dbff397bd
- **277.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df35d656ef0b463182dceabb6d0970d0
- **277.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5552; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d71ab36acc0f491b88fe45e2fa6c31bf
- **277.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6fc0d2144ad54ed0966b1ca240a8c5e7
- **277.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f9f8ecc45a3e4693b6a72ba8995ff353
- **278.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b7be9489c1445f5991f5f466ca19dbb
- **278.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1019b5de9f574a199d6b77bad7411f73
- **278.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5576; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f59ea4bb294e40f6979bbf7ceabcc36f
- **279.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: db92dee82f9848e2a6a6da2fdee3eb90
- **279.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0249f92cf604efc8a5d959852f839d8
- **279.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f91895d698234adba93df0887f7fb7bd
- **279.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e850f930aca44499973d748fb8edf0e6
- **280.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5600; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 696634185c054deabb32b0426c8c7908
- **280.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 758b116394824e6c9fd5b3ce4f4f38be
- **280.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a5852cef30df47f59802ca00733a7925
- **280.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3254ea781be0436d9abcdaacf180e973
- **280.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7742101b6f7147ccacbb23998d279731
- **281.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5624; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 932d538ffe1f4c50b00dd54df15e4e21
- **281.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d8ac697105b944dea190a21cc68ef1d2
- **281.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d43eb9cd0a04f90ba7aa42d9b5f80ac
- **281.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 58996b6e6ced47e6aac6f405a1c22953
- **282.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 239d40892121495dbf91ac3e0b59da2b
- **282.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5648; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2e57a40bcadd463eb09b42833c5f78de
- **282.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 59fca45c68f44024aa387eabeac8127f
- **282.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c8ea875936c4b598b8f36b72595ef98
- **283.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e7f1a5cb4924972b46fd67c75de8f0f
- **283.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a9b5b6423184555a073980b457d3365
- **283.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5672; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5c4768ad1a0045f0be20bcec856c114c
- **283.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 213005675d784d6084cbe4c814563c47
- **283.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b6a07ccbbe848859681d942685d52bc
- **284.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 68ea9312a752420eace4d21dc1751326
- **284.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 835fdb54f07e412d99ca2a12ccfae141
- **284.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5696; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: f41812db0f9043ffaca96f1dc5fd148f
- **285.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cf4c0e475df0445a99cfe2e291a431d4
- **285.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 076b88dbbc9f474c89bb53ab7310f68b
- **285.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5708; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6a6751bad0440998b8cd0fe53589367
- **285.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d1f2313a08340c392a7f6e8491197b9
- **286.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5720; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 42172e36d5594af39b723d4015faf190
- **286.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e113fb2d980e48f2a18ec6eafb422a6f
- **286.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49941ef01cb74c9881c3d1351419faa6
- **286.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5732; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e8694ffc104e45d185e5a93bbb434d95
- **286.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48b75c113373479db546b925fc127e14
- **287.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5744; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2c90860051924cfab6bd645f12a3cc47
- **287.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 778d00b8af88487ab9becdd4cf24aa3e
- **287.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aae3db2726a144d991cb9f99bb43c623
- **287.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5756; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1abc216ef9d54c83b7ef66759052ae9f
- **288.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8fef8c89cad84392bbf96c9c20abebbd
- **288.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5768; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 10e07a0ce5f14bda87d362a5cf8198a2
- **288.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 662cbbd15002472fa6669f993ba39159
- **288.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 901f636b4007418084d8ea253fb60309
- **289.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5780; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e08e751e7575433b824191fcf39c9729
- **289.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0ba8965a16047e0a2198f75ac1524cb
- **289.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5792; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 76998e2a77f74384896e8714ccdc3cf2
- **289.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 07725010e0c94cf181539a1373f55aef
- **289.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d1243e5429d04bf1a31927de24f9d481
- **290.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5804; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 10a37102c8474acc8e9474ff3353eaf3
- **290.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 985234a7e7194b1f81384aed91dd44c4
- **290.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5816; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 329db5a3544c488a896d97b962dd5258
- **291.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 59ab94d08fe84aa0b6f344cf8df32969
- **291.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2463e883af64ee29f46a0d34b54cbb7
- **291.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5828; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 790cb1bb6ca14d90b9a731da32079e1b
- **291.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b5499b2c8444c48851cb88ce1ff79bb
- **292.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5840; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: e6918b5c47e24184acd9bb455fdd629d
- **292.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8281392dca184080bc9f5571c8dd5742
- **292.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7106f350dcce4ab0811fab98f13b24a4
- **292.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3eb7bb5fa85743e6835c41c2297c51f4
- **292.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af14edfa9bbd427fb6ce39c9045bfe44
- **293.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5864; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a435f59901aa43e796a35411ebfdd764
- **293.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c28c7ddeb28a4d359c48420daeb49f84
- **293.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b9221b5945a47db8bf1a1e9cd40bf89
- **293.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5876; action={"params": {}, "tool": "skip"}; visual=unclear; refs: baff7ff880c54e3bbc92da2ad85b35c9
- **294.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0aeb6f52e62b4d39abf7276b91c4d0cc
- **294.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5888; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 43450cc5d3d2481ebf94dc4991133145
- **294.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7a9985f750624894903443b9d3478e6b
- **294.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0fbd79eaeb17483496943796c959cf35
- **295.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5900; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 04538eab8b53443b88f710bf95fd5756
- **295.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0815c8dea744acdbdce92c9d682482b
- **295.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5912; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f4a72254d92f4c46b08429e803a42a96
- **295.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f9bca638e6964a5f9fded73613ed7dbd
- **295.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ac1cb8bc3bf476ca07eb799328b15c6
- **296.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fec474d000df478eb065cd514a720d46
- **296.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: abb7a81523874a02bc30e5afd9e33947
- **296.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5936; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e505cb9cd6ec4470bc8eec8cf0470c8e
- **297.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1bccd9fcf3904ab2b9849635cc9f6003
- **297.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4fb95d97b6d84b1fb3262532263158cf
- **297.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86a0fcebbf144686868ff0e1ca079c12
- **297.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c77df7fd38d442e48f8c6a37bafa1074
- **298.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5960; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b36acc94679445e5ad5378424801cb8e
- **298.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 43f30d932e904589af6c5af4067fce65
- **298.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee93c8e5eaa74c799ff9a6fd3625fe6d
- **298.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5972; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63590fbd6d4e49f9962ac6dc0076d34a
- **298.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 664771c667974aaebb4a7f8a6f4c915a
- **299.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5984; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 3dc62f0c95034358be0734942d8b0043
- **299.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9a7d3dad97394297966dde7e57a3666e
- **299.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f737ab089fa041f2a3c6eac812781dff
- **299.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d461635a93fb42d7aaa05575d530c349
- **301.14s | G4** Inputs released during interruption; refs: 95180d5795664a6781d0ef079bd2b422

### blarglike — 20261229T075407Z_r01_02_blarglike_blarglike

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 41887d9fd4064d6486008b36dbfe01b7
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c7d7999377d141d4b51c0c2877809104
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9df1996e754420d9bf27ef8655bde04
- **0.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:8; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b8131db2b51148a38f10e1f4ff94dc88
- **0.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aafd0ef412db48c5bfa42eab93ec3efa
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d42714f8b24c42e2be0f1b7a4bf3fb05
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 926be88bdff3492c9d6088be6c18fd78
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cab5baab6aae43929e1b090c942b64cd
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a71b4113c8ce4f0b928910b4a3347c2f
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 127c78a1c55e452b944bd2af85071f8d
- **1.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 08f899c529974191b4c6a5c1c2abac13
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:24; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8777f8c27a54474392f1c5b190795f89
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 09bfb245e2814cd393cea8f91ae7388a
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7fb5727803a743f1be76abca3fd625c5
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce0cbfda78f14c27acaa3360a41618a4
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3e86f6ab6f6746dba4d325f55028bbaf
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34a1d0469d994dc2a342cfcad625f231
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dfe975ad31614013a62bdc2f252e6cba
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9af5a7513abe4b229f3d444571746a1d
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:40; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0f87a1252674925868d666c3f00efe8
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b6a2eeeada34b708432ab4b54cda1dd
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ae8aeb3175f34866bf3eea03699845cd
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57528fbabe2048a7ac213ee8c11be851
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 540c3141bff949bf826b1dcb64168681
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e1c8e26e2b347169c492ef9bb6f3344
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 9b67306c746742a4bd643156b0e461a6
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9596ed72ebbf45ebafc621858cfa9626
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f6257cab2fb1490d9d50f760cd17219f
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41190a282c8b47c6a11fa0b68f7b2103
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f81d0a0a9445448a8efb3c29f3b3db80
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 34dc18218a6341cf8d4b7a4fb21d2601
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e1f6964c0ea04054b34ff29405eb2d25
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40e3b6110718420ea5a6f683c10ac1d6
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f485c4772dda4f7580ddb204d45b8f3c
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40af269019ce4e2e9df62f91fb37a140
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7bdcd1d9eea4cc2ade005914cc426a2
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c0695754bb54f48ad80f8a0c7b2aab6
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 026f2fa5a95e442dbfbf29be661c3cef
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2069c0f29bd747e1897f9d1341356272
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9b408fb5538f4fcc909f3572a72a22e7
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d71b0748aa164f65a5e2710a91367020
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 38fc8e316c8746429c4bf4ae7993b53c
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff5a6f574dad4b5ba8655d19c01449ce
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 077d7fe08f44464e9dd9046d04e3b445
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f257fdbc41b4cf0a71c4b1bf2a1d0c7
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ec9cde32a272495488ce42ba3d886831
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 609a96578f8b41fe8ba40fc93670b33b
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef20951fa7914ccda0f04b624a456cd3
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 00a44eab464f4c528f45155598fe9921
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 103c61c2979245ff969f9a66bc97b89b
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7555758d6e4c44f297544b795b1ab9fe
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 035f37125e184ae08a8636001ca267f4
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b364b6affa147629fd4e1f62f365b7f
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 51ebda2b93b74990b05c08543dd52f76
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 814d2ce67db44ca5a250f98d42e28f68
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d58d5e7296a64e309a307a608e3d492b
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e880d85548e74deda17ad175e64c97df
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 6a8d6a88d5824cf39c142eb7231ddb76
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7bc743ba2c7f4050b54162174c22db20
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4ef52e1058b844ed8353a1268825b983
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a20a8f4b1b44d71b9a410a031119f9e
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c2f1481d3eda4c01ac42336529e950b8
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cfe29a691c784e80af7ca2af21be2551
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09b3354ddb334ec0ad6e22c8db37d7ee
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 42748d34b2424684b854c1b5238ab6c9
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5434247a8561489b8917fecbd8e6642b
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3993535777f94549a6a8372685e4ee83
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fd8a3b7a58594e27906cf27460dfd229
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6cc77fbcb01d4a4e9e1c5692ec36105f
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6ce1674a09e94f35b877bffc496edc14
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 295e9169915d439188d134b8b6a0f80a
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 778f2da4603c4772a3365b801e27f6e2
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e500efb8733e4c8697b982af14895b2d
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: dd03edc565c64c45a86e0890c1d66fc5
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03a695d73b6248d6b70d11e19466585b
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1fb1c4e7e26c49aabaeb727b0133c6cc
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 802be83616b94168b85f67590049ba90
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 465f717fc6804275b0d4b450042d68c4
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1cd298cc54654c6bb9a69f0391d82151
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31435c70847b423bbb25c9ddd8930df2
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 954e933a7230449cbb2e9a284d020c61
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 88c218c88fec489781e373482aadaaaa
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6751088420b6435aac34582b47ad14a7
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e444a9a6d7b140ecb2df6c6ae2a06cc3
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 935624fb7b8945629382657aab1fbb51
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1c183877efc24d4eaffe3351a7a02c4e
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 427c36b3b42f46deb803cafb90102025
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c2dce511a6f64b818154d43386292834
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f66fe46ca3164d34a8ba27a450b034e1
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: e1c6657e852f47b9ab1d61f5d7c6338a
- **9.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8859cc57439a4e1184497436b9597a66
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ce316de592d4b07921a4bc45b19462b
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1f3b59322234fc78fab327d84412f91
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4682c5d0aa384665a4c5039c51dafca9
- **9.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee033d0e912c457a97ea56a8ecb1cc45
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c8df4ca3f3144d818b2da48f2e73fff4
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de0a30af26c74aa886a6ae901f1c80b0
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9f0acec60fb348c59293fd4e79713f17
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 937e9cfa144b46d8a590b8901f0d514d
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71e6d678c3114aaebbcd0eba50a0751d
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0303b3f16bf54548b64951f19b9f3e04
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2edb3984b2cd4926930304f7f42bf576
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 31f3eccb8fde4456b4d7441b3af1dcc8
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 117400c081c8472bb45a09bf20c85487
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a8feba1f37a46c8b06283db48a299f5
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 0b2d3ae9b8ed4dc3a8cd27f26a313502
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 403b4a233aa0497eba76eeafe2005b89
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 62cefa5ae4f9426a9e79ef8caae9b082
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 67247856d8f84d57b25c3d1b7824fdaf
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ef7b21a2909d4973b493044cb67b187c
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 423b3ea1fe2c44c79a9f578c799b94f6
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7972af94e34d41d39254b40c363433ed
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6d36f212b09474aba1b339c32fe0f67
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fa5ee402b6d34c2db0bbd462e0841c6a
- **11.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7aec78674f449d7813ed3adfaa33b3d
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 860de416deca4dca9db083c91ac5dff0
- **11.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b8a3e3199e346a08b450d9377677d11
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5534d9868dab41b3bf997446ffb9dc22
- **12.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51a0183d14924cc0b3620b907caf48f0
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a79d1dd67b994c998feeaced836edf21
- **12.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffae13d8bc1449c8afa53639d9e39b45
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a0ed182d89d6419291cbc238bb6680d2
- **12.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d95c0dd09f7f47aa9f79f67ca3ead258
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6b7590a3f034456b993e1093cc04f17
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 457895f1c0324436be5b3704091dc613
- **12.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5b9b1b0f6ef145df8c5d9e1984fd2981
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e223ecd0ffd9466ba589057041b5b913
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84b5ee0176984bfb9487e4165c3c8b5f
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c9a15975bcbe479398c2b2c68d5bc40a
- **13.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9d56e826dd1d485d95f22c88d7736e57
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5eeeb4c041b140b79762502897ffc115
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 234ec5e1474a411bb1d1670d9a422840
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0088616fb598428dada509a0ce477cdd
- **13.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0a13075e45294766930a8c1e27c26b3c
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a6f7a80e7a264fc4b735939eea5abf79
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: abf5adeb51cb4f389052a03bd3d9ba11
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 98a23ecf13fd4efda5cab7bd67ae43eb
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 605a629053c14908bdb0cd9afea58bda
- **14.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 05b8981ad4174746b53f304f7a98b759
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc5500d5bdbc477590ebd5211e838be2
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 977cbd335c034f40a7bed3e39ef4e85d
- **14.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1fca21c6885a4fe59413c152da04d4b7
- **14.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f1f7d9f3aba4105a79f4eccd5196e22
- **14.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a44cda7d6c941a887771b516253f524
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35d5798d85d24d0096490cb35cd3e22d
- **14.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 83586e2858db40c4bff320104207d489
- **14.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c440ada48144938bf55f177620a2b61
- **14.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34c383fedf1446e5a08f4823c7f05af7
- **15.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cf93f509432e41e793f26bbf93c36b51
- **15.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cefe3377464345bb98866f640f0b9226
- **15.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f028ee0ad094017bcdd8240601a4b91
- **15.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8401444970434303b42f15827e9f0736
- **15.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4783e4e211004c2d91cf1ba76cdb1d69
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: e57ceed77bdc4898819323811d74f47e
- **15.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51ee8dfe2373470eab63c40025c471cf
- **17.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ccf0db35ce23416ab7b3685203af820c
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c48e9fa8722445891cba4adbff81ab8
- **20.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 629eed4fa64341ad97c0ef8af1d439b9
- **20.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 47c42309fc48419cbef35d304b4c2963
- **20.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 184d3e41a51748be8bfdc0eb9f6a4756
- **22.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 64c1c6c65c5f49d4851e4fc789a55dac
- **22.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bfa1f25a89ef457990d445460789acb6
- **24.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5a32a05f62bb41c1adbb537273aa66a3
- **24.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 89f852e57bbf492f815f4b6d7b5d8bca
- **26.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4daf6cdc5e9549e1a46f7acf8b0753a3
- **27.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d2b19d673eaf4eb2b814a0c9732b32ae
- **29.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; repeated 2 times through 32.0s; refs: 9421b76633e34df59fbc8ad0c040cada, 1c14f12f299040079d575a77e29230a3
- **30.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b22863a17d234b0e9bb152faf03d70a6
- **32.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9da3ebe019944a9fb81c916e82787937
- **34.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d1d1f1ffd3954a979c7b392d1f09f485
- **34.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2480cdadc86847cfa7807ddfc3eb6852
- **37.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cbd5cb15d02c4a599a61f3ee448d7e87
- **37.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e6a5d05425e94bb993a9852258a556dd
- **39.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2f7361d4744b46b0a2c6a6e419f683de
- **39.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: dcf20e95d9b14fdbb3a6ca0ed1552eb5
- **41.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 910ea83794614b019c407768563b4d13
- **42.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0c720cf546df422ca8cd8c67763360ac
- **44.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:888; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 524c877b85ff4768aa3d4a3b8aef16b8
- **44.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d9928832642d4eeb9a3578a39cee2659
- **47.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0c81de95dbcc4ecc82f2a75228fc69e9
- **47.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9f2204bfd0bd459781e9e53772ed779c
- **49.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c73629e166994ddb83cfaa57011dd800
- **49.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6b78f7a1149b4d869df40f45b028c0aa
- **51.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7b9475908b51437fb2250a755eb972a6
- **52.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 477ba869d77d4ee498db57f581e94338
- **54.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1080; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7b37d9be828040808331f9594ae5aa8c
- **54.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2ca1715a8ffd438bbda4ed307c659b4d
- **56.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 401ed18513b24c20b9acf22a309406ce
- **57.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cbe3e62266824d17887ddc63108110b6
- **59.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c26d3e98fdc64fe3a30c9f0ea8ccaa43
- **59.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d517048c8faa4dcfbf53f505e2570d03
- **62.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1240; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bafbe08266fc411783e75bd856e299d0
- **62.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: abb10b0f2f934e88ba621cb56a46f87f
- **62.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1244; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: c7f91c8f0dea452793d914b9ca137e58
- **62.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4d9eea9ca925428b8b4f4dcc2eab5b6e
- **62.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f70b242e610741b187f096be97257343
- **62.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1252; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 5de3603094b347058180137ae6f037c7
- **62.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 55c1f632742048608d0667467e92d4e4
- **62.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca7656eb5f64450789bca42b0958b31c
- **63.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8055c36f67b94df6821bcf06a226dc36
- **63.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3fbc5144c334490fafa10f865b9fb3dc
- **63.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 91753aa8ab7241ceb2eba29d82363470
- **63.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 176d1b1f2126487c8aeef6710ecdc2bb
- **64.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d1f604d955349388c6d53943d88d90f
- **64.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 726b10b0c2a74a459b2e6ca340ab239e
- **65.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f405fce37ef049d298070b803ad9e774
- **65.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3f889a13994444fab2d402a13ec1d239
- **65.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 993b791110b74abcb8c08967f2fd9abd
- **67.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1352; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 69.8s; refs: b1c10835a1c34592b0c3a35860dfaf7e, 2cd363eba5fe450e884aaca26cdb6971
- **67.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca4e6dc4a77f4d8fa59e4269ad625183
- **72.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a3aa81e5baa143e18c2e3914d5efcf81
- **72.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 73031669183f4ed2aa0d0416605a4de8
- **72.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c0b7018969341fb9d403d2361ebfa0e
- **74.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1496; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0e8287dafb0740219869f505d635a514
- **75.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5165879cdf1c4333bce806b4934a8996
- **77.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f7883782363341f1bd83b98ed22a688f
- **77.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a8c4cfad22f147ffb80cdca874e51289
- **79.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b57170d888dc4e38856ebb21cb0a05d0
- **80.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b40e8d7c5fb44f519362ccdf83736763
- **82.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 873b4ef73f8049048582228571497a7b
- **82.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f06370c409664e55ad67f1cdad7ed86d
- **84.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1696; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 79ff935c75ee4802a4cf4cbb74a1d7d0
- **85.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a8978b3579d74fb4bbf3dc9e9175b263
- **87.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: da48bfd1d44e4511adc783e1cc795fc4
- **87.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cd3a3863cb0c480aa5791e84157aaf81
- **90.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1800; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 92.4s; refs: ee6cc8b967554c75b6cc26894644eae2, a9d6536490294cb5b9ccffc081975d2d
- **90.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8738de5828084a63a949f840c248adfd
- **92.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ce0a8a8941724d25af5736fd1ac9cecd
- **95.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:1900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; repeated 2 times through 97.2s; refs: d9f2a773a1364041aa0a844392797f6a, 407acd73106245169604d063cfcd0ef6
- **95.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2c90aa407a064f629a6d37f068085f36
- **97.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: acb73e92ce0b41d4821108d5cb754616
- **100.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2000; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8d6e0c1cbf8d42baa00afb22e478322b
- **100.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 10f183024f6e411eb581803f97666840
- **102.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f5836d6dc54c4686aca946af63fc8903
- **102.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2f94d3d4104b45b8a20161deba6d9963
- **105.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: eed72684a42849988cfdf8293f115d1b
- **105.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6f9be08a117740f493965a693f857237
- **107.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; repeated 2 times through 110.4s; refs: a019853438964f8bab54f0cd704ca65d, 98869a3c60174c6bb41ac781d39e2444
- **107.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 30a36eb629f549e2ab877b40db7c6c75
- **110.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0f7af33c3e7e43cb836e9f3e5646b9ac
- **112.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2d5f97ca002b49bf93c979336757fa23
- **113.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7120055cc3d84a909858812ea8d28875
- **115.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 72bbb342fe0e4751928b2926333cb089
- **115.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 506d000d068c4a6a8d148c520022629a
- **118.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2360; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2f074d62aeda45f7a5fcb3d1ca22df23
- **118.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ebfad6b04b304af796d5087862fe7e9f
- **120.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2408; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b6141e5e5f8e4dac8d95831fadf86d8c
- **120.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7cb6c8b6c18243eaad22f4662ec1d54a
- **123.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 247ae7761bdc4ecbb9d9609e9eb56647
- **123.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 59cbc52e49734276828c0b527f7a49ba
- **125.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2512; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 21bb61ec1493427cb2ec5db556b76d66
- **125.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 604280d7e3354c81bc0b320324be990f
- **128.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2568; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 24ae0e3e813f47b3b8f6afb998b7784c
- **128.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: dbc8db2167ce4ff2802dd9d5b91e861c
- **130.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f8a413c95deb4fe88bda5b3fb307bc9e
- **130.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0d0f212a68664077bc508ea5da4ee84f
- **133.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 70646b37dd4047c9b29e3f00c235829e
- **133.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 10eac683922149088eca023b8d44ed82
- **135.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 33d7ca1568144150a2659798d0736151
- **136.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 54d967bdd48841d08a9664160381aa06
- **138.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2776; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ecd2bcf80b514cb28b91434677994aa9
- **139.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a6e956f39f4a4511aacb2961c9b1eb93
- **141.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2824; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8713e71a9704402793bc402b25718537
- **141.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a9e9fa8e4fcf4db19fec05d2f64d9f91
- **143.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 6834d850e41044a48cb29aea2946864e
- **144.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9975808356704e86be024da8dd44413b
- **146.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2928; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dd255ec96b20440f829c0fa21ff98461
- **146.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 342fb75764324e0ebeead8bdd9ce6c12
- **149.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:2984; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c0b3b1c4f2b146e1827568e8ad09ebc4
- **149.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b5d8c9d09a03430f8b5e62a0398ae4a7
- **151.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3028; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8052ff5ea8474f33944dadc6e8c04713
- **151.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 48f5d844c9784a7f9ebabe8612f8b336
- **154.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3080; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 95c342ecb834469eab3a80825aaa239e
- **154.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6611888f0d4042a5adc780f3d90368c0
- **156.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dcd5f56864ff4cf9aeb5a139fb4862a0
- **156.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b86d7dd98b3d4e0a9817ecfb33531dff
- **159.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 80182a1f69cb44afa74a1d9456e74b17
- **159.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a5ebfdf2f02e4a1cb24734dcac8a38e6
- **162.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3240; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 9906e3aa5a6f40cdab8529ddda98a41c
- **162.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 74a76c4d9ed34966ab390acb390412e4
- **164.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3288; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: abe83ed1353b45ff9f0353a72f6e5ddc
- **164.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 123fe15dd80a459aae00543211d13a15
- **167.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9453af073a9d4a689a9599aab8d92798
- **167.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6961282a53a54b23974caae32feaf139
- **170.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3400; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 229d17ae07e64ad7aaa209d8fa052cfc
- **170.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0308d18bc0a94704a7dd6b7fc1e09c54
- **172.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 4103bb8e1db24e22aad6a0137eb95faa
- **172.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5bae21e9e4f04a20aa9575d6e27eb023
- **175.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3504; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b3bc24cdb3484bec903f33ab6add14c3
- **175.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 97753f319f7441ef87d1c89df152c1e6
- **177.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 906935a68d0c425c861b5e011bf0e6b2
- **178.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e49d0d1a4b1b4594a2557d5f1b189678
- **180.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3616; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 5a06fcaba90d4751ba4273dfaabfe79a
- **181.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 30438b886d8b408f8377814548d5f397
- **183.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bfb11937a871401e89c2fd154054b970
- **183.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 73a4c78e2488432193786c907422d648
- **186.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3720; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3ac532ed98ba4f66b615e530c5b6a1a9
- **186.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 99971d244f1c4abe936d64a14e494791
- **188.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3776; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7f33fd6498134a86b622f442f5dd4d69
- **189.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 27af135730ad4ba6b14fe277c9f187e3
- **191.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: ca13bc6d3bb34820869d710dc414c0bf
- **191.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6394e05a41cd4657aab08e3970a353f3
- **193.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 18e08923d57a4cb48a7be4c57fe1920e
- **194.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: babc43d39ef843c5b669371e7c9031d0
- **196.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b9e66c75a6764ebbafc6b0bb2e18c516
- **196.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ca4a91236c1748c4bc5aba3c5bd2f2bd
- **199.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:3988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a48f0bf7360843c79455c54baec4f6b0
- **199.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c9abace1cc9c41de8562d6f59c22c461
- **200.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4004; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 226cf75d53c04fd2a924e9f02245e21f
- **200.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d8af18ee4ebb4646b018a5ffa1b4024b
- **200.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c037b6524cca45b4bbb0c2aaa99ee72b
- **200.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4012; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 7d3cd6b49b5b4dbf9d4550c62af6a445
- **200.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2365e0ceaf56425587b4dc5db3f63ed3
- **200.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13d612e4040647c6a47cf1d4ef6f19bd
- **201.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6106aaeb9ab64d80a0ce40b976c667b5
- **201.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ae844727d99c42ecbcb775b9c33dfce8
- **202.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 698886c1d68545baab602b92251f3137
- **202.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c04808593884623a91e5ba009502245
- **202.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 68daefef7635463fa5b63bc42be71a89
- **202.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 052248872948424bb9f0f0d4f0bffec5
- **203.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0e46af9d9ccc42bd88424a9d689191ad
- **203.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c5d024d9a48c46b1b23be6362d0c4f30
- **203.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1cc40256136d48cdb290fdeafca67d32
- **205.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9f74ca903a4041fcad7a4b4102bbcea2
- **206.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74636d53a492473797f18f1672a30b41
- **208.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 1d8d5a920d79468f8bef8d84d008f109
- **208.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 182f972d44a144078eec1f38bbf992fa
- **208.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 08b1f59bff8542e09f40ebd096147ac6
- **210.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4216; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b6a34aaceab3494dbd9feb85e6c3f071
- **211.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2f2c0c9022a945e0a36ce5c60bb814d5
- **213.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 78f66aa75c4b4563ab0ac2a715b231d1
- **213.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: deb6bbaa026b45d4830d7d02babe5add
- **216.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 595316f13f7e41308ac0930ed60837fc
- **216.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a70fa12ee75944b5a964ce234e7f94b1
- **218.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: c63667e78e544b75a788f16247137f23
- **218.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 436d7d2e5745483b9a14093f8da11d45
- **221.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 223.6s; refs: 0c539c47fcfd43efa3ee9ba7cff17674, a44e6fb0dbe644e28987b24333e818a6
- **221.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: eb861ebdf6b049cfac06384346bd3930
- **223.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b9520e012f884e91879bfd4a082fd41b
- **226.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 4 times through 233.4s; refs: a4ebaf811fa44e5aa01e7d4b1c28a2d9, 66e46c5b3b40456e9de5c2fdf0a44c23, 2bfc5dda8b954e99a1802d7720a180c3, +1 trace refs
- **226.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 39e0409a387646adb78a561859cca90d
- **228.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 875cc2469d254d29ba9c44a1f31f43ce
- **231.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c983b919c90b4cc8b4dab79b467e0022
- **233.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9b0b2bf038c7426ea6a96b81b9008e9b
- **236.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4728; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 4 times through 243.6s; refs: 075bb3142d294eb2a661b06e793d2c4d, ef9178b85b3e4fd2be43dee26f4b21c6, 327d3b99af4d4342a11c67895b6d01e1, +1 trace refs
- **236.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ac695d67a45247898709f3eb60bc30d8
- **239.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 08c1c5354cac45e5b6c2ebe71f0dcad3
- **241.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2a8a8fded0d845e8a36c892876b29895
- **243.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fc5551496ef540c6b4863904e276025f
- **246.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 249.0s; refs: 54c6541f21314e9f8647590fc62e0465, 2207c66307374a4ab06975380e12e6dd
- **246.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7130d6fa740449f2b0ce479f325f7fcc
- **249.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b1329534821b41dd952d38784b46ffb8
- **251.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 254.0s; refs: 087b775361844dc2a7a84eec476919d0, d09d181751eb4256a3e570a1e9027d0a
- **252.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5340e66ac2974a0698197ade149e9abc
- **254.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 675115ad86ac4c79b2089c532676eb81
- **256.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1be3c580a9324de180f58971fa10f7a1
- **257.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cfa07fb6c4be433d93254db701f5261e
- **259.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fe273ccbcb0945588cb1ecf319a090d8
- **259.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 556d46335ae8446fbd4ac5f682237b12
- **261.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a93d80a7207646dbb5068e2d552d4e2d
- **262.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 62b3c354615141408d1e8a3d8359e2b8
- **264.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5280; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a361a47e42f7437eba81b59359ca7a23
- **264.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ee227916e1d14e07b73eaf74652dface
- **267.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 269.2s; refs: 240e03f3b18e419d96f704d4964a5953, 875aa3384181490ea45a67f806e44c7d
- **267.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bb21435c221947f3ab131b89737a0846
- **269.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9f3bc3ca1eeb48dd83ce21c036644f83
- **271.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 274.2s; refs: c0345b4e0a4c4d0ab46a47ba87fc791b, d596a78b801e4b06bfdd21d6d7024d43
- **272.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 20414928f78742aa8d846064d76e3240
- **274.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 29ab8ac110d041cea6cef24cdb78bc1e
- **277.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5544; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 170ebdaea6a243759df821890f9bc472
- **277.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9f79922ac3f9422e9b523669a0885480
- **279.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5592; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 57dcc3f6956c4172bee340a7569311f0
- **279.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6ecc9d4546c94996a8ed982f2f295951
- **282.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3a8d94827fb548b9a32ee3e58e3e2e0c
- **282.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3c393c538ada4deeb8b46b503120b0be
- **284.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 62bdf294652f4f0f8f9686512efddafe
- **284.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 599889d5b05c46998d385ec4db6fc478
- **287.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5752; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: abc66e6fd035433d8b2e887469aa8c45
- **287.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fa360bc4b465478681f663320be49869
- **290.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5800; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4baaf4828a18423dba76c1962728367d
- **290.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 63e84513934e44bdaba0e66a4bee086f
- **292.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5856; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 295.2s; refs: cb64cff6bc824ec8af3afc8f1646bd0e, d34fb4268a6d4aa6a458ef204023e6b9
- **293.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: aae5c38ab79a4b4eb8addaf9c5e9e427
- **295.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f671e73f0c9c4e7a89c0b696124a9835
- **298.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:5964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e78e7ba242f44a22872b1a5485c77724
- **298.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 48ae81337b48405fb8a849576b25c602
- **402.60s | G4** Inputs released during interruption; refs: 275e7883f92d4c6e8c7a35e44db64f78

### cavebots — 20261229T075407Z_r01_03_cavebots_cavebots

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 97de7a94eb364d4faaa28098e86f8d81
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1818cede9bd44661a19dc2196978a726
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4a9d67e19a947779c9b1f6fd03144db
- **0.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:8; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 007d16ec94464b22b67a6cf5068fc86f
- **0.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d96549ecd874edca367e5bef3ffe8ff
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6ab7c17573034deb94a2f3bbdfe11b0b
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 496349b14c4b4311ace07f605bff3c4f
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5fe66416cc974b37a0ec57cae9c08f24
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 024b0ad3739d44e2823cef26927d87e8
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 03c60a06ba23478e8b72994e5b32729e
- **1.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62471c70f8a54a8287c7dd51a40a363e
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:24; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ab5974611f24027bad4e3eede7bd28a
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3ff36ecf0eed407caf42e6a5efede35b
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 261843156079447f95c23af14b8f732c
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 64ab5b728509459bb7fcaf376521c257
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dd243e6d2f2245489fb84e6316d0ce6e
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 607381d954aa4f3095d82ce5e44521ef
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 04e35955ccc545e7af2f1deadc78a041
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11d37451b01f46dba5a08363fdf6b6fb
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:40; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75607c5cfc8d46049dc861aefc060403
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 82c18b902ee941ad8b0ee9458b649e12
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 54ca59eceb734caa908bed0f5fd11f29
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03de1bdfed244913a1e018c3f29b1a0e
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c6408c3b62c945bcab2f5a5174f77d21
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9150215ff75d497b85c91c61caafaf8f
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: ea3db83624c84652ba8e48f7b4b3f510
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 720bbfa1271649ff9b98646050f2dfa7
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d5067991cf07483c8328ad51c4b09fb7
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a5a4dc19fa04abaafd8a1433ae68463
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 1568b77a59db491581a671b88790a71e
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a32bba2e0ad4c4b8011aa5d869b3af9
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8851d79f86da476fab13c4115f5cc4f2
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da09b2c9be82437d8952c2ba0bc05c00
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a1de4590337e4d789b94edaf7e54cb9b
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6968dc65c5cf4be8a7684d79ac2caf87
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f45af95e04245b2a3fc90f72f2e9f75
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 682552afea9c4325bd8ccc02c90f50ef
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: b6f0478ca4fd4677bd724938c4775208
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db680bf4c8e1433192db4fe73fbdc8d8
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ec84d2a841b499094ef57ca6b328bc9
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 11b7fad3425f4f27b560adf77c0f6135
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 31368a03c7ab4ae68a55fd0ce1fb3221
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ac2caa1040341549bbf8107b981cdd7
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f99edd9e7c14503927b05ecfdcdf540
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e90e2cf94fc465c8964a7d9734f457a
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "w"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 65baa231260e4efdbd2549cd53a3f0d6
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 406bc62a065040759b5b77cf44eba9cf
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 16c7029d722c4b2d948b8681784747f2
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba46f030132f4c46a4b2687fb0c13660
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 0c7260415b9b42e1ab93a44fedc387a1
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f8ad8bd646e4f489e998eee451595e7
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 330f4078bf6448d494eb5960f1f791fb
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee6d245725f5476ca730a966eaca8493
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "w"]}, {"buttons": [], "duration_ms": 0; visual=unclear; refs: 10850c202b164335847cebe48f826234
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce9000539ca54c909fabb21c3c6e7782
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c5b2bb484ae4ff6b7b39bdb29f63360
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ac51a5a62d744eab3496c7b628d33db
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:116; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 180, "y2": 180}, "tool": "drag"}; visual=unclear; refs: 10b61ab20e464568b3043210e7ed6e2c
- **6.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 180}; refs: 7e0dacbd125e40c9a6d28fb1c34329ad
- **6.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 8afca7025ec840cd9e46b8e48d1b2b9a
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:120; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 7.2s; refs: 99da91c949414d2db3de5c99f16ff8ae, 4a2fb31a3f6c4461a007f6fd7ad7c981, df05f101401f45a48e5e37ba939adc13, +4 trace refs
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12040d96e5724cbcb9786710275bbec1
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:148; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: 422cf0eaff0d4932ba9aff2a0a6a98ab
- **7.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 360}; refs: 5bf6dc29f3dc4d62a04a41f99732232b
- **7.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: e0e38f3247624989bbae8f5b21e1b760
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:152; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 8.8s; refs: 4d273bb4c34344ca957e88d198138839, 5bd5dcb8fec8495a92914fe3982aa441, 8f540147fc3d4a3a910d6c62d9d345e1, +4 trace refs
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 54febe894a744ff7a529747e3e7af3a0
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:180; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: d645a5aa85ec41fe80e6bb68e806f8e8
- **9.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 540}; refs: fc36b37364e64536b9e1e7613d4b121f
- **9.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: e33f5b9de612497fa125818c11233e97
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:184; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 10.4s; refs: 3208dc861b0f41249863e94d1160a0fb, 892a80febf764635ae73ae9c5e1644c6, 917fe601ee60401ca6521406b059e4db, +4 trace refs
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a559d0925bb848d4aba275cb8a5bf80a
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:212; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; refs: c6a5dc4da1c1497a984339e387d9bc31
- **10.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 562}; refs: 36f1685b9321482e81177e4fbc246b38
- **10.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 1d7f71bb31a64088a262e712d90e707e
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:216; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 12.0s; refs: 1c26365131e147808a2db917ad159058, 67539e9553ba4bc98d71002966674199, 0e715864aac7474b8d912b897389f733, +4 trace refs
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1eeac03a5f04457a9919ebf22e052083
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:244; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 720, "y2": 720}, "tool": "drag"}; visual=unclear; refs: 9cfcfb70669c4c23823e2ead57f7c55b
- **12.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 720}; refs: e85d767cdb834ae8b77c73c6c8bb09c2
- **12.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: d08caf7a2fe7420986b3c113522db032
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:248; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 13.6s; refs: 48f71f8c23424ab795c90c27a9fdb574, b26482a8de494e6fa21670bbf2ade29e, 9d03df5eb4d84f77acd6d7d89ceb1414, +4 trace refs
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71cfb218fdc14110a34d1624e87123b3
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:276; action={"params": {"button": "left", "hold_ms": 200, "x": 400, "x2": 400, "y": 180, "y2": 180}, "tool": "drag"}; visual=unclear; refs: 08743a0a31f14b9399c9c3a60e62dea6
- **14.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 400, "y": 180}; refs: b7dbbfbdf83f44ac9cf15dd6e0128ff7
- **14.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: f1df11472e454ce6990035108b3864a2
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:280; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 15.2s; refs: 4555a9f6dd8540378a824d9cd635b7c7, 80dd2346a82d42809c1838a917ae5f27, ef2b6a8f29b14938abbdfa9bcafa0842, +4 trace refs
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24e9d86c84db4dd197b2a71371013e37
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:308; action={"params": {"button": "left", "hold_ms": 200, "x": 400, "x2": 400, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: 256e49cd98554e1dac08fa248e250914
- **15.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 400, "y": 360}; refs: 1a82e885281142fea2b3481af768885a
- **15.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 4c95bd7dadec4fada41317fc7d036602
- **15.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:312; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 16.8s; refs: b5f089657d0945e59a3fd0d5acfcad15, 8f479197cff34eabbbc8cd814cf642b2, a7fb1328dfb74c40bda94fc1a9aacf6d, +4 trace refs
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dfc59181e1d84b829c7b9f366ee6ad88
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:340; action={"params": {"button": "left", "hold_ms": 200, "x": 400, "x2": 400, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: d1ff92789bf0473ca42b6440a007ab16
- **17.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 400, "y": 540}; refs: 19602d4b11bd48caba336496c36c98b7
- **17.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 65146a2e083f486ead84173084b81958
- **17.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:352; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 18.8s; refs: 108fbcd54afd437b902948feaa2995f1, eb2901ce2f9a49e38d110833dfe403e4, 17edecbbcd5640b3a2e029f17269564a
- **17.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 539b7d32a6c044e1aa9e2a0602b878ca
- **19.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0ca4c9f960e54dd2bddd3ec0ae608aa8
- **19.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1dafb41bce024fd5b1c4065f3aa0077e
- **19.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc7f3d5ae3fb4bc28d09a510c8c0afd8
- **20.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d52c68b3910a419997580c4dc4670ac3
- **20.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ef0acfb073840079d7ca9ea9f5ea5af
- **20.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 58718bc8715544b09026790f20f147f4
- **20.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4a9725bace0949f2b95592525bbed473
- **20.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9710970826b04e5385acf98e3aabd732
- **21.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0bc78f7641f249e5b59d73278451b9f8
- **21.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d90f62b34a347c9850ff7dcea947f40
- **21.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 05a4261013ad46d8baf3c9698dbde215
- **22.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a2f8ca6398854a0f991acb6c3403bc5f
- **22.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a7c2cf6ff3d4748b6a8db93b290e366
- **22.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a65887df1956495c99f14aea92fa498a
- **22.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac043e0e8dd14b0c8d2a570e957f5c9a
- **23.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 25a64f7974c743188289c70f15f104ae
- **23.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 356f7c26625546f8af5f57d5848ed59f
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 053efa22ec2644a3a89734f2dd0bf423
- **23.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e2e3b3182f904ce99bf73eef26b4d09a
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c26c2ae0b06404c879863630249bf40
- **24.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 6e6ed3a87af845d6b62f8223cfb17fd3
- **24.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 13c25f280c8f4795840fe7782caa9511
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2510b87edca44e485f4d1322503bc32
- **24.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e5daab4635bc4a61a9d27625cae7a902
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c58b682d06949adb3a3efdd68064787
- **25.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 26057ba1959d4ab5b558cf0f2c130d0b
- **25.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a87be75b67d441238ec358ea09690209
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 99f9c6a76ea74449ba29cc7fc1789406
- **26.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae977d2cd16f4c7bb0df5ee5ce771a8c
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e3a68e254ce4f4294971a0c6670291b
- **26.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 26a29e227def4c1784dd9ccfb4437ed9
- **26.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4384458e8126489e90704f4abae1c618
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fbb1f4dde73447609c27687ff5c1fa0d
- **27.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f55c815af7f3498fb25eb9cee4de9368
- **27.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 566f0296dcbc48b0853bc7d8fd397428
- **27.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 4f22e5ca567f40bebfdbdf636b3f00db
- **28.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1f0c96feea714b7db0528c0d4d70a530
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 574e3d5a39fb4d9f98827a2ab1ea5456
- **28.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3805a5628d7f49718e85aea8d4fca8f2
- **28.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb1f2a1cffac43b497fb6de3a2907efd
- **29.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: e1c8a4cc9f6d49959def8e5322e5aa41
- **29.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fe3f33c832844fd1acea2fb6ae979e61
- **29.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 116e119db9944070904e7aefd6a42927
- **30.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7fb426b69324d9f9c2e3bfabbe3f897
- **30.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 769eb6196aef46f89a4283a4f06256ef
- **30.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 88ba53e47276466ab245fb88f87690b4
- **31.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f4d233c0a406485a9e779bc94df41ccc
- **31.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ad10372996a477a98ce51a977df96e4
- **31.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 85933e02909845c480756290a150db75
- **32.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ec71f08d30742e782e66bf7e510b5cf
- **32.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4d666f4366ab4761a0a4d642f7815807
- **32.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a83ebdec84fa46629f1a3174cc62ea8b
- **32.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7e476af98f84442ae8890499e20347f
- **33.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8259bee5752c4d99aebadbc835e6e1fe
- **33.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12fbc45f84624310ab9be829335f70bf
- **34.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 22961916e2f0487aa462f7db142d896d
- **34.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e125a8923a6140b5a30ba3f3d9d88f2e
- **34.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26a8df1d1e744da5a145fa9b0c792311
- **34.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75c165d9c237405eab04bc075f7b96c2
- **35.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f26e8c007aa94b7286bde2bbf9fd1375
- **35.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: e2a835d3f053498d8ce831306008a9a7
- **36.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5ac0ee44ce17445fb40b2d811bdf9bf6
- **36.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 281c39417bcf4994ac25c2e7b100b412
- **36.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75e889ee665b4236947cd2d9bb80bb0b
- **37.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dee54ff794cd4fe6b68bb9e959d7fc7a
- **37.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:752; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 1c37fc4e9e9143f8b7f9214641a0ccd0
- **37.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0223668ce6cb40f0b65ac4e541e760e4
- **37.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f992810a65fb4cca984d6f9a080d4f84
- **38.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 745e0ebd9d9f41eaa26ac20abc996de7
- **38.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 63556e2ebe074279963bc5f524641960
- **39.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 3532d7d0b3234d2fae3b48b6510dffef
- **39.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7f1ee120ce904f8091906cdc5f285fd8
- **39.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 23d63ca92673483b9b1e3ae19614e967
- **40.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 401dd280dd1548dca609c13b76b1ca08
- **40.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bf0f7e1b57694d7baa35eb2265aad18a
- **40.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 48c7b51f91904d7493a74c5dfbae44ee
- **40.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0f60ef45bfb84ec694e300b7d6d9dc32
- **40.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c76fff98f43242988b2c10bc3d270b36
- **41.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72afbf6a65e34349ab6fd4786b658271
- **41.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0f50d30b07544e9b335f3ab1be0c7a5
- **41.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 617b6e631c964941bc46c14791475268
- **42.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7e6c8ef97e6f452e8d05b9a82971e0b2
- **42.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a1eaa7adc6a49eba523d7ea25ca54e4
- **42.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 37afe4be8e894943b45146be9fb1184c
- **42.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f186b41cd0645b8bb6e913b8c1831f3
- **43.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6e4b871be4f5471081f8999b64b03855
- **43.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bb5dc661483e4c9091cd1ce4fac1f991
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df771da5b4ea4cd3a9e1e3fcaaf1c27d
- **44.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1ec0c42ebca4ff1a0df76d223890528
- **44.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d82b96c71bb42ef8c8d722a155b6b5b
- **45.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f7f5ae41ad8640d1af3c337ec5330295
- **45.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1d1b7a470fcd467896a9b3bcbfa10c3b
- **45.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6512ef4407724a28affd290a32e23399
- **46.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8abae491a4e34ec98fb66b4c2fd56501
- **46.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e4e88d6cb94d42f5bd5d728f240bec10
- **47.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0ec60b24e302452da23d524cf93564b5
- **47.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 156d10130aae4aa68c25d46abe592299
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 872ae8af477a42ccbf6084272419fe6f
- **48.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9ca3b21eb8a4bd3b4196cab43d520bd
- **48.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dff13f30203e449cadf9d151f2ec5dd3
- **49.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 9667f6def8fa43e2bd52133e0ace3ff2
- **49.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0e9b52f2fbfc42c49cfc7662aeb19049
- **49.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f5c774a3bd884fe592a8bab7a681929f
- **50.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f264f574ac9b4a0293b0b859fc349fcc
- **50.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 979bd812e2434a309f006ebccc796604
- **51.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9a022493208349bcbb4d6051c0a2f650
- **52.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 27b49787b43b4210858a30c65f45680f
- **52.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b6f99645ef54889b31f2292b92b4cbb
- **53.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bead1f4ad8f8497696d0ed30b112defa
- **53.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e8fb9e6d21242deaa411482617ef4c2
- **54.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1088; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 2484a6ac2c5a4a19844c5a140723665f
- **54.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 27c0302dddc14eeb86c1eca86427df49
- **54.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf8b73ee7c3a4a988645afb0287263b5
- **55.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ecc59d2290a5436f9d611f3019214670
- **55.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08174a472ad74644853f4fe1aeae8a3f
- **56.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 154ca2c49d3343e58e53bbe4922b707e
- **56.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fb92bf60b44f410a8903dbac3de239c3
- **56.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a82586a3c6254a309c7880516bd0fb0c
- **57.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63a2d66d5b38498f92d557c2eb7f8cdb
- **58.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 22dd723671ed4cce980a014a92a6d175
- **58.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f89ff9520e454d188b199f4a2136288f
- **59.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4c64f3c71eb34725b2c31ae229a401d0
- **59.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c222bb6e5723430dbdf6171a1e8393b0
- **60.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 15ef9e3c04ae43cea31f3447512f0650
- **60.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2a37e2d7d5042c2b43c041d36a91d25
- **61.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 29c069cce5474e8eb0f6f1d87a76e181
- **61.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a00269838dc14b5dbfc2c03d70fc8c55
- **61.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3d8af374557412eb26fa20790cde6e3
- **62.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d525e7bd348411e9d60042119d1ed09
- **62.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e62ef73245ed451989fe0342f9a10c03
- **63.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 47601056ce294a4db4ee97f9d778e56b
- **63.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ae20395a09cb42ccae83ef170fe5ebd0
- **63.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e186be684b44dc0beef27ebf86095a5
- **64.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 28c9989f796e433693cf6bbbc64a88f6
- **64.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e69a6e1c90564bb084b21ac3ee63d6b2
- **65.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e88321d9c98c4f3e987b8f00e34f51a0
- **66.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8b967b222f8c4b40afc38d37750f8db1
- **66.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63da0be89fbd429ea508350d63536a62
- **67.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 952aa056055f41d5b9b1dcea0e3a10c3
- **67.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47cd2f8cae7f45da9b29ff01fcf2527d
- **69.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1384; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2a7a911e308b441cb85f7b778bced55a
- **69.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5ae6bda1ce284f2ba903ba090b20793f
- **69.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cbfc678f91014a648f64bbc631bbf00d
- **70.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1416; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 7a26655ed2d14fc0aa420879024e1d2a
- **71.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: aeb1bc720ba449739d80b73e50657f6a
- **72.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 3ef4a9be12214d43b820e8aed69f789f
- **72.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ee12643130254586bbd5ff003cacc874
- **73.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 662b18137ab1439e8b0fb595e97ce49c
- **73.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d4a4ffcd5bd4bd28bdabfa13b28aec2
- **74.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 60a4a2a9e86142dcafa561f2b00787b6
- **74.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e76836cd2ab74642b8a9d5385365c8f3
- **74.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e4b5f8d3b104c968b608c7ee8c8d6b5
- **75.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a09f7e04559f470ea7f4990262b8ff91
- **75.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7f12f089e4404f50bf42a510df5df446
- **76.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8a58573e55c64871bad01f0529c7a167
- **76.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6044b107cfda4e159b9e9d395e3f9325
- **76.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6690bd8a19a444edbfa941a2a3de4a4f
- **77.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5b79c2dd39244f1a3e50cd91166f109
- **78.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f9cb6356ae0e4068b18cd75476d8da3b
- **79.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0c1260aca11647e0b275fbdcc4bb2a71
- **79.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b6b9416e8b6b47b9a9f2b88f92c3ddfd
- **79.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12c1aca0dfb14f8fa847bd62ac148fd1
- **80.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 154c0af42dd64ca7bcb36b268e0e6740
- **80.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7d73c1fd59d84c719d7959ec0db14fd0
- **81.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1632; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5b083f1f3b564bf9b799a1ac5233a543
- **81.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3916e66b126a42deb20060a2952d74ed
- **81.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a2c750241084a5299f9535fa5b717a2
- **83.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b9052b2697ac4d6b984349f9223b1a9c
- **83.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b221efc900414c6b8f222c222e2f4515
- **84.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1688; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 308b7f76adb64beead95dd5dff16f01e
- **84.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c9f939d5d0f54f08b00481a7a36acdde
- **84.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb2accdf49ab46339fcfb576d72a009e
- **86.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a299a3634b4427c8445302db9645426
- **86.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c2d131e6b3648f8acdb197798120fb1
- **87.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1744; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 19e8514b33d6462d8314e7efa64b6601
- **87.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 80b7f5259d1a46de93996f7f92301aaf
- **87.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82fc69a708f94bd2a7f62f8e9ffa6372
- **88.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 106b0b3b078b4d769412cb8bb74c04c1
- **88.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2bceb1a4ba3a4fbaabc3fb4edc7c9aea
- **89.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: a3094d5b767946f19a38179c35c39e71
- **89.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 39ccb9e821d64859b0288f0f678e70ee
- **89.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d02a169c2fb94f97993c82f59bdb3fa4
- **91.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1820; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 904c6c3e76004449af3878e971efa36b
- **91.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5606f2a11e3144d89682243db2912eea
- **92.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1840; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 3bb79cc9aaa7427da8ff6931004b5a41
- **92.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 06de261edf8d4f70a9be81e53532645b
- **92.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec3f4b22d7de481184cd27c93c8a383b
- **93.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 55d55bfe568946219fcee3f220d80f08
- **93.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97d28c8b184d412094dda0500283348c
- **94.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d59a381ffce844d0883076161da50f0a
- **94.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 04fc1fb84628441981237b6ab02f3e52
- **94.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d10be433f2a4c44b5431fab76a2f5d5
- **95.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7746d6a31eda456db835d350293f0e3e
- **95.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2cd21306dc0c4ed7aa150f9adf9346c1
- **96.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1920; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b39b95cf3f7241a289b1371a1f71a362
- **96.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5f0fb307d2ac472d92621e6184758436
- **96.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b8cd95f90e9f4280878f570fd6bb91e9
- **96.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 52f0eee05631473bb84e1a486e55808d
- **96.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e3cb0a0e00664c668d6e6e7796fed986
- **96.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1928; action={"params": {"button": "left", "x": 800, "y": 596}, "tool": "click"}; visual=unclear; refs: 2f54d75a4dff4c03b095ddf60f64928d
- **96.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 596}; refs: 8462d19d7c8048dcbd3f6c96a90e3a65
- **96.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 905406ae1d154048adfa2961d408e6f2
- **96.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1932; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 97.8s; refs: 96bd587cb2ea4fba927eb93e4af13126, b120bc9c91374fa5bce096b1b9ea81fd, 1ca0144584ee4200a71d82911ec217ab, +4 trace refs
- **96.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9effdb5030d4064be9d4399536fa2ec
- **98.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1960; action={"params": {"button": "left", "x": 800, "y": 336}, "tool": "click"}; visual=unclear; refs: 65da879793304c67bfda391f4cddbd02
- **98.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 336}; refs: 681b0762158f42759512697251520cc0
- **98.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: e5ee7304670f4314ae2716b6bbe405ac
- **98.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1964; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 99.4s; refs: f9c10d606cf047d8aaa6a7b0d775d562, c9146302153a411aa0e3c1d236e4d98e, 934cbfaccdda4079b23c1eb779abd0aa, +4 trace refs
- **98.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bf56ab558f0140c68fc70651497b0ffe
- **99.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 6232e8738c7e4ee389c07d187005ac61
- **99.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 316c4b86ffa249a9b84a23e6f084919e
- **99.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58609ee6e61943538106939fa43a9abe
- **99.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc038368a43a4ff0956dac6eef2c8d82
- **100.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e35675ee55c949df8483ea474d906cd1
- **100.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: cd1c6702939b4c4681aabe45cdb38278
- **101.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 236752760c624d1e9b9e90181f8adcca
- **101.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b7be213a36e4996bff4f9976fb6aa0f
- **102.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 932fd000c2ba4dd2898281b34b370a05
- **102.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 031347a163484e94b5cb2f4261359216
- **103.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cce9e050c9ae43b8b479ac84b4bd8d6b
- **103.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 83e12af74a9c43dfbdb0ad9722526ee5
- **103.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c8cd9d9dfbb040d0bca3b646420a3ecc
- **104.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad2abbe4d9e444b4a4aec4ff84eeb422
- **104.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a7ba27e8a4dd44cf986b14f97ff7142c
- **105.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: bbd09c539a034c98b7910569ac9eed9f
- **105.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fb59ce236003445d80765518c06956b3
- **105.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b000f0558a346c9815edd5c44ed51f6
- **106.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e0dcb40b411745a489147c4438248f94
- **106.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6518ca42f8ef4420a5d2fb118e85b449
- **107.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2144; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 17dc03fc998a400db3defd86b8fd51f6
- **107.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 56bd49d8aef2462d90b00ef20d9a85a6
- **107.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8856c9c82454442b105e5245c3c3feb
- **108.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 954921b1b7e344a8932426ded5aff832
- **108.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6f5a51ec0c748879da9ba0aa109ca5f
- **109.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 615ce441d9264c1d9e60ec7163ab37cf
- **110.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 33543cb7f9e941bc85a4d8ae6c62c0e9
- **110.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a116e5333cf420499994cd59e2627ff
- **111.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 518d4eafb6134e0e982ca9bbacccca56
- **111.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a075508955194027a61812de8f34a8f7
- **112.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2248; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d3af85cab9fd4d1aa6d54221d21b10b3
- **112.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cf99a3bf583e4d66a48faa237aaae58b
- **112.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd898b9f670b4f4d971fef1c5f53714e
- **113.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2163a4f2af67445bbccf560e6a01a9a8
- **113.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c68e5030c08b4fa9a67c14df385fce7c
- **114.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: efb7d0e199d84d279dae26692f9786da
- **114.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f1d233d035354d77924eb52e0c9e3fdb
- **114.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e4591293d9242c9b92210ec0e90b0e2
- **115.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 82a83a6f76c64584b6c0c04fa23b67ed
- **116.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b02dc3bddae4448d82c75c5737a4fbcb
- **117.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c69e248de07b44ac9cd309b890c30fae
- **117.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3f2ca9372c254c96a094224a094f45c6
- **117.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4f3bfaf6d284ce4b0be91161b796647
- **118.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f79b24cef0a48da949b584d75a286ae
- **118.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1afe31a967b342b88d48cbfdecc45ec5
- **119.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2384; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 308c5bf92e564e3da73be4ffc0af0fca
- **119.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d6e2c65b72584ae49bec4dff71ed6fc5
- **119.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2133f54cc52b4d9cbe2ff32e59e786c1
- **120.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: efab22f4a3804a53b614a8cdbf012f39
- **120.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d882298a7fc4c09abc6a979984e7899
- **121.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2424; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 39a207aafd5645429559fba7918510c5
- **121.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 398979bf5e25430f91e55f73083c9206
- **121.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9c03c777ee84f5992d6f6591086e1c0
- **122.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b78f64f0e4e0404a8d201758a0668a4c
- **122.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 83e6ef26a3fb49a090546e541def552d
- **123.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4c154e3e00b44bea832684204e3ea83b
- **123.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d056ea4ace8a4f2ebf3ff4b13ab9efbe
- **123.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0aea41eaa884e33a98b535d4d986abe
- **124.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d09fc09afa294928b12b7a184d4008ee
- **124.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f9dead8afa1b4969aa7af53dca1cb5fe
- **126.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: ea7ce87fca5f4825abf4ceee5a97205d
- **126.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5f9bbf0588cd42f59e9a9a29b97986cb
- **126.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 326536278b174d3e8db0b757fc4426aa
- **127.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c0ce557cb2e8427885a64c86bb06673c
- **128.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c0c12762b88f453791669a33979b91b0
- **129.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 829fc5c221604a15b5987244a364ae4e
- **129.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 42d9f4d198054d99a9f1164c6ee9846c
- **130.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 94f4b51a5aa54dbda189905d5c796f32
- **130.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5ecc6c0e87f242b3bbfa4de651e0346b
- **131.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: eebd729e18f74dadb4bd1452aa0e3bd9
- **131.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f0ae82e5011c47aaa16be38d333e15c6
- **131.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f23821146e2c403093d165aeb4d49c27
- **132.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 371a57dd56294201b9eacf81ac89f942
- **133.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 235c691b133741a3bcd391504edb9576
- **133.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: a31baf95a67041988f5ffc273f67523e
- **134.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4fdd22db1a2c467eb0a566e196ce9325
- **134.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd1fc8ee60b547029b1a3752534b8144
- **135.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c00623f6c5864409987f682246bbd3fa
- **135.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0581adc50485494682fd2e44e7541674
- **136.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2720; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f08bc1a3cfb341c4b0d958fd0ee9bfe2
- **136.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fce6cca97b004648b138e0ae96214a9c
- **136.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8317b482f9f64c858a0ebec36aa43870
- **137.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff30f6d676b54b1986f8b8f1c1b5bcb0
- **137.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a4e1e6a9aa34cdaaa7baae0d92564e5
- **138.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4c124ca4a73f4787989595943f7f68ae
- **138.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7e9a3f01907a481a8a1e8f8e3744c802
- **138.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eec4e459e8b34572bcd03830070edd42
- **139.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8b5db9160b114f0b917279f182278245
- **139.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a539ecf5bb64815bea42566fcdbd0c8
- **140.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2808; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7308111639c84a26ac7a007dddcd6b13
- **140.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 031e1096c5a7483aa245ec30c89bece5
- **140.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b6c30e052b94402ba42e715f3204145a
- **141.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d8907743889424fb8d4420aa8b7a10b
- **141.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89e011e3ea9d4d6f8b72782b8a08f228
- **143.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: bc8a675a33a94510928eec6107fe16f7
- **143.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5526567f62254582b413a64165ab5f75
- **143.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a5b6932759b3494db1de76d586e63f92
- **144.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 311e4abb50664cb2be12a6a00ee3753d
- **144.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5b4fd1fc88d64902b9b766601d142766
- **146.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2920; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f3ef748a61d3491595319079766ece2a
- **146.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 564274988b5b4853b6938008532d03b4
- **146.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd1a02ad32094486b488d8b03add7119
- **147.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fe34b5b51e7a4b2cb4f526e9e208f64d
- **147.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3a3949dc7e224fdeb5de0c951a2de90b
- **148.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 630bfda4e8b948aa806e89d82242e077
- **148.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 437005209aef400c89fd1287f23942db
- **149.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 3a0b9f79f29649a7be065ed1775b950c
- **149.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0fc524c6f4db4e99a0c45b9bb96bd8ad
- **149.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e3373c4ffd74abcb659a2d29d1601f9
- **150.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a24227fad344e5e9726818620765f39
- **150.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9dc52f3848d644d889c254d82b19191c
- **151.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3028; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 119ea5d3051141f4812fa0bb1758335d
- **151.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3e3cf943998145bc80fda5a6d9700b79
- **151.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01e2943af9854a268982caab53460022
- **152.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 67563a7123324451a3df4b6c64840f79
- **152.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1eb39ef7e29c4831aa7b7c8045fe60a3
- **153.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ee957a73c89944aea26c47f3d6fe467a
- **153.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bd1ad41e39bf4baba3f6ae3690d435ee
- **153.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 96504047e07e4d7f9bab63950a438108
- **154.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1c2371fa11ad46b1a30ad00070cd86a9
- **154.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e83346fee89145d6b8dcd2aaf086eede
- **156.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3120; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 9b49a44002474b919551863148ed77b1
- **156.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cd9742f5791c43a08f2d78eb12953457
- **156.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50655947b4ea4e559485160676dfb9b1
- **157.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba544cb390b74fef95dd5960d5f4b8b8
- **157.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3e0dc9a8b7c4bb5983503eafcad84f0
- **158.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e31481ff652f46daafe023b6a4e98e03
- **158.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 835313e5b64d456e99861f3050ecb465
- **158.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d18dbbfc0d164cc3b2619df9a4224916
- **159.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7fcf29321fb140d1a8e500c82a77c008
- **159.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2fb34b31329f4221a41288c0d7826ebd
- **160.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 3a6bfe806cd0407dbbee202888571525
- **160.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d8a664fd55f345e088497ee6f946ee92
- **160.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ffe49b9739194beda2ded6cc5acecd84
- **162.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 48b9cb06c2c44f55b1d88e6d0df63f1a
- **162.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6a525c85758405ab59d5cfa49830f80
- **163.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 31226820ee4b4700aae95af10372a1b0
- **163.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7df3d29932b0437a85263d946a6d6be7
- **163.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b460734319f4791a33b65447267db1d
- **164.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66d70ec92c4d48068e21bf5b96288848
- **164.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9adfb9daf7a643249f14917b2119b406
- **165.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f77db991874a4adeb07f304f3d2922a8
- **165.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2cf2be33599f4af2a96fc94dcf289341
- **165.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd4c06b6015648a2adb2445a4c2d49c3
- **166.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64e964c3771941f3abda5bab97530483
- **166.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e447a2d69da041f3bca89c8a34f8a040
- **167.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 47a204974caf459db258062530da614f
- **167.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f90368de067a4137856086676defe832
- **167.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82f0ca9b9d33477fa352cab6f1477a72
- **168.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1216e52004b74f57b3404e98d370045f
- **168.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a3525136f5b4271ac4bbb994728a879
- **169.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c38bf8d0d5194ef6921e58ba6e89b430
- **169.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c3abc880f2974e8d8d9b7217efcae042
- **169.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6ed96e54f03346638b13091ad0c9dcd3
- **170.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c6b9dc6e33f4df29195ea1683ee13dd
- **170.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d0c2734d133e499483f1795082bc16f7
- **171.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 95c7ae999b014eb28b08b2c48045e930
- **171.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6db1add0d1a64e7187e9c05738bcdd29
- **171.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db8298663e10467e95685d61c8a0fa2f
- **172.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1d93dde195e4c7a8d088dfaa4b2fef2
- **172.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4184ebd754d04b25a3dff0b548e045da
- **173.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3472; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 8a3ae2ac23ab4985ab89f377efc6c2b3
- **173.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e5fecbeec0c74ac5b9d03c0bde92bb85
- **173.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c102c965ab474712a7d44c04fee11657
- **174.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3413023dc303439d94b8cb5aac1164a1
- **174.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84931b14695e442997bb0fb721dee5f8
- **175.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cd20f22d843b4566b9b54e745bbf90d9
- **176.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 524fcaf5211d4db8a38f626da81f75f2
- **176.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 89a79375e5a648a3ba6b36e4891e8a9e
- **177.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a5af1ca2c1b4490cba597111969c6e68
- **177.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4416423ef72649c485ec6fff25bb756b
- **178.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3568; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 9a4354973e764cfca25842387b317634
- **178.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 71dfa5cb8e3a49088c9632e5932f98d2
- **178.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82dc4ca761534d269dd44f425df33134
- **179.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f9c2a7af345044d4a7c6f1d74a93b2ed
- **179.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b4b5ffcee6374662a0bedfd4b1821eed
- **180.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3608; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2de3ea8b38b641afad9083b689d39368
- **180.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b86caa129d12482fb05b2259ac396ce9
- **180.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 330e312b949b4e29ba8893c1d2bd386f
- **181.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 112bbe10d5e64b0c885d96a3e8b577ee
- **181.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dac587c3ac4d4450960086e40e4c3d8a
- **181.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3632; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7709d01182204480a5101e520ad91619
- **181.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: aa9da100a19940a287e72e13705d2138
- **181.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d12a96fd9c45414ca0e603d3d309a232
- **182.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 28c41c9150fb448ca5c93dc80fb6c4d6
- **182.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b092ec4dfea34365b0c7251fe26bcf90
- **183.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 86d13dbd91e94cc7913c080ea2df1c36
- **183.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 909f1e7157904c59b63807eeb336cee1
- **183.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 090266ddf98749c7ba0af6c29ab8ac7b
- **183.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3418fb22f7a4880a6e616557dde41fa
- **183.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d4bd3a2934bc45a4861501c36d09ad82
- **184.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3688; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d5f3f265a52c4b4ebc6dfc98aa614e4b
- **184.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4ca3036316d5478182118534171d8315
- **184.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17f7208202004ea69a929b3f54e0a452
- **185.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cf590a1758c54e028645d78a92882173
- **185.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02033b0fe4984831b85bdbfd3f9dd361
- **186.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3720; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 71ae4572c07a473896311a454406489e
- **186.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 393fab05e3e14a7bb654ecbb8c19ac77
- **186.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f6f77e5902b456bbde65c135c1c43a1
- **186.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce9f70228e394d629718676e1e62a06a
- **187.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96d7c1fa5793489594ff889963cbad14
- **187.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 907bebef95814c7886b514a4b52ac5f4
- **187.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e3ebc5c1fdb04d518171c42e6fcef9c5
- **187.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6a3abb520954242a1137d45be53891a
- **188.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 660c4b4f35e44ec9828694abc60ef147
- **188.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc23bd3d5ba54c3cbfe1c71e423bee30
- **188.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3776; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ef1de07d6fd84dea80ecd59d478a20ec
- **189.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 06009f9e7cea48939d58cd6200bd728e
- **189.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c33e36a91b4c4903aa4b32bef3851191
- **189.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9be85682c8204899b73a15284f650c3c
- **189.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c188c4a942f4e73bb15d8aac6a2501a
- **190.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3808; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 912ee20630f9436b9c39e9dfdc52512a
- **190.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6fdc50bd38f943bc807ee536af864593
- **190.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ded2423a7764519aef8d19c17feb674
- **191.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a72816c3cf5c462797f4391b2b48d111
- **191.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b551e1c39d448b991d79bce6add18a5
- **192.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3840; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 483756d03aab41d3af7c4edb317fe09b
- **192.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 942d3256b8d94168a14a518a09b759c3
- **192.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e14bf64061d402bb3278bf3545b241a
- **192.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f5ced324b0dd4b63ac3f3cf1d799cc9e
- **192.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7f6e4529cffe471cb1a43bd7c0a91caf
- **193.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3864; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0c31472794bd4ab1ad158997e64dc94a
- **193.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: aba7d2d821914dfcba3bf184aada46cc
- **193.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 32b4fee810f544cea97d96555ea1e3e6
- **193.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7cc9721db3f047b3b31edb52b3231936
- **193.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45367d3ebaa644a18c0ebfdb45d578de
- **193.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3872; action={"params": {"button": "left", "x": 800, "y": 596}, "tool": "click"}; visual=unclear; refs: 9af7788ae3d040c58bf364e157cce1a0
- **194.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 596}; refs: c751a9252d344f76bce265dcbcfd4ca9
- **194.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: c69b9f348ba34a578b083fbd3e932ab0
- **194.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3880; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 6 times through 195.0s; refs: 4f64725d0d1b4b0595c7a4f60b3104e1, a82643d61e6f4b9c97f1779b8494b9e8, 67e70cd74cf842bdba33ab0ee3f6838f, +3 trace refs
- **194.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ad91b835582d455980bb25d43c309c20
- **195.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3904; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 752cea17631c447b816e1371b8726392
- **195.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: aa99511e12464f7fa7758aeccb95f608
- **195.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 377f1fbf5e124dc3a65cf380ba33b712
- **195.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 74f0198999b14c5e922d71663c19c3d2
- **195.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84b29a07990a44c899e8ce0e902e4916
- **195.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3916; action={"params": {"button": "left", "x": 800, "y": 336}, "tool": "click"}; visual=unclear; refs: e8a6a8f1800d4259a61b27e117773b9f
- **196.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 336}; refs: 78fb320e7f6240ddbaec2507fb5bf0d6
- **196.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 6770ff1ef81944cbb7d74db42b6b79b8
- **196.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3920; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 197.2s; refs: 30d10cc229c749a28c0735a6e6ee6719, aeb38bfc2d84422798c30ab2bb35a9ae, 8bb4d64aade146afad6c325e66fbc4b6, +4 trace refs
- **196.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49f2aa5bfe2042d3873deb88022e02d8
- **197.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3948; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: f1132fe52ad54a9f963dff7d39ada862
- **197.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9cb0849b96864007ab2a9cb6bc3273b9
- **197.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 847a02140a98451d852364d1dcbf7fcc
- **197.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3952; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 198.0s; refs: 35f4fec1a6444a36bc5de0667ad96f82, 81e994f1ed7d42c0ac705aa5198b07cd, 5a9f0bb73e10462f9785a4632781cde3
- **197.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 73fe7392f88f4fab9dbb158ed74b1c64
- **198.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3964; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 88839457062a45e0bf773aa23421e2e4
- **198.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52ba236a84bd467b864faf1fb261f623
- **198.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ece91fcd427342f5a812d0edd6395a1a
- **198.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a017ef7520c841deb78b0dd43c0574d6
- **198.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3972; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f650d448ffdc4e859971835eed7087d2
- **198.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5822041fd6094762a3c26e41e21dcfa8
- **198.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7acbd2cdf6864f17a1033c2d23e8a19a
- **199.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a505290bd18846d1832e7baea9a6d061
- **199.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3980; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 585371a6d58043e39e575d1eae672293
- **199.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dd1c7b07a931441bb71b4030a61999d4
- **199.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f31f8cffd2d946fc9301a3fb1f5e7c89
- **199.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7cfd5f4cf2da4283b03da799b600cccf
- **199.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: ee6aea0a03524491bd20821fc2c388dc
- **200.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3cd61093bc814530a1a58903c52098fe
- **200.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bfa7dd7332ee491ba5fb7b7ad3ba13ac
- **200.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5ab5279998a84c38bc9cc7211c7b7ae0
- **201.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4024; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f163009d88dd4c2f87146b68fbbf51c1
- **201.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 745cb98448134f55b44b6abf764a9a00
- **201.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 009b91cf90634f1cb018d10e907289ed
- **202.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e337079b4c734664be23ceee95ee7e8b
- **202.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38098f9dd00541a69cdc5a6a76c6f7ab
- **202.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4056; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: b7ad0da9bb374e1aa3cb6b7225d44917
- **203.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 832484b034bd4a818022bfaf630caa6c
- **203.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e569b9cb0e1477ea6b104f4158b1474
- **203.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3af15a89d44447168b870c1e51b7025f
- **203.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c078014da85e46a29db8ab4769f541b6
- **204.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4088; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4e6bb1beb2ec41a99dc9d9439ac8f3b1
- **204.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9b7eae3ee8c4478e97b6975743b52a18
- **204.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 707cf3103e1d454d946d66a6d0c24cd2
- **205.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 885f022fed104f609b8664f95e087b66
- **205.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f83803c1020a47029d5b6bf415b6dd31
- **206.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1ae6d4c1a4c94b6cb3d4e1309c03afec
- **206.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c27fcf5323804d028aecaaa1580c8e0a
- **206.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ac61cdeca4341dabdce50b3c771ab82
- **207.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c3c581942344c629adc3cc8faff556e
- **207.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4f2ba84699cf47498c2b976a3cc90dae
- **209.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 58fb2282a22c484091f344aea5139f91
- **209.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8f201dfc05564623ab4133a2074b85c8
- **209.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 05bfa9021ad643e4b28a2b6e3d482979
- **210.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b012c5202b1f4123b0a82bb3d7f94a02
- **210.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e77554cf20e44deaf65aa898a62f008
- **211.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4232; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8bea27a0c0264cfc9e644d5f8804b88e
- **211.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ef71a531b2c14a9bb94a44e2cafb4fb8
- **211.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b6e4b0681eb64bc8ac5fd7c12d11c70a
- **212.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de7c89b85ee9474c9b44b424f7083aa2
- **213.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a45a85820c74546ab05fe5fe2757fc6
- **214.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4280; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 441bf84385894bf3a743186eefb2df21
- **214.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5faa61d84224420ea0293b1f7224bfd0
- **214.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f84a7e23338742a1a22385c5c3f119a1
- **215.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 73c58cd6ea54404fb93b53d1e8f41187
- **215.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 90cf2ad3777d43f5b114a3994299fe67
- **216.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4328; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: e126db253ad640fcafc04ff7e5afc090
- **216.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b1d450b88d794ed599f62273c00b5e35
- **216.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e9cd7c945d5422d981ebccf1e38e0f4
- **217.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ddae7d49db74c23b984457d79cc1a71
- **218.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ac86f1fb531442ab684069c67479275
- **219.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 477ba9685aa744d588f7dd624445b3b5
- **219.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0d31684a694f447aae8c6b3372151b72
- **219.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b31a29c6bc241a6ac415f6b6b805143
- **220.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc4f26645e2c43b79268ea39a35531bf
- **220.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ccd893470f4a49dd87f0bfd09a74b3de
- **221.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4424; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: a39df0a84ee347f3b3b09cdfa71e1dc3
- **221.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c32c618462ea49cb9188be6a001c00fc
- **221.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9736bbff26fb42dfb48a70221b93c88f
- **222.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7b489f4926f4021975d8304ef2776ad
- **222.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ca00ba885c44e529177aca57def978f
- **223.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 236224b97eee40a09c4ab32fad883b5d
- **223.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 08baff531b34421eaabf09409f12fafd
- **223.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a1b8c39b26bb4441adff72e3c587e1ca
- **224.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8656e538e7114fa0a4f96a3d4ab1e6ba
- **224.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9cd60d5f5831474883c3164af5a1f271
- **226.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4520; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7d2fa703a7164ba78c9471c68370b5c7
- **226.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7043319b93bf47739686cfda37b3683c
- **226.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bcb5ecca8f0e4136bc23c09f3278199c
- **227.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d323f59a06c0421ebcd70b09071973d0
- **227.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d56cfdb930144a68ac24310db9698be6
- **228.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4576; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: ddaedf41e3794fb78139a226a59969e3
- **229.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2a254e073a9b480da547703a5b432e21
- **229.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f40621934fba451f91e0febe0ea67cac
- **230.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fee18abc04a34ed790595b6f826716b0
- **230.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 305aa72df3b547d8a122f0e4e8552779
- **231.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ced2911bc1094bd682f55d7aa2ad899f
- **231.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3337f3c606454355ac0041492e984efe
- **231.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95600794e57647aab66a4faa77f4a739
- **232.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c270afdacfce4e50a367de794bb6480c
- **232.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c61c61c7850b4889b62b33e782dd4a0a
- **233.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 98b0fd02d004425d92d1503791dc2246
- **234.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f0d060911f2b441e9b3ca1524a3b88a9
- **234.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7dc11d09500f439a8c07e60eba617fff
- **235.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 067d69d74eed4dc68c37ae58695b28b6
- **235.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d6b2d038a76f474095f3ede10494e34c
- **236.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e4a39ee4f3c8445cace3207be4849788
- **236.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9cb64ff4ad8445bdaf02756e08605f41
- **236.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef6985ae56884257942dc792df947096
- **237.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 95088763a1fe4ca3bf119b78e528d33c
- **237.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7f760e9039f940e38e01f6707fe964e6
- **238.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 86b90648e30447bdb1bd9594dde3360a
- **238.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f0a1077e6eb64068991a093b7f4dc297
- **238.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 680be416c5944a58884bd61dc7b6a7f6
- **239.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 401ba9ca278d4b90b19fad280f507b03
- **239.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc50dadc7ead475e9323db676faced20
- **240.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: b3ce6a3acd2446fe8307c6b6a4a12b9a
- **240.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8269d46c9ddc4ce7a391ff156dd4b4c7
- **240.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9eb0e376a10e489c8a7d53cf072e7034
- **241.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c876b96183f473580a9f1cda10bbf26
- **241.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3f9a04a4ed549ce892986005a6fbbe8
- **242.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 47ddb94f5ecc4b8e8ca757cac39a0e7a
- **242.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b10ba87ae6c649b7bbed4d8034434fca
- **242.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 720e9073c074409997a3898301c1c518
- **243.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a4ba6849ff3b422c989c810a9097bfcc
- **243.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f8733428312d4586b630d4811df53544
- **244.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e17ec1fdf6f14a41ac03bd2fc5e34998
- **244.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7d913f10ac8d4e20a03f9d000cdbce1e
- **244.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 25fc4f4ac46146ff839f05a1395c674d
- **245.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f27713753e8d47e9838cdb208b4c2483
- **246.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 811654c31efb4ba7970356e063dca201
- **247.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f2a00f6d22954aea895acea0880f4331
- **247.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 40aea2cca2814d67aa9af4b21f4a55d4
- **247.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb68a3c13bcc4e50893cf1a40eb24543
- **248.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4964; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 89fd7f3d3769431b91146fc7c037392b
- **248.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79efbbaf791c4dd095fab35f7bcaf79e
- **249.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4984; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: bb5608337eaf4fef8673a77d5c5b31b8
- **249.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 706c7d68a8fe4fa49470e160ef7910a4
- **249.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 214f359391f64b27a2909c3c025b7883
- **250.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eabac100c76b4675920cf7de54e1853d
- **250.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f37227f0dc3440d48fe08c69b2d37698
- **251.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5024; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 837964493d4c4b7c8111b22467199ed1
- **251.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f3ec29e0d99c43948e416397e938a9d4
- **251.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 19d304d534264f4080e0339caec76bd8
- **252.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c52c11ae459f4695bd7ea51b3a15a179
- **252.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8645382f8e64c2f926b16c709f3e02c
- **253.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5a303c5ae6424ddcba74e7e5089753fd
- **253.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b4c2116cdd484e4fbcba5f40922cb615
- **253.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de7c8644719241f9bc6e31f83aeff1f0
- **253.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35f6bcdb03174707a770f9f2fd4adaf8
- **254.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0480a110fbe04c659180c8cd39204f09
- **254.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: e5decb872f174ac7849940e74c0060cc
- **254.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7a380a0c0ac242958421dd41b08f432a
- **254.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d1f189f01ce4d26ae6967a9e30acb06
- **255.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 52d9d983d5b54e88a1ce524cb7c00149
- **255.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 62f8790c6d9d42c49ca96d1ca308c347
- **256.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 9674a57b54fa4ab5a91fa881fa8c8fd1
- **256.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: dd107f00e40443c2a909bde475684ecd
- **256.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e29f2094c7254d1788fc260eb85a580d
- **257.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bfa8ebe2a020422c917f958849dae497
- **257.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc9052b74a3e4cb48e65a70f8f90af74
- **258.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bf8321b224904ad5b1bd2ce8b54b3c50
- **258.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1ea9ee32287c41789b105d651b47fedb
- **258.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7139e2a80e9944deb3d6c62853b8523f
- **259.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0b762790be3f4e22b32d5029f2480cac
- **259.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f14b9dffba5143f280cb6f931f1c95dd
- **260.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7da40d2228b244d29224632949c2b410
- **260.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a6383d372e5146aea05713c1d457ed2e
- **260.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d41a7f8f13754595a94527ba76cbe757
- **261.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b6bff97c7ef4494497765d8b9b660455
- **261.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12b383687d4d46758ea91441bce473fd
- **262.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 64ac5b166cbf4ff8989acc8880f27083
- **263.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f1dc68610d744546a6ea114cb4bb7c4e
- **263.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc0782a215174f1dad7914fb714d0bee
- **264.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f77ab7ed7f5c49388ba5ce6482525680
- **264.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12d52085ad0347e48aae133eee478386
- **265.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5304; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9dd1a4974fb24bc1845bc51cad73bc38
- **265.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 734009ba78214c8da680e1e5a95c3ce6
- **265.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7fc217f2f8f444ed8b7cd8e88def4015
- **266.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3adc1f736d6455984b52a09e8e90424
- **266.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3de6bf14b02433a823f280fa4cce29f
- **267.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5352; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: b62246fdaef348bbb49737981a56bbe0
- **267.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cfff669db83d4f7fb83422422cf46b8b
- **267.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d48e64a9e4a4caca740e7950469149d
- **268.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a3047610b66142fab0bfe378b304256f
- **269.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 342fa85805a94b43b3d5b9e3dfddb385
- **269.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9b85f5e94f92463790e6b0321081ae3d
- **270.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 94c1251fd2cb41e6aad0a87cc549fcc9
- **270.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c773e2a54990463ab1bdb9d7cec9bb9d
- **270.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 308e7177c2824dcba82ed6ebbd1febc0
- **271.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12731ea6ce0f49b0b2599741de17583f
- **272.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5440; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 1f91af55a2bd4915bddb5b104147ace4
- **272.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4daae1622d6646efa95bb0ecb029137d
- **272.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ca5c841fa0d40a6bf898db36c45c090
- **273.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57da982273d641fe84d31235eccb3d7b
- **273.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ace6ab08be0b47709edd91143d33155d
- **274.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5480; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2d74a9d8ba1b485dae8e183ce27eaa0a
- **274.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 754de69e5e6840dc9a20849b28b4eb36
- **274.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be1d25b8d2704f8a9f58ff42c1494bd2
- **275.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 82d2c8d225444b65808c0e141aeb5c74
- **275.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a7a0904af874eeda7ba0b352e98bedb
- **276.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5520; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 06daa3b8152346bfaf7475cd4a588e69
- **276.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9aad965a0fc9433691cba1c7998018a5
- **276.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8efcff464cbd4a459e529bec1472a348
- **277.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d9d44548945471cae6774589bce5bc9
- **277.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc9eae929d2647f5b7647a8f2ed72e59
- **278.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5568; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0d0f1966ee8f49bd94c83c43c9971e75
- **278.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b9e7602c3fdb4f918e6f6477b84a1700
- **278.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a1fcac3fce054d6fb7f92db012018671
- **279.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f4bc2a94f56a484ba05b209f90cdbfb8
- **279.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2b871f1d20014ba3a39ae67382c00027
- **281.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a028636573d447dca144c6fa94909233
- **281.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 401d6b4609b44f9b8538bc530c855cdf
- **281.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e77f284a5d04938ad68f044a168473c
- **282.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 10d4d9e47c2a4ba093695db4bd8089ec
- **282.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58d7d235a0ea41f19258c472f7e0f58d
- **283.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5672; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 473245d6a34a41a1a5de6eb8de307d5c
- **283.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bec95fdd809343d6b3698beaed497245
- **283.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df47d05d187f41fd93cced6d4561b5cf
- **284.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3d8d8ae9fbd9467b968d8bd85e613927
- **285.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a77712cd618402fa6c36a6c9eadd8f6
- **286.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5720; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 8aa16e92881b4f8899ddb4f286d5e6f2
- **286.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c2df0210fb62423db19c20924a71eaa8
- **286.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 617e173b0e824aebbc1b7b19bebef215
- **287.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2dbfb51a067c49ccbb419f9bb641f550
- **287.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fabaa72924ed41df8c9935105330d84a
- **288.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 745cc9a31e2148d1b6023ace263acdda
- **288.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f560ae6eda81440da9772787bf5790c8
- **288.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cbb09ec8522941849b54c02c8f05df6f
- **289.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e4fce9a9c4e4c39a71d06d186766849
- **289.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2bd0bb869f3847b1a256ccaa03d8f6a4
- **290.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: d3ce16275c5742eea762a229165c9bee
- **290.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 41312a0698f6450ab8b950732c8b3aa8
- **290.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f348b59f06348f3b4732c6aab2bfa66
- **291.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5828; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e21c3f2990443d09f89c8a23419f7b4
- **291.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94d49ba4e91942809aa60fa95f9b33aa
- **292.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5848; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 9013809932af446b809133a2b4d479fe
- **292.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8175767c113c40f6baf290eff4d07ae3
- **292.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ab9e27cc63c417690de06f036ae93ae
- **293.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be7c24dc02a943a4b12948d1cb5c70e7
- **293.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 42492903f1be442f83ae022d42e5679e
- **294.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3341557735524fb3bf6e351a2ca794ff
- **294.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d066103b29dc4595be7723d35f618043
- **294.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ecae9c958604832aa8f6ad9cf908ba4
- **295.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 595556fa41ba452487fcb72075aa7f55
- **295.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74da0266a6b74a5799e39dd342ab89ea
- **296.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5936; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 869636b6c764496cbcef370dda6aa28d
- **297.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 91d239bbeacd4ae595435dd4608e4b85
- **297.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d245bcb5d0a4642b1f641a03b387076
- **298.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 69dc867a1fbb44ed8920e1e24a729a76
- **298.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 21b90436bf384bb39d1c03a41ded56cd
- **299.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6456f9466f944171a9fa14f2e1d4431b
- **299.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7ce6a0d6be4e460daacfd4ea8cc5b950
- **299.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d89df3c75da4db899e615277666dafc
- **328.72s | G4** Inputs released during interruption; refs: 86bcea6e1d99414d932ff47138c3ed53

### off_line — 20261229T075407Z_r01_04_off_line_off_line

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0f0bc6775cfc4d4e92d858e09303e5d8
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: aeeb88ed75964333810121ff877e2236
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 624315248bfe42b3a87ba3eb9bdfc9b2
- **0.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:8; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a801a5437bd343acb6a964f3c492751b
- **0.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 52ebd4551e254c019e4fb091706526da
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: c19985f196bf425f812527aa64a1ac9d
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 756c7bf068e84cfebe22938c288a5ce1
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1660ebef326846cab82d064d6b3a6275
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ba0a1aaeb944e6ab17280540b8314c3
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c02e251002bf4667bf660965f579b25a
- **1.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ccc3276dc764698a94b60b39a09f914
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:24; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b717d1c093e4fdab3b4d4b4ad56d8a8
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 903041b852f24f908d17cd4ca12b3db3
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 1c49f78d53ed488e82918ee891dcda21
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ad710899c5c842ba915ca07aa55d0711
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fa15212b3ca4408886dd48522f723a22
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61ccb5bd572341c9b7d79d85fa4ce203
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 991fabdb2ee246779207d5e56652f2be
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02462dba5ec8467990c03f88a6f6a37d
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:40; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b41d425deaa64db19e53a493ef7e993f
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d6094afcdfc44507a68a3bd396898b4c
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 323a47d031e4480a88846dabd086c3ed
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eeaccba5559b407ca2d9aab129b3b943
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f15155b7e9d44ae8ac2618051160571
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e8b63971bd846dc8d3de6d99b59acac
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 901a4fba8c41466aa86ba4f5c6f629dd
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9da028a73ff14abaac2d7515f2b8639c
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 28c087dcf91b49429b280b47d4616367
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 430b7aeb1bf340bfa65c9196419ef3a5
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 73dbf91a6d784c5ab2a7f9dbff070c57
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d02e48f92bb6469f8ed24809ac6044da
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 54d451dc08bf4f50ae8e9d0b1315cdba
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1709e46d0e6c417aa7a1957085de49c1
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 5f4eef880b99410d87047f2159465dd9
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee3f747ae7c6495c983ab1eca4e48033
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8817c1ee1fa94d8286117502706fb602
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e69666d06d5e4d279c3348ddd79cc8d5
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c84b74f6c9c44b27b0987053395ca713
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a82a3593b6c348ae97ab8faa40c72c90
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d1a94e812c34cfdb9aedc18435deb7f
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9e2f4e3d04914131aa40649cb68b5751
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2d4c26d636554a53967998dbd313db58
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6d2c6463b06944548cd8859d7e2f5793
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6bfca4c3c4a4300abbf293b0bd972e0
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e0d6c829e9e54882a8d18cef38f9fb0b
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: fee0cc713457464fa55bb932d9584ae1
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aba6f028217747dfa593a7ccceb82371
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6df754a163f84727a17d5be782f54e56
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7be7a0178ba04649aa036447b4da8485
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 561d75124315465587f84698b58c2b6a
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b8d78c1f179e49cd88263a63b6ba8193
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 434882a24a6e4e7988b8a10a33fc5f69
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 39d392955c164193ae5cb06ee9b38641
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b9d87f26f2d74e81b07f4035976f91b8
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bdcfee30ecf4493f8093a057dc897ed5
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: acd2901f82e44de6b602fae254f636ce
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d863489b3324b8097b9abc9f8b1950f
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 420eaaf0110b4ffd9149aa471248093a
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 430288b0274d4153a154d0944c2c0cbc
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e20510bc6b5b4256bc9fe022ad54f188
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4269bdfa96a940fe8e5abf3276fa996a
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 87605fcb23af4c108efe2072de2c95ae
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0dcc0c4a35874609a88f05a1035b0484
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d38bfde9aada4e1d8952254124603ba5
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b27b439eeaf4b9c990d09cd6a62d3ab
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: da781b7f688c462a9c30d69608e89292
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ea23644a049f4c71a0a241865ca5687f
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 59f568af370a4a91a086a2e3d58e0d00
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96a6c90dd73344bca8dd769c25cf13a1
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 03bcfd5e27894c659c7ba1560ea87465
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3924b536deb44e0b34c7312a99e41bf
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1ed23dea6564edaacb186b4a5020046
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08c1deb7d693435ba7fb3057cae58cb7
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fd507fb3021343b28a1c826dbaf34732
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65da83b665ad4d829098e61574caa833
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eaae05e01a23427c8e802034d67c0e68
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 83b6ea5e5f8e45f0a901f1e1ff0683d1
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5661251b3f004458aa43e2acfee096b8
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51d0653734e642c1bc2b0dad52b66f97
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 684c2c4181c8469e8379c855813b4282
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc24e17f635d4340a854ec6eadcd3999
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 42f165048f3a4917b9a5ca91f1d51fdd
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 24c01130421f42008a32d53c5b1a5522
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce2e2e17cd954d1d8fd25408f3fca5f3
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a8cc5a6d17744e919542f263ba46e0c7
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: eec415313ece4816ab1487c4f90559be
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d3a501f7367a411ea12357cc606f8bd2
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4fd34f91689a471580eb0553a60ef8df
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c12a3119c09240868523c8725b57e06f
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 89ecde86b7b64508aa4098b24c918ac1
- **9.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1344ecdea92940f0944a6fb4b3aa1315
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d6974a7a4d4a423b8e7694968861769a
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 487383ceb4d84ad89268d02ddda09e26
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: cae7036698c64d2a9baa873a18119c24
- **9.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1848305beea6420f9207683bd44262ce
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 062b4f01e7ba4bf682ab3c500af5a9d7
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 814f216e030e45c089cebdf3e981b592
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f8363801366044488b6b4eb04bacd0f0
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 31a42c318fe04f27aca9d3c0c0d50997
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6449a481d8f482198c826b6550bc07c
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94495e9b73fb49bbb5a977738def74b2
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 8ed6f64074a841c29ddb11364b8156bf
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39bb6f42b0a4495285a3dbefac1e032c
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c4aefd7bf7ea42618e44f00d903f71f2
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d3c565b717747acaf159812daa4ba8b
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 4d7c4e8e30e74e789149c442ec7649b9
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7553b0f8c034e9795d76b6618d6fddb
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 40983b6f121844e985755e98ac21fc9a
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7676698db111415aae29ece9d2f33032
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9141fafe5fdf4f29a04acc0356a31250
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d183eb5fbb249619b8aeb875ef5bc2e
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1cd866b81bda47a890bdceb4dba183d5
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ab2c26952de40ea802e7de0835a4878
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f8b27e56650a4931859451175027d2c1
- **11.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 641cbf7a5a78480db7b9edc3397a84c4
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 69064adbf0654a5a8c7f6e463fcbedf2
- **11.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 903942ad0bd04203a8c554342b44872c
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 6b31ba327f3c4fc19e83e32f902a0bbc
- **12.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 59ca635161444df38ac32bcf99ec6519
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f608bd48bf004391bd861c1bee81d305
- **12.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b1839e88a4ff4355862d1d0101a62a7d
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e4b2a88fad96426b811e684237707cdf
- **12.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b87069da3fb448e3b32713214a9f25e3
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8cc4065fabf8403aa72e6becac64e303
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e9be62f998249ea9e4e679b69e32e30
- **12.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1430fabe3f1f4982a59234b83a282089
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6aaae970930d4204812855728ed661d4
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7e81618f0aa43929a206bb245915f47
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 73dd63ef29e84884b55c2a2031eafdf8
- **13.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: a75b3cc373624ae499fa276e030bb5cc
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 648ace64338b46c59e6ca9714f22deae
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 471a5de589e84d9db1c79a9761c9fbef
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91b6b8db5b554779badce091e2162ad9
- **13.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 98ef42c0359e4fde87aa0ecb0667f408
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc130e804cfb4ccfb55974048600f4a6
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7a1713432b214a8ab8debc8c6ae35d65
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 881e4a05bdef45e0adf557ba2630c251
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 41bcc8254243440fbf1ddf6a0f675e03
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1fe1c76954824ec5b081861a3a612536
- **14.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cf204c1e6c7a41549cef135cca19c28a
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b7e1dc19ccd4097b866d9a4f4d84d89
- **14.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2691d8add34945e58b1dc82c2b597881
- **15.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38e0c84228ef41b1bb228472fb1f20d0
- **15.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 33e16a16ccd942cdb92b66d15311ae72
- **15.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a22cbdcd79644f18bdda0b678dd12656
- **15.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e5d129d4416040d78e56766bd4765409
- **15.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 171a83eb3f744fda882241bf779ebd9d
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b40a3d18841747ae93bc999b87cea892
- **15.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e194d1d146a40e690b791f7022f513e
- **15.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3ac32a76e0f14ff6b878d4e4fe2d4eda
- **15.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87399b02bd1d4e609277209a3e6fff9b
- **15.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ddfe6d4b9b78430eb4cee12cb2e240f8
- **16.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 21736e0d632c49de9efe07b4e22a08b9
- **16.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: b41e71e76d8b4a609b4026108fe2d188
- **16.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff2beefd703f47e6adf0faf7ddf573d1
- **16.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a4181043cca4cb694b7133c7b5b8b90
- **16.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6630ec58618c4da4a44de42cb2b65331
- **16.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: fa7d0124d48a4fb9ad8758ef87156635
- **16.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d20e167a27743ccbcbbf3330e6ab49f
- **16.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9bb73e290b2b4e2b8e0a088e124c2bd8
- **16.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ed1fed8b8d6a44f784aaf6cb0e78f739
- **16.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ff343231f53b4223a11ecb4a9e05e619
- **17.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38e66312b2cb41e4b077ab48a386b5d8
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2af0962a118c409c8bb283e42ed30e01
- **17.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1d1e33c663e43fca9dcdfb783235e70
- **17.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 45569e2096ab4215817b2742969a148d
- **17.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53e4bfaa2c1b47c5b84d01a63e0e4c64
- **17.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b47e7112e6f3462ea563e2fdb8280c67
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34cce7b8b07a46469398ccf0ce840f4a
- **17.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 64a99f2e8b9b41f783078f70068e43a3
- **17.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef87bf51dc784da288cfabf427cb94ad
- **17.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 82f463008b7447ddb917bc1739750960
- **18.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2ff3c47cb7c44688fdf6dab9bdb16dd
- **18.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: bae300ae767d464883c27f21ec7f9b28
- **18.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5925bc67ad4746c4ba7150d443cf9e89
- **18.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b28599c1b6749a2a94377fe280ace3d
- **18.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f98c9ce4f9b483c8000b9a778c865cd
- **18.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 6082feb801f7442eb10bf4b612508cbe
- **19.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7acd339de91475796364325f5a9eb6c
- **19.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e870cc92fdc146aeabd2b85f9a6a8147
- **19.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9cafdea47f4e4942a0822fc4d0f324a5
- **19.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: afeed5172533449e8cff085449592b56
- **19.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67b82ba6931c495ba535ad9dd9e09a7b
- **19.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe28addc930f46379782c88aea78d01f
- **19.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 09dfec49bf724000961ece369e21cbe5
- **19.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 75038d1ca66f40ee84fdf943a49ff41f
- **19.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 32d59009e5da4ab19a8fabfe2959802d
- **19.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b7468940b9043df8342dca7875fb5e4
- **20.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84bc5dd97afa4635ba44a57d48a42e71
- **20.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6726cae646c44c72b4790b8a61adfac3
- **20.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ad1c58f5c68450c8eb49e2df65f57a3
- **20.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 536e6a3ce6414863ad16bbcb793dd1b4
- **20.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 083b5cb1358648f8bfa851c0a93d7f5a
- **20.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c6a29f854a5f428f9c5e9a3e519890c8
- **20.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ec24976ccc64893b75093a68cfc5e88
- **20.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:412; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4addf7c368924d7a872859fa6370145d
- **20.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 394d67c08dd14249a0a7da56f2cbd215
- **20.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 899b0a760b29450dadd12e17a6f0c5eb
- **21.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b5752902aea14b649fe7f17abc4844d5
- **21.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1191331c9569495cb021337f7c3be00d
- **21.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d42f86312d54e4ebf3c53b0d05eca95
- **21.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 849b2745f0804cdea451ad5e5abfe644
- **21.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ad83587a3b7440749289328d709da4c7
- **21.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7f9245e9a9504d5cb5aa2a6dd099451c
- **21.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef27f53efe9f45548c64ac859978d579
- **21.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c536c236ab00438d913b0f6246c641be
- **21.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ea79bb4faee4693860feccb702a2388
- **21.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:436; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66392351b7094374b54334f62e263e12
- **22.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 190d60cd6d024954b14beba92f4a3f79
- **22.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: af5f74c96877497ebd2648d2d8015a02
- **22.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0b99f7e6b334c6bbd23eca667a0b77f
- **22.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 24fac62146f34875913739268cc2e9be
- **22.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f1a3b59aaf6943daa0391abcc89bc73c
- **22.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 04d911e0512d49aeb538c5a6da371349
- **22.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dea8fa37d06340ec99cc6b47e13d70c6
- **22.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e1d25171ced45f6a34e1b7fccb6ce30
- **22.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b2e2902bc54543f288788aaa05fc8bcb
- **22.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 15def84e50554b0c919a09633a6c3bc1
- **23.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3da6180ce0f7484aa2ab5010889ceb04
- **23.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47645502890f4cdd8eae0f154a3e5ef9
- **23.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84b553903f2748a9a3dc73d6d47c2784
- **23.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 80d7ae5362204128aa4f73c12899701f
- **23.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 667cfb6a61a54f81ab73d31580561d5e
- **23.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c03c2a3b9704fb5b7403fbcbbf62039
- **23.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cbcb8200dfe2432b868330ba981c17b3
- **23.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 08cbec90df26449a81930603dba91a55
- **23.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c6aae73d6bc24698ada7506264ae11c3
- **23.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc6e487bbd7d4e5d8e2a3121a2c50213
- **24.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b7dc3b29ba54adcace0ee0093b8dcb6
- **24.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c544605d7d124471947bcfdab1aeb5e4
- **24.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af3229fcd93a45b587a8da4128b00477
- **24.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e3fbf0b7fefd471cb3758da60d0f74b2
- **24.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f63c27bafd1e48d1b89af49b4ed243ab
- **24.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a7c062a3404c4e26b0428e6594fed4d2
- **24.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 45e32edd1612443db8c9ba44fed5cfa4
- **24.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d947c4c78c024d7b99d9dd0f30694499
- **24.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 998e7d9b91164c2da1090dc88357a7d3
- **24.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: ba8f62e2f57d4599a2b4151403975354
- **25.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 42614f27710547e9922c2f432342a40f
- **25.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c6e310c24dc4c1ba34793bf09e33442
- **25.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6c70a686fa94926b8151549ccc35bd8
- **25.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d210dc94087a4208828107ac6efd0321
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 970ac23a93cb45beadaa04d7cc18be61
- **26.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 24edaff4cc254eaea9c608acb58033aa
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d0f0f6b0561e49988132668842ea36ac
- **26.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 5b7494133fb74dfd9c98cad361a4326c
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 683e2ce69de240c486d57e64201101cb
- **26.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7854d26aa7874a839dd602cb2c1215da
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8308807df9046f0a04e491638ce69cb
- **26.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 024fa0ac72d24d93aa7fd0b34d25719c
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8bc4b5f2004949e9b1984fae7e5dd089
- **26.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c187034d58d41c79beb24f8270388c6
- **27.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5457d92c778c4316bdd27a91cfa0790c
- **27.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 7302c510a45941c78c7b813b299fd674
- **27.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36d6a76b58c24869bf88942a204e3851
- **27.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75672df2134449a5861675020ddc41ee
- **27.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a3da8779cff426288d211b49cdcba7e
- **27.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: d4291f7643154f8f91bb2f2f350fd921
- **27.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a5e3db2a0f6349cabaec78a1bec50e2e
- **27.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c209b8751bce476599dedc252503881d
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a0ba862946e6407f9e1a6ae0b30a445d
- **27.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5ec481db4d2c432e8781b4848fcd8e95
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12c4d21a900b4c7ebff71448f5ac1e79
- **28.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc0de5f6d7e04ce0be180b29bc7655bd
- **28.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb4f57779b47474d8e518bb0cc8a27bc
- **28.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 41e0bc6bc1ad4097ba46e72cabde00e4
- **28.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3703b433bf3f4148a744ee8287a2febb
- **28.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1877d8908e14e03891609b0ec839ed2
- **28.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 43db1765c49643a0be44c26092aa48ff
- **28.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: ba5c714e06d54400b4348b45a4f36c67
- **28.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2039166b66cb400ca4eaa1da2429f47b
- **28.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ed961ea2dfe34385a0c80294c043427c
- **29.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 985a6f2ff74244a38f803056468ff278
- **29.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b40e8716c0d341f9a4828ad88d58e673
- **29.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 698713b7a55a41dd92b19319b563a790
- **30.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5139483e84c4426906a1df25f758df2
- **30.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c72cf452cbb4423ba88b6c26119990e
- **30.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 9244a5d37fc6472c89c7d650c382673f
- **30.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1bb260999a1488bb83be401aa936991
- **30.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4ca9853b6f3c4b86906084859bd18a52
- **30.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f1e06a7a31e143abaa88537ccca07949
- **30.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e71ddf1913854984a7bd4e2e9a80fb4f
- **30.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4a976d2e7644dd09f1bff3017fe790f
- **30.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a2b69f3224d4d4093285c646182cc33
- **31.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa4f0fddca584339a42224eddd36e201
- **31.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 76eb42b48ef34291b7c399a5029e4f6f
- **31.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 92c262cc81ba4c1a81ebd8fd57d97ca9
- **31.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 04f576ab50654b7a86cdd5d7fce6e53a
- **31.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cde5b0801816423c87ed9c1136f828f6
- **31.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 38d76ddf04e040119f2abf275146b0b6
- **31.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: acd46a429b05478297da608b2abe2fed
- **31.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc09ccb7c9684650b7ce40abcaceffcf
- **32.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9893d0ec3f9649b196b1fd675bf171ba
- **32.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9d1d132d6444443f89dd2032387443f7
- **32.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d74ab96992f84740ae4896356023cc90
- **32.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af4e3ac3e90c4bae857ce77a7528d545
- **32.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e90a4db36b174ad3be8f76aa2d169d72
- **32.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 246e22b4a4b449b6a9b31c8dba341ab2
- **32.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d20b53ce0f524e3aaf13dc2592c0cb36
- **32.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ec4bc0651fb4c3fa0334412c5a5f8da
- **32.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bcb1a6ec297346e596cf12e76b9c15ba
- **32.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: b02456659e4b4306b29c82f0b67d04cc
- **33.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 382a0d9eeb8848b79d99e7c042d2fac1
- **33.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84c524f1f5764a5487d7c8e128f04ff1
- **33.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 595427c3829442519ac7a57d2d8f573f
- **33.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 64b0801d17ee4d0785d8b90070f784c0
- **33.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a235515daddb4fac93b4cb2552df7870
- **34.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 205208167a41426c8d001cda14f55298
- **34.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31158f0c3bc241c1a0f7de5f7bfd68db
- **34.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: c5ebc29ae1b84e14950f82f21bed1ced
- **34.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a77a506ec21246eea94acba07b9c4827
- **34.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4557677c0ae648c99c6df4ff1db432dc
- **34.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51070da8d47246d5a1ee9682a71ee068
- **34.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2c10da55939547b9873a6742e1afd424
- **35.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a21332bb249d40ec94eb956464317795
- **35.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4686ef9f6156404ba9286562840ed5ca
- **35.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fa38718a791d4796bbdc32ef198587d0
- **35.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f500858ff7554854bb992915e5edfe9d
- **35.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0c3f2d569d246cbadaa5fc8dd02c886
- **35.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 52ec8765d51e47d4839791da99ebf6a2
- **35.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5495ba96ebb54d6ea48b4750ad3b476c
- **35.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 285a3c5831b9479391f39f7adc63d05c
- **36.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 172a3382d6934b91a3940fdfaf25760b
- **36.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca97a314027c48ccbb71f872d52b0ab1
- **36.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5a026f6a1cd475099b835dff8571d62
- **36.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 93915032fcf84f4cb4dfdc42b1b7c29d
- **36.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee0ac0be536c4446a56eacc8dc6c6c70
- **36.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 081b45ed14e3436183fc9c3b1ddd2731
- **36.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b95e9037ade44a8a94cbe684c1b88a10
- **36.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c16424161d06444baf19f2a6fefb7af6
- **36.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0c97d6652de47cabb7499d45745daed
- **36.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bec830abeee84a3ab4853dd5ff3f5bc2
- **37.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c7f8c5c6374a49c7881325313c063f2a
- **37.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: dd826292ed094b1f864a628c366753b7
- **37.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 19e7b8157795450999623a69085d198a
- **37.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:756; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c36d7aa892aa41acac38639b8ccfa766
- **38.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3448fb6de417458c9f74994d2ae4d9b7
- **38.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:768; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 92816612917a4760a0018f9135457ab1
- **38.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 63fb8061432e498aa4c7535997ecbdae
- **38.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5892d31ab2ee4d32a59b35b6d5b248a8
- **38.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec853b57841c4e24b79587591a5278e3
- **38.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e7ae386392af4e108cc0cf58070940b8
- **38.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:776; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 45f2457c8d6c4fdb9dcca0af7c58f41e
- **39.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0094414a139c46fbaa14864af181a580
- **39.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:780; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3e7ef4907c094abc91ba2e56da9029ef
- **39.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c8083cdae98346438634372b0baf5aa4
- **39.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5131151599a54473a0a2173362fef7b7
- **39.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ab6cdbfaf64a4aa2b3cae65847747043
- **39.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9300ee38bdb4fe69cb252be769e1674
- **40.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7f622de9ea664b7e97ee52e0d0fb32f9
- **40.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 864938f86cfb4067949603565efd3840
- **40.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 43b009f0ef4143c2b30ba9d8fabfd34d
- **40.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:804; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84ad3bc3580b4f4abd2c223e4ac88cb5
- **40.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fae61c468bb84c8c8c13fd65d0056d05
- **40.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f0354192f46b4e9480aebe5a2c2d45f7
- **40.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 751f4149029240749011774b2103bbcf
- **40.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2aa519a36eb4e48897c33db561de6d0
- **41.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 553fb18a880a499ab2633638f347d709
- **41.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 47c096e2d340457f99a15dd6b56c7c96
- **41.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a563a07a8aac40f6b7b2eead4145a75a
- **41.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 308d4c36842e4e02b7e0793cce584f29
- **41.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a766850347004a8b870daea69b99ff2c
- **41.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 41f0308a574e4a4e8c2f2d62499488a1
- **41.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a9a2b606ceb4bfc99cd42ab5c706c27
- **41.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3fa32914241f40eeaa6818c229b96038
- **41.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24d4dcfc98f1476b9869318aa86ecc88
- **41.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 78ccf8e4a8094ee4bc73c3143987c583
- **42.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b36513281c1454aaf52ee8e09cacd16
- **42.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c370d61e9eb4e5c8c0bcf03934249ac
- **42.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 113f99261c714a4a94b50e9da8f9a0c6
- **42.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 54dc74cf9ce54ded94fd50c333258a64
- **42.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d5cd70fc063349019041e9c59e552f21
- **42.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 90f3888a7c504ad59399e2e653253979
- **42.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 932c3f4eee18473b885ffe95eab2bf5b
- **42.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 5d6728621030498ca527961c8d598fd7
- **42.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e669dcb07b54b1ebd71e4bfb3be6682
- **42.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7d56ad2658b44029a1f0f8fcfa9b7a75
- **43.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 603d9828e7e24acfb83762f72bfeb1ea
- **43.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 873ace2198cc45abad4e04ca44dce211
- **43.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ef1503866504726a44e3a572b8b5839
- **43.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad920fb410a4410da074d1638db15a2b
- **43.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48d1a581da7a4a3a9bf4a5915646decd
- **43.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: d37b681bd9bf4be1b2ef9fbd3b0cd01e
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa50efcbeb3e46569d3e52006461956a
- **43.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13fbb51fc846452a90971ba0476f685e
- **43.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 150a3196afbc402f88d04e99ed5221ea
- **43.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 562824bba00849baa33f8cf68768fe86
- **44.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e42a2ba0862246ddb26846dfe7c39872
- **44.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ba8e5106d294aa7b815551ec32eff6d
- **44.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b01d977f9354dc4b3f2eb7f86f1f004
- **44.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:888; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 8f10027f4e9e4b4ea806e10bd7af6a61
- **44.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 312a5b8205e4465696fdf54dbca10d8f
- **44.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 718f55d39096464a8afa57b2d8ace56d
- **44.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41aabf5081d44f1496c8dfd6fcdb8e2c
- **44.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:896; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 440909df68d1412db9c308c593eeaaeb
- **45.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e2c6273fb96d40998ece426625812751
- **45.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ecf00048141744eea6f9ea369ecbb9d3
- **45.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c6aa7383b0c4be5b5d6aeca04eee578
- **45.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:912; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 59bab317344d4e3bbfe30a51ddcff8a6
- **46.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 496c2a93ab784d8cbdcc9c0dfce98e4a
- **46.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b562d0c13211467d8862870b8914b591
- **46.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09357ba108934a3e97b1e19367f0c2ed
- **46.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2bf5a474674450f8cedd9aa32897d55
- **46.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e935cef24ba14496956c8b58af7eef70
- **46.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a93f1acc65b5408696ca1489a6f08d68
- **46.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 42db97870cdd43a48b5759102ef87fbc
- **46.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 65c5751e52494332af62846a35a6f59c
- **46.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:936; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 70b5e26f7d77405ebcb37e9560fc874a
- **47.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e2fb971bafc3490484e51889a9b933f8
- **47.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f33e30e45894151a10c830415f0a084
- **47.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24806d2ac7fe43de9c5720df69fa3d78
- **47.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:944; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 16bea4faf3a7432183f9c5fc6c57e3db
- **47.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53a2a5f19c1747d2966c4710e6ec5317
- **47.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a58f4bf2789e49f887a968e0c44dbdb5
- **47.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f318948fd84949e89320992063a92703
- **47.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c9c60859d64d42eb89b8c00d4cbffa99
- **47.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 340168ab163e449bb0b36bdc29fcf6fc
- **47.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff61addeaa1648119de1f71a12da21fd
- **48.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bd57c142a1a1419ab01a54bf9bf95053
- **48.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ffad748d4cf445abb18aa678682cde67
- **48.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c179c350435348c8ad5b8d6e818676f6
- **48.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:964; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f46d74defb7f49c2af2f285e1125f81c
- **48.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f7a7719799264f898f7a5e7ea1732218
- **48.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:968; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 18f8f382d86e41a3a3ca4a12e58a2a1d
- **48.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f69f1ab5fa846538170951d81a9b0a5
- **48.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:972; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a08c7d51d00946e5a593248995d96dbd
- **48.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a899193d9fc047aa90c61322c9bb6ea3
- **48.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7533a67474634ede92dfd59f6daa80b6
- **49.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f895d4e5d33348f3924d1a6a1e282ce4
- **49.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9267cf41f4ff4be2bd963705ca30b23b
- **49.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 841d8fb2c25a48a48465c1e17c533d15
- **49.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 22f58c8677f548fca2d7f42ec930cb27
- **49.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72261c76052f4005b7d221fb1fc2ff8b
- **49.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:988; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 417871a58bf44829905e7f5e999d573e
- **49.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1103b0a0844f46adba53206d3725fee4
- **49.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 9cb12ad9e58a42ce9b28cc4c795ba0e7
- **49.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd9f0a5e6fc3437d9238fcb09f065842
- **49.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 527fc2810d474f4f9c0d0f4dac259853
- **50.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a1d1ff9abdf4fa5ae3732d7ed477db1
- **50.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: fd4db0e26f6f4219884939962346d0ca
- **50.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c2bfdab31c543328f7139c0f76ea524
- **50.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee0032242e374554bc7266ffc01d1895
- **50.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c33fc4aa7fce48a69da33bd9966e5864
- **50.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: dcc7a6591c6f4e28bfb11cdee7df85e0
- **50.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7db4049437f41a1a431773d1f832fb4
- **50.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1012; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 525bee003e9741ca84ebefd903c84197
- **50.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eaca764bfce94162b0f30534b18b261d
- **50.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6303d6a3f783429997ea59e373e4fe84
- **51.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ff6367bf4ab4fdc9da3c2315e7c7705
- **51.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1020; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 60560ec1a0e74016a1a221f23f54ad6b
- **51.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ad883a2185434fb1a513f8055f246874
- **51.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 0fbb5b73b803442abe2fe6557a873d06
- **51.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b316ac903684589bebbe1ee0c38c160
- **51.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c72ee52e53e4140921a5cb1cbe2e6be
- **51.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84c650bd9c9d4989af283bedaf2906f0
- **51.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 1a2bb1f0c62040cbaf284c07f9ebb3b9
- **51.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 09d1dc4fd8c04e5a968ae3c8256ce458
- **52.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75749802d5be4940af258a9f4c52a3d1
- **52.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8e8acd436434c75ae30a7c841413df6
- **52.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6f9d38f3a90f44cc8c3386d61692e728
- **53.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d6fdef266b384d8b923f0f10e5223293
- **53.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6761c55e8c824267b857de518d6b370f
- **53.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef79664ff1694c55a1d62c68504bad5e
- **53.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33a2a9e9a935410985cff2237e698cb3
- **53.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: bb7022d7ac9c47ec9d5c50ef5be3223f
- **53.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef84873c4c304cc6a331553df3dd60fb
- **53.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4cb26fa1573343888a0c29671774a120
- **53.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ab40d77dbf94a4980cb0695955a5b1f
- **54.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1080; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: d3ffffb76d2241a99a9a79a3fce66af0
- **54.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8df5cfc0b3714ed295fdc9e655f8d87e
- **54.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e2e9f27013ee452d8d18a9b6550faad9
- **54.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9630cf1f4e3d4d628687c9c221b05cf6
- **55.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1104; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c5e3441faf5b4b09a22ee8338c671299
- **55.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8f75297aa88746c58886ea431f70da1d
- **55.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b8af6c3db024a7f948c7b88ed11850a
- **55.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de5de17aa6424522a73cb74a4870dae7
- **55.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ac95b8265e6430084f3897ae039e85f
- **55.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: fdcfea321e0f469b8befe31a665bbc16
- **55.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3a732f8547d4d6a9ff3d982d5a54bf7
- **55.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ed029f19fde24a5cba675b90dfa02e72
- **56.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51f1ab640b1c4e35a0b8eab1337f579d
- **56.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1120; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: feb3cff457a14328a744c0d53e10a799
- **56.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b3ee8c6995c4a378c9f717bfdcfc395
- **56.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 73f0e5b84cc3491792500d35958ce3f8
- **56.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f747349978754b07800032f98dd248af
- **57.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 12f70831d8dc43e5ade57aea597860f6
- **57.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e607d61f026f4dc69f0d781cf8cdb13b
- **57.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c9869f39f2048869b57958476a04df3
- **57.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe6cc6dfe1914ebd94b7d9d6dfde1d2c
- **57.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d9026713372c4ebd83c67038538fab44
- **57.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1152; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 5e45efbf27cd42439afe54208a7ed63b
- **57.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d05a2cdd04f4a92b73ab9d58393719d
- **57.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d34a4e21c223402c82ca0c0ea436e683
- **58.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c739ef0175354fe1bc8379b970d80169
- **58.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a038269428144ca5b97621c847ddfd93
- **58.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16356b42b6264204b408b5a5f3de9489
- **58.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e9a3bdd12f74def96dbe8d9a55736a8
- **58.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f2147584806a4f71a85dd94772b4d1a9
- **59.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f34d297977f849b795ba6995f4fa88bb
- **59.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ee6b105ff884a10856b26d4ea355dfd
- **59.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f0a2e104b2cc471b83dc80716e7e655a
- **59.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c065b9a738054adf982e773547f16267
- **59.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1192; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f02f8887c70740d49e7ec55742c56a40
- **59.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3464496eca2a43ae844bb5798eb16363
- **59.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31949509dabf48d28d7b54543a74408b
- **60.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e7efc31da0647afa1fb5bb96f35c413
- **60.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1200; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 74c4f1b1d3794f428560d81ce8b30fd9
- **60.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 872427a6cbeb47cba7556078b01a9194
- **60.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fd84faeec3ff42c884e0633a85467b4e
- **60.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6fc47b7dc4a343859e88937f799757ba
- **60.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 0cdeab9ace034fd9852e8b1efff88fd9
- **60.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ab684880809485583381b1046dd8395
- **60.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4bbb46623df6402faa174bcb740a8257
- **60.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ef00918aa25400095250a8164b6aa15
- **61.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1224; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6f4304ada31e42ee95c9d10a530fbd63
- **61.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7bf057e10a814f6395350ea6f8f5f4b9
- **61.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 528c522529fc40ac8c929950f32dcc7b
- **62.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 631f6b58dd1a4f189cd540b9cdf8fa8c
- **62.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1248; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f4d457d9383842889ee3dff66ca2eb5c
- **62.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a97f3fcbc7b94e859901f8918c9df33b
- **62.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 13e0d23e005544fd8b77d3c23bb4c44e
- **62.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 46960d8a2eba4af1b4589bbe460d2e7b
- **62.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c593efb0d284052893f403dc4eb0d59
- **62.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1256; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: fb9720c1ab7f441b98def94595485091
- **63.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b782fcda85c4c149962f7990f212f79
- **63.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 26502314268844189a920223cb01fb70
- **63.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ab3f9e6995a4c76a364508192f1001b
- **63.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 5fe403e2d0c04d6eb0e2e81b8884502c
- **63.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0b79f4ac7dd46c7a633925779150a4e
- **64.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 01f5bc289ef24dc6872a1d6e5f684ee4
- **64.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ef096b75758480d95e3ccd284b1e4f5
- **64.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1296; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 54e92e62ca98428190d1f9b9724649c8
- **65.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 269ecf1c3c524799a863227d51050dfb
- **65.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ad90c4ec5404c28b927257ca08dd295
- **65.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b56334f1d70458aabf7f96d64b0d650
- **65.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ea675f24892f413aa2843c9634466bfe
- **65.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1304; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f66badd19e92483d9636b79a1d140002
- **65.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cb5d2200795b4f91b525d8de940c49b9
- **65.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13166f0688cd4551a8ff2f9941f082a9
- **65.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 898aed6f63c342e2922fb5bbf7c727d0
- **65.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1312; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 02f4b869c60e4bf6801bbf34f3016749
- **65.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6145194b742e4610b29bdcefe7b1f0d8
- **65.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae40b74f87694f5db8f7d51b1e98ad47
- **66.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa09055648804ca19b19d7b1b3213aef
- **66.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 571c70750d7e442d96163f566de013d0
- **66.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d40c744eb8b49c98e6c2f44fd5ec1e8
- **66.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1ece452ec0fc4d249f4ae8cdae3dab24
- **66.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16f8da58198545e5b97d7bb8fba11c0c
- **66.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1328; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 491d05c9bf004c4695ed54367960a201
- **66.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74047d53837b495f8b18406524cc571b
- **66.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 94aec811fb7b4dc99bff933fd018d052
- **66.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9cb0acad912041cabc209e4475451600
- **66.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1336; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b98719998d5943a3bd7d0e1e0254d801
- **67.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87f8cb614d164b69b2d724be7d18f0cd
- **67.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 575aaea777104d799f9352953a9b7df0
- **67.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 154ce8a74122464f8613a2a0279b81d2
- **67.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1344; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 546132f7dd704f21b8f3b522d51d0501
- **67.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2543069811154cf1b54659c9aa4174fe
- **67.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d6812e35dc484b4abc2cf49329b34e0d
- **67.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5c887d0c492417d975f29a1d0fd5f14
- **67.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1352; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 92347d66da5145f2a70b9bddab346c4e
- **67.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d5d3421a1df64b63b07abed1f8c71f3e
- **67.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ed3a7c28fb2403cad525b61794ee9f8
- **68.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb94bea6445d4a6c8143c0ce82ee0e34
- **68.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1368; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 13b652731c3544e489adec5c54a89443
- **68.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58ee93372321424ab347b1b915d3af72
- **69.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 692d2cd2ec3449a5863e3d18c01bccc3
- **69.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6eff88f25e224c598178dfc59239eca5
- **69.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1384; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 86034ab0353441888a403481ca57099c
- **69.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 312001a056b0426b8182126444e4a224
- **69.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a85e7a874c64698ab6a8db04f7324d1
- **69.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b1ee746add374e72bd54e29add1e6a09
- **69.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1392; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 969edd85d9134ca085bbe23f899b951e
- **69.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4414eba7cc544a57b5912a064d05ec71
- **70.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9470ed9317394022bf9edbf97967dc66
- **70.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 10af46a028954925b3598f7358ae2e52
- **70.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1416; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c514b0c38dcf4f34a46c511a2196407f
- **71.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 714f54d5da024ce9b540d257527ccd61
- **71.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b9eab1ab21c4c3aa08d6680d6c67b69
- **71.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d8c556c45fa34675b3dfd8969f870d6a
- **71.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa75206bfce2482e88101943f9fc14e4
- **71.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1432; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 72628eac82af4b68a4b2c98e9c3b112f
- **72.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 451b60635f8c4d24bc28bb07ebed0c43
- **72.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c419c67d3934d8192b73dc6bd6fc906
- **72.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11115a312d5d4f338b94c6cf4f72d8d6
- **72.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 85630bb40ba74dcd8e9e2badebfb0416
- **72.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f61169dc9e01471baa7b04885631093c
- **72.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9f61358fd3143308079051cf0a52b5a
- **72.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a89a5d1efc942a7862b33d02b111774
- **72.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b382d7af633f4a039dddf8aa0d69c034
- **72.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: bb68e3c06eb84a3d8dd83a1a19a0e891
- **72.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d200e2997b604acb98ddd278e49b2160
- **72.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f90e1fb48f9342d1ab6953e0eef3aaf5
- **73.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ee957b221bc4abb85fe98efe6d08012
- **73.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0015534126c943a3b47f0685b9c32c1c
- **73.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6043228e977e43d6b108bc695e46c04f
- **73.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 431e6cacd2b74819b7c18a4460543222
- **73.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 90ee1c17a78741f38f8152f26a4ab7a3
- **73.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1476; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: bb74fb0668514962ae5cd72d2939e5f0
- **74.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f102eac1594462ba5f4985e5b117d02
- **74.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: abdbb38baaf84509a3d8a8bb07ff207e
- **74.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32924d9a76c74a8596dc902557f4c025
- **74.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 478d21ea0088428aa98f113e1f80a161
- **74.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: faf223b7f9244bb78f435de00753418f
- **75.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff5ec36daa9b4f419bf57fb7809ea167
- **75.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0706d6b0aebf4b109e2248d74fc4bb1c
- **75.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 7b9e2ccbe60440b88afa9b07359e75ef
- **76.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 57ca84b57e5c44dba9795504e063f00f
- **76.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2877c64ed644417af7980f75000f7f8
- **76.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 90acbdbcf40445a48fb3552a91e4fb9f
- **76.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b604f342f5634a2ea4350b5a9d76af69
- **76.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1528; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 17f91bb4d2e34dc78054503ff1b2b3a0
- **76.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4680519cc3dd45c8afc532b5c538fbdf
- **76.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac34a449f85540f6b864b86cf4455509
- **77.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58c1056a9dcf42169de8cebd72bed10a
- **77.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bd691bbe2d9b4532a0cd16d0d09419c3
- **77.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6830f0d78b6e44f9845f642e28f75071
- **77.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0732bbbaafd84dc4ae650620139a7a4e
- **77.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 693eb736e1774dd8bbab058c11403dd6
- **77.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c9f25cb5edf74b1e8e74399e0264fd96
- **78.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88487562a45d47508dc0ebf751dc25e1
- **78.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f2e207fcdfa0499fb88bcd1aa1e41152
- **78.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e37f4a4c26a649ac85b5bc3b19f69099
- **79.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: de78beff04654d73ad3d5173646de7d9
- **79.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9d1353ff59e04289afa1bbaefc9f32fb
- **79.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27da8b2d941e47a085184aa10794f719
- **79.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d66e1075837742918eca0ed3d2c2e873
- **79.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2421d02a7e3a4caeb6b173e1bbf401ed
- **79.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 61ec5fb35dbd48b6ab75d39d9f5793fb
- **79.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62f9a574196e47609030e71cc3167c6d
- **79.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 28ec0e2a98604f1a90cb9660a1db86d1
- **79.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cfde0bb1a0954b028861b1c80dd9286e
- **80.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 47e319676c7d4835a43e1427a6dd7b2d
- **80.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c357d1ac9dec483eac88bdc6592f226c
- **80.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b03e4d10a514154add741e780897bb4
- **81.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d6c2742b22c47b887cbc3a33ad8c573
- **81.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e276bdd0e82a428dbe454484cb0df75b
- **81.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1baa67c722b54c81925947d0cb8fd1fc
- **81.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aaf36d86a9e2455ab4a3837a6610f902
- **82.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a31455a16674763b4e02c9fd145b3ff
- **82.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64a28c0decc7447095ba36291905c2eb
- **82.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9af5e82e353a472cb97049277caafab9
- **82.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2452ca39e5aa476bba37df08353ffba9
- **82.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ae3110e0db034e459a3b7a1ac7daa057
- **82.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57064f522c604076b3b85301eb5e8d47
- **83.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9361df1db2dd4b4594eab5ad629359cd
- **83.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e2dfa8b6667b4da3b565c919c4ca0bf1
- **83.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9bd6434593c24cb58ea31505375c0fe9
- **83.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be849d2528df45e0adb3d18fcea091a9
- **83.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18c19dd1040a467f9ba0dbea2d9213b4
- **83.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9f705a9a48bc44ff882896e1a270ca4f
- **84.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff0fe3f25ec94b47b4e41a2f67de7690
- **84.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e88c15b75f2b44e1a17c353e8e69b274
- **84.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40335998b3c14b13bf0ff0e3165dba44
- **85.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: e0e69108d9d145889ac291d8a645d894
- **85.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a0f38feaafb74c14b37da118543eae8d
- **85.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 731751d5756246ea99de6c1d6112cbb7
- **85.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65ab29e4a81343ccb96f3e1714881538
- **85.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2b069252d6e14aa59e2d469647439b94
- **85.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1708; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 92cc421051b446619021a2a79c32be7d
- **85.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69e8816b85bf44f48d957bb0c0ec9291
- **85.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 97e9c6b1ce704638b85a08565cdc7446
- **86.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 742863794ed64763ad9c47f6aabefb67
- **86.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1728; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e64ff22ba6d64802974d239861295147
- **86.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bfd2cf2623a64bd391d668ebdd09c178
- **87.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b4a873c1fb5f4397906de1796226133b
- **87.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49a421be0dfd4809949b2f74a894e609
- **87.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 17a8b84cf79d4b47bf5cce1d9405d25d
- **87.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 85569df5a6114e6799c1fca2965223ae
- **87.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4576f532a2f4e259b1957b652008c03
- **88.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1b5286cc2ce42ac8ed80c43953e40bd
- **88.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd4fb3711fb6407ea05a7ea888cce72a
- **88.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bc30a9df238744078aa3ee63154b5ce0
- **89.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 78a6a21a872544e09260023cc21e12a2
- **89.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e098510886c4c01a797ef2c50f7c94a
- **89.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e5665c65b4504ec3a773ad13ce4826cd
- **89.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a75b12d05ef0486b9321f5617ed49573
- **90.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1800; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 64aac7673ac04b8b9ec6e2b8104f00a4
- **90.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2ca4dd545db547d89dd2c93e4b6c1469
- **90.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e6f0fc6d7044ffba6db4a213c79594b
- **90.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1812; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 097095f831fa483ca3de34d48c376919
- **90.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 09d77a363d4949a08f63a90c5db84a02
- **91.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1824; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d79560f05cac48df838fb9b596821c32
- **91.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 98e48665640c46a8a437e44300581ed5
- **91.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a447672531d4b23912e59293d96ab60
- **91.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1828; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ddb349356664bbca61052fc8ae8856d
- **91.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9953b0da4505464490a2ad47c76d4bff
- **91.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b46bc6fcf42949be83ade9b45d7dcd55
- **92.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03d4737e9fa2494c8a57424488bd2635
- **92.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f5412789035413abaf447bec19c271b
- **92.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f868716f8304483a3da69a09e142b87
- **92.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: dcb3542312ae480b88846bf62547ce47
- **93.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5443005d17b44e9dbee2562a76516e8b
- **93.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35a554dd1fca4d599ab4aa6535a75985
- **93.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7878c9c664742c98e7d4d68337e343c
- **94.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 97b2688cbcc540d6840b7938ae35c8be
- **94.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1c65562578314378a9d08ecfe94cceab
- **94.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 25b7273e484c41f8ba2449e50fa22620
- **94.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 896ed71add004619a4cb3ee906b5ea6a
- **94.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96b2d5b34396469f8aaae8bcfb0288c8
- **95.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8bbb0b759d5640cb8145e0eec2cc1788
- **95.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 46e4e73ec48244a9bf54f55fe808501f
- **95.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb8aaa3da41440d9993a6d3d345bcffa
- **95.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7bad6fc537544203b925c25a4e075886
- **96.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77825bbe7aa6483faeea289c10b3e2ba
- **96.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1928; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1d56ebcb114c410bbf4d9b69b8420906
- **96.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b8781d4da4af4997ad46122bc018988b
- **96.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a69bb855b514182b8f8a84ece6f5c89
- **97.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 69b2b4054dc0474bba1ab1797ef933e1
- **97.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60ab619f81794969ab7ca751b12a2e0c
- **97.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1952; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: a38f7cd9a8bb49bb94ba3906dcb37cf2
- **97.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3cc6dbd81f5940d0b2cd418e4e227b1b
- **97.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f5b8e2385f694121a21aa56d1cd33030
- **97.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a686089089454dff9a7de213071e92a6
- **98.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 82055b2696384f378648bf6ceed3c7d2
- **98.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1968; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4f34ec0d53c54456851c84530681e725
- **98.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ae98e2751ea44810999af5aa55babbe2
- **99.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 36678d5d284240c59f0d52a011a17eb2
- **99.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc54db46308041f8b06f88042f542e53
- **99.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 6d011d7a083645b98873272e27de8a67
- **99.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 358e8fac72244a0c8a09450113cc1911
- **99.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 120a0c4773f6409d82e7b1b09a611fe4
- **100.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 133adb296cf742dab5ad9207ca20e707
- **100.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c20ddd6b738440d9719674692f813c5
- **100.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 1d550bfff4294cf8a679ea145df5daa0
- **101.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3a97de9f7e614826a7177159b95b5863
- **101.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cea91c096fb0467181698258d7e9ebe0
- **101.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4615ddd21cfe4592a2c9970cd844d530
- **101.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1ce8a9fd99241dc8976a7818438de47
- **102.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2040; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c8c47d3bd8914bb18c0ae7be8c6dca64
- **102.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 71ec6f57ae264fbfab774185c4407b03
- **102.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 55e920d34adc4096a774a2e4682dd715
- **102.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d662121bef474cc5992b686fbad536cb
- **102.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5ed796d5cc947ad8101a213268a8a75
- **103.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2064; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: a88e3557e1bc4fa6a05824d58c5ff914
- **103.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 497f78deba1149cd8da113a4cf4d7b58
- **103.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3be71bc9beb4788a11ef9869ec46c72
- **103.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5feb34488b2047fb93081fbecb4e3cbd
- **104.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45ce830648d8416ca563562e4551e6c0
- **104.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2088; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: c9e7ee12aaef4c31b8d3302b755bb23f
- **104.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: baa3cf24029f4410915f6f7de86641bc
- **104.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0dfc8998db4b4154b608289d69345120
- **104.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 08b1ca676f3d4860b363f3a7c51e6685
- **105.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eb6b8bdad1ee46f99726daa9525a6c47
- **105.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 59312cddf7124718b602601b12c3e1ff
- **105.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0729d89a4a0643fdb32752945215169b
- **105.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03847f7d5101404ca5d75aa75ddc55d4
- **106.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2bf275a484564ee088a43152bd6f04be
- **106.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffc1bf84d66a4b019a36110477c8126a
- **106.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: a330028f5b5e44ec82bb2b8c846cf0ca
- **106.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f19bf80c5d204837b8ab1a518fd77481
- **106.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e8a237c36b6489da01aba2911ea4d0e
- **107.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c2276748a96f448b87d0c5792882c337
- **107.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b88ccc38331410e8201a16529fb54f7
- **107.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a5c50f9d44a349068f9f327e48f9fb4e
- **108.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: eabd7cee0ff2418f92081970cccd8569
- **108.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f3ef9ae87644f27936c5384cda80b1c
- **108.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9f39cfe70d2e4b6e9697455070bf151b
- **108.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a492c88e17c47878cbdca71633cfa29
- **109.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 81c7b4c54daa4a79bd5ffd38799da7e8
- **109.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 507f339b4692423aad8c7daba3f51583
- **109.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69287343e6ee448eb22d27dcdc3579d5
- **109.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 231220c367df47a9b252411c45caccdb
- **109.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b89158e7ae948e29d0362cda450cf23
- **110.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2204; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e17037ab2b8642889d05456f1cda4b62
- **110.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 12a77fccf6d74bfdbe0c5228e6b69e33
- **110.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 832a194d98194ae2acdd0bc262595930
- **110.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c98103754ebf47b1adc1b1c1cf586475
- **111.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c4e255cb93c34e9cbb0c256439cdf87b
- **111.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 40daa538237541a5ae1f8900c79b409f
- **111.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: dae1f53a30cd4975bdafc68afc5cbff5
- **111.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd56f6acd2a043c48d582d3253eb1cb1
- **112.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1d48323550284f639f4a075030cd54d2
- **112.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e012aad75d854110bb102a48bf4705d4
- **112.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c9a0d34f1eec49a791da27579490724f
- **112.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e8ee85df6ffb4949ae975555b1b2acb6
- **112.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 92c0651b2bac4294985f8437804d42e4
- **113.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64ea8682102549ef80966ec398bf39ec
- **113.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 128fe1a33a484a708626adc7e14c24a6
- **113.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5805f067705c4db6b8a1b8485edd94b5
- **114.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 470609998de4486692252c9fb9c3483d
- **114.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 211a3c558fee40da8ea680eeb4b988a3
- **114.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44fb540578714ae8b21aef573e9ed3d8
- **114.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b921b4b07264eaa9d9d57f765f74db8
- **115.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2300; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b8ccaa145af2415d9fc7f095642a2319
- **115.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4298e041d4d449a79ffece4dd241f058
- **115.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 092f19c0a4db461998facd51d76e62c4
- **115.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35feff5878a24958a985fee5c63f8c5c
- **115.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a4eb0e7194cb4a578646e2ba81fdd40e
- **116.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 84b539c9a83c412da86bd959255b63c4
- **116.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2e3d5abc4a084b8cae0fc66d9bcb10e9
- **116.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1c48f41aa0346f188b178d7bef5b943
- **116.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f08da0814bec4d4ea2f9caff9b30e5cd
- **117.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc990ee819894597a4776f7072285240
- **117.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 9e2cb3207bed49f2a7064d6406da540f
- **117.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2adc499712374383b2503549d1f4dc36
- **117.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27f3478a49dc4e93baf1d5c3416d633e
- **118.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d22291a048004242b454126096d378d0
- **118.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8793ec5f89b14610bad2c4a8209cdefb
- **118.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3e37c2dadcbd4c66b3bc498b41f302d0
- **118.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 048c85d7dcc545a18c0220e4e3bc0faa
- **118.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa3b8d1ad65149dfbd8eb9be9ad4d271
- **119.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0185c666395d4b769128641313d8f357
- **119.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f71d1befc22744d2a52e149bce9f3511
- **119.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 51de6a4906ac497a994d75fe4b74e026
- **120.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9cd2df29964540499a955b1935e12c09
- **120.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b3d0578998740139ba565efaf03c123
- **120.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65eabe3ec96545b48744fda411ce0559
- **120.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1412fc135be420a94b4d1a6b56c00cd
- **121.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2420; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 843a6d3245bf406dba64de739374037e
- **121.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 919e373cc8c9448190844ec1efd004dc
- **121.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd6361a3093147cea43ef01183f8f33a
- **121.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bfebc5554dcb4a339f655270d14b017f
- **121.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e29508e225e47a79e296b3f201f6d4e
- **122.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a43bee9e7f6548699b8f6abd8db4f18f
- **122.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f2a6bf1a6d674920bf67e2e95ddd3997
- **122.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9bf4a0593f94a21948fec8f823ce852
- **122.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5293543b7fe4da09f899399bae52ac6
- **123.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 102ca321764142d6976523147229f962
- **123.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 5b9bf1ab9af44c6da4a5205ee4306d42
- **123.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ac1ab9e8d5dd4b8c9072a9807829ce0a
- **123.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d7f07cc16454804ae1e3b46aa4ad699
- **124.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 334da2dd8ca54c9c96b705e741c6ae4d
- **124.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd618bfd440c445b875c22ade9c82865
- **124.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: dfa4cb79ed23487bb0d54d48d98c09c7
- **124.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 87d730dd05d3469e8521ed797735f882
- **124.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 410f5dd5c4e34c26baf7690fe890af94
- **125.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4502e6928d934f3984d5ea3f39348c1d
- **125.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 522e878739c74c73913bc81daa631148
- **125.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 28d52a40514b4d64b453e83151f97d19
- **126.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6fdea04321f14b74a83e45673e4de7d3
- **126.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d4abd159ec1455cb0d825a02df22b8e
- **126.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a366c03708a7449c8c9b4dcb0f4e368c
- **126.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fb07917c90904cb097f63b3d48f62d22
- **127.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2540; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 52fb39f905644828927b40c0fd01a073
- **127.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 14537468ce734121942e7e062dbcef40
- **127.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d00010ac70a84e9795189a0eac3720c4
- **127.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 485463e8d1ff4621806b49b20a28cab0
- **127.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae39a9d16211416fa01a65054318fa77
- **128.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: f494fe89250945d59bf0f73c89daddf3
- **128.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 92d69c54c711492198b8b559a076ba74
- **128.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c3a258110ca4dbab84dabb85bddb840
- **128.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c29cf3e964704cc4ad3fa98af95bcc74
- **129.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 694adffadae74a6181550ac0a4d8102f
- **129.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: cd6268f6aada47d28c6faf78bfee1302
- **129.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7d2e0657548442fa82f8d017061c8231
- **129.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 490fa14aeb744797a11c071b0dbdc858
- **130.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7ae4288c5b3449dbb4911d17c8969b6c
- **130.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d72229e697e4d68aa724c93b649d174
- **130.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c7bf2860e2aa43c3aab723a7fea63c58
- **130.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 303b442c64a1465f8204ef75c6d7924f
- **130.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d3b76b0de154449ab06c9a6258c62622
- **131.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64185a5651dc4a26ae4e3dad2b813c9d
- **131.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 98c381d55904472ba717fd19bf2e8231
- **131.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 08f6883cc1b24fa3b99c2a1f19787540
- **132.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7bd6a98e1a764f24bb1c8d82403adc48
- **132.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 34f56f1ac70945a79d240248fcd62d14
- **132.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e7e7a81a7b7440e997ac5e52840b33bd
- **132.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94e21682f6324ba6af264e8df87724cd
- **133.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2660; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: c8c7f43612884edc911f7cb90bdfd02e
- **133.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8ca73f355e53485d9129e160ba760f4f
- **133.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 533f88b9d4a64793822368290b68e79e
- **133.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b915c6ce94f04670a57dfe6d1ac73307
- **133.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 87324f27da5a4637b48c8a34cd9c3df0
- **134.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 126e4b38949046278fb30aa3b5d4af4f
- **134.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5f85c4aa08ee46b29c86a79f1ed8074b
- **134.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d3121416298240329eb7f43dd019cf81
- **134.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee07adbbb03b4d13b6591e64de323e01
- **135.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d996b5daba7f4f67ae141ee172347557
- **135.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2b26ba805ac84a6ab0b54159b0ea0cc7
- **135.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cc05ac4ccf6546b68b3429c1c57b9601
- **135.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62e99755427e4801a59242b60fe52ca6
- **136.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 373e144de84445428835c92457dcaf3e
- **136.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 37bf956cae3943988174adba714b32f4
- **136.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 1503bba42d2f4a1695f76dfcd2adfe0c
- **136.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 34e45cb1ef804d4fa25f62cbc69393cc
- **136.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70e611b88a334b828c0e3eb195f0df7a
- **137.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a71216af36649f290a9247b01ddc37f
- **137.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d037d58dc7074a6cb23b9855066845aa
- **137.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 072eb42cfa3a413cab4a3715d803ded8
- **138.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 002ea6fa68e1479e8a73e3fa3fc14ba0
- **138.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ac73e6c5fea48fca0441fe2023eb453
- **138.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6fa01f79ded48b2a6aec42f0398a072
- **138.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1bc68a414ea340659de2a5da75a4aa78
- **139.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2780; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 113417475656417b922959142dc59e10
- **139.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 01e03aa9ea0a4cecb4e21368fb6872d5
- **139.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39f2ac32002845edb6d83422f366a2ae
- **139.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9cc9474e938a403ca820e8879640fd59
- **139.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97c3b085092b4369ba6314bf084755f1
- **140.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 78ecf545a9cf4ce293e92da2caaf2133
- **140.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 40d8ef6c8ead497ba76d795a158e00ad
- **140.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60d34482612c49d4ba82d0d5dc4b9aca
- **140.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bcbc29b5e26b43169c1480f0a34b6e01
- **141.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 454b81fe74d8447fb21f45162eaeeb2c
- **141.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: f7eb5e96a31d446ab985d159d08013cd
- **141.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f8321905eda5416781207fabec7d3ae2
- **141.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a7c019af899f4a3595b7680e6dc320cf
- **142.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be9e83d87727436f8062204d449cc743
- **142.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29bb5b948dfd475cb02ece99fe1266e4
- **142.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 22a66263ce80457f933cca5848f2bdc2
- **142.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fef71e6e58f44787b325b404505d2037
- **142.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52c81e447f9547a98a10ad1ccc28cbc8
- **143.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee0feb72776d4f60a12f0fa7ab556399
- **143.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 175885add025471185e6cceac72bd92f
- **143.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7b678c1767bf489ba1b684dd1f41dcd8
- **144.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e85923a6865641ff81ac33b7c9cc2b4d
- **144.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c5c313a0da941aab20673d36cf71531
- **144.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 241cdc8498c64841a16c4393524729a1
- **144.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 958c0d593c774240aa19741fb13b7584
- **145.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2900; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 74872142d76e4c7eacc56e1672b6bf46
- **145.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b1387d8c4d0149d586a081df84a00de9
- **145.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c6ad82cc664e43f18d15a7e1153960b2
- **145.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f1716c80d9944e1aafdb38035d705aef
- **145.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9cc5d03ebb9a44b2b0901580802d5579
- **146.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: bd2c7b5ceb2a40ccaeed1845a480111b
- **146.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d63c6e94bb694fbebcbe7c4cad489805
- **146.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82b142b7864e498c9cd75ee21642f350
- **146.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c2fe1829333400ca774184ad7faf68f
- **147.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0521d206081742dfafe8c015fa205da3
- **147.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: bb3ae61d7be44ec8a82c676ae55050c0
- **147.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d41e433dc60c4b8cac84b4e8a5c46be2
- **147.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ba3504a6ef546eba7af76137b640e04
- **148.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dca92ed4b457464d82d6b048e2225cdc
- **148.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 683623df11d64d31a01dd40daeee89a1
- **148.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 637fc55771214b6ba033c72adc775fc1
- **148.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 14666a22e4284b1a9d936fda5a46bd1b
- **148.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc99d130b8024c25bf31bcb7673a19fe
- **149.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c324cc952e7a4d259e3362275b0d1c43
- **149.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ad4e5d9c8024f4385985ed83af41062
- **149.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2996; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: eeae069263844b0996d7fb856c61dfb4
- **150.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f41039c7f20b42b380ae4df39d0856e5
- **150.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 009c133f7abd40369d143c043b6f94fa
- **150.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c427c7ffcba64d44a15aec1bc7af6088
- **150.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8644629ff75a4a0ebba073c1b0ca0d09
- **151.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: aa04d43f24bc46c68b7077e8d2875917
- **151.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 17092c2998b2426ba8daf2de4acd6cab
- **151.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e22f45650f3749c49bce3f3a2d316b87
- **151.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f9789dca4464aba8d56109b46bc8c81
- **151.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d9adaa00f86a4a31a5c97d1b37eadbbf
- **152.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9233cb9f933d43729cac117e053f896d
- **152.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a112ed7daa164e9fb555aa538ef53391
- **152.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b07f5ec334b64926a63faeaa6c64b3a5
- **152.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5dfb2f82267c4335b92f776995a07f5f
- **153.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fae8a9aa4f0841b08bf6b1e2ebccbe59
- **153.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: adc2d001352a4067b9e8b2ec1489a704
- **153.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2f509933be6f4ad3821d63af3a77cea2
- **153.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e75c62c53ae4abe897906278776ddbe
- **154.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 271a600a453a44ee8932c35433c68013
- **154.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d89dfc4393b472c819ea36dd20e82a4
- **154.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ed6da5ee122c434ab302153dbc4e8fd0
- **154.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e5cf343cadf642278a2596c17b9286fa
- **154.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6ef0d424a120442282b8bc4b96b609fd
- **155.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13975efc5dbe4f9a82ef0a6a8129da58
- **155.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 471c636f963a4083b6663aab319dc538
- **155.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3116; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 341abf3948bb4b38805f1b7efdfded76
- **156.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 75f0f25618f5451e8f02691123a26dfd
- **156.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de9877d9fe114234829f00bb2071fa7d
- **156.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c00cc6ed67b94558accb97d6e5d04028
- **156.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f9c836cfc5634c96aaefb7de7ac4ce27
- **157.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d09ecc955bea4924b18090c2ba5321e6
- **157.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c430e722bef64457a35395870dc482d9
- **157.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a4d3b0a7df04512967be4adc47d1bb6
- **157.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 60915d510db946d68926d557683fc73f
- **157.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3013a97942a4953b418525de480f70e
- **158.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5eedaba894704a19ad822a1394097e94
- **158.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b8c7eacff93e47af9a28719e307981a1
- **158.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 97eeefbe51164842a1cf9528cc797c58
- **158.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a47ae8df90449b28ce209795aa12da6
- **159.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f1d6fdd05b65495bbd5ff61775b26814
- **159.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: e62cc6885f8242c099d382969b1ca3a6
- **159.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8d449a6bf2ea4ad8b5bd80a256238dca
- **159.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fbc8cc8660574c718cfbb6dc81a85db1
- **160.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0b7087ff47094f769cdf314257dd7e86
- **160.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bdf77b5356aa4725bd17f5c3174b2c96
- **160.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4fcb1bca85ed4e9da837daae98a7d294
- **160.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9a7433083ed24f96881f9af4b38008df
- **160.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90993d090e114d82b5b16f6a2f2cebe7
- **161.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7ab1479b93ec401c94fe896efd12242e
- **161.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d0637d9c7f3a454aac710dc9b68237d9
- **161.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3236; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 1531fe2b9909456da6a9727c851fa652
- **162.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3e74472c82c14d33bccd8d45f6470a6a
- **162.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d6cbdc801f464ae9bcdb0c605ce2521c
- **162.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc08787bf53c4eb9b74d573ff86fde8d
- **162.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5af246cf8c04b7e8630be9fa6183b63
- **163.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ed855797b54a426eaf36163a06886ef6
- **163.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9d1c5bca99494d4aa7885e0c5e7c14d7
- **163.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eed3103a7da847bd86933e4617087ba6
- **163.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5d211bd606314b06baa6850b2ef49b13
- **163.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2256e78046274e3f86b03bb372468cad
- **164.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 3760c5aae2dd4773aff003e2d464b0a8
- **164.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: eb522df86e6d44659407cc56237de370
- **164.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c71141aceb594b848a94bca9cc55d859
- **164.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c01262e0ccba4ada9f39b9e6bf4d4086
- **165.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d179b1bf2de4c129dd65f4bc39ce7e6
- **165.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 58bd5e897b6e4853ae091f3ba5ac0d37
- **165.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 688a4f179f54406abb1db6a01ccf0b3f
- **165.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eea3879e951243bc87c2b0b8b5347156
- **166.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84bf7c50efcd4777b95d7c7beeec5417
- **166.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4fadbbf495e34b58b88fe0037c107d05
- **166.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 5f66968aee9b46af81fd633d01923ab0
- **166.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2e812f6cb1fd4f84bfcf5a6f27544885
- **166.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c5274d0f2d2b472fbb7075451dce6bd5
- **167.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b66b50ad70384d84a355e2687a2e6515
- **167.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75e982093d3144d4b6cb39f11df0fbd8
- **167.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3356; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 64306b9afeeb460d84bc40d3fbe429e9
- **168.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d350ad91dc674202ad86616295265fe5
- **168.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aef92ffef4d349ddb79ef5003e56a8de
- **168.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2156c9ecea1b4ef3839f98be1ca252ae
- **168.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cdf9d42da642474cac6847afb5e55f66
- **169.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6206da59644d4538a8e422c881873011
- **169.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 84142da7835146b3bda8f42a848a6f87
- **169.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cefe476863844ac3b0d9a323d0c55222
- **169.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 36cbf0159d7c44768a34101ca4f1272e
- **169.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97fa1404eb0640158fe9e9c4ce0bce40
- **170.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d46b07a5349b4df6ad90c16483aff122
- **170.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4ab0bfe15e344be6a1186c4ddab70c99
- **170.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3614dd865ad94832b50910442d640bf4
- **170.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9048833eb46949e09902f396690028fe
- **171.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 891a6e01503f49ed90f2012b94cf8bba
- **171.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 3fc21988a06b49d4850cb9d34b15aa5e
- **171.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b525feba7d314c38b2dca12689237202
- **171.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 919ee972c3224932ab1360888e21697b
- **172.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6054def52844171bc6cadd58335513b
- **172.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe4645938aa544969e79eba67d797cc9
- **172.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 127987f1a3e54f65a1291c72edbc0ebd
- **172.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e3d2bf76cfd74ff6bdf9e04ad0f44b20
- **172.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f8f4e29ac374965a4e61cf397028cc2
- **173.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 870436ae696a4f69b7bd7ea8dde48d65
- **173.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 43e6135b2abf4232a76f8b43994d797e
- **173.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f97560e1e2e94919acadccc52a251f22
- **174.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7dc57ee9bd0b45f29730e86c827a7012
- **174.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 317d09a52a464cf0a664df2346fff977
- **174.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0021d2745ded4befb31e766f4e1f1769
- **174.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f4bbda182e2f4d9cbf6ad406e13c70c2
- **175.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3500; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b799cbfa18a6419bb1b9f3dd3d6f7167
- **175.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 278340e3bcc24518a1d551dbe0adda36
- **175.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d07ee305dac4bc8b77a60d6c7a2a253
- **175.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af5ab4f4a3814b169ef9a8f04dfcea02
- **175.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1605f7ffc354f5ba47d5eea5677447e
- **176.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 38a60999d044432bbb23c9f84351c646
- **176.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 58996037a2b84e9d976d3273eb7ef534
- **176.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a78f4a09671475685054bbb55371152
- **176.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57aa1b53df9a465a8ec9f1ca96d7f241
- **177.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fade3973b4e7485cbc885bbe2c054d8a
- **177.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: eca4273d5543461d9ffa4378bdd06c66
- **177.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fe8d59b940a74fc3b67461df647209a6
- **177.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ec4310cad664019a4a022b46c7ec87b
- **178.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6785ee47d3b84f808b39b169882a4920
- **178.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 376c065653724a96bb7027a23a0aa538
- **178.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 762c4f8a5f8f4e6dbf98fc80a309c881
- **178.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c2d9b9c34e7344e583df15171c0e82fc
- **178.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb0787da0ec54644be77ba8bf9bbd971
- **179.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d4130c91bd5147c68e99f655152ad532
- **179.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4793998c09f1492385df33d5dfa8d8df
- **179.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f14fb86a47004cc49c5769918039b6a6
- **180.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 844e80032ea84ea5857baa4e64b106d8
- **180.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 120fe11bac9a4bcb88d5421328163d6e
- **180.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe43e9aede454b12a93248597f28e29d
- **180.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c61cd6374ac448fd849982644edd97db
- **181.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3620; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 9fb7a1984b36477bb79a3d5f40cd1227
- **181.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ce3bfedd5ac749f3adec766b4bbbfbb9
- **181.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 401b2fb3bd00491293383fe5e0cf2a3f
- **181.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 830c72367ed1495cb74cbce6db092c46
- **181.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2527740c69594520b5d19d3ff457e2d9
- **182.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: ada4cd7ad03f4a368f6c1a4299b8f4a5
- **182.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fc20cfeb256444e89f78599cbfd18790
- **182.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 45f62dccf00a4392bd1c3958f3b35308
- **182.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e7b274e1ff8468cb5fb93e25aed3e2a
- **183.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78c8f9f4371a47aa838ef0d7c0369218
- **183.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d68791b58855482790f83bd353a9ac0b
- **183.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 048943509c854a3fb277f3278f43ae09
- **183.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ddb8231ba3d04535a42767dc7ea92d30
- **184.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7e4f701ce9104438a590094dd4794718
- **184.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d783ecd9ee241e69a2dde9f6e5e6b01
- **184.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f4ceff6aeab84dbfa670f97d6398edfd
- **184.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6d556c88847543c6ac8f4c77706334ee
- **184.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 89c1658477b04c03a03e4f30507cb429
- **185.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b31205865d894951b465c29d8807747d
- **185.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 98c264d4e3f246b39a906ccc73fca455
- **185.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3716; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 58486e76b0924d6a9828a91d9630e398
- **186.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 13f585298e9548f6a6499dbea59b4397
- **186.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de15607149c8458baf6e65f55ed0f5b6
- **186.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 897994d7c6b74a60850f4411431ff971
- **186.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3294e1ed6d04b14b71dd6adb7871626
- **187.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 35921c6c90b84da1a57ca93e6a44c7aa
- **187.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 01c7a78d96b24cbc8e6ad00a1033ced1
- **187.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 09f6217f25614f0a87fd1198e3a769bb
- **187.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 011dda49c2a94c80bb147191a485a8c1
- **187.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 480934d83e124984820ffa0e987ff0ba
- **188.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 97869113e1904a16b9f7815938b89c21
- **188.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 15c0fbb0158547a28d3ef46bec7da979
- **188.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17565c90c3cf4e3e99131c82ec91f16a
- **188.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a0f080b83f849f3842d7309869e572a
- **189.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c5a8410159e4889a34c793a687f09f5
- **189.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 98897c8155de4d30a70cc1384b9e315c
- **189.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 23a0f17abb9d428dbbe7d72ded9c7067
- **189.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b27107d353ab4b66b66c6b8ff9b5d7fc
- **190.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 36100a3b3feb46738fcc3be91202f20a
- **190.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 337c07166dd040d9a7fe549c3a0da518
- **190.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a4eec9dfa950434483e2d93de829dc69
- **190.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 57c2aafa6a0e4339992dedc1142dfa46
- **190.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 125e18b64d5a4346b2074e93aa1aba5d
- **191.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8dd961218af347898a4dad461169d3ff
- **191.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b971f84619604455aeae465c3587b407
- **191.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3836; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ff32e3c7b98c465b9d080ecf0da61759
- **192.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cb0f5c9e267d475e93db91fa188b1c20
- **192.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c44c759438847dca243e87bb21d5733
- **192.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2ab25def58c4c90a7ae1cab85922354
- **192.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5074e138e053416fadfbf29d735e0338
- **193.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 98e54136d3c943aab9c19ca9972a6292
- **193.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 40590f64461447dfb30c107af0b4c2a3
- **193.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53e58461381a4a4387465df3c601b3a0
- **193.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b8a61b0248d84745acba9b020250adb1
- **193.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe4e22b70b2b44e89758ee53d735806d
- **194.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 41d900f73ec3427aaeb508a73d1ce1a0
- **194.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8751d069ff81484f939e9cb133797d82
- **194.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3bc851181a4949e89d81734b04bc0491
- **194.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f3e4bf978d247c0895c7db26c84f0e1
- **195.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92821d3781bb42f28305b3bfad5f9f32
- **195.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: fcad2cc0f6464a83895faaaa5213d62a
- **195.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c30a178e707a401791e8c51776b67f6a
- **195.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 893b0bb9c5bb4da9bd5a64335ef07569
- **196.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c6b725685124a3b8deb9dd621e116c0
- **196.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af4fbda70ba549fcbd11fd9dbce9552b
- **196.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: c487eb9333e4474ba232d10c46eab6e9
- **196.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 255ed95a29c046cfbc7f1f8aacaee578
- **196.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b1821b7a8ea64407b09f14442b2506de
- **197.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 12333587a7f745e4bdd1b7b42345041c
- **197.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de93b277273f4f5aae61d0211ac90660
- **197.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3956; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: a1b61b91e57f42b99e50972276d9faf1
- **198.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d6cd93429a66484cb7e2a48509d078ec
- **198.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: edfac35919ff42518ab2e6c5e7009cfa
- **198.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 49fe871dea9d4f5ea87dfa78c114ea7d
- **198.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 913b4f51fc094fbaae5a808c36298bcb
- **199.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2654ec87859e4d79a60181cbb6d42fc3
- **199.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c481982446c44ca9b3bb7dd392701cb1
- **199.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6cb7156a0d15434eac387e884e5c4173
- **199.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3477a1dee4604d8c84724ef41886f50f
- **199.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8aad77956d4b4ac8ab9ff8826c80daef
- **200.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4004; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 3310192e404f46fd971ba44b02347693
- **200.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a9619c98dbb246158d6fc9e7acd250c4
- **200.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d8cf0aca6bb740c48b2eaed4aa3dfac4
- **200.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 428b0fcf20474339b1c640a306497aab
- **201.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 37608c7a1ad648d094865609ef4d9ed4
- **201.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4028; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 34335355c10a4e58b1c14869849b15af
- **201.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3277075bbc59499e898da45877a05d3c
- **201.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 864ad130f087401996e1df4ef51c873a
- **202.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7fcdbadbf8714cb781765a2bb5ef0f39
- **202.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2fb1d02d19f4011bee92eb90bf163c1
- **202.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4052; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 90287ec9e13f4775822a0385cb94dc17
- **202.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d9713154481042d3a99d0af29dce296e
- **202.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: faa2fd378e63456aa8fd86c69b1f9bf3
- **203.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 37733892b9e24ff09a08516e6031a4f9
- **203.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 413b10b9460b4809a6d5c6bb4cb073e3
- **203.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4076; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 20b433c4454346f5a3068f95557e4780
- **204.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 40148bea0be8428fa2980124bc2ea9ab
- **204.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9fa45691bcd423aa306740dbddc92dc
- **204.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 521c0fae1d404058b2c5ed3cb824eb08
- **204.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0aff3d0f753543009e0680dfe3ecfb4b
- **205.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c8f4c14272534eeba7c91620237404f8
- **205.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1f60d59cd23c48769a7a53170a9d55b5
- **205.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 104885c66bca4c6e8c6720f5e7f58c18
- **205.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 48dc02750d6e4135bbee4d8e325d260e
- **205.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ed2bb607f962403290de83305e482913
- **206.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1c2f7b5de79d47b6b23ba26de8647640
- **206.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a0221ead4a7b40679b4d3c9f059cc6e8
- **206.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1649a7d84dd9435ea19e3200eafff27a
- **206.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75ac27c4cbf64366acbf4d66337d5df8
- **207.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3e1cb71b2eef4642a364a65d7008f475
- **207.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 98ba3c12ed99459ea1478d65ea07e60b
- **207.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 601c0aea6dbb45179687e03a75959faa
- **207.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8bfd581314004a7ea734632d683ef3e4
- **208.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77ef7cafb52549e3a226e7bc69004203
- **208.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aca812da4d714bb3a91d8dd677c71d2d
- **208.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 3bab9f51e6434f9e84b90bd2cb74af1c
- **208.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 34e14424811842b286fd0f510072c3c9
- **208.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a11ed61b7d6f41da80fc8232134e11f1
- **209.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6f099b1925fb472dba2698019a767c26
- **209.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c67825713db14838be79c79402d69d3f
- **209.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1cd209f738cf40ad9bae6d57ea622ae7
- **210.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 24176ae138054c54a3f32a12f16bea80
- **210.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 47de7fcb3572451199f5d04dd0dc43dc
- **210.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a5e6ebc2541947929dd5a99610e43689
- **210.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 00119a17b1444588aca035cb3a2e4a7f
- **211.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c9e545cd4b4d4ebda51e5854312cc32e
- **211.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9dbfd93c86334f73afa30abc9d927d46
- **211.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7d3a3b6423544b7bf4cb77600570a5d
- **211.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a5e75e10aab4215a7ea32890e41c521
- **211.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d792ea2366d44030882c8668bd67a393
- **212.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c47fa842f30a4db391835de7f7494bbc
- **212.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 339798a12f1e450b814abee3dd383f48
- **212.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51f4b827b12342378328d59d5073b348
- **212.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0b7046b6fe5420591e66fbb7b656e6f
- **213.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1390e9ed25d4a8aa593e995c803d302
- **213.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dd7d86d4b2324056841e0903bb739f7d
- **213.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ddef61bceb324cb18a2051329baf573f
- **213.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5503baa74b494775bfde5bceabd1015b
- **214.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e87a1cbb4a1240198fd2df7ad8e8d389
- **214.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aafed04d8c054a28aa9a911f6a95987c
- **214.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4292; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 83e5aac94fad4816950cd7a722ca3a14
- **214.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 919ecaf15289471e873f8d7aceedc2b2
- **214.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c783a5dd4ec4439fab1d7a88fcd427ea
- **215.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bb39165656784bf7b1c2c9ac6a89c651
- **215.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b97c5059fa642518d861d49ce4189ed
- **215.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ef46b645997f443fb59f70a22ecfa592
- **216.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 116ea14882fb4563bfcc44de67ae0d4d
- **216.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b47973d8773f4fe6ad70dca0ea6e408a
- **216.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: efd1f7ce632142b0bb6a1375a1378175
- **216.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16ee5db2d599457585290b77ee4e2d45
- **217.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e7033f8022194e58b46cdae2e70b3240
- **217.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9d4441af24f440628a1604702f633d46
- **217.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b534d8f7bf447e190ff41151bda6388
- **217.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d452e0ca415f41aca37ce2fbb0862f3e
- **217.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1bb985670df74bfba4a973f09d217797
- **218.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 31196b292a6e4127924c6f5475c0ca07
- **218.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: efd04360cca0452785facb2baa668a34
- **218.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7cfc458b6f04dac9572b59bbcfb7034
- **218.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac6f5185f8554f0795e1bf02beb35cbb
- **219.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 188250f8af0d4f3ea1eb1fc515a174b6
- **219.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0861a2cfdb0744f6b51d44f6abc421a8
- **219.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 967b0e1c7dfd4cb99cbf850d4eadfea1
- **219.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 315da749f9bf493294f91e1f69e5851f
- **220.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 87ebf5dd087740d0aeba01db61b79ee2
- **220.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b8eeb9724d9414d9b7ac668a2de0fbc
- **220.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4412; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 9f1a8ae4d26a411789792191b266889c
- **220.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 91fd2bf7f0904f85adccb1860ef6e597
- **220.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 00fd065cb85e4e91a346daef627c6fab
- **221.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1c7a3879ff72441da2a9097ebe0c7805
- **221.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8286489789574efea6be723aaf96928b
- **221.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 772d981270a442e49d7d92ae37fa5690
- **222.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4b627eebd73a4468a49c9474a0635e13
- **222.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a3220792c99c4f9085852926b2a7c9f1
- **222.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b4532ee2d2d64f3dbc0ff80aae28a0aa
- **222.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7847f3a1e37c4c2e94d8a43b590b2409
- **223.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 5fe2b4b0a8534e6ea3e2bc5e4073e599
- **223.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9f34a53627e64086886d08ed38c2ede9
- **223.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 890995ad2d0243ab8183eb3293b6ac1f
- **223.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad9740c0f79b4c47835c7fad723ce8dd
- **223.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5766491217e648f9a6a783da2e3c2b31
- **224.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: e3cc40ee645d406f877fe940841c9915
- **224.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6b43ac63c20b4ceb890675705ef3a294
- **224.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 130d052745124ec2b47448a8febdaf67
- **224.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c086544ec1c43f4bcd215881fea0f68
- **225.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7d3d8f08dd6642bf87219532f0d31987
- **225.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3743551f08224bc4945b6860c599a5dc
- **225.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0147a0e6f1614e9c8150ee73906c6cd4
- **225.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74324242d5fb44f893eb95c9007be01d
- **226.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e55b747b1b4044a281dd0b266fc1947b
- **226.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fb97c74133934606a4dbf948f404128c
- **226.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4532; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: bd81fb600cf6420fadf40cf6d48a3248
- **226.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4e3b00784d1d46e7bc5a1b299c87575d
- **226.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8afb1f5f239f402282bae5eb5933cef3
- **227.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6fede61852dc4ed7a593979bc7501985
- **227.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c6700b10ea746bc97838db7c84203c8
- **227.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6839903fa3a742988f1198e601bf78b3
- **228.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bb03aa38b6254dfd99c6083efc53be2b
- **228.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c64d4fcc8c794f2988dd6ec0c24c91ef
- **228.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75d351e419a044ba992805168b985ed1
- **228.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6b4cfb067e44e56bfd1920640250baa
- **229.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4b1344e2551f4d1eb7ad0f2dc17b3e79
- **229.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 029fe6fc4b2f48b28dbae2d80733452e
- **229.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d079f852bf44badba84f5754fe7c1c7
- **229.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 45d048f13b22459db21637b33e925bcb
- **229.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2b4d7414978433789468181ad692310
- **230.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 288ccfc73e2145ed8cf8ed894583ef68
- **230.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bb017a1b5ee44ede81f36a160746ba5d
- **230.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3e277298e6441cc95e434b2756bc53b
- **230.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: edb251bf0f894397b9a72a2b72645d1a
- **231.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5874fd60f6264807a79d29f06cb63141
- **231.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: a76ca4f24ef44429950990445b53346f
- **231.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5018b143c3fb422fae9e9dab1ea4bd34
- **231.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cb78e0793d9f4a2c94e934187c124b27
- **232.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 361fd2c1ad5c408e86dcc7288e08bdae
- **232.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9422ca87c8ff4ed8b8b57704c9a2933f
- **232.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4652; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e57d14a6cdf249f7a320e90c81ac2476
- **232.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0a9e8c83c0ae46a5ac47db1bb1a368f7
- **232.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1c496c7f5f434d6e9ae07f7e057d3117
- **233.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2cd77cc1a134809856634e7be0d271f
- **233.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61d9b9b723164ffabb55f38890b7e028
- **233.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 495108afbe774908895d1441467f1d13
- **234.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9297efbd76b647808563ffcca5db0da3
- **234.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aebe0730925d4409a373e4312b5217ce
- **234.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9533f81e456b4e25997e5958d1f86a10
- **234.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 794ff9d6505143fd87c507ec36ac2248
- **235.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 8caa58ec10f34ef98eb010d69e18064e
- **235.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fbe79b21bfec4d66919d1d8a4218b19a
- **235.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14eb1ce41a5d46688b4555398d120aa3
- **235.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18e66333b95c43fdb62b7f41b4da8e1f
- **235.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c59139f9d344401abb9aac73ff034e9
- **236.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: b6b28bb053464d6c875776260c842b98
- **236.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3026410c45404770b461ab40f60fbcab
- **236.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 306832dd16644940bf96df5aee71cd20
- **236.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1237d2a163ca4f6194aa1ced08acc9a3
- **237.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 723280dbf96a42c2a424a84a0d03c990
- **237.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0b02acdea3114cc9b305e89e0e8a0ed3
- **237.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9af6f124dfa9426abb787e18bd8f751d
- **237.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 199aab5b8052403789d954c25d1652f2
- **238.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34c3a0e0d98544aeaee4245c58b9b200
- **238.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f324d88be144b46b7489b28d47c352f
- **238.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4772; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 3bd27cb27594406b829daaf907213ae8
- **238.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3f138858b93845e4a67cebcddcf3f693
- **238.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ad7aa588db2477c916d92d0edf14334
- **239.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1ea1a5c6833643ae99325824bdc9bf23
- **239.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 020f2b0ac6fc42d39d1d7a1119b6e416
- **239.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e01c91a3808b4869a295b45ad7f46391
- **240.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9762acb9038e4c99a780ba233379d680
- **240.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b1e8526fdc9468e8787cc5a72240946
- **240.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f0317e1531c41a892be3346b938a428
- **240.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75464e381ca142ff84da974af96b10cb
- **241.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cecd4abcd15443e08d42e5c9f8796968
- **241.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: da9aaacd7d5b4bd6a81d70d09fa3a9e5
- **241.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 251861e5e4134f3db592a752449e0b3e
- **241.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aece52921231444da3b33e21e1d91a54
- **241.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cdf5cce3514b4d3d80e8d31ae762a42b
- **242.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 14fc1fc4a0e84b2da027d8b04daa2f21
- **242.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4db6ab73874a47078140ed083a39aac8
- **242.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57572682ac7844868914060d714cfa7a
- **242.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4dc301ae84714f52aaceb4d7848a2478
- **243.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f980924ccf974f3e8560faeaef0fa171
- **243.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7e2f53a65b6740aca2b74eea8bd30dbe
- **243.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f50cc211aef745099dae6eab74c3fc88
- **243.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f9fc4a4c5d741aba39f61c53694b72b
- **244.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6047816dc5164440ac1803e6468079f1
- **244.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4082c7a901e948c3a9cee9513639e430
- **244.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4892; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 48bdfbff98bc464281aad54ac9885464
- **244.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a9d307a8a0e64a3fa9a05107211c4e46
- **244.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c51ee180fc40496799245198333ba864
- **245.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 89831f61bd344b2f8e4e321cae4beae9
- **245.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 56bf00aeb5b944f6a4a1d9aded4552c8
- **245.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 405696b6c9ba464b86d9a00a2e32aa9b
- **246.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fe4d62ea3e8143cea0eb1afa08690a8b
- **246.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a12d2e9ae004cc9a736198b3338c018
- **246.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 798b8cea27a140339fe418e487f848f4
- **246.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f42aab6a80104a1eaabc0ac7c7a2c072
- **247.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: b0829b8cf7964cffb92bb3158dc730fb
- **247.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 41cd868e660741a997eabe0621691b99
- **247.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f70624d89294389ad6b4fc749c83988
- **247.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a431a6274944ee1ae7bbe5d65fbe970
- **247.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 558ed1a589ed4449b51c2f3898f6a7e7
- **248.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 3ea90212feaa463e81c03929ab1991cf
- **248.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 53ce371cf4eb4e7e95534bc8c7e49ebf
- **248.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba72d6779b1a4cfb881a7c8c6dcaa754
- **248.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f74df80e07bd42eeb393ebc6ef76c98f
- **249.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4f8ecbb0ee9a4f4ebff3f859b23546fa
- **249.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 23e49a1c22514723b07b3338d711f1d5
- **249.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0b6f985c784840dea8f908c10cb0d590
- **249.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b1ff5672c8d44bc5bfbb742a0e9d6b6c
- **250.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c621a4ae48a24a10ae93e8177093ac8f
- **250.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 516af170de5d43ebac128f5231b783a6
- **250.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5012; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 5688fc058edf4a51aa6d3844a166e5c2
- **250.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 83e25fa7471e4a5a98aa45a062923807
- **250.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f370c1499b94edda1b2e7de8dcc0ab5
- **251.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 940c2afda84c478195cc367f321a00f9
- **251.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 81134aa7b1d84f7d85979cedc87e8b7c
- **251.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4f97ede50a2b4767be0a40918127596c
- **252.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 545af5dcecb04d578c4b305c4b4c05b2
- **252.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 07cd08e09b81416cb811e53996752ae5
- **252.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9d0e81169aa4a48801996df112ea887
- **252.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d0da82eb264458290887e99ebae7142
- **253.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 238a00c3a9b944a2af91dddb8ba3a42e
- **253.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1f6828e27a5b4c0c94f15a3d043eda8f
- **253.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db91f418c9364a26ae4e2175e3055f43
- **253.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2eec64c7e08148ce9e52b774d1ceb8cc
- **253.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 70fcecf3ef27406c958e3f1944b32197
- **254.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: c0d82e513d89463aa6bf633f479aa119
- **254.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 224d933099dc49d187942f62e09ce1c7
- **254.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa9c274c97f84a2d88905ea6578a6b66
- **254.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 40b3afad672c4769ba552617acce0c92
- **255.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0808825e3922465e936afe89dc101cb2
- **255.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 471af0c9ef804344bd28e47f8bb9044b
- **255.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cff1dd8a580f4934894a960f0ca07fde
- **255.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a45b4fbbc874f41a888aa2d5dc81daf
- **256.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dd46c2376c164c6eba3341d8dca6fefb
- **256.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7d1ddc84ccdb49b8918ebaf6f2710d6b
- **256.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5132; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 582b5a55a9c14f0e9996624e619c7cf1
- **256.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 87b35e965e64439e905c84a81f6315b8
- **256.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02525b8b9b124f36be2c6fdea84fb913
- **257.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1028ba14aae43fca1ff4fcb513689d8
- **257.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 36f5d6ee4efc4675ad2349052fe5b3fb
- **257.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 81e65765569d4b2cb627849eaabdabbc
- **258.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 22e3d4e2364f46949d4eb9f90de215c0
- **258.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 75ac7ba80fcc460e9257c4f45697db1e
- **258.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3254cfe7cd3f4ec8b0e5717d567baf80
- **258.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 19d87b8e908f4dc8a14523c9468e14d0
- **259.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: d8186baa1a63405098561739ab757822
- **259.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e27d771c7b8443ccac0ba4cb445eb15d
- **259.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 790ed1369a5346b08da0a74a2d4bd48c
- **259.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5cb18513d5b4576bc691a1d7298a6d1
- **259.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffae8a182d3140868d2316aefca8e981
- **260.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: a5b88115d6324a26a1f4d709f4531a91
- **260.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 80c046b6dbdd484a82fce59cdf4c1024
- **260.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb7600dd14b64d9eba7e28c1a362d42b
- **260.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 916a20044e434927897efa814f13932c
- **261.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 249712a4877c45ea9b893a0b25d1b0df
- **261.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ed077f23cc38492e8c828dace1a43fe6
- **261.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: adef995b250648aa84a60f247c9d78d5
- **261.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 671d9abfedc8495697176b468441a0a2
- **262.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a665e779c764e9d986dfb537db99be1
- **262.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 348476ed87ba4c41af4243c7700c5338
- **262.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5252; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 6a4fdaec1bcc4d349601e5585a3926b3
- **262.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 653552df8cc943ed97e9dafec662f01e
- **262.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74bb73dff13a4097aacaade5718b2d53
- **263.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd8469e9d01640a8a733146d3ae4c2e2
- **263.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d0208522af7140ed85421a7f5a971ef0
- **263.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4ec76d9002114fe6ab6b799891c960ae
- **264.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d87fed8c00994324b3406d0644785101
- **264.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc91684323cc44cfbaccf1018b9595b7
- **264.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8b289e15ec3048e5917d6f472f457738
- **264.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2568ea5373c04350bcbf50b9575e5e28
- **265.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 783bde4b8bdf4f39ab6b9dfe18efeb59
- **265.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 939dd69c499f4c1f889ef556790ec170
- **265.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f27ce6b01e4b4f1e869ac8cbe300a592
- **265.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1f63d3975b940e491866c7deef4621e
- **265.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb6061858857407ca17a221be87f7c6c
- **266.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 12c3303e9ec04a98b63ca8205b7efc16
- **266.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fe4fe49affbb4c019177eca9fa1f98ea
- **266.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: afce2cf9c1f54e8e9d18c095d885fe66
- **266.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4939a8b4d1cc4b60a75a46f35e6211ba
- **267.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a522f054814540dc9fdb5ebdd243c229
- **267.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8f68fa12753b49b3acdcbd7ff509e29b
- **267.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3eb7d4ce0a664c6ab14308a81d46cb91
- **267.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 05bdd82d2a7c4240a4954bf5a02091ec
- **268.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2194cd9434194db984ced6f0b2d9d31e
- **268.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a91eee83e8bc4ccd8e34ee76aa2646c0
- **268.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5372; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 84cb42f8c4004e01a282f33ce1ebb8f5
- **268.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 755ac22f40084498b52c0bc7f5183d3f
- **268.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 33e2c92d3a82432390b08883a489e83f
- **269.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d5cdbbab000a458c942430bab1293b0d
- **269.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a1572bb4eb64b4cafe1aef3321b5be9
- **269.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 2b3c661ead994febb6b9d32a206dfb60
- **270.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ee5966795833417ea9d5f9e56700edd8
- **270.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1b48a9470b64c678e6b82bb578d922e
- **270.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: def470df75f04fcfb1f85e1d4c831d7b
- **270.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d3aa59076b88473e96c2dbe9d804176d
- **271.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 4c56a9ca7cd748dbac2d473992d5d866
- **271.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 92fa1af6527f4ecf99f8d9b3dbeaa806
- **271.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c1323ac2373475a8e1958aa8ed93660
- **271.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 10fc7f2f15f84ef5a4186ee7ea77cce7
- **271.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78c1fe82f9bd46218c8e7014ec598175
- **272.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: ebb4c10735e14202a18254e3d6de229e
- **272.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d67453f17c9947479e7b10435030c86a
- **272.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb2e5a36661f4c37af9791cc53d48021
- **272.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc78ca8770a848059616dec4803e0beb
- **273.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f99c00704b55411e888e79a36743d6bc
- **273.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 48d0837e2d3d40c48d8416f220a5f0f4
- **273.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0dd223e5b5754448bb843d32e2df40f4
- **273.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7acf9d788444d56b5e376d69651ce59
- **274.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03923bbcf5a74c49b2528cc6ff9d8449
- **274.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 05b2eb39676043bb803080c5248e5fc0
- **274.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c4a70664ee81430d88cbad528bb8173c
- **274.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 857e015952694235aec2cee5b47c589c
- **274.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46d6cacf3b064e8ea4910c041f490a46
- **275.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39b18a374a054e87b5a1906b70755550
- **275.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5c78419f225b4660b461b46a926e3cda
- **275.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b5e23ffea59a4509996e6a8a36fdec66
- **276.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ed021ef1b81d497398b82075561330ea
- **276.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 058294788fa94b57ae62121d02d010e1
- **276.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8e4d04751a5e45d5a0483beac7151e19
- **276.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 03077a7f635d45639ea204bf8e72eb1c
- **277.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a314de65207e45f396166a97a01f2f9d
- **277.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 15befaaeac124afcbdb738abe20a4e00
- **277.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4797893d67f64c3192612c1340b945d7
- **277.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2aa20f8b8e114b64822ae1401f2b0455
- **277.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e77ef5712bb944b896a79381add8d543
- **278.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9baf12836ac54eb0bcecbedfeeec82d2
- **278.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 65716d1999db4126bf08119d94f14333
- **278.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4829b7e3a15a4fb196684e759ed4ebb1
- **278.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 55a1a9b73d7241ecb928cb1cb9c2365a
- **279.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33f638f2909742d19e47ab6ba159078d
- **279.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5588; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f257acd5e83e492dbde9efb818439b3e
- **279.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: dcc43ee7ddfb491f94fd2354eb950e40
- **279.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 13d2eb46782c4763aec7c33c529f2cf5
- **280.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ae5e08a09084e8481a7e285af93c75c
- **280.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 034d9f1dc2144053a73e1ca8e655ecb8
- **280.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 601877d7ec894ba7bd0f6bc9da9a8d5f
- **280.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b3c38b01f6c84bf9b8dba14349971f1b
- **280.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e2755bfe62f4d938aeb1892cd89d96d
- **281.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7145544eeefe426ca65dd059d4c60cd1
- **281.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35211e72c73a4b2b8e7676441ded6a52
- **281.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 92fad598666144099bb9a2f7a7d3aee6
- **282.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 48f65328775547aab94ac5dc9f9f43d1
- **282.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1850d97563147ea9438846d892b0fe9
- **282.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2bb3eab3ce2b406289456640663bc751
- **282.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48d6b6a3651548348cd935ef7c3c9338
- **283.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2c2232803fa649e29d65ac7ffad893ca
- **283.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 10c31278896f4e16ad0b4e24a3bba2f2
- **283.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7865769757444044b09f604bbbf901c8
- **283.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c11dee6d80a84f79819c2e563c34f0b3
- **283.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c483278e57a4563be5109ad6089318f
- **284.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5684; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 8076bb0a55c2457d929e268f14d748d1
- **284.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4b6360bc3eea45758c3d3bd0d8255fee
- **284.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c00ff2f3c7e446394e92f8ad65b3802
- **284.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c80aef875e8441a1a7e387f74712cafe
- **285.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ebd2a3f21c7d4e59a801f22197b61e54
- **285.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 0abc134e1214493b9a29e77439e18013
- **285.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5ea9166f5d4743cca28e6fb8d51d87b9
- **285.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d9ad7938a0b4248baef390478f07c2b
- **286.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec1c451133794d38a55a23402556e13b
- **286.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 700f2684f0b34e86823bcebc6d0bb814
- **286.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5485220f840440a5bd94f8dbe6368f5e
- **286.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1ca7a6f1212b401687ef6ee0162b3185
- **286.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6749f036883748d290a5c48401bc28c4
- **287.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e595681a4a0e4761bef9f35181f6498a
- **287.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e4d5f75e95df4d4aaadca2af68a89d9f
- **287.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ef5b371928d247789e437ed39f4d3a0c
- **288.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ed4ecb7b4c0b4816b32827485a495d5c
- **288.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d769061579b146a49a14bb2853206ea0
- **288.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c0ba6a4afea42ab80afd8652abde966
- **288.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d9451da72c76414c9c88fe2da5d6628e
- **289.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5780; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 788693c9db5a4b1b971eb55f74d51721
- **289.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 346ee2bf705b40c1a136d9553dc5bca7
- **289.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d399435b93a842ecb9c324607011dcb0
- **289.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 68bacf2cc8154b89beb97e9953b1a65c
- **289.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 499bae774b0245e09e7bd0001f1c9517
- **290.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 215c327d5f6245a39a86ce637cc4a6d6
- **290.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1512bc865ebd46bb844eceaf6976fe05
- **290.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 85b9338df25244eab166b6fc337e5808
- **290.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba35f68e98914e3b9e131d9a646bedc7
- **291.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 52788a9bcdc842aaadc601add0c322c4
- **291.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: b5303e87edd04143bcbbc614fce505c7
- **291.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 25c3ee1a6b4d48acb416baccf677ade3
- **291.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6440f0dd374c4ea385752395bacaf818
- **292.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dd5acc45e90b4b5fb535f342f08303e8
- **292.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40cc5420cab04584b66f6c734a2aab73
- **292.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: eb359445756543f0abfdd5ba9690ba9e
- **292.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 31d6f9fd0e36472c99f14af8893027eb
- **292.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7dd6d1934b5b44efbacf77573397fef2
- **293.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b54024903bc4c1996e8093ddde61d70
- **293.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d8c65963d00428590883503374cff24
- **293.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 71358809b0e7402b8ffe018ce6a8db81
- **294.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b69aa6265b1b49a48408c9ed21d90fa9
- **294.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 32c38729824047b1ad1aa2cceddeb6c2
- **294.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 15becf994afc42d3b824fb5997578551
- **294.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95d9da1ebaaf4109ac8b19b809c18399
- **295.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5900; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 8ae5a70403db4702b26920f6ca22f21e
- **295.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 51b1e0bbd30b410594bcfa7e9ce5517c
- **295.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c71451142d1b428a81d06fe69d2157d7
- **295.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ec1774f85364a0c8545f42d0510edc3
- **295.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 423708f61a1f4f3f921cb3bddf9f655f
- **296.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2cbea410f7c6470ab66256a4cee3ff41
- **296.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 866b36b473a142ecb0c6c267d6744219
- **296.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b5fce60099ae4071a15622acdca05f30
- **296.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1c36de236cb4cad98b5b22f26222277
- **297.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fbfa663af8d946f48cb47194a606699c
- **297.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 1001bd6296ca490a8be941a75ad4ca91
- **297.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e4f2de7a6c884effa3da4cbccbda86ac
- **297.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 665b8294851a4d818faf007ff828c714
- **298.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72e51032348e4416b415371e6b665ad4
- **298.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e58c3d04af043658ed046c9b404b2de
- **298.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7554cb5196d04bae9853196238aad5c4
- **298.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b9dd764597c94c239223a9023b9409e6
- **298.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 823967ac4b244944b9686b985c8eaaf2
- **299.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c4b3525f4afc4e57a938bb4acbd237dd
- **299.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 73933cb85e4247d3af5f116cbb8d40f9
- **299.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 49e49a8fae954943a22050d7c927d055
- **300.36s | G4** Inputs released during interruption; refs: 6671ae9e71d748538ef1994b1925af27

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 2; Not applicable: 6; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `unavailable`; classification duration: `1.21s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `118.789s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|

Codex reported 0 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


