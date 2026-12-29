# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "gcastarter", "benchmark_version": "V4.5.13-GCA-Starter", "duration_override_s": null, "duration_s_per_game": 300.0, "games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "headless": true, "model": "qwen4-35b-a3b-compact", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "20261229T081923Z_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.062288710165030584, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.062288710165030584, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V4.5.12-GCA-Starter"}, {"classification": "historical_context", "compatible": false, "reference": "V3.3.121-GCA-Starter"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 32030, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 14275, "http_requests": 23, "model_calls": 23, "prompt_tokens": 201076}, "bytes_written": 9872744, "dropped": 0, "dropped_essential": 0, "events": 9144, "finalized": true, "flush_complete": true, "flush_duration_s": 6.967084482312202e-05, "instrumentation_overhead_s": 0.6938042936380953, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 7, "saturation": 0, "serialization_s": 0.21674730395898223, "total_instrumentation_overhead_s": 0.6938042936380953, "trace_bytes": 9872744, "trace_writer": {"bytes_written": 9872744, "dropped": 0, "dropped_essential": 0, "events": 9144, "flush_complete": true, "flush_duration_s": 6.967084482312202e-05, "instrumentation_overhead_s": 0.6938042936380953, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 7, "saturation": 0, "serialization_s": 0.21674730395898223, "total_instrumentation_overhead_s": 0.6938042936380953, "trace_bytes": 9872744, "write_errors": 0, "writer_busy_s": 0.9960488884244114, "writer_terminated": true, "written": 9144}, "write_errors": 0, "writer_busy_s": 0.9960488884244114, "writer_terminated": true, "written": 9144}, {"agent_metrics": {"agent_kind": "gamescaling"}, "bytes_written": 3452893, "dropped": 0, "dropped_essential": 0, "events": 5111, "finalized": true, "flush_complete": true, "flush_duration_s": 7.658381946384907e-05, "instrumentation_overhead_s": 0.24507051589898765, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.11604649410583079, "total_instrumentation_overhead_s": 0.24507051589898765, "trace_bytes": 3452893, "trace_writer": {"bytes_written": 3452893, "dropped": 0, "dropped_essential": 0, "events": 5111, "flush_complete": true, "flush_duration_s": 7.658381946384907e-05, "instrumentation_overhead_s": 0.24507051589898765, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.11604649410583079, "total_instrumentation_overhead_s": 0.24507051589898765, "trace_bytes": 3452893, "write_errors": 0, "writer_busy_s": 0.5389143961947411, "writer_terminated": true, "written": 5111}, "write_errors": 0, "writer_busy_s": 0.5389143961947411, "writer_terminated": true, "written": 5111}, {"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 22708, "http_requests": 29, "model_calls": 29, "prompt_tokens": 236052}, "bytes_written": 6633168, "dropped": 0, "dropped_essential": 0, "events": 6862, "finalized": true, "flush_complete": true, "flush_duration_s": 5.825003609061241e-05, "instrumentation_overhead_s": 0.5648569713812321, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.1707585323601961, "total_instrumentation_overhead_s": 0.5648569713812321, "trace_bytes": 6633168, "trace_writer": {"bytes_written": 6633168, "dropped": 0, "dropped_essential": 0, "events": 6862, "flush_complete": true, "flush_duration_s": 5.825003609061241e-05, "instrumentation_overhead_s": 0.5648569713812321, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.1707585323601961, "total_instrumentation_overhead_s": 0.5648569713812321, "trace_bytes": 6633168, "write_errors": 0, "writer_busy_s": 0.8637975794263184, "writer_terminated": true, "written": 6862}, "write_errors": 0, "writer_busy_s": 0.8637975794263184, "writer_terminated": true, "written": 6862}, {"agent_metrics": {"agent_kind": "gamescaling", "completion_tokens": 15794, "http_requests": 50, "model_calls": 50, "prompt_tokens": 104186}, "bytes_written": 9339161, "dropped": 0, "dropped_essential": 0, "events": 9930, "finalized": true, "flush_complete": true, "flush_duration_s": 5.307001993060112e-05, "instrumentation_overhead_s": 0.423956370446831, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 7, "saturation": 0, "serialization_s": 0.17659254255704582, "total_instrumentation_overhead_s": 0.423956370446831, "trace_bytes": 9339161, "trace_writer": {"bytes_written": 9339161, "dropped": 0, "dropped_essential": 0, "events": 9930, "flush_complete": true, "flush_duration_s": 5.307001993060112e-05, "instrumentation_overhead_s": 0.423956370446831, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 7, "saturation": 0, "serialization_s": 0.17659254255704582, "total_instrumentation_overhead_s": 0.423956370446831, "trace_bytes": 9339161, "write_errors": 0, "writer_busy_s": 0.7098892803769559, "writer_terminated": true, "written": 9930}, "write_errors": 0, "writer_busy_s": 0.7098892803769559, "writer_terminated": true, "written": 9930}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4869, "mean_s": 0.059426, "p95_s": 0.0796, "threshold_s": 0.5}`

### R-02 — Decision latency: WARNING
Expected: Decision latency stays within the configured threshold.
Observed: 22 latency samples are invalid or exceed 2.000s.
Value: `{"count": 1911, "mean_s": 0.30559002455861967, "p95_s": 0.5202575467992574, "threshold_s": 2.0}`
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `2d8d573f06ae477ea73981309d57e087` at `223.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `a5555f4ffeef417890ae253212f43783` at `234.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `925777c74c9d49e0836d8c2dfa714634` at `237.0s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `991bfa2d7c0d4405bf1c1bfe6f085e23` at `241.2s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `97a58bfe1229468ab28395dbabb88c6c` at `244.2s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `9b2c2f8fb3b248ee867827cb2236b1fd` at `246.6s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `dee7d85ceedd4b4e885fb95c4384ebe3` at `249.0s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `e9aa30de5cd14556a7d221df4c1d18d8` at `253.0s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `ce64d8484dbd4de280b1059a516660a2` at `255.6s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `11e5370dd036427d866f814b429ee703` at `259.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `a701e3d7ab3547b9913c68f7071aed21` at `262.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `555023205093400ab76f66f991d22976` at `265.2s`.

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4869, "mean_s": 0.123885, "p95_s": 0.2226, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 1063, "trace_errors": 1063}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f92294416d994f6dba32a6b6ab090684` at `20.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `5f70f1fad911488b87945bbb349f5d20` at `20.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `7b535bcae6694fc7874e0715ad6440e7` at `21.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `1bf05bc30d08484394bff7c071d0cf92` at `21.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `c8df09dad81e45f1bc52e44204105430` at `22.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `7e4ba04d7075489f99162e8450c242d9` at `23.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `08854ff72ce44c97b5e7ee1bce9cfbde` at `23.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `8516abf6046d4c8aa505cc8a0309f6f3` at `24.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b5e60622f57e46daa4d0eadcdff2f263` at `24.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `09aaae93874b426ebebb498bcc8b20f8` at `25.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `af00480b3dcc4c9fb5904ff6e928c24c` at `26.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `81a0b5bb0b82484493eb0d0463437925` at `26.6s`.

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure or response parsing failure occurred during gameplay.
Value: `{"actual_timeouts": 0, "completed_requests": 101, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 102, "successful_responses": 101, "valid_empty_actions": 0, "valid_empty_requests": 0}`
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `0f344e7a7fc84bd09e7bbd2ae6e1c95a` at `299.6s`.

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 102, "responses": 102, "unmatched": 0}`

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
Value: `{"asteroid_capitalist": {"decision_count": 773, "lifecycle_owner_samples": 773, "lifecycle_samples": 773, "recovery": null}, "blarglike": {"decision_count": 1, "lifecycle_owner_samples": 1, "lifecycle_samples": 1, "recovery": null}, "cavebots": {"decision_count": 457, "lifecycle_owner_samples": 457, "lifecycle_samples": 457, "recovery": null}, "off_line": {"decision_count": 680, "lifecycle_owner_samples": 680, "lifecycle_samples": 680, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 4, "samples": [{"completed_actions": 407, "delta": -50, "effective_actions": 357, "game": "asteroid_capitalist", "issue": "effective action total differs from traced completed actions"}, {"completed_actions": 407, "game": "asteroid_capitalist", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 366}, {"completed_actions": 241, "delta": -77, "effective_actions": 164, "game": "cavebots", "issue": "effective action total differs from traced completed actions"}, {"completed_actions": 241, "game": "cavebots", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 216}]}, "asteroid_capitalist": {"completed_actions": 407, "completed_execution_ids": {"count": 357, "samples": ["0078f288e70e44b1966cfd6d0a1a91e3", "0095e56093ac415ea24f659bbe51583e", "009ae87dc78a40bc8f52568ef11d136b", "0137ec17d818450ea382df01d4f7c1d8", "02367dc9c6fa4be092ad25ab65a9c994"]}, "completed_programs": 357, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 366, "cpu_suppressed_by_lifecycle": 366, "dispatched_actions": 366, "effective_actions": 357, "effective_minus_traced_completed": -50, "physical_execution_ids": {"count": 366, "samples": ["0078f288e70e44b1966cfd6d0a1a91e3", "0095e56093ac415ea24f659bbe51583e", "009ae87dc78a40bc8f52568ef11d136b", "0137ec17d818450ea382df01d4f7c1d8", "02367dc9c6fa4be092ad25ab65a9c994"]}, "physical_inputs": 471, "selected_action_decisions": 366, "selected_decisions": 773, "selected_execution_ids": {"count": 366, "samples": ["0078f288e70e44b1966cfd6d0a1a91e3", "0095e56093ac415ea24f659bbe51583e", "009ae87dc78a40bc8f52568ef11d136b", "0137ec17d818450ea382df01d4f7c1d8", "02367dc9c6fa4be092ad25ab65a9c994"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}, "blarglike": {"completed_actions": 0, "completed_execution_ids": {"count": 0, "samples": []}, "completed_programs": 0, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 1, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 1, "effective_actions": 0, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 1, "samples": ["cb7d4049bdef4a4495dd7faf7ac330cc"]}, "physical_inputs": 1, "selected_action_decisions": 1, "selected_decisions": 1, "selected_execution_ids": {"count": 1, "samples": ["cb7d4049bdef4a4495dd7faf7ac330cc"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}, "cavebots": {"completed_actions": 241, "completed_execution_ids": {"count": 164, "samples": ["0053e639ec3e4a3d9fd8a204b80a02bd", "026a87eda65341daaf1615baf8c5a864", "055d121c436e48efa2af23a123702e6e", "056f25317a064a05afccec246e3e4e35", "0837b5102577459bb3d996391b58d3a6"]}, "completed_programs": 164, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 216, "cpu_suppressed_by_lifecycle": 216, "dispatched_actions": 215, "effective_actions": 164, "effective_minus_traced_completed": -77, "physical_execution_ids": {"count": 215, "samples": ["0053e639ec3e4a3d9fd8a204b80a02bd", "026a87eda65341daaf1615baf8c5a864", "055d121c436e48efa2af23a123702e6e", "056f25317a064a05afccec246e3e4e35", "059383c9fc174bb18b6105748c5680ff"]}, "physical_inputs": 312, "selected_action_decisions": 216, "selected_decisions": 457, "selected_execution_ids": {"count": 216, "samples": ["0053e639ec3e4a3d9fd8a204b80a02bd", "026a87eda65341daaf1615baf8c5a864", "055d121c436e48efa2af23a123702e6e", "056f25317a064a05afccec246e3e4e35", "059383c9fc174bb18b6105748c5680ff"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}, "off_line": {"completed_actions": 340, "completed_execution_ids": {"count": 340, "samples": ["00dc00bdf06444158fa84fc1b1d0a29b", "015ea29227844c33a332ec65128216e8", "0335a5f749504918a1acd811e2b4d611", "036f803c2e0f4a29bfd06433a824e24a", "044a286b2b844fe6bc9fcab9524a1576"]}, "completed_programs": 340, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 0, "samples": []}, "cpu_opportunities": 340, "cpu_suppressed_by_lifecycle": 340, "dispatched_actions": 340, "effective_actions": 340, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 340, "samples": ["00dc00bdf06444158fa84fc1b1d0a29b", "015ea29227844c33a332ec65128216e8", "0335a5f749504918a1acd811e2b4d611", "036f803c2e0f4a29bfd06433a824e24a", "044a286b2b844fe6bc9fcab9524a1576"]}, "physical_inputs": 484, "selected_action_decisions": 340, "selected_decisions": 680, "selected_execution_ids": {"count": 340, "samples": ["00dc00bdf06444158fa84fc1b1d0a29b", "015ea29227844c33a332ec65128216e8", "0335a5f749504918a1acd811e2b4d611", "036f803c2e0f4a29bfd06433a824e24a", "044a286b2b844fe6bc9fcab9524a1576"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 861, "started": 903}, "terminal_executions": 861}`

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
Value: `{"deadline_comparisons": 0, "games": {"asteroid_capitalist": {"count": 23, "median_s": 6.048369096126407, "p95_s": 7.6879551040474325}, "cavebots": {"count": 29, "median_s": 6.538131763925776, "p95_s": 8.755847931839526}, "off_line": {"count": 49, "median_s": 1.4535446548834443, "p95_s": 3.6483494699932635}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: asteroid_capitalist: uncertain/unknown 299.200/299.200s=1.000 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); off_line: uncertain/unknown 299.200/299.200s=1.000 > 0.500 (uncertainty branch)
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.19999999999993, "observed_s": 299.19999999999993}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.59999999999997, "observed_s": 299.59999999999997}, "off_line": {"fraction": 1.0, "lifecycle_s": 299.19999999999993, "observed_s": 299.19999999999993}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.19999999999993, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.59999999999997, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.19999999999993, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"20261229T081923Z_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261229T081923Z_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261229T081923Z_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261229T081923Z_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 1911 | 87.13 | 0.30559002455861967 / 0.5202575467992574 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 102 | 4.651 | 4.205129428367859 / 7.942322924965993 | 101 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 102 (100.0%) |

Physical execution owners (from confirmed action feedback): {"gamescaling": 61}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 773 | 0.2143019882231387 / 0.4163715769536793 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 23 | 6.076677953601694 / 7.6879551040474325 | 23 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 23 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/23 | 0.0% | no accepted, applicable guidance influence record (23) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 111 | 0 / 0 | 59 | 0 | 0.0 | 0 |
| 30.0–60.0 | 52 | 0 / 0 | 39 | 0 | 0.0 | 0 |
| 60.0–90.0 | 64 | 0 / 0 | 42 | 0 | 0.0 | 0 |
| 90.0–120.0 | 118 | 0 / 0 | 63 | 0 | 0.0 | 0 |
| 120.0–150.0 | 50 | 0 / 0 | 38 | 0 | 30.0 | 0 |
| 150.0–180.0 | 113 | 0 / 0 | 58 | 0 | -30.0 | 0 |
| 180.0–210.0 | 50 | 0 / 0 | 37 | 0 | 10.0 | 0 |
| 210.0–240.0 | 50 | 0 / 0 | 38 | 0 | 100.0 | 0 |
| 240.0–270.0 | 116 | 0 / 0 | 59 | 0 | -110.0 | 0 |
| 270.0–300.0 | 49 | 0 / 0 | 38 | 0 | 20.0 | 0 |
| 300.0–301.08634366397746 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `d28f05db20ee496f975ed79ccfdad410` |
| 1.4 | 0 | 0 | 0.0 | 0 | `b7d8f2c4a76a433f8451891b52360b85` |
| 2.8 | 0 | 0 | 0.0 | 0 | `fb5d1b8581e049e994942a8e294bf99b` |
| 3.8 | 0 | 0 | 0.0 | 0 | `65ec9d87fc1645f0bd5136a5939ea2f1` |
| 4.8 | 0 | 0 | 0.0 | 0 | `2d65d3ab3cdb445e817a720442135dda` |
| 5.8 | 0 | 0 | 0.0 | 0 | `6861cd3920d24edaa69dd965a135b3b2` |
| 6.8 | 0 | 0 | 0.0 | 0 | `00e6a2e8e79e4986a03d6e0e7e0820bd` |
| 7.8 | 0 | 0 | 0.0 | 0 | `85f21764ea0a4fc38a725467f0444769` |
| 8.8 | 0 | 0 | 0.0 | 0 | `82f9b46c1f8249d3a73c415ddd94e990` |
| 9.8 | 0 | 0 | 0.0 | 0 | `24f5ae56e2f64fa6bd6f847b7bdb4b74` |
| 10.8 | 0 | 0 | 0.0 | 0 | `64899d8064114ec9b7baef1b222fd6a5` |
| 11.8 | 0 | 0 | 0.0 | 0 | `0ed3540510ac4e50931bc49a5797eef7` |
| 12.8 | 0 | 0 | 0.0 | 0 | `440c038b75ca429a9ffb6c9c23726893` |
| 13.8 | 0 | 0 | 0.0 | 0 | `818b2d0412b2412890df19776dae3d73` |
| 14.8 | 0 | 0 | 0.0 | 0 | `2aaf14c2b73942c3b68f820c69f4f9fa` |
| 15.8 | 0 | 0 | 0.0 | 0 | `60bacff5f7154ada8c70af633a24f71b` |
| 16.8 | 0 | 0 | 0.0 | 0 | `1eaa5561e86743889726203919e522ff` |
| 17.8 | 0 | 0 | 0.0 | 0 | `2d09196c57a64a18a0fbe126149a6865` |
| 18.8 | 0 | 0 | 0.0 | 0 | `2f4070dc5f184b2da4fda9194ba41244` |
| 20.0 | 0 | 0 | 0.0 | 0 | `f7bd5c48242d4bbfa7311622f2170ea6` |
| 21.6 | 0 | 0 | 0.0 | 0 | `437db9be79614145822f98ec15a5723c` |
| 23.0 | 0 | 0 | 0.0 | 0 | `ce18bd36f01b49428f5be1d5efcc54b0` |
| 24.6 | 0 | 0 | 0.0 | 0 | `6942dfec182a429ca8475b061a558295` |
| 26.0 | 0 | 0 | 0.0 | 0 | `5a8053bfba4e433ca91433f162f02bff` |
| 27.6 | 0 | 0 | 0.0 | 0 | `9fa8bc16f15d4e238e28a632d52fb315` |
| 29.0 | 0 | 0 | 0.0 | 0 | `15e25af6a7dc4ee29d5dbeda6308a8d3` |
| 30.6 | 0 | 0 | 0.0 | 0 | `a10d707785e24cb69d2fb62f496a0d11` |
| 32.0 | 0 | 0 | 0.0 | 0 | `e69e7b77490a4354bd81a15f183a8be3` |
| 34.0 | 0 | 0 | 0.0 | 0 | `6bb04e2e1f9f41afa6d09716c3e6215b` |
| 35.6 | 0 | 0 | 0.0 | 0 | `3a903d30f21541aa9a6a7dfd79650b5c` |
| 37.0 | 0 | 0 | 0.0 | 0 | `2898e00d67c34164a320f130dccfb942` |
| 38.6 | 0 | 0 | 0.0 | 0 | `b32061142a704ed6b9ca04e57345eaea` |
| 40.0 | 0 | 0 | 0.0 | 0 | `cf1dc1dc7b254d8baea8ce4748eed49a` |
| 41.6 | 0 | 0 | 0.0 | 0 | `ebafd89b54bb4b9f9131b2c3a50b8f4b` |
| 43.0 | 0 | 0 | 0.0 | 0 | `edef7588104d4305b58f32f97f8e905c` |
| 44.6 | 0 | 0 | 0.0 | 0 | `7379bc4c017c4cb3841f70e9061ffe5b` |
| 46.0 | 0 | 0 | 0.0 | 0 | `f032f7625cef44c1abd5cb78b94674dc` |
| 47.6 | 0 | 0 | 0.0 | 0 | `8129ca3437854ebb9b269f3182a8cbba` |
| 49.0 | 0 | 0 | 0.0 | 0 | `179ca6e79bc5409d84593300592fcfa2` |
| 50.6 | 0 | 0 | 0.0 | 0 | `85c1213169ef46e8a2ca4bc72f9dfce8` |
| 52.0 | 0 | 0 | 0.0 | 0 | `8fcc2b8b253f4b02b0d25de27779dfee` |
| 53.6 | 0 | 0 | 0.0 | 0 | `06bc5d6d330c44b59a1f4ae170c7b534` |
| 55.0 | 0 | 0 | 0.0 | 0 | `2c4beffdd4ee4c2ea4cdde7e4f512cfd` |
| 56.6 | 0 | 0 | 0.0 | 0 | `494ecaee194c424bb21271e684198ef1` |
| 58.0 | 0 | 0 | 0.0 | 0 | `d9ce1acc8722447ba290288cbba210f4` |
| 59.6 | 0 | 0 | 0.0 | 0 | `269b3ab45c684c1bacb2888fc9c539fb` |
| 61.0 | 0 | 0 | 0.0 | 0 | `ad71a0939f9e4883a05f0201de9faaaa` |
| 62.6 | 0 | 0 | 0.0 | 0 | `e73ac540a5aa44248375d2bc71782b39` |
| 64.2 | 0 | 0 | 0.0 | 0 | `6a9d09ad69a64f828773bf3ea19b0e1b` |
| 65.8 | 0 | 0 | 0.0 | 0 | `22926354cf9a4648b17d4ef0fc90216e` |
| 67.2 | 0 | 0 | 0.0 | 0 | `cd31e5ea1b044448a756759bd1dfcdbb` |
| 68.8 | 0 | 0 | 0.0 | 0 | `1da12dcf375a43a196568c2afc294b5f` |
| 70.2 | 0 | 0 | 0.0 | 0 | `438219cbf47a4b208b95ac2b9246e305` |
| 71.8 | 0 | 0 | 0.0 | 0 | `e52160ddaf544326bace64a4aac8b908` |
| 73.2 | 0 | 0 | 0.0 | 0 | `b51755ac3d8f40a6aed9d95d259bf9d9` |
| 74.8 | 0 | 0 | 0.0 | 0 | `02202ace25e04ff3a7275e394bbe661b` |
| 76.2 | 0 | 0 | 0.0 | 0 | `17f3926d32384dea8a839d3b5c549093` |
| 77.8 | 0 | 0 | 0.0 | 0 | `d65edd0243bd43b395c5f76628581e4a` |
| 79.2 | 0 | 0 | 0.0 | 0 | `13295a301253456693b681672df73133` |
| 80.8 | 0 | 0 | 0.0 | 0 | `60b3d0c0179f4324898b0735d7fa6f53` |
| 81.8 | 0 | 0 | 0.0 | 0 | `0ccc60a4236845c69a4f9bfbc70d637d` |
| 83.6 | 0 | 0 | 0.0 | 0 | `546699728e7247509cbd98076e61ed5c` |
| 85.0 | 0 | 0 | 0.0 | 0 | `ad4dbba7da58472aac8ff2f2085f669e` |
| 86.0 | 0 | 0 | 0.0 | 0 | `700f35cb673f4b16a3414f6e71ed691d` |
| 87.0 | 0 | 0 | 0.0 | 0 | `389d695c9a554cefbedd1ea66158d6d2` |
| 88.0 | 0 | 0 | 0.0 | 0 | `db7707e35fc54b73a6e25577077a3efb` |
| 89.0 | 0 | 0 | 0.0 | 0 | `767cac86b4f242b59c032e418dc0eea1` |
| 90.0 | 0 | 0 | 0.0 | 0 | `028f60a5dd404231b1b63e9e2602b11a` |
| 91.0 | 0 | 0 | 0.0 | 0 | `639656a2589f4a1da99370b1f0331261` |
| 92.0 | 0 | 0 | 0.0 | 0 | `fd1a3f4924cd4a5ea0d8931aa7549248` |
| 93.0 | 0 | 0 | 0.0 | 0 | `edb047d7d7f847dc96efab7be9959f69` |
| 94.0 | 0 | 0 | 0.0 | 0 | `41020d1831c04db1ac64f9d6372168cc` |
| 95.0 | 0 | 0 | 0.0 | 0 | `e85002e151e64ffbbce60a15259fe67d` |
| 96.0 | 0 | 0 | 0.0 | 0 | `372cba9efde94587b532fe7d620fc2f8` |
| 97.0 | 0 | 0 | 0.0 | 0 | `1a76072b5656418aa9a318ba6c630cad` |
| 98.0 | 0 | 0 | 0.0 | 0 | `d4d42c38798f408fb403c19aa26da854` |
| 99.0 | 0 | 0 | 0.0 | 0 | `dbc56964e1154572852feba61828672e` |
| 100.0 | 0 | 0 | 0.0 | 0 | `14e7bcd17b434e6095c69aafdfb084cd` |
| 101.0 | 0 | 0 | 0.0 | 0 | `a80c641998004179a4d06177174e92dc` |
| 102.0 | 0 | 0 | 0.0 | 0 | `11618c0cf29043e280dcf7c73a0874a3` |
| 103.0 | 0 | 0 | 0.0 | 0 | `bcfb789f899b4a2d91f2cc87cb52e856` |
| 104.0 | 0 | 0 | 0.0 | 0 | `a74397f95d1a43e4a7e79b6119c280ff` |
| 105.0 | 0 | 0 | 0.0 | 0 | `d6be2ade3da84e608fef7101c5880001` |
| 106.0 | 0 | 0 | 0.0 | 0 | `62ce24458ae441bd8161b6a6e81444ac` |
| 107.0 | 0 | 0 | 0.0 | 0 | `02f64c2a96b14d1e890eb562f9a01611` |
| 108.0 | 0 | 0 | 0.0 | 0 | `62a072e5da5240b7b14174f2d320a6da` |
| 109.0 | 0 | 0 | 0.0 | 0 | `de03ca8c32b14c918f81eb02326c866e` |
| 110.0 | 0 | 0 | 0.0 | 0 | `a2b0c990713c441885c228dd8d04643b` |
| 111.2 | 0 | 0 | 0.0 | 0 | `837a9ad078b948f9b40ed4b1cfd8cfbd` |
| 112.8 | 0 | 0 | 0.0 | 0 | `b11e07283795423ea83d1dfc71a4e93a` |
| 114.2 | 0 | 0 | 0.0 | 0 | `029bc70c3f5346769934fa0406611847` |
| 115.8 | 0 | 0 | 0.0 | 0 | `78f4c745f62c425a896ee6eed85f0d22` |
| 117.2 | 0 | 0 | 0.0 | 0 | `536b3b063735479f99229e4b53caa672` |
| 118.8 | 0 | 0 | 0.0 | 0 | `e9680720df794cbab1350e00f1430ef3` |
| 120.2 | 0 | 0 | 0.0 | 0 | `d15ccc41623d4f9c8471e819ab44d5b4` |
| 121.8 | 0 | 0 | 0.0 | 0 | `265b31f7019c432e8bf254addddb6bb7` |
| 123.2 | 20 | 20 | 0.003472222222222222 | 20 | `cdb9dd51d99043c99b4fa239b4bcad47` |
| 124.8 | 20 | 20 | 0.003472222222222222 | 0 | `b636504cf7f744f6bbe6f18f3786e4a4` |
| 126.2 | 30 | 30 | 0.005208333333333333 | 10 | `d4fc529b23424c6db33d94b1769b9840` |
| 127.8 | 30 | 30 | 0.005208333333333333 | 0 | `020715d51daa420e98ef7b101b9c4cb2` |
| 129.2 | 30 | 30 | 0.005208333333333333 | 0 | `1fc8b3a8a3ff41b0b833a11c536a4451` |
| 130.8 | 30 | 30 | 0.005208333333333333 | 0 | `32390d54a0754cd98e6ae131dd642c58` |
| 132.2 | 30 | 30 | 0.005208333333333333 | 0 | `ed12ec97f3d64c82bc35e64b156057a0` |
| 133.8 | 30 | 30 | 0.005208333333333333 | 0 | `c3a6ca3cca104c61a82ab197d0dd0002` |
| 135.2 | 30 | 30 | 0.005208333333333333 | 0 | `4da7accdbd5449049efb38cb33076e93` |
| 136.8 | 30 | 30 | 0.005208333333333333 | 0 | `7c2616236d6b4717b3b65d79ab42dbf9` |
| 138.2 | 30 | 30 | 0.005208333333333333 | 0 | `9f144453f3e644e5b0596cae86091513` |
| 139.8 | 30 | 30 | 0.005208333333333333 | 0 | `1c12c3815891440b9a23632e974ff41a` |
| 141.2 | 30 | 30 | 0.005208333333333333 | 0 | `d4349874abc544b4877ad20159795fde` |
| 143.0 | 30 | 30 | 0.005208333333333333 | 0 | `e5a8fa0ed7f142edb248cf45042ac9ae` |
| 144.4 | 30 | 30 | 0.005208333333333333 | 0 | `53885855bbdd4cd092f637db423f9d2d` |
| 146.0 | 30 | 30 | 0.005208333333333333 | 0 | `7902d06f33e6449c8b8928491ad18699` |
| 147.6 | 30 | 30 | 0.005208333333333333 | 0 | `690ba4d562e74c28bd32e4ad42e5bc8c` |
| 149.0 | 30 | 30 | 0.005208333333333333 | 0 | `f5aafbf2266a41a899b0f0c27208ff9f` |
| 150.6 | 30 | 30 | 0.005208333333333333 | 0 | `5a581b33da18495f995616803123cca3` |
| 152.0 | 30 | 30 | 0.005208333333333333 | 0 | `e4396a0aff114c00a59ac3ca86beec83` |
| 153.6 | 30 | 30 | 0.005208333333333333 | 0 | `1ad795d48f424d95a6c1a8c7d3281d91` |
| 155.0 | 30 | 30 | 0.005208333333333333 | 0 | `0c039a8e6b90420bab4f83604354ef08` |
| 156.6 | 30 | 30 | 0.005208333333333333 | 0 | `d4048d537381447e874052acaf87e1cd` |
| 158.2 | 0 | 30 | 0.005208333333333333 | -30 | `98cdd2a15f014886a13ec65804082c0e` |
| 159.2 | 0 | 30 | 0.005208333333333333 | 0 | `24e24cb28e724366946afe589ad1a89f` |
| 160.2 | 0 | 30 | 0.005208333333333333 | 0 | `a74fcf05103246f593e857566da36055` |
| 161.2 | 0 | 30 | 0.005208333333333333 | 0 | `2b769d1a261748d6ab216e44a7b9bac6` |
| 162.2 | 0 | 30 | 0.005208333333333333 | 0 | `5a9bd0d65f2947128630a462ac8879ed` |
| 163.2 | 0 | 30 | 0.005208333333333333 | 0 | `ae358c863121410d8a26a123e70e03ad` |
| 164.2 | 0 | 30 | 0.005208333333333333 | 0 | `6cdf664a45794d6a9d6eac086828cd30` |
| 165.2 | 0 | 30 | 0.005208333333333333 | 0 | `1ace0de302e2403d95f8321aa54b7882` |
| 166.2 | 0 | 30 | 0.005208333333333333 | 0 | `8a8da70befbd4986b6b12f8bd50d0b34` |
| 167.2 | 0 | 30 | 0.005208333333333333 | 0 | `8a5110875f314045aa5f255781550a60` |
| 168.2 | 0 | 30 | 0.005208333333333333 | 0 | `948a5232084c49e580b9a2cff9fad1fe` |
| 169.2 | 0 | 30 | 0.005208333333333333 | 0 | `6ab406d1b72c4881a709078b513ef83d` |
| 170.2 | 0 | 30 | 0.005208333333333333 | 0 | `9baa51afa42a4420b25c65bdff5263e3` |
| 171.2 | 0 | 30 | 0.005208333333333333 | 0 | `7d1c7038683e48b59bd2497933eb427b` |
| 172.2 | 0 | 30 | 0.005208333333333333 | 0 | `7a2b7ed468d347699bf8db7266a7d2de` |
| 173.2 | 0 | 30 | 0.005208333333333333 | 0 | `330e79768026416083126dea3dc6baab` |
| 174.2 | 0 | 30 | 0.005208333333333333 | 0 | `5e2cb7e3f52e4171b8e3837eeb6eb3b1` |
| 175.2 | 0 | 30 | 0.005208333333333333 | 0 | `4b6eb398834d4964b9aed30e2dc90f0b` |
| 176.2 | 0 | 30 | 0.005208333333333333 | 0 | `1a2424c052f74955af03e70b072a63d6` |
| 177.8 | 0 | 30 | 0.005208333333333333 | 0 | `0b47969693e448cdbf8441dc342f8b65` |
| 179.2 | 0 | 30 | 0.005208333333333333 | 0 | `f91abd3ae23c43878eee1ba76091ebb2` |
| 180.8 | 0 | 30 | 0.005208333333333333 | 0 | `31f660c4b2fa4e3e8750526f724bfe45` |
| 182.2 | 10 | 30 | 0.005208333333333333 | 10 | `cbd40ecd7d524e5899e96155b520046d` |
| 183.8 | 10 | 30 | 0.005208333333333333 | 0 | `24747952837049758c03889ff87713d6` |
| 185.2 | 10 | 30 | 0.005208333333333333 | 0 | `7cf80d54a05145d48047fa8a49c94356` |
| 186.8 | 10 | 30 | 0.005208333333333333 | 0 | `32d810e61b924edcaaac27e8526af06c` |
| 188.2 | 10 | 30 | 0.005208333333333333 | 0 | `fde1031fb85646c193565e68b7ac2d18` |
| 189.8 | 10 | 30 | 0.005208333333333333 | 0 | `bf1538dafd6948da9b2497cd2fbab925` |
| 191.2 | 10 | 30 | 0.005208333333333333 | 0 | `d9dbb54fdb804038bdc7fb9d6b76a137` |
| 192.8 | 10 | 30 | 0.005208333333333333 | 0 | `e57752db3f704d1d899bee57d5059536` |
| 194.2 | 10 | 30 | 0.005208333333333333 | 0 | `670a85ad2ab34d569de9f0557eac07e4` |
| 195.8 | 10 | 30 | 0.005208333333333333 | 0 | `91b7c7d54b1e4397873155c027b9327a` |
| 197.2 | 10 | 30 | 0.005208333333333333 | 0 | `a469eca9b4f7470c8a3fd9a8c50e58d6` |
| 198.8 | 10 | 30 | 0.005208333333333333 | 0 | `78b19639b7eb480db25d35e648a3d7e0` |
| 200.2 | 10 | 30 | 0.005208333333333333 | 0 | `f6a104c3755040e7be7eb645a9ee0913` |
| 201.8 | 10 | 30 | 0.005208333333333333 | 0 | `7b86c1578b24451dac9e3e8e955ca428` |
| 203.2 | 10 | 30 | 0.005208333333333333 | 0 | `36c6e36ea6f443c2997a8ccce64a9b7c` |
| 204.8 | 10 | 30 | 0.005208333333333333 | 0 | `e9ffe3ad725743599f3015953b016936` |
| 206.2 | 10 | 30 | 0.005208333333333333 | 0 | `0f6910f44c37419eb53b143942cf098a` |
| 207.8 | 10 | 30 | 0.005208333333333333 | 0 | `3e4822d173a0467a88425299d18bd44a` |
| 209.2 | 10 | 30 | 0.005208333333333333 | 0 | `4281c64dbb7f40bea8f3211f16bdf31e` |
| 210.8 | 10 | 30 | 0.005208333333333333 | 0 | `93674adceb4d4353909e93e3d410b0eb` |
| 212.2 | 10 | 30 | 0.005208333333333333 | 0 | `6639308efe564e29bfbcb88cb2ee9c92` |
| 213.8 | 10 | 30 | 0.005208333333333333 | 0 | `b889c6f29c1f466aaa6c89910dcdd459` |
| 215.2 | 10 | 30 | 0.005208333333333333 | 0 | `f4aa2aae0e8542599e5f16b12022d81e` |
| 216.8 | 10 | 30 | 0.005208333333333333 | 0 | `97098c6b4a9f4e059f94d19a0a26af20` |
| 218.2 | 10 | 30 | 0.005208333333333333 | 0 | `ddd4c10c2dc74cb48e8e5b76eaa5efef` |
| 219.8 | 10 | 30 | 0.005208333333333333 | 0 | `dd2b9055b4964870bd02cfe62430f3e8` |
| 221.2 | 10 | 30 | 0.005208333333333333 | 0 | `e43b81ebf16442c6b02402753136c0ea` |
| 222.8 | 10 | 30 | 0.005208333333333333 | 0 | `e176eb6fb3684ec08db89357cf7efebf` |
| 224.2 | 10 | 30 | 0.005208333333333333 | 0 | `8a5c6b5a5b2742e1bd7ac281166085c9` |
| 225.8 | 10 | 30 | 0.005208333333333333 | 0 | `22f6096d06934a0680881875e0e14b85` |
| 227.2 | 10 | 30 | 0.005208333333333333 | 0 | `a18e97cfa9d347868bb5405a243ffba3` |
| 228.8 | 10 | 30 | 0.005208333333333333 | 0 | `cd321c6e42404f10855213a2c2c62eb4` |
| 230.2 | 90 | 90 | 0.015625 | 80 | `6bea5851acaa461493ce6712f6b8a146` |
| 231.8 | 110 | 110 | 0.019097222222222224 | 20 | `1c01f96e622641f5bd9958f4cfd0f5d4` |
| 233.2 | 110 | 110 | 0.019097222222222224 | 0 | `096eb2f5561f4269bc187811dbd19d67` |
| 234.8 | 110 | 110 | 0.019097222222222224 | 0 | `edb63530cf394bef895f743d38a61362` |
| 236.2 | 110 | 110 | 0.019097222222222224 | 0 | `ca7c43405151443c993abdb55702fd2a` |
| 237.8 | 110 | 110 | 0.019097222222222224 | 0 | `f6fe6c1892cf461ca27f8420269b3b85` |
| 239.2 | 110 | 110 | 0.019097222222222224 | 0 | `79b4101949854728b341167e143c32a2` |
| 240.8 | 110 | 110 | 0.019097222222222224 | 0 | `2e50c5ca5c544d779ff493b42dab37f8` |
| 242.2 | 110 | 110 | 0.019097222222222224 | 0 | `8ea6d0fec84d4f968b645532d9040688` |
| 243.6 | 0 | 110 | 0.019097222222222224 | -110 | `3524f3fa71a241a6bb50d1544cc65082` |
| 244.8 | 0 | 110 | 0.019097222222222224 | 0 | `a4c18d665ed64d18adc8a4f6b3590ba6` |
| 246.0 | 0 | 110 | 0.019097222222222224 | 0 | `8540dca6e6e14a8e8594897f1384d31a` |
| 247.0 | 0 | 110 | 0.019097222222222224 | 0 | `d36f65eaf2924d4fb2e742c5391bc4d5` |
| 248.0 | 0 | 110 | 0.019097222222222224 | 0 | `97a8062458564398aff43b49c7d42ac8` |
| 249.0 | 0 | 110 | 0.019097222222222224 | 0 | `1fc71c40a5a54cca9f405cc36a2887b7` |
| 250.0 | 0 | 110 | 0.019097222222222224 | 0 | `cdba585fb9204cc2ac3a2c23faa10b93` |
| 251.0 | 0 | 110 | 0.019097222222222224 | 0 | `89f6fecf6c7242a2ab30d92f86a7fc01` |
| 252.0 | 0 | 110 | 0.019097222222222224 | 0 | `6786686d8dca483295827a835f4eab60` |
| 253.0 | 0 | 110 | 0.019097222222222224 | 0 | `f5e1a435c4184a11b62de0efe4e457a1` |
| 254.0 | 0 | 110 | 0.019097222222222224 | 0 | `cb1fd5492da6486da6f0f03b8f1c9135` |
| 255.0 | 0 | 110 | 0.019097222222222224 | 0 | `ceee38d918024afe9a01d998122631bc` |
| 256.0 | 0 | 110 | 0.019097222222222224 | 0 | `f73612cbc91e4b529c7bfbfe6697b853` |
| 257.0 | 0 | 110 | 0.019097222222222224 | 0 | `a2cb1598f2c34ba8a0f2ff068492861a` |
| 258.0 | 0 | 110 | 0.019097222222222224 | 0 | `949e1f1c9e1a4175865f757ec9d23445` |
| 259.0 | 0 | 110 | 0.019097222222222224 | 0 | `6b1be034f64647f9ba1e8f6a551ecf42` |
| 260.0 | 0 | 110 | 0.019097222222222224 | 0 | `6aee1ca892d34391b27010ed0805f346` |
| 261.0 | 0 | 110 | 0.019097222222222224 | 0 | `0c28e4b99e374926b2223a195112671c` |
| 262.0 | 0 | 110 | 0.019097222222222224 | 0 | `3353b8bb35d64c26ad8e021d00f9ffdf` |
| 263.0 | 0 | 110 | 0.019097222222222224 | 0 | `95d4597cf18f4fe0be0a5fb922a3891d` |
| 264.4 | 0 | 110 | 0.019097222222222224 | 0 | `980545538fa44faa82b2ec70568289f1` |
| 265.8 | 0 | 110 | 0.019097222222222224 | 0 | `4e311548f05e4edd980bf272332db8e9` |
| 267.4 | 0 | 110 | 0.019097222222222224 | 0 | `e7ad4b659c8147398c9cd2317e6ef77f` |
| 268.8 | 0 | 110 | 0.019097222222222224 | 0 | `fdac17310dff4947b44b0bbe66441795` |
| 270.4 | 0 | 110 | 0.019097222222222224 | 0 | `183f6d5dca0540f9ab16645cad471f2b` |
| 271.8 | 0 | 110 | 0.019097222222222224 | 0 | `0c64380a17484d2aa4d8618dd547fdbf` |
| 273.4 | 0 | 110 | 0.019097222222222224 | 0 | `20cd233e1b2e42e5999ee0edb46881c8` |
| 274.8 | 0 | 110 | 0.019097222222222224 | 0 | `bf22669b2e304f129cf437b38be11e52` |
| 276.4 | 0 | 110 | 0.019097222222222224 | 0 | `48c4d2d9cc2f4392b67caf5d48790fe9` |
| 277.8 | 0 | 110 | 0.019097222222222224 | 0 | `a6e97a5dfe3d4c3d9b858c0256408d59` |
| 279.4 | 0 | 110 | 0.019097222222222224 | 0 | `d169ca65eea949ee9b6e4c78461071ab` |
| 280.8 | 0 | 110 | 0.019097222222222224 | 0 | `0db78139738049dcb4e6b21d6ac9f693` |
| 282.2 | 0 | 110 | 0.019097222222222224 | 0 | `d27e49e460dd4c39877a39a371035b85` |
| 283.8 | 0 | 110 | 0.019097222222222224 | 0 | `6d3d8831fbe3433cbcf4461a22d513ab` |
| 285.2 | 0 | 110 | 0.019097222222222224 | 0 | `a206578502c741db9612fcbbf79f8ba1` |
| 286.8 | 10 | 110 | 0.019097222222222224 | 10 | `3b5ff4b5bbc74a6e8d3fb76d509fa8ce` |
| 288.2 | 10 | 110 | 0.019097222222222224 | 0 | `a194afefe9d647b7aec69ce71ad12c6b` |
| 289.8 | 20 | 110 | 0.019097222222222224 | 10 | `c961c69ab87647ca927c23e2c049b1fb` |
| 291.2 | 20 | 110 | 0.019097222222222224 | 0 | `27b2fc9b75a24fe4a6ae45a7d6363b9c` |
| 292.8 | 20 | 110 | 0.019097222222222224 | 0 | `2ea31840b5e646b4ac1242f7a9be1073` |
| 294.2 | 20 | 110 | 0.019097222222222224 | 0 | `37b0eb80bd4d4190b0e5ca81d52b6571` |
| 295.8 | 20 | 110 | 0.019097222222222224 | 0 | `f8b163ec6fff446d9612274a6bd06b52` |
| 297.2 | 20 | 110 | 0.019097222222222224 | 0 | `a0860a0986a842449f73f7aaacbad4ba` |
| 298.8 | 20 | 110 | 0.019097222222222224 | 0 | `d9b79324e9a948d6974827395847ccc8` |
| 300.0 | 20 | 110 | 0.019097222222222224 | 0 | `f7db6d4e72e648198f64e441fa117ce5` |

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
- **Strategic LLM:** insufficient_outcome_evidence=23

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1 | 0.0343921089079231 / 0.0343921089079231 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 1 | 0 / 0 | 1 | 0 | 0.0 | 0 |
| 30.0–60.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 60.0–90.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 90.0–120.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 120.0–150.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 150.0–180.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 180.0–210.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 210.0–240.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 240.0–270.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 270.0–300.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–389.86652942490764 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `32889f4283094327b0a36ab1bf030dd4` |
| 1.2 | 0 | 0 | 0.0 | 0 | `5e2ebaf94de941acb54997b1b7a9c031` |
| 2.2 | 0 | 0 | 0.0 | 0 | `45d853b93b52499a8916d203f643b343` |
| 3.2 | 0 | 0 | 0.0 | 0 | `a1992bc8634e4208813e16d2caeb23d8` |
| 4.2 | 0 | 0 | 0.0 | 0 | `bd68d0f2bd8a43a3830292eeb2727a6f` |
| 5.2 | 0 | 0 | 0.0 | 0 | `e7748bc9dc534cdab5f97e8e98eb71f9` |
| 6.2 | 0 | 0 | 0.0 | 0 | `b3c291da164b48e5b1bad381342f71e6` |
| 7.2 | 0 | 0 | 0.0 | 0 | `161ec030d4a74e2492062652b9d2be47` |
| 8.2 | 0 | 0 | 0.0 | 0 | `5a49304628914e04a30309db5d298951` |
| 9.2 | 0 | 0 | 0.0 | 0 | `3c4efc8e61d14c989bf6e1886d3b327c` |
| 10.2 | 0 | 0 | 0.0 | 0 | `a22c6f1d023645f5a93e1e5fef1974a3` |
| 11.2 | 0 | 0 | 0.0 | 0 | `041f79f0eb73446c8c90bc203046fb24` |
| 12.2 | 0 | 0 | 0.0 | 0 | `51ce0625e93040b891ddb3ecd97e4d8d` |
| 13.2 | 0 | 0 | 0.0 | 0 | `aaca6a1903f0482aa760b08776716917` |
| 14.2 | 0 | 0 | 0.0 | 0 | `ea74df85f66843d7a40100ff59f395b5` |
| 15.2 | 0 | 0 | 0.0 | 0 | `72c5bb0df07d489596583cd6c7834dfb` |
| 16.2 | 0 | 0 | 0.0 | 0 | `653f2df864b042ce9a88a42e5249f23b` |
| 17.2 | 0 | 0 | 0.0 | 0 | `39c3974893824fd4bf42a52bf3c87dea` |
| 18.2 | 0 | 0 | 0.0 | 0 | `c55e7b15a04449ee9fcb5a6a6575982e` |
| 19.2 | 0 | 0 | 0.0 | 0 | `3902fed8641549e7bf9a1b146022a005` |
| 20.2 | 0 | 0 | 0.0 | 0 | `6a02e300d53146dfa7ec7f28c6f4890f` |
| 21.2 | 0 | 0 | 0.0 | 0 | `eeca1f741d1344ea8938d598da73e1ee` |
| 22.2 | 0 | 0 | 0.0 | 0 | `febe656bfcc34ac19872793d4d5fca38` |
| 23.2 | 0 | 0 | 0.0 | 0 | `55e8a06ea645445db8e1ffeba6260720` |
| 24.2 | 0 | 0 | 0.0 | 0 | `838d4bae8873487da082ad7627c73c43` |
| 25.2 | 0 | 0 | 0.0 | 0 | `f85b1494156b49c8acdf521585a201ec` |
| 26.2 | 0 | 0 | 0.0 | 0 | `f7893887ea0942b28345e405f75562c1` |
| 27.2 | 0 | 0 | 0.0 | 0 | `5b2a47086b1b4badb4744372b4f66d70` |
| 28.2 | 0 | 0 | 0.0 | 0 | `607bf9ff509144f995082a76e1138b44` |
| 29.2 | 0 | 0 | 0.0 | 0 | `96c1dd10f97f4727a741de5c4214957b` |
| 30.2 | 0 | 0 | 0.0 | 0 | `a3ad5229ae7a42c3a6e582cbace0c4b1` |
| 31.2 | 0 | 0 | 0.0 | 0 | `0e83defd4174454382e1780727c9937c` |
| 32.2 | 0 | 0 | 0.0 | 0 | `6a8b1ce700de4b56b5a3da121fe07f84` |
| 33.2 | 0 | 0 | 0.0 | 0 | `71a2f64a972c4e89be7d28531eeb6d6c` |
| 34.2 | 0 | 0 | 0.0 | 0 | `ed970782ddf7469e9df36357dbfa9200` |
| 35.2 | 0 | 0 | 0.0 | 0 | `20f86a92ccaa474d9d57a9124a0d3393` |
| 36.2 | 0 | 0 | 0.0 | 0 | `acbfb0ba4dd740569822ca47f28c9552` |
| 37.2 | 0 | 0 | 0.0 | 0 | `c3532ba71e4749f0a8ff631afd2ac313` |
| 38.2 | 0 | 0 | 0.0 | 0 | `dfd5768989c645b0aa797e74b861d238` |
| 39.2 | 0 | 0 | 0.0 | 0 | `b474c42f6ca248dbb49591edb0febcd8` |
| 40.2 | 0 | 0 | 0.0 | 0 | `9ead46c834d74259bc9d5bc9bd18614a` |
| 41.2 | 0 | 0 | 0.0 | 0 | `45ccd8cd892148aa8d282763ce98fb4b` |
| 42.2 | 0 | 0 | 0.0 | 0 | `e595801404fd4701bb5eb7db8f6d7b67` |
| 43.2 | 0 | 0 | 0.0 | 0 | `fc982f3590bc44aca3addc8d595d612f` |
| 44.2 | 0 | 0 | 0.0 | 0 | `77f918f950444100b5414a86889c0871` |
| 45.2 | 0 | 0 | 0.0 | 0 | `79443699bf4a4e14981a091e8f404cb7` |
| 46.2 | 0 | 0 | 0.0 | 0 | `4bbd352695ec473fa26a97375ec39012` |
| 47.2 | 0 | 0 | 0.0 | 0 | `3849e125f0c74a0cb2b086c8256847f1` |
| 48.2 | 0 | 0 | 0.0 | 0 | `8bcc95deb63c40dd8349a5bb91ab85ff` |
| 49.2 | 0 | 0 | 0.0 | 0 | `16e9a8090f454f3ba299b2b90b2d9182` |
| 50.2 | 0 | 0 | 0.0 | 0 | `878c2ed3bc3c4f89a439c2d204e685be` |
| 51.2 | 0 | 0 | 0.0 | 0 | `b876dd8622424eee80d5ac8a9e05cacb` |
| 52.2 | 0 | 0 | 0.0 | 0 | `22dc8f6db05e41e49d0b83ee84a07865` |
| 53.2 | 0 | 0 | 0.0 | 0 | `3668c802dcbf47d7bb93745e51274f92` |
| 54.2 | 0 | 0 | 0.0 | 0 | `3b9116a5dae246d2b8c267cfd44d7da3` |
| 55.2 | 0 | 0 | 0.0 | 0 | `fc652555faad40839aba9285b02e303c` |
| 56.2 | 0 | 0 | 0.0 | 0 | `e22edbd82ae444729573a763142dab5c` |
| 57.2 | 0 | 0 | 0.0 | 0 | `dfdf89f40a514717a34b072fa0e99003` |
| 58.2 | 0 | 0 | 0.0 | 0 | `1521ef08d5b041759629b6408bc804c0` |
| 59.2 | 0 | 0 | 0.0 | 0 | `2fe9315bdabb49938ba4d28d00a18111` |
| 60.2 | 0 | 0 | 0.0 | 0 | `8250bbe3fda340dc9327dd652c21e350` |
| 61.2 | 0 | 0 | 0.0 | 0 | `b52c6e425ed6411bad8fcb01ac59c0ac` |
| 62.2 | 0 | 0 | 0.0 | 0 | `7e19ed15c55842b085fb20a36ec3a026` |
| 63.2 | 0 | 0 | 0.0 | 0 | `cb7408fc66ea4e97a17236f9efbb0cb9` |
| 64.2 | 0 | 0 | 0.0 | 0 | `2485df317a194f7f88201a50b199e8b9` |
| 65.2 | 0 | 0 | 0.0 | 0 | `4a0d468f3f8b42a48e82b2129d24dfd4` |
| 66.2 | 0 | 0 | 0.0 | 0 | `3ab3ba6dff144c56b5b0b0a040e4ca11` |
| 67.2 | 0 | 0 | 0.0 | 0 | `42cdf99493594112ae67f11f794979e0` |
| 68.2 | 0 | 0 | 0.0 | 0 | `860c2f38d3064024b28a7f91f44505ac` |
| 69.2 | 0 | 0 | 0.0 | 0 | `bc29571a44b64c29a244e61dcce4902d` |
| 70.2 | 0 | 0 | 0.0 | 0 | `d774f4de178945689be3e963cf4879a3` |
| 71.2 | 0 | 0 | 0.0 | 0 | `d0c31e40641f40af9946f723ee3e5d5d` |
| 72.2 | 0 | 0 | 0.0 | 0 | `c4f0867443344e1d9939ac7e9f46246d` |
| 73.2 | 0 | 0 | 0.0 | 0 | `d2d58b146b7b442c9f80dd40ef4cb9c8` |
| 74.2 | 0 | 0 | 0.0 | 0 | `a29d2a2d8cb04e0a890e8ac9094865ae` |
| 75.2 | 0 | 0 | 0.0 | 0 | `d34283a95dff4bc791b91dc14795bb48` |
| 76.2 | 0 | 0 | 0.0 | 0 | `eccd12990dfe4792bc86bb151da072c0` |
| 77.2 | 0 | 0 | 0.0 | 0 | `7c7ab354af9a43818d746af0b001f801` |
| 78.2 | 0 | 0 | 0.0 | 0 | `04a8f44ddc3c478e90287318b6fa1199` |
| 79.2 | 0 | 0 | 0.0 | 0 | `411fb2b98df14bb9818c0c924337538b` |
| 80.2 | 0 | 0 | 0.0 | 0 | `7bd1eb95678d447ab7590d289b11fa4a` |
| 81.2 | 0 | 0 | 0.0 | 0 | `3973eee4c9774d75a7618b79fb0443db` |
| 82.2 | 0 | 0 | 0.0 | 0 | `e050d94ed9624de491b184a94c1c0c79` |
| 83.2 | 0 | 0 | 0.0 | 0 | `a8bb7a194497407e865c7418cb9e065f` |
| 84.2 | 0 | 0 | 0.0 | 0 | `02c9671bf8f24d8389b4746a01b2c29a` |
| 85.2 | 0 | 0 | 0.0 | 0 | `39d8d70b53ff40cda684b5e7dd2f4dc3` |
| 86.2 | 0 | 0 | 0.0 | 0 | `40551f5ef86c414dba995d0b99804b1c` |
| 87.2 | 0 | 0 | 0.0 | 0 | `158d449e9fcc44ca8b6965bed6768c0b` |
| 88.2 | 0 | 0 | 0.0 | 0 | `116762db8b3e4016865ae8ddeea75945` |
| 89.2 | 0 | 0 | 0.0 | 0 | `faf8b91492c3426381002cd5f454002e` |
| 90.2 | 0 | 0 | 0.0 | 0 | `efed0a609d3c4f018457964a221f7083` |
| 91.2 | 0 | 0 | 0.0 | 0 | `5c53b37592804ac6a80ede09fc9f0ea8` |
| 92.2 | 0 | 0 | 0.0 | 0 | `b87057a3ba3f4386aa3f5cda003e9cf8` |
| 93.2 | 0 | 0 | 0.0 | 0 | `97c30d58f0b740fb966f2aa034de8083` |
| 94.2 | 0 | 0 | 0.0 | 0 | `77ab58fb59274d57b8efad2e8704df56` |
| 95.2 | 0 | 0 | 0.0 | 0 | `e0047b073ca94b33bd81868ab6030ff6` |
| 96.2 | 0 | 0 | 0.0 | 0 | `03f552126f50459ba4e3d3194bc75bef` |
| 97.2 | 0 | 0 | 0.0 | 0 | `76808e0ed3cd4f9da78bbff40ee3378a` |
| 98.2 | 0 | 0 | 0.0 | 0 | `e4af7592f7a64b56bb570cbb21b39654` |
| 99.2 | 0 | 0 | 0.0 | 0 | `8a7db021d92b47acb2e998a815509199` |
| 100.2 | 0 | 0 | 0.0 | 0 | `896b619a7baf4fe0944a324dcc4e0449` |
| 101.2 | 0 | 0 | 0.0 | 0 | `efd02742ba164275b981a010d89f3a70` |
| 102.2 | 0 | 0 | 0.0 | 0 | `d6e2835f1eba44e99452c2615e76427c` |
| 103.2 | 0 | 0 | 0.0 | 0 | `b288e0afc7a64d969154ba8420dc079b` |
| 104.2 | 0 | 0 | 0.0 | 0 | `0e9f2d197a07414f98255db4c4c521c6` |
| 105.2 | 0 | 0 | 0.0 | 0 | `0f8b210e5561485b8508626d7fb3dea7` |
| 106.2 | 0 | 0 | 0.0 | 0 | `3bf323e6fc0a41fe9b663c74eb3bbe75` |
| 107.2 | 0 | 0 | 0.0 | 0 | `0eb53b4208884d2a9f3aaeb20ce067f5` |
| 108.2 | 0 | 0 | 0.0 | 0 | `da294e80406a4bb095f1799983e83046` |
| 109.2 | 0 | 0 | 0.0 | 0 | `6d79b2876b1a4d24add8100111c3dffa` |
| 110.2 | 0 | 0 | 0.0 | 0 | `3ae964a8439440de8e5d550a2f631ff2` |
| 111.2 | 0 | 0 | 0.0 | 0 | `2a3afeb83d6e44de801f3620f28d7b30` |
| 112.2 | 0 | 0 | 0.0 | 0 | `4a0d3efde8f84f468d489b7f4da0f312` |
| 113.2 | 0 | 0 | 0.0 | 0 | `85fe11ec358e424ea9b8b94f94c6a48c` |
| 114.2 | 0 | 0 | 0.0 | 0 | `69d16dd48ef04cef9e3f7215af4703fe` |
| 115.2 | 0 | 0 | 0.0 | 0 | `89cfae2f9ddc498c9f5d526546857ea6` |
| 116.2 | 0 | 0 | 0.0 | 0 | `43ac170f349841b3b9f55efd6198ad91` |
| 117.2 | 0 | 0 | 0.0 | 0 | `847fd55d5c3f414f993ca3bb11efde35` |
| 118.2 | 0 | 0 | 0.0 | 0 | `656c96149d4849feb419648975b7ac2f` |
| 119.2 | 0 | 0 | 0.0 | 0 | `cb99cef6bf034eb3912f440ff4a6659e` |
| 120.2 | 0 | 0 | 0.0 | 0 | `c063e57397074d84a61a4195f4789be6` |
| 121.2 | 0 | 0 | 0.0 | 0 | `dad8f61f8a864324a250c40bb8f886c1` |
| 122.2 | 0 | 0 | 0.0 | 0 | `2c88aae808534f6ca67a8f19e8412647` |
| 123.2 | 0 | 0 | 0.0 | 0 | `290155f44cbc46b7a4b52f9509dece28` |
| 124.2 | 0 | 0 | 0.0 | 0 | `0b6f3a669320426fafcd1672b8c98f31` |
| 125.2 | 0 | 0 | 0.0 | 0 | `2f7b348d5b4a45fe90a4896982408c90` |
| 126.2 | 0 | 0 | 0.0 | 0 | `0e634162873b447086881189517f3872` |
| 127.2 | 0 | 0 | 0.0 | 0 | `dc400187cc384f96860f1d3244e31258` |
| 128.2 | 0 | 0 | 0.0 | 0 | `a0763c7cffcf44cab9aba36b68667bff` |
| 129.2 | 0 | 0 | 0.0 | 0 | `5f93cc863b9645eb83ea81e5fb6cbf59` |
| 130.2 | 0 | 0 | 0.0 | 0 | `095248b0be2d447985d2db5b37456792` |
| 131.2 | 0 | 0 | 0.0 | 0 | `fb9ba1f97f95408691c078634d9a8281` |
| 132.2 | 0 | 0 | 0.0 | 0 | `6f7a7bbadbf345e785e3e55f956a6456` |
| 133.2 | 0 | 0 | 0.0 | 0 | `442ace86084343b5bfed2603fe40028c` |
| 134.2 | 0 | 0 | 0.0 | 0 | `7f5d8518d1d0404683e531452836fe86` |
| 135.2 | 0 | 0 | 0.0 | 0 | `b2e1d22a0a0940ac978a6d1306c18a1e` |
| 136.2 | 0 | 0 | 0.0 | 0 | `a0f6df6b3e3f41728bbec37e7ceca200` |
| 137.2 | 0 | 0 | 0.0 | 0 | `b79b7545062a425e975abb5fdfc9adbb` |
| 138.2 | 0 | 0 | 0.0 | 0 | `fc16124066334d81b82ab9cf374c087c` |
| 139.2 | 0 | 0 | 0.0 | 0 | `4aab389a8cec4523aa8fe83c98fee82e` |
| 140.2 | 0 | 0 | 0.0 | 0 | `07063f7ce8324ece99b6ffea5df275b6` |
| 141.2 | 0 | 0 | 0.0 | 0 | `f020a2f5a1214361ba1d61663c423e38` |
| 142.2 | 0 | 0 | 0.0 | 0 | `e190f9eca27b45fbbfbdbdbb5ceb0548` |
| 143.2 | 0 | 0 | 0.0 | 0 | `135f60d7dbea43a5bbc56beeb8bc94a4` |
| 144.2 | 0 | 0 | 0.0 | 0 | `de88a6d280994515bd06ad55a419b224` |
| 145.2 | 0 | 0 | 0.0 | 0 | `ccc7ce52b0324a4f8d1011a7f1c1ad78` |
| 146.2 | 0 | 0 | 0.0 | 0 | `daca3f62a05149bfb9630f072c05ec25` |
| 147.2 | 0 | 0 | 0.0 | 0 | `aa3da3170c5d4bd48ebe9a16174a7a23` |
| 148.2 | 0 | 0 | 0.0 | 0 | `02b7a56bf6ef41ada5738b7beb14f16b` |
| 149.2 | 0 | 0 | 0.0 | 0 | `199d73c7377e45f7965a20c695071da8` |
| 150.2 | 0 | 0 | 0.0 | 0 | `9c21855344aa4b1dbefbbb779fe4af34` |
| 151.2 | 0 | 0 | 0.0 | 0 | `ee910ea95ea140d69b3bd05d923df589` |
| 152.2 | 0 | 0 | 0.0 | 0 | `d8b9ccc9026f4462a34e30bb800cb516` |
| 153.2 | 0 | 0 | 0.0 | 0 | `4f8178e3d3da404f8f546ef15b0924a3` |
| 154.2 | 0 | 0 | 0.0 | 0 | `8ed05315b5374b1890b24fcb2a03b6b8` |
| 155.2 | 0 | 0 | 0.0 | 0 | `949b1c834a5a4112a4fee997d7ccb9ff` |
| 156.2 | 0 | 0 | 0.0 | 0 | `eb7e55d7573945ee925f8015417cf00b` |
| 157.2 | 0 | 0 | 0.0 | 0 | `e04cc58ca375412096cb461cabbedff9` |
| 158.2 | 0 | 0 | 0.0 | 0 | `13a6c791337a45b29c172ec177bfe043` |
| 159.2 | 0 | 0 | 0.0 | 0 | `984f13e957974a0a8670e6028d65332f` |
| 160.2 | 0 | 0 | 0.0 | 0 | `7a41e60cf00e498c8e90cbab8ec54327` |
| 161.2 | 0 | 0 | 0.0 | 0 | `30e39e22760c4fe48221c85f95cf18a7` |
| 162.2 | 0 | 0 | 0.0 | 0 | `d68449d62f02478c8d4f9a2604ab1427` |
| 163.2 | 0 | 0 | 0.0 | 0 | `70f4229ebb284722a08f7f0e2671cb56` |
| 164.2 | 0 | 0 | 0.0 | 0 | `97d36829cd41498f8e06deb679556099` |
| 165.2 | 0 | 0 | 0.0 | 0 | `cd92783e78144bab815682151be17350` |
| 166.2 | 0 | 0 | 0.0 | 0 | `2bf5d45b13f54e89b81ca7df0d1335f2` |
| 167.2 | 0 | 0 | 0.0 | 0 | `c030303a62be4653bf0b724cc6205b4c` |
| 168.2 | 0 | 0 | 0.0 | 0 | `5b2b131f99534df3b365fb6df821e7de` |
| 169.2 | 0 | 0 | 0.0 | 0 | `624d51c9d12d43fe93630d565111eb8f` |
| 170.2 | 0 | 0 | 0.0 | 0 | `3b3b754ded804484ba43743c9317677d` |
| 171.2 | 0 | 0 | 0.0 | 0 | `e59bec3a680f48ddaa7d67a69f1adce3` |
| 172.2 | 0 | 0 | 0.0 | 0 | `1a8e20fbfcf54abf857338dee6f25778` |
| 173.2 | 0 | 0 | 0.0 | 0 | `2c683f22bce74db589f473cb4ef16382` |
| 174.2 | 0 | 0 | 0.0 | 0 | `eb0d71cdf8e148c5a33917288b150f26` |
| 175.2 | 0 | 0 | 0.0 | 0 | `6d7ba330d8d74111994c3720f6add784` |
| 176.2 | 0 | 0 | 0.0 | 0 | `6713bf8a241d4905993954756aa42774` |
| 177.2 | 0 | 0 | 0.0 | 0 | `33a49a1ff6dc426a98415f0d0f23da79` |
| 178.2 | 0 | 0 | 0.0 | 0 | `91083594e5574b1a9544a331327f68c9` |
| 179.2 | 0 | 0 | 0.0 | 0 | `e16bf33c7e9f4e4f8da74f7bec641dc0` |
| 180.2 | 0 | 0 | 0.0 | 0 | `d4ec9f0b77fb43ec8787e45f42f9bf74` |
| 181.2 | 0 | 0 | 0.0 | 0 | `513001b48f1b439d864b87aa150aa883` |
| 182.2 | 0 | 0 | 0.0 | 0 | `8c525232d9e1426cba8ccbe022478d7e` |
| 183.2 | 0 | 0 | 0.0 | 0 | `675a9073785042a59f01c466342d86d4` |
| 184.2 | 0 | 0 | 0.0 | 0 | `12383b242f8c4ba394d2df1c2530bdea` |
| 185.2 | 0 | 0 | 0.0 | 0 | `0112057b2b2a42bdb5184dc7fb13810a` |
| 186.2 | 0 | 0 | 0.0 | 0 | `a24c3c7cfb8c4bc9b78cdb217903ba87` |
| 187.2 | 0 | 0 | 0.0 | 0 | `2f2bfd9a71cf413b95844f6bc0f45c88` |
| 188.2 | 0 | 0 | 0.0 | 0 | `cb36a2faed35476f92efda1131e32768` |
| 189.2 | 0 | 0 | 0.0 | 0 | `40e79949d20f4a798a3e63d52529ee7d` |
| 190.2 | 0 | 0 | 0.0 | 0 | `b509434d6b4b440680d4d88dcf70bae5` |
| 191.2 | 0 | 0 | 0.0 | 0 | `42937d1c77324745816bf8bbd15cfecb` |
| 192.2 | 0 | 0 | 0.0 | 0 | `ed2bc7d27cc54c71a88cf43c90559053` |
| 193.2 | 0 | 0 | 0.0 | 0 | `c1bd27f8e1a3495e93660aa76c8714ba` |
| 194.2 | 0 | 0 | 0.0 | 0 | `0ddde9a11eda44e6976655cb3d59e84a` |
| 195.2 | 0 | 0 | 0.0 | 0 | `0b6ade908d344d368cc1bfeef06afd9a` |
| 196.2 | 0 | 0 | 0.0 | 0 | `c804c2f3a1c04d36b10097462632c22a` |
| 197.2 | 0 | 0 | 0.0 | 0 | `75a1bf2cb5e9486181daa62a416ac722` |
| 198.2 | 0 | 0 | 0.0 | 0 | `8c8541b555674fc18796b7e1e2d7afbb` |
| 199.2 | 0 | 0 | 0.0 | 0 | `3e1b73b6507a40bd813c1ada4daa49e6` |
| 200.2 | 0 | 0 | 0.0 | 0 | `2af02883e8374c76b55726947714dbdd` |
| 201.2 | 0 | 0 | 0.0 | 0 | `b7aceb46ab184e39bb311b537e6f597c` |
| 202.2 | 0 | 0 | 0.0 | 0 | `6cb45010f4dd47ddaf353e9881987ab1` |
| 203.2 | 0 | 0 | 0.0 | 0 | `dfdabb5739c647b4a4e920bf8c0ad009` |
| 204.2 | 0 | 0 | 0.0 | 0 | `39a39c79839c443a993a53df0b387580` |
| 205.2 | 0 | 0 | 0.0 | 0 | `501795fd8c6c46e0bd2d6cdb78fa656e` |
| 206.2 | 0 | 0 | 0.0 | 0 | `e4e9d0de0ed44839aea8ea1036ca0c45` |
| 207.2 | 0 | 0 | 0.0 | 0 | `89692195b2ed43e88267d8e735d0d25e` |
| 208.2 | 0 | 0 | 0.0 | 0 | `d2e39e978ef743fb8b6a0e81fdf800d7` |
| 209.2 | 0 | 0 | 0.0 | 0 | `e3854784db214eb785c47bb11c0670c6` |
| 210.2 | 0 | 0 | 0.0 | 0 | `2552ea641aaf4724b032f5e709ce123d` |
| 211.2 | 0 | 0 | 0.0 | 0 | `63cebc51595d4fb29be20deaa8d01e68` |
| 212.2 | 0 | 0 | 0.0 | 0 | `9e28848e173246be9cf05ab7ddaa7ebf` |
| 213.2 | 0 | 0 | 0.0 | 0 | `447ead80391348a481e578264ffa0d5a` |
| 214.2 | 0 | 0 | 0.0 | 0 | `e9247db27f4e4373b834f75a6afc11b3` |
| 215.2 | 0 | 0 | 0.0 | 0 | `b6b0fe0e9f79405facc380441f03bca8` |
| 216.2 | 0 | 0 | 0.0 | 0 | `b140c1a0ec914be09c3d916410bb994c` |
| 217.2 | 0 | 0 | 0.0 | 0 | `efbfd1b11d5d40bab838d736153ed508` |
| 218.2 | 0 | 0 | 0.0 | 0 | `7605205617474f92aa463744aa88a040` |
| 219.2 | 0 | 0 | 0.0 | 0 | `31650c912cca4d1aa3c89d81a563cad9` |
| 220.2 | 0 | 0 | 0.0 | 0 | `279a9d3fa6ab4b0c85d06a1d9c89a12d` |
| 221.2 | 0 | 0 | 0.0 | 0 | `7cb7b9acae0a4446a80a775ab6dce61e` |
| 222.2 | 0 | 0 | 0.0 | 0 | `fbb0746136414f779a975983a0956f6a` |
| 223.2 | 0 | 0 | 0.0 | 0 | `be60d86bc26944afa1becf13c2fc266f` |
| 224.2 | 0 | 0 | 0.0 | 0 | `adbb802cdf05432f89cf669e1ea82bad` |
| 225.2 | 0 | 0 | 0.0 | 0 | `a08b240033d0419282a3799f32fdad5f` |
| 226.2 | 0 | 0 | 0.0 | 0 | `6d5d22b00a414f6b8c54d1e044f502fe` |
| 227.2 | 0 | 0 | 0.0 | 0 | `3ee8d976494843d49e8d260fc9636cb5` |
| 228.2 | 0 | 0 | 0.0 | 0 | `d84b65b32d5f4f7dbe1ed84d777c465e` |
| 229.2 | 0 | 0 | 0.0 | 0 | `125e0578c3a44c54b550e90ef042ab28` |
| 230.2 | 0 | 0 | 0.0 | 0 | `75fa13819c8741b2bdc5ef85d0b42c63` |
| 231.2 | 0 | 0 | 0.0 | 0 | `88ceee60cf96463cb972d48888f1269e` |
| 232.2 | 0 | 0 | 0.0 | 0 | `05d64ca4f07c4fe399ef52730956c407` |
| 233.2 | 0 | 0 | 0.0 | 0 | `f2cb76bae06e407289eb2057543487e5` |
| 234.2 | 0 | 0 | 0.0 | 0 | `ae59e0c4c22c4a00b521c7267d5352e6` |
| 235.2 | 0 | 0 | 0.0 | 0 | `5c339ae7aa53436383a04f6fa2fc172a` |
| 236.2 | 0 | 0 | 0.0 | 0 | `2865202369fa4b57900a6ef4b9256cdf` |
| 237.2 | 0 | 0 | 0.0 | 0 | `659b6871f1e84ecda47d400f4f0ce790` |
| 238.2 | 0 | 0 | 0.0 | 0 | `225d3a025a8a4d4b85872fed0ad772d5` |
| 239.2 | 0 | 0 | 0.0 | 0 | `5e2a9ab72e1c4ba8a88c71ec8b18e3b2` |
| 240.2 | 0 | 0 | 0.0 | 0 | `33b19b9d7fac4f5ea285506193c0e7ca` |
| 241.2 | 0 | 0 | 0.0 | 0 | `d207ed9f27004d7fba5677a2c291143c` |
| 242.2 | 0 | 0 | 0.0 | 0 | `2ffcac41eeaa42b093ade48ec267b3e7` |
| 243.2 | 0 | 0 | 0.0 | 0 | `829e55f31d654a259da1c93769ed798b` |
| 244.2 | 0 | 0 | 0.0 | 0 | `6bd28474c98d471096a6cb0940a6f4f5` |
| 245.2 | 0 | 0 | 0.0 | 0 | `426133d48aad42209881c5da6cc1d62d` |
| 246.2 | 0 | 0 | 0.0 | 0 | `83d4477a430b4a4ca3aaa6374afb44b0` |
| 247.2 | 0 | 0 | 0.0 | 0 | `7e87f76f6af34117916b665c0f1612a6` |
| 248.2 | 0 | 0 | 0.0 | 0 | `4b700043f9cf4a2fb3e92eac8344a807` |
| 249.2 | 0 | 0 | 0.0 | 0 | `fd43eb7c1bac476ea2acb88045e9e56d` |
| 250.2 | 0 | 0 | 0.0 | 0 | `179f4f0f5a9f4056aacd833b05600346` |
| 251.2 | 0 | 0 | 0.0 | 0 | `086e3a3002234aa2990a08795ccd6735` |
| 252.2 | 0 | 0 | 0.0 | 0 | `2e13903858044fb9a71db625908a9d71` |
| 253.2 | 0 | 0 | 0.0 | 0 | `73553ecb07834bad9d83de0724de4f32` |
| 254.2 | 0 | 0 | 0.0 | 0 | `cb3d3158294648f6a94ad65c22ff3d08` |
| 255.2 | 0 | 0 | 0.0 | 0 | `290088a1c4b4420387745c1695856c72` |
| 256.2 | 0 | 0 | 0.0 | 0 | `d938aeaac0574789ac80083dbc9e18a9` |
| 257.2 | 0 | 0 | 0.0 | 0 | `936b36b2e147493b9ac88c032cd075d8` |
| 258.2 | 0 | 0 | 0.0 | 0 | `da79cdaaa7e943d58e97f2a5cfbe6d3c` |
| 259.2 | 0 | 0 | 0.0 | 0 | `7c3c941b7a4d45c497076ca270dc4b55` |
| 260.2 | 0 | 0 | 0.0 | 0 | `65a872e57d3b4c148577f2d1eddfd354` |
| 261.2 | 0 | 0 | 0.0 | 0 | `c4f54e522fdd4163b1da77e33b36adf1` |
| 262.2 | 0 | 0 | 0.0 | 0 | `e7602649ea124b9f96bbf07e68d729f1` |
| 263.2 | 0 | 0 | 0.0 | 0 | `172a327535144a39b96eaf9d1616cc1f` |
| 264.2 | 0 | 0 | 0.0 | 0 | `8860710ef9144804ac8b81470268ec28` |
| 265.2 | 0 | 0 | 0.0 | 0 | `645d0d65a3eb49b6bdd5a325883992d6` |
| 266.2 | 0 | 0 | 0.0 | 0 | `435ede01b12146f58a1892a0cc6610e6` |
| 267.2 | 0 | 0 | 0.0 | 0 | `b82bf887bf034d99bf2ae5c5e25e41c4` |
| 268.2 | 0 | 0 | 0.0 | 0 | `61e3406e0d554cafbd0e156c06989616` |
| 269.2 | 0 | 0 | 0.0 | 0 | `4752c0b36e774056b09dd7eb9b015025` |
| 270.2 | 0 | 0 | 0.0 | 0 | `aefde45384b24bef9426f67a0208fb5a` |
| 271.2 | 0 | 0 | 0.0 | 0 | `cf036caac3a74ec88bdf438dcf36c195` |
| 272.2 | 0 | 0 | 0.0 | 0 | `ad3e85361be143be9c7700780b3cca77` |
| 273.2 | 0 | 0 | 0.0 | 0 | `b828bef010f9436fa2be46274171d23c` |
| 274.2 | 0 | 0 | 0.0 | 0 | `d98da7137e234448ac17c7ff952dd53c` |
| 275.2 | 0 | 0 | 0.0 | 0 | `83d0d940967040478630d22a9866a688` |
| 276.2 | 0 | 0 | 0.0 | 0 | `12d0bf066ffc41989940fe2e3367bc8e` |
| 277.2 | 0 | 0 | 0.0 | 0 | `2015ae9cb5d54d9c9577a3ba05d76338` |
| 278.2 | 0 | 0 | 0.0 | 0 | `977225c355534999988e18b63207b3de` |
| 279.2 | 0 | 0 | 0.0 | 0 | `792377a7748b4a6ea2e5b89a2b5da1b8` |
| 280.2 | 0 | 0 | 0.0 | 0 | `e44894c4f55f47d0a4a37660f4ee94b4` |
| 281.2 | 0 | 0 | 0.0 | 0 | `1e20b8a2c2474ba8a29a6dd992856266` |
| 282.2 | 0 | 0 | 0.0 | 0 | `8173809a3c9347ceb8ef7405d804a79f` |
| 283.2 | 0 | 0 | 0.0 | 0 | `23b13aa159c54342988a530ac563021f` |
| 284.2 | 0 | 0 | 0.0 | 0 | `9b8b16bf41e54654a281980e553fd884` |
| 285.2 | 0 | 0 | 0.0 | 0 | `3bd8e1bae5a24d9081f09cd530228b72` |
| 286.2 | 0 | 0 | 0.0 | 0 | `4e43904b282b4611a4ec2eb4e13163f5` |
| 287.2 | 0 | 0 | 0.0 | 0 | `1addd1b1ea5248718bdfbfd707a6fa9a` |
| 288.2 | 0 | 0 | 0.0 | 0 | `171ec34a27624d0bb789ed13537ae95c` |
| 289.2 | 0 | 0 | 0.0 | 0 | `bc4834052db340ea89fb9a1a6d902487` |
| 290.2 | 0 | 0 | 0.0 | 0 | `0ca24dcaaab34240afbe0510851a6d4a` |
| 291.2 | 0 | 0 | 0.0 | 0 | `2dac05562ae84c1cb2edad76fdf6c801` |
| 292.2 | 0 | 0 | 0.0 | 0 | `5517e7eb1b754b9fb844f86dd8adf02f` |
| 293.2 | 0 | 0 | 0.0 | 0 | `a8a9a24818ec45919e0e05985f9058cb` |
| 294.2 | 0 | 0 | 0.0 | 0 | `f5ec9011a526449d9e7b81e95cc422ed` |
| 295.2 | 0 | 0 | 0.0 | 0 | `6bc17bbb0386435a97e33d1e54a75c80` |
| 296.2 | 0 | 0 | 0.0 | 0 | `cda5dfd749994e6d95db0ac1e0223eb3` |
| 297.2 | 0 | 0 | 0.0 | 0 | `182aa5b8fea4482287c6bc2fe7e320b2` |
| 298.2 | 0 | 0 | 0.0 | 0 | `3fc4c6a5f8534529978ca09edd62d9a0` |
| 299.2 | 0 | 0 | 0.0 | 0 | `06500985f50e491d8579afa048e25c0f` |
| 300.0 | 0 | 0 | 0.0 | 0 | `6b6531d436b144a4933c2a82ffa0ba13` |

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
- **Strategic LLM:** no explicit component failure classification

## cavebots

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 457 | 0.5143125694636378 / 1.8988510000053793 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 29 | 6.4407932383152815 / 8.755847931839526 | 29 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 29 (100.0%) |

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
| 0.0–30.0 | 105 | 0 / 0 | 43 | 0 | 29.0 | 0 |
| 30.0–60.0 | 50 | 0 / 0 | 36 | 0 | 30.0 | 0 |
| 60.0–90.0 | 50 | 0 / 0 | 38 | 0 | 30.0 | 0 |
| 90.0–120.0 | 64 | 0 / 0 | 37 | 0 | -68.0 | 0 |
| 120.0–150.0 | 50 | 0 / 0 | 38 | 0 | 30.0 | 0 |
| 150.0–180.0 | 47 | 0 / 0 | 36 | 0 | 31.0 | 0 |
| 180.0–210.0 | 49 | 0 / 0 | 25 | 0 | -68.0 | 0 |
| 210.0–240.0 | 17 | 0 / 0 | 23 | 0 | 31.0 | 0 |
| 240.0–270.0 | 13 | 0 / 0 | 19 | 0 | 30.0 | 0 |
| 270.0–300.0 | 12 | 0 / 0 | 17 | 0 | 31.0 | 0 |
| 300.0–324.6713213559706 | 0 | 0 / 0 | 0 | 0 | 1.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `a4c2ce00714443dd862512f6164c359a` |
| 1.2 | 1 | 1 | 0.0016666666666666668 | 1 | `4d25e1a57c6c46b4beae380e6c972769` |
| 2.2 | 2 | 2 | 0.0033333333333333335 | 1 | `0f73caec162644e4a88ce9cfcb4e13cf` |
| 3.2 | 3 | 3 | 0.005 | 1 | `3d29fae366ed4674b7bda4525384247d` |
| 4.2 | 4 | 4 | 0.006666666666666667 | 1 | `673e39a3e26b45e5be6df9e0aa34b031` |
| 5.2 | 5 | 5 | 0.008333333333333333 | 1 | `928c9b99f2bb48b593387f5a7dc78a60` |
| 6.2 | 6 | 6 | 0.01 | 1 | `553f4e1ea5a44861932288284603fe6f` |
| 7.2 | 7 | 7 | 0.011666666666666667 | 1 | `c1e58367739847e1af81cbfe7bd45c28` |
| 8.2 | 8 | 8 | 0.013333333333333334 | 1 | `55b3cdf193af436b93389cf1272ced48` |
| 9.2 | 9 | 9 | 0.015 | 1 | `901cebdc78d74426bf269e50b1bd0b7c` |
| 10.2 | 10 | 10 | 0.016666666666666666 | 1 | `851ad6d22c9d4e5a8ec0deed086fec1a` |
| 11.2 | 11 | 11 | 0.018333333333333333 | 1 | `d891a6ee87e54ebb90c63b66bdd56778` |
| 12.2 | 12 | 12 | 0.02 | 1 | `096aaa8a18254355a3ed9e5df8bd51d3` |
| 13.2 | 13 | 13 | 0.021666666666666667 | 1 | `eeaedb318bb3426088aee61d8cff75dd` |
| 14.2 | 14 | 14 | 0.023333333333333334 | 1 | `9c13d956b81e477dad7776034e2148a6` |
| 15.2 | 15 | 15 | 0.025 | 1 | `dd11d709dd2b4d85bfcb1ed5cc8328a7` |
| 16.2 | 16 | 16 | 0.02666666666666667 | 1 | `9fccfa4d0181429885a0768827d4c8d1` |
| 17.4 | 17 | 17 | 0.028333333333333332 | 1 | `6a681754f98e447890020645e5573040` |
| 18.8 | 19 | 19 | 0.03166666666666667 | 2 | `7ec9753e863f4454ad9c05569abb46b4` |
| 20.4 | 20 | 20 | 0.03333333333333333 | 1 | `bda7bcdbbfe34ba48f57d517d5ba61d5` |
| 21.8 | 22 | 22 | 0.03666666666666667 | 2 | `08311e76778a4fdb81936be17357c546` |
| 23.4 | 23 | 23 | 0.03833333333333333 | 1 | `f65fe92e497b44a582c0aaf5b6bf1aef` |
| 24.8 | 25 | 25 | 0.041666666666666664 | 2 | `6f3f388fd2b44caf8f32f22f86656160` |
| 26.4 | 26 | 26 | 0.043333333333333335 | 1 | `767e3b7fcb6f476b87c6ef0a18c7571f` |
| 27.8 | 28 | 28 | 0.04666666666666667 | 2 | `9c5e32d1090d4c3d85f0b7b07bc5c749` |
| 29.4 | 29 | 29 | 0.04833333333333333 | 1 | `689a84a125cf47d490a4803a55508c1b` |
| 30.8 | 31 | 31 | 0.051666666666666666 | 2 | `4a9cc94856a84bb3aa95bbe02a120e3f` |
| 32.4 | 32 | 32 | 0.05333333333333334 | 1 | `ca7fbfa5eab047338509564f94414dad` |
| 33.8 | 34 | 34 | 0.056666666666666664 | 2 | `7fb1c0d27679481d864213cfd3c644dc` |
| 35.4 | 35 | 35 | 0.058333333333333334 | 1 | `351d1ecddc614c7fb6ccb29ac63bab2b` |
| 36.8 | 37 | 37 | 0.06166666666666667 | 2 | `529088d72a4b4831a276d07675ce02f8` |
| 38.4 | 38 | 38 | 0.06333333333333334 | 1 | `fe8cad84d83d4de5b2bff7bd75436457` |
| 39.8 | 40 | 40 | 0.06666666666666667 | 2 | `ec5c27add83b4e7890d82fc056889a87` |
| 41.4 | 41 | 41 | 0.06833333333333333 | 1 | `4104d277ffd34e7f9d5c514d20c35522` |
| 42.8 | 43 | 43 | 0.07166666666666667 | 2 | `5933b6e5779449d98bcdd145930390a6` |
| 44.4 | 44 | 44 | 0.07333333333333333 | 1 | `ac1612f274264585ae103eafe51c0dce` |
| 45.8 | 46 | 46 | 0.07666666666666666 | 2 | `1c3a8032e2fe4591870a9fcdff0ddc4e` |
| 47.4 | 47 | 47 | 0.07833333333333334 | 1 | `cceba243e0d94cc48258b71f04055af6` |
| 48.8 | 49 | 49 | 0.08166666666666667 | 2 | `cb32014f6fe8473883f2d4e19aa4113d` |
| 50.4 | 50 | 50 | 0.08333333333333333 | 1 | `64494625cdbf4cbf958c49c5d3e4766e` |
| 51.8 | 52 | 52 | 0.08666666666666667 | 2 | `f1d54b4c2a464593b064f5fe0f96f4be` |
| 53.4 | 53 | 53 | 0.08833333333333333 | 1 | `fd91e626e33a43008bed42af9ed7c913` |
| 54.8 | 55 | 55 | 0.09166666666666666 | 2 | `b6fa64c1e336406195bceac9325e7cd6` |
| 56.4 | 56 | 56 | 0.09333333333333334 | 1 | `6805e880ff7a4b81a5ced67df31612b3` |
| 57.8 | 58 | 58 | 0.09666666666666666 | 2 | `a220a455bf7f4e81a17ddf5c82c34de5` |
| 59.4 | 59 | 59 | 0.09833333333333333 | 1 | `299cdc4af4684751878b11d0586ea8a8` |
| 60.8 | 61 | 61 | 0.10166666666666667 | 2 | `3d5460c1c3d34393b93d47eacdcacce2` |
| 62.4 | 62 | 62 | 0.10333333333333333 | 1 | `92c95f7d1ca5483abda1d58af6e57989` |
| 63.8 | 64 | 64 | 0.10666666666666667 | 2 | `cf7cbac32a634562b8ccbc7ba528e0e8` |
| 65.4 | 65 | 65 | 0.10833333333333334 | 1 | `32f855a3acc04734835ec554198a810b` |
| 66.8 | 67 | 67 | 0.11166666666666666 | 2 | `1fd9d2347d79438db3e39db3173dc5bb` |
| 68.4 | 68 | 68 | 0.11333333333333333 | 1 | `c08637979a6a4ab1992e5e0acd5f8ba1` |
| 69.8 | 70 | 70 | 0.11666666666666667 | 2 | `bb61c51eda964cde8aa8f42043306882` |
| 71.4 | 71 | 71 | 0.11833333333333333 | 1 | `6ee0d608caa24840b2a406a420a06712` |
| 72.8 | 73 | 73 | 0.12166666666666667 | 2 | `ef2f6acf586b4068844e13abf1acfb81` |
| 74.4 | 74 | 74 | 0.12333333333333334 | 1 | `5ad5eee4a26e4caa9fd1437c09dd85b0` |
| 75.8 | 76 | 76 | 0.12666666666666668 | 2 | `0a80863b382043819bcd80aa61c80edb` |
| 77.4 | 77 | 77 | 0.12833333333333333 | 1 | `b923bc1c465d49e681993216ed4170b3` |
| 78.8 | 79 | 79 | 0.13166666666666665 | 2 | `6f9dbae2fe60420f9c3098e051c220cf` |
| 80.4 | 80 | 80 | 0.13333333333333333 | 1 | `85a4ef2bfb054cfeb10b98803db1ecfe` |
| 81.8 | 82 | 82 | 0.13666666666666666 | 2 | `ac2b4802e6c44713a69a8ae577f3efe6` |
| 83.4 | 83 | 83 | 0.13833333333333334 | 1 | `351ea12832f948b6b8c6db2c39c70b33` |
| 84.8 | 85 | 85 | 0.14166666666666666 | 2 | `398995548ada4588b9fbb72c62b0f85f` |
| 86.4 | 86 | 86 | 0.14333333333333334 | 1 | `d8e61678bbfa4abba979df1b0c596efb` |
| 87.8 | 88 | 88 | 0.14666666666666667 | 2 | `bc128e65ec384584bdd35af58a7a2e59` |
| 89.4 | 89 | 89 | 0.14833333333333334 | 1 | `dfcf78f7314e494ab6b423138a44601c` |
| 90.8 | 90 | 90 | 0.15 | 1 | `d6d73b6640ac41a3a59bec2da9b949c5` |
| 92.4 | 90 | 90 | 0.15 | 0 | `0f4f54ead6e5419480500cc45e51e78d` |
| 93.8 | 90 | 90 | 0.15 | 0 | `62eeed9dc1d04c649554f2bf73f82b92` |
| 95.2 | 90 | 90 | 0.15 | 0 | `a0ae3c52d75d4555bfec129330b858c7` |
| 96.2 | 90 | 90 | 0.15 | 0 | `108bb1f1c4824d34801474a353e54580` |
| 97.2 | 90 | 90 | 0.15 | 0 | `cacb84f354dc4c13859e9de5432a96bf` |
| 98.2 | 0 | 90 | 0.15 | -90 | `1e85e886b20a475590609a2ae92e4ce0` |
| 99.4 | 2 | 90 | 0.15 | 2 | `96492bae35a54fec8b0379bc8462cc0d` |
| 101.0 | 3 | 90 | 0.15 | 1 | `627ca2d95dc748c1bb042a03f404ebdb` |
| 102.4 | 5 | 90 | 0.15 | 2 | `cc361793ec5141b987a34d5604abb73e` |
| 104.0 | 6 | 90 | 0.15 | 1 | `be3c414727254a55bee4a6a5b530694a` |
| 105.4 | 8 | 90 | 0.15 | 2 | `3902c577558c4ab6a75008b35ddae3ae` |
| 107.0 | 9 | 90 | 0.15 | 1 | `a5865d5123274d2eaa1bba0c7084db59` |
| 108.4 | 11 | 90 | 0.15 | 2 | `1655fb49edba48f580434792f7a77c33` |
| 110.0 | 12 | 90 | 0.15 | 1 | `3f84318b9d9241608bcb3ac82b899f63` |
| 111.4 | 14 | 90 | 0.15 | 2 | `936059289f4c43cf93292d092a62cac8` |
| 113.0 | 15 | 90 | 0.15 | 1 | `a90b074641c8460db07ef6919b97de46` |
| 114.4 | 17 | 90 | 0.15 | 2 | `d3d229ef639341109e1c4339c05b3c7d` |
| 116.0 | 18 | 90 | 0.15 | 1 | `2be40a6fa66c4479999d7bb7a3815aac` |
| 117.4 | 20 | 90 | 0.15 | 2 | `cf4436e90b31486b9e305e77d0ac5992` |
| 119.0 | 21 | 90 | 0.15 | 1 | `cb487b1a92c8426a8c6de8806ce1094e` |
| 120.4 | 23 | 90 | 0.15 | 2 | `f137c8e080e24c96a38d2ff30fcdd7e7` |
| 122.0 | 24 | 90 | 0.15 | 1 | `1c5e980a64a14688b2f89cc308c39db7` |
| 123.4 | 26 | 90 | 0.15 | 2 | `83f473a76ab54a3d8c1fb1e1aa354a91` |
| 125.0 | 27 | 90 | 0.15 | 1 | `b53ce51099ba4c0f8ddf7b5be9291350` |
| 126.4 | 29 | 90 | 0.15 | 2 | `9ce2b8d8f0404ec79f7e8ea4e000e2b6` |
| 128.0 | 30 | 90 | 0.15 | 1 | `71d6f7dc7ed34cf180a6277bf9f76995` |
| 129.4 | 32 | 90 | 0.15 | 2 | `de69a8dac80a4b67b6067fdca135805a` |
| 131.0 | 33 | 90 | 0.15 | 1 | `f64a5ce1cae7416da708f630c0fa0d91` |
| 132.4 | 35 | 90 | 0.15 | 2 | `58a0b56a905f4e9889a5ba511f95f4dd` |
| 134.0 | 36 | 90 | 0.15 | 1 | `c41f9e82764047899a5084a4eb6cc07d` |
| 135.4 | 38 | 90 | 0.15 | 2 | `06f91dc66688449586781b748f9fc1b0` |
| 137.0 | 39 | 90 | 0.15 | 1 | `5d6c3f29d8bf4ce5a1e4fc06dde32ff6` |
| 138.4 | 41 | 90 | 0.15 | 2 | `f09aaba8301a4648b6b95f08fee4529d` |
| 140.0 | 42 | 90 | 0.15 | 1 | `66288ef6d1804d2f841d51ae229768fe` |
| 141.4 | 44 | 90 | 0.15 | 2 | `1732e52243214b7ea49c2741577c03f5` |
| 143.0 | 45 | 90 | 0.15 | 1 | `d4bad0f2da0b44b492840a6e133f3c6a` |
| 144.4 | 47 | 90 | 0.15 | 2 | `e7065b0b3864471c858c45c29fb3c95c` |
| 146.0 | 48 | 90 | 0.15 | 1 | `56a12c38a5e341119a3c4116b2c03fe7` |
| 147.4 | 50 | 90 | 0.15 | 2 | `c72fafe919494a93aa9f80ef8221030a` |
| 149.0 | 51 | 90 | 0.15 | 1 | `f05030ed07c24befbf1ba5eb3877da3c` |
| 150.4 | 53 | 90 | 0.15 | 2 | `88cea2003ac846168b1a1691fe3478b6` |
| 152.0 | 54 | 90 | 0.15 | 1 | `45fe419fd0d04b029ea727aea7bd5db5` |
| 153.4 | 56 | 90 | 0.15 | 2 | `ff924dd26cdd40c4befa7edb7b2aafc4` |
| 155.0 | 57 | 90 | 0.15 | 1 | `dd8f17d86bb942cabbf16e300fe2bd84` |
| 156.4 | 59 | 90 | 0.15 | 2 | `86c1023bcef8499bb50f53627c4569e3` |
| 158.0 | 60 | 90 | 0.15 | 1 | `e4fe072859304f44ba9643d0a119bd37` |
| 159.4 | 62 | 90 | 0.15 | 2 | `4b7b7d7fb197494f9712748663504de7` |
| 161.0 | 63 | 90 | 0.15 | 1 | `1d17954ac8e8456ab103654c86444e8f` |
| 162.4 | 65 | 90 | 0.15 | 2 | `57fe5dedfd1d49519d2e70fe71881267` |
| 164.0 | 66 | 90 | 0.15 | 1 | `9025783ee32340c7852cee197d4f760d` |
| 165.4 | 68 | 90 | 0.15 | 2 | `3b6578e95891426e9bd93b251f79fb6a` |
| 167.0 | 69 | 90 | 0.15 | 1 | `2d90dd3ab98e4fcd9c3191fab08743e9` |
| 168.4 | 71 | 90 | 0.15 | 2 | `ace237d35f574d90ac98c79b8ff58071` |
| 170.0 | 72 | 90 | 0.15 | 1 | `248ec8f658544539aebc80182895ef0d` |
| 171.4 | 74 | 90 | 0.15 | 2 | `7aa918000fec4e0d8fc66409cf4cd23d` |
| 173.0 | 75 | 90 | 0.15 | 1 | `24fc05aac5e7457aabf1c00425616625` |
| 174.4 | 77 | 90 | 0.15 | 2 | `ef98297d56f54c7386dd88752e219fa5` |
| 175.8 | 78 | 90 | 0.15 | 1 | `9f691754deca49f89198d3c079123cb1` |
| 177.0 | 79 | 90 | 0.15 | 1 | `6b8f0a060629459eb25f36722e538d72` |
| 178.4 | 81 | 90 | 0.15 | 2 | `f795c24ca63f4885b2cc602dc27acef6` |
| 179.8 | 82 | 90 | 0.15 | 1 | `41e8c7dabe6c4057bd5162dec9ef52fc` |
| 181.0 | 83 | 90 | 0.15 | 1 | `f5fe81e74f5947d9b1eb248c75a54f91` |
| 182.4 | 85 | 90 | 0.15 | 2 | `2793118305504e5c8e62845570fb314a` |
| 183.8 | 86 | 90 | 0.15 | 1 | `8e22b89f29e54079a886d4fca1587466` |
| 185.0 | 87 | 90 | 0.15 | 1 | `5f53eb55db9c43b797030d49df0871af` |
| 186.4 | 89 | 90 | 0.15 | 2 | `f3ec411205b441bdb1ab80f47c6c783d` |
| 187.8 | 89 | 90 | 0.15 | 0 | `c98f4376ddb34f5ebd1fc1fb694a994e` |
| 189.0 | 89 | 90 | 0.15 | 0 | `6d1dca04fbd04543bbf9850c0397d521` |
| 190.2 | 89 | 90 | 0.15 | 0 | `5b24ed7d291d4bb69801b9c1d9f580f1` |
| 191.4 | 89 | 90 | 0.15 | 0 | `112db4c443d74ae6a49284411b9b8f84` |
| 192.6 | 89 | 90 | 0.15 | 0 | `b9beda8ba5da4c56a4d9b674066306c6` |
| 194.2 | 89 | 90 | 0.15 | 0 | `abcf9d82e2154637a171d19b03160958` |
| 195.2 | 0 | 90 | 0.15 | -89 | `cf967146feda498a83130193f3e06075` |
| 196.2 | 1 | 90 | 0.15 | 1 | `93906b5b2fab417c9bbae143f9a76077` |
| 197.2 | 2 | 90 | 0.15 | 1 | `2fa85f3059384b8ba8e1b3f23464cdb0` |
| 198.6 | 4 | 90 | 0.15 | 2 | `9dce23e965c34652a7bfba8f154825e6` |
| 199.8 | 5 | 90 | 0.15 | 1 | `6e175dede36e4c75aca76ec040844bec` |
| 201.0 | 6 | 90 | 0.15 | 1 | `b0f28bcff0a8458f8d51f2c2b04b20be` |
| 202.2 | 7 | 90 | 0.15 | 1 | `a3dbed5c2ffb46e992b6a9d7d7cf830c` |
| 203.4 | 9 | 90 | 0.15 | 2 | `b28d1ddd433a418d849cbad55af2189a` |
| 204.6 | 10 | 90 | 0.15 | 1 | `0cfb5b42b4894f33b210cc29464c02f5` |
| 205.8 | 11 | 90 | 0.15 | 1 | `42b2ad9a57bc4f0daf47c88f34a48b07` |
| 207.0 | 12 | 90 | 0.15 | 1 | `7a9e4509ad6d40499f90463fd99ad8da` |
| 208.0 | 13 | 90 | 0.15 | 1 | `97d12f2bbf3044e28863641ce82d99e0` |
| 209.2 | 14 | 90 | 0.15 | 1 | `08a7885a525f449dafaa141db031781a` |
| 210.2 | 15 | 90 | 0.15 | 1 | `351fe2baa8e44b1cae4b34d7f135e2d6` |
| 211.4 | 16 | 90 | 0.15 | 1 | `b6fc1cd850f84a269ad7ec28cfca307a` |
| 212.6 | 18 | 90 | 0.15 | 2 | `72edd93b8c6641d7a32c436e9262aa7a` |
| 213.6 | 19 | 90 | 0.15 | 1 | `892b09dd5df54d91a52309b1f35871d8` |
| 214.8 | 20 | 90 | 0.15 | 1 | `56ffbea7b1874737bd59e22a4e96310a` |
| 216.0 | 21 | 90 | 0.15 | 1 | `d4fa2d4486e24e26a13935d5077c8c0e` |
| 217.0 | 22 | 90 | 0.15 | 1 | `0f2711b3b7bf462092e3e877a2f5267a` |
| 218.2 | 23 | 90 | 0.15 | 1 | `d0672cb3e2d2422bac96b7f7807d75ef` |
| 219.4 | 24 | 90 | 0.15 | 1 | `3a0b899803ed45d5822b8ec50271463a` |
| 220.6 | 26 | 90 | 0.15 | 2 | `76260877215b4516a6d5883c7c20de08` |
| 221.6 | 27 | 90 | 0.15 | 1 | `ed5ea3eddf114244954d118a6bc9d1f0` |
| 222.8 | 28 | 90 | 0.15 | 1 | `87882539c911459084b055b9b87c0141` |
| 223.8 | 29 | 90 | 0.15 | 1 | `d050324ba03942d7b05bb4be6da62c67` |
| 225.0 | 30 | 90 | 0.15 | 1 | `f50ea679b4d84d54ad3e9820983c7e12` |
| 226.0 | 31 | 90 | 0.15 | 1 | `9a62f0c7af9949af86039e720e6708d5` |
| 227.2 | 32 | 90 | 0.15 | 1 | `b5740d860e3c48d086e0873c9e598b56` |
| 228.4 | 33 | 90 | 0.15 | 1 | `f23b75736fad4b1290dfb09e223ff8e5` |
| 229.6 | 35 | 90 | 0.15 | 2 | `f5c7698153644f7e80772bf0cb656a6f` |
| 230.6 | 36 | 90 | 0.15 | 1 | `561fc7b9992d4b1381f8eab227fd2f87` |
| 231.8 | 37 | 90 | 0.15 | 1 | `5d62eac57e63448698f03d638f00318f` |
| 232.8 | 38 | 90 | 0.15 | 1 | `d3bde7c8c3cc40999e46b6dd74cf8a92` |
| 234.0 | 39 | 90 | 0.15 | 1 | `1799e4a4dade426f99756774175edea4` |
| 235.0 | 40 | 90 | 0.15 | 1 | `39f3cde5b36c4ce6816ba36ecc6eec6a` |
| 236.2 | 41 | 90 | 0.15 | 1 | `7739a1b389004c349b1c127a0e55787b` |
| 237.2 | 42 | 90 | 0.15 | 1 | `42665ab70fb64331a4f769e506d28d74` |
| 238.4 | 43 | 90 | 0.15 | 1 | `29b54d403e4c4a98a9461794b6bdfed9` |
| 239.6 | 45 | 90 | 0.15 | 2 | `3227605423c94524a5fc1ea9ccd4708c` |
| 240.6 | 46 | 90 | 0.15 | 1 | `8af4741d21ec4006bef9fb4b6c5cc2c8` |
| 241.8 | 47 | 90 | 0.15 | 1 | `230c63b9738b4959a740894c51770de3` |
| 242.8 | 48 | 90 | 0.15 | 1 | `c999704bf23143edbd16aee588f8452d` |
| 243.8 | 49 | 90 | 0.15 | 1 | `d4d752d116ac46baa4251e1e2848b372` |
| 245.0 | 50 | 90 | 0.15 | 1 | `1846cb9c86c4449c8cfb2ed5ee7e2ae6` |
| 246.0 | 51 | 90 | 0.15 | 1 | `590bd6bd16fd46a49461f651edcc7178` |
| 247.2 | 52 | 90 | 0.15 | 1 | `d84810dca7f9472da4ce89d4cc437587` |
| 248.2 | 53 | 90 | 0.15 | 1 | `fb5cd7446f7e4537a3c02838c0dc80af` |
| 249.2 | 54 | 90 | 0.15 | 1 | `8966ba35ff554cb38716b2d9b07b50e2` |
| 250.4 | 55 | 90 | 0.15 | 1 | `d966f40c4f9c464795e83a1c75f95f99` |
| 251.6 | 57 | 90 | 0.15 | 2 | `7409a66f7816454eaa25bd27376627ba` |
| 252.6 | 58 | 90 | 0.15 | 1 | `5b2836a765ff407cba6bef97727b6579` |
| 253.8 | 59 | 90 | 0.15 | 1 | `091af1f3a0ce48ff93f9556d03b59991` |
| 254.8 | 60 | 90 | 0.15 | 1 | `694eef4a978d409da0035fd2d9664944` |
| 255.8 | 61 | 90 | 0.15 | 1 | `3b8030e6fe6142f4a4c55403a971c30b` |
| 257.0 | 62 | 90 | 0.15 | 1 | `5cdf6505a35940148bbbd1500e69b7e8` |
| 258.2 | 63 | 90 | 0.15 | 1 | `1358b1d07a1d4bdeaddde12a0d09a3ac` |
| 259.2 | 64 | 90 | 0.15 | 1 | `e03552945c0f423ca780a479e237ef32` |
| 260.4 | 65 | 90 | 0.15 | 1 | `cdb99a293f6846059a05b469647c59f0` |
| 261.4 | 66 | 90 | 0.15 | 1 | `351512a46d9c4411b4395bec0b906008` |
| 262.4 | 67 | 90 | 0.15 | 1 | `78ae9f1f5703451d9cb651916e73ca88` |
| 263.6 | 69 | 90 | 0.15 | 2 | `c521372e2d3f4684b8f2440314a9264a` |
| 264.6 | 70 | 90 | 0.15 | 1 | `943c5652ad4b448db01bc0c62922bba0` |
| 265.8 | 71 | 90 | 0.15 | 1 | `420c791ca89e4aceb7a09d3f9c880a8d` |
| 266.8 | 72 | 90 | 0.15 | 1 | `903e487eb21e4f7f9259d9b49d97cffe` |
| 267.8 | 73 | 90 | 0.15 | 1 | `de3d1e1e5c2444929ecf5a073074007a` |
| 269.0 | 74 | 90 | 0.15 | 1 | `70683e8a4be04571957f0eb82a5d6cdd` |
| 270.0 | 75 | 90 | 0.15 | 1 | `7232c3cd384345dba6ed9ef83152dbd7` |
| 271.2 | 76 | 90 | 0.15 | 1 | `bf35bb1b378b4e4698eeca9ecdf09944` |
| 272.4 | 77 | 90 | 0.15 | 1 | `1d2a5127e5dd483aa9f678706d339de9` |
| 273.4 | 78 | 90 | 0.15 | 1 | `2be83a43e83444f0a4131a824b31bb21` |
| 274.4 | 79 | 90 | 0.15 | 1 | `106ae64a3ed045b99864f84210e43bb4` |
| 275.6 | 81 | 90 | 0.15 | 2 | `0216d8d442534d8086bbe7e58295a659` |
| 276.6 | 82 | 90 | 0.15 | 1 | `0fc364468b3043a7ad47efc4d9f06518` |
| 277.8 | 83 | 90 | 0.15 | 1 | `b1d49b2770b4435bb5b0db8fafb41a73` |
| 278.8 | 84 | 90 | 0.15 | 1 | `b5ff936f597749d48ce2f55b7fd7e8e6` |
| 280.0 | 85 | 90 | 0.15 | 1 | `ee5d962ae945471b96891a36e728142e` |
| 281.0 | 86 | 90 | 0.15 | 1 | `b83784ae7d22499297ee06a3cf2368e4` |
| 282.0 | 87 | 90 | 0.15 | 1 | `bc4377b4292449f1af889516e062250c` |
| 283.2 | 88 | 90 | 0.15 | 1 | `dd6d3b0e8c06421ab83724e37ea7436a` |
| 284.2 | 89 | 90 | 0.15 | 1 | `f64976a165d84be29fb65a285bff1536` |
| 285.2 | 90 | 90 | 0.15 | 1 | `e310de028b974c078ee1be833cd069fc` |
| 286.4 | 91 | 91 | 0.15166666666666667 | 1 | `17db51b253b04f289cebcecdc89a5efb` |
| 287.4 | 92 | 92 | 0.15333333333333332 | 1 | `7a0ebf6c4c0d4806b0a83df492a0a55e` |
| 288.6 | 94 | 94 | 0.15666666666666668 | 2 | `99451df23acb4b99aecb21662f21c8af` |
| 289.6 | 95 | 95 | 0.15833333333333333 | 1 | `11be82d5ff1b466abade3012b48345e7` |
| 290.8 | 96 | 96 | 0.16 | 1 | `b758a3a1d29a48f2ac45f47219e9d1fd` |
| 291.8 | 97 | 97 | 0.16166666666666665 | 1 | `c03f89bfca2e4afd95101a30005178d4` |
| 293.0 | 98 | 98 | 0.16333333333333333 | 1 | `b61e188cb4c641939bf4eda3b4104e64` |
| 294.0 | 99 | 99 | 0.165 | 1 | `db2e845109a544348a46733fd7de1197` |
| 295.2 | 100 | 100 | 0.16666666666666666 | 1 | `cf7203eb224b4d03a6f06cd10bd0a756` |
| 296.2 | 101 | 101 | 0.16833333333333333 | 1 | `80597b2d19ed480386e3376902980a87` |
| 297.2 | 102 | 102 | 0.17 | 1 | `e38e9c7603bd4ef694cabb54c92b8bde` |
| 298.4 | 103 | 103 | 0.17166666666666666 | 1 | `b06a259501f4411e8f93cd0b5575e2aa` |
| 299.4 | 104 | 104 | 0.17333333333333334 | 1 | `9ba4027ea3454754b337377087f993ff` |
| 300.0 | 105 | 105 | 0.175 | 1 | `1327aff536cb4b2fb51c66cba27f8627` |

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
| CPU | 680 | 0.26948803482536116 / 0.42045228206552565 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 50 | 2.0034994983912577 / 3.6483494699932635 | 49 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 50 (100.0%) |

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
| 30.0–60.0 | 120 | 0 / 0 | 88 | 0 | 9.0 | 0 |
| 60.0–90.0 | 72 | 0 / 0 | 52 | 0 | -5.0 | 0 |
| 90.0–120.0 | 52 | 0 / 0 | 37 | 0 | 25.0 | 0 |
| 120.0–150.0 | 50 | 0 / 0 | 34 | 0 | -27.0 | 0 |
| 150.0–180.0 | 50 | 0 / 0 | 35 | 0 | 14.0 | 0 |
| 180.0–210.0 | 50 | 0 / 0 | 34 | 0 | -14.0 | 0 |
| 210.0–240.0 | 50 | 0 / 0 | 35 | 0 | -4.0 | 0 |
| 240.0–270.0 | 50 | 0 / 0 | 34 | 0 | 4.0 | 0 |
| 270.0–300.0 | 49 | 0 / 0 | 36 | 0 | -2.0 | 0 |
| 300.0–300.3440733749885 | 0 | 0 / 0 | 0 | 0 | 3.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `054632e1556444398245188f6b46f104` |
| 1.2 | 2 | 2 | 0.002560819462227913 | 2 | `213ec4555b0343068c2663c427d9a8cb` |
| 2.2 | 6 | 6 | 0.0076824583866837385 | 4 | `1bd30e18b3664ea6898568ba76e3eefb` |
| 3.2 | 10 | 10 | 0.012804097311139564 | 4 | `640decff239a4dd5acef1fd21d7d503a` |
| 4.2 | 16 | 16 | 0.020486555697823303 | 6 | `dee077de2cd94d828ac95b2f7f3b246b` |
| 5.2 | 16 | 16 | 0.020486555697823303 | 0 | `2918edad18a54e99aa4644068a8fa1b4` |
| 6.2 | 2 | 16 | 0.020486555697823303 | -14 | `23c769a637f24439b918d4f2a6903b58` |
| 7.2 | 8 | 16 | 0.020486555697823303 | 6 | `5f822f4f188043caaac7abea1d073fd4` |
| 8.2 | 12 | 16 | 0.020486555697823303 | 4 | `e1a21a5b6f7049778d2e21bd5fbca3d3` |
| 9.2 | 16 | 16 | 0.020486555697823303 | 4 | `6e5c6af4ef24493db0d244672dc0b83a` |
| 10.2 | 16 | 16 | 0.020486555697823303 | 0 | `f185a609a2ee4c05bbc7182e3d48befc` |
| 11.2 | 3 | 16 | 0.020486555697823303 | -13 | `2789ccd1a92749c7b28533e5d1f3c732` |
| 12.2 | 6 | 16 | 0.020486555697823303 | 3 | `f901db51d75c4999b5a8c236616ec1be` |
| 13.2 | 10 | 16 | 0.020486555697823303 | 4 | `68659b853f3f4cc4a4a77e69ec643973` |
| 14.6 | 11 | 16 | 0.020486555697823303 | 1 | `775a5f7e174a444293b55d970f7396fe` |
| 15.8 | 2 | 16 | 0.020486555697823303 | -9 | `bf54e7369ecf49c5bb6d46e1459bd1b3` |
| 16.8 | 4 | 16 | 0.020486555697823303 | 2 | `0262814237434931ab6aa2d368da197c` |
| 17.8 | 4 | 16 | 0.020486555697823303 | 0 | `dd497b94b7d24d118d357efdf2c1c375` |
| 19.2 | 4 | 16 | 0.020486555697823303 | 0 | `421fffbf17bc4b83841db54f6b0b1382` |
| 20.2 | 4 | 16 | 0.020486555697823303 | 0 | `03e5347b75ce4b3aa72d5a59122322e4` |
| 21.2 | 10 | 16 | 0.020486555697823303 | 6 | `c6ef647c74fe4a11924346a243c534d7` |
| 22.2 | 16 | 16 | 0.020486555697823303 | 6 | `eec1608e310044399bf1a502705e5497` |
| 23.2 | 17 | 17 | 0.02176696542893726 | 1 | `3ff937302e6c485b955c98262af85eb4` |
| 24.2 | 19 | 19 | 0.024327784891165175 | 2 | `1a13303602f145d2ba8ed0eae888a3ea` |
| 25.2 | 21 | 21 | 0.026888604353393086 | 2 | `9a870f2f465b4473b6173907c8de096a` |
| 26.6 | 21 | 21 | 0.026888604353393086 | 0 | `0a2d9f539f3d4226ac75dbca6513a5ec` |
| 27.6 | 5 | 21 | 0.026888604353393086 | -16 | `e67919f59eaa415e90150066e013ae0c` |
| 28.6 | 5 | 21 | 0.026888604353393086 | 0 | `2b4d7dfe94d14ccaa0ba6a5ab08b6dc9` |
| 29.8 | 5 | 21 | 0.026888604353393086 | 0 | `b829f0b988f446ecb9ffcbf8e2d82f21` |
| 31.2 | 5 | 21 | 0.026888604353393086 | 0 | `2b74a4ceb7a5449eb6a707c61502e988` |
| 32.2 | 2 | 21 | 0.026888604353393086 | -3 | `8fe2f0bc514a40ceb3a022814ac42c35` |
| 33.2 | 6 | 21 | 0.026888604353393086 | 4 | `98670ed851704e2e999fbf3bad534c29` |
| 34.2 | 7 | 21 | 0.026888604353393086 | 1 | `0df4bf1e70ad42f09cfedba4a7a919a5` |
| 35.6 | 7 | 21 | 0.026888604353393086 | 0 | `9d634ba71f704c2eabc77588817253da` |
| 36.8 | 1 | 21 | 0.026888604353393086 | -6 | `90d086d0e6c945c297992bac32c269af` |
| 37.8 | 5 | 21 | 0.026888604353393086 | 4 | `d108845ce323498a97c87a41cfc98ed1` |
| 38.8 | 8 | 21 | 0.026888604353393086 | 3 | `f1cb38d0dfad4d689b3f1a968eb1ff8e` |
| 40.0 | 9 | 21 | 0.026888604353393086 | 1 | `a00d01039b734993937a933fca1b5071` |
| 41.2 | 2 | 21 | 0.026888604353393086 | -7 | `c9a5d60c9b63416685baaf8a538422fe` |
| 42.4 | 5 | 21 | 0.026888604353393086 | 3 | `dcf18d9e15874986be911a259ff7c781` |
| 43.4 | 5 | 21 | 0.026888604353393086 | 0 | `f8a046d7c8da4ca18eb6fcd3a3d70168` |
| 44.4 | 5 | 21 | 0.026888604353393086 | 0 | `9b1c0eadd1d94c909e31625a3fba8a07` |
| 45.4 | 7 | 21 | 0.026888604353393086 | 2 | `d8db8176746b46948f122a3047e0e5d3` |
| 46.4 | 11 | 21 | 0.026888604353393086 | 4 | `9c288d3222ca42728c6fd8126b8d35ad` |
| 47.4 | 11 | 21 | 0.026888604353393086 | 0 | `e0f5e97626c24c1f9f3d96586e9b16f2` |
| 48.8 | 11 | 21 | 0.026888604353393086 | 0 | `cd240068f47c47ba9d2bcb3d422aeeb3` |
| 49.8 | 5 | 21 | 0.026888604353393086 | -6 | `3fc565f719014d14b0ce75c7f2ddd0e0` |
| 51.2 | 12 | 21 | 0.026888604353393086 | 7 | `c72b9fb80cad48e3989aba5a76b1c7e3` |
| 52.2 | 14 | 21 | 0.026888604353393086 | 2 | `746593322af14a29960703943333bf11` |
| 53.2 | 20 | 21 | 0.026888604353393086 | 6 | `684d2ef2865444438f286ec6069e6c23` |
| 54.4 | 21 | 21 | 0.026888604353393086 | 1 | `79ebfcc7880340ecbccf2dd4dc9030cf` |
| 55.8 | 21 | 21 | 0.026888604353393086 | 0 | `44643c63694c4e478ead98f4abd210e5` |
| 56.8 | 4 | 21 | 0.026888604353393086 | -17 | `063e7fd1389c46fa9db27057619a68f0` |
| 58.2 | 13 | 21 | 0.026888604353393086 | 9 | `a4e2fd0394e64010b774c19c7c4b74ad` |
| 59.4 | 14 | 21 | 0.026888604353393086 | 1 | `4ea33fd5d6184047a441721085662260` |
| 60.6 | 2 | 21 | 0.026888604353393086 | -12 | `2e4af03bbac6412eb80a0b316d5f4a35` |
| 62.0 | 4 | 21 | 0.026888604353393086 | 2 | `523bd1e995e04ef595151a784f61fbbc` |
| 63.2 | 8 | 21 | 0.026888604353393086 | 4 | `45c83215deff49eda378e1f0eaf73bc3` |
| 64.6 | 8 | 21 | 0.026888604353393086 | 0 | `422de442fb1b488a9d0f604fc6c21948` |
| 65.8 | 1 | 21 | 0.026888604353393086 | -7 | `fd8b4f36c86442d39dfe25ca4b142ab2` |
| 67.2 | 9 | 21 | 0.026888604353393086 | 8 | `102f20ad3178432f939033777d26e15b` |
| 68.6 | 10 | 21 | 0.026888604353393086 | 1 | `acc1120e842042a6b7036116d0f9cd05` |
| 70.0 | 10 | 21 | 0.026888604353393086 | 0 | `bbfd3228ebce432dab647846b2696faa` |
| 71.2 | 8 | 21 | 0.026888604353393086 | -2 | `10f0ab4cf9374f02af33be58e9952173` |
| 72.8 | 15 | 21 | 0.026888604353393086 | 7 | `7660ecb61e4c493f8c6a549e0c666c9a` |
| 74.2 | 1 | 21 | 0.026888604353393086 | -14 | `4b1a5413748549d6bc61e2f1af057fad` |
| 75.6 | 9 | 21 | 0.026888604353393086 | 8 | `101a6123e249484ba7a14b49bb81768c` |
| 77.2 | 9 | 21 | 0.026888604353393086 | 0 | `172be7a82faf4ecd827c45a1804e90c9` |
| 78.8 | 1 | 21 | 0.026888604353393086 | -8 | `1b9207a5d8cd49f2912b69467146388e` |
| 80.4 | 10 | 21 | 0.026888604353393086 | 9 | `9c5dada173e54e89a3aea8c3c951ccd9` |
| 82.0 | 21 | 21 | 0.026888604353393086 | 11 | `e4ffd9f73cc0474ea4cd250e2f180c0b` |
| 83.6 | 29 | 29 | 0.03713188220230474 | 8 | `fe411bc1945145dbbc1e6182f82ebd7a` |
| 85.4 | 34 | 34 | 0.04353393085787452 | 5 | `8f1d159963424711b994ba8cf4dcb9c8` |
| 87.4 | 34 | 34 | 0.04353393085787452 | 0 | `bc305136279d40558aca1da214feb07f` |
| 89.0 | 9 | 34 | 0.04353393085787452 | -25 | `aeddfc5e17814c5fa57d85dbd30dcba0` |
| 90.6 | 17 | 34 | 0.04353393085787452 | 8 | `ff7202c4a0d843e294d4dee046303a45` |
| 92.0 | 18 | 34 | 0.04353393085787452 | 1 | `9ef744ece0c640b99787084dcfe84d21` |
| 93.6 | 4 | 34 | 0.04353393085787452 | -14 | `8796d3d03d0c4eb1b9d09aca1ba0d851` |
| 95.0 | 12 | 34 | 0.04353393085787452 | 8 | `6c23bc32d5f648fab06f0a6fc7109ca5` |
| 96.6 | 15 | 34 | 0.04353393085787452 | 3 | `332bd0d182fa4c1b94ea7d132b0387f3` |
| 98.0 | 24 | 34 | 0.04353393085787452 | 9 | `3b67636c8abf43cd802b9ea6d47a2b60` |
| 99.6 | 26 | 34 | 0.04353393085787452 | 2 | `48bc3b62804b40b4803d62793c896cca` |
| 101.2 | 4 | 34 | 0.04353393085787452 | -22 | `18150fefc262407ba1ab9ce2a980f8cf` |
| 102.8 | 13 | 34 | 0.04353393085787452 | 9 | `d695eb2067f6473494e69851ab40084f` |
| 104.2 | 20 | 34 | 0.04353393085787452 | 7 | `22cfc830646946df8c71567554897342` |
| 105.8 | 20 | 34 | 0.04353393085787452 | 0 | `331ccd844bca43a1953742116af43a1e` |
| 107.2 | 20 | 34 | 0.04353393085787452 | 0 | `aa69c89ea2fc4c09a434ca83cf2e131e` |
| 108.8 | 7 | 34 | 0.04353393085787452 | -13 | `290dec6d4cbe4c84b8d4825e1d07c158` |
| 110.2 | 7 | 34 | 0.04353393085787452 | 0 | `0e76a8933b5049d0b2fadeefea4e9b37` |
| 111.8 | 7 | 34 | 0.04353393085787452 | 0 | `6f14969df36949c081364bc5d6f58414` |
| 113.2 | 5 | 34 | 0.04353393085787452 | -2 | `16d2b144dafa4cc1b238be9f7b3f443d` |
| 114.8 | 14 | 34 | 0.04353393085787452 | 9 | `473c563292784330b53b0e834a2e3873` |
| 116.2 | 21 | 34 | 0.04353393085787452 | 7 | `38acd4d4e3ad41388319868c72377a9c` |
| 117.8 | 24 | 34 | 0.04353393085787452 | 3 | `5592de63ebf4407d9e19c55d066f09a2` |
| 119.2 | 34 | 34 | 0.04353393085787452 | 10 | `145c8cb1e1a2408a9c9d78574f98b7e4` |
| 120.8 | 34 | 34 | 0.04353393085787452 | 0 | `a2656da5b9d146b1ae4ca6e22d552866` |
| 122.2 | 2 | 34 | 0.04353393085787452 | -32 | `3c0da82c5da34061a481cb7329f6014e` |
| 123.8 | 10 | 34 | 0.04353393085787452 | 8 | `dc498a489fce496eae4a4c0ee345a563` |
| 125.2 | 20 | 34 | 0.04353393085787452 | 10 | `f438081601144c6fa6497831a8f39b01` |
| 126.8 | 28 | 34 | 0.04353393085787452 | 8 | `997f39d6dd5242c69ea49af8601ea69d` |
| 128.2 | 30 | 34 | 0.04353393085787452 | 2 | `9af40734367748eb8fc2ceeabb67f841` |
| 129.8 | 38 | 38 | 0.04865556978233035 | 8 | `056da22cad1e4910a9c0098376d2e195` |
| 131.2 | 38 | 38 | 0.04865556978233035 | 0 | `053b79bc3d074a1cbf6e83a7a93c1e07` |
| 132.8 | 7 | 38 | 0.04865556978233035 | -31 | `eb5ca45f01a8479692bace36b2fa7c9f` |
| 134.2 | 7 | 38 | 0.04865556978233035 | 0 | `c1b981a6bdaa4aa0927472eade69b18f` |
| 135.8 | 7 | 38 | 0.04865556978233035 | 0 | `8b297a06e15044af9dfaab57941d9a53` |
| 137.2 | 5 | 38 | 0.04865556978233035 | -2 | `25b44a1d05b6479cae41db9e6241460f` |
| 138.8 | 14 | 38 | 0.04865556978233035 | 9 | `732779fce3f546208d556eec39db65f6` |
| 140.2 | 14 | 38 | 0.04865556978233035 | 0 | `03458d8614ae40d289e519bbc1a7f72d` |
| 141.8 | 3 | 38 | 0.04865556978233035 | -11 | `723bfdb702d54c669eb8bce1e14f8a89` |
| 143.2 | 7 | 38 | 0.04865556978233035 | 4 | `71c8e966370d4c0c8e14c6085594d501` |
| 144.8 | 7 | 38 | 0.04865556978233035 | 0 | `76c7a55976654f44a26b523201736cfe` |
| 146.2 | 2 | 38 | 0.04865556978233035 | -5 | `7b42692699544c7686f046d64016f4cb` |
| 147.8 | 7 | 38 | 0.04865556978233035 | 5 | `f432143bb6964e898a5682d5603414f1` |
| 149.2 | 7 | 38 | 0.04865556978233035 | 0 | `49779562921e4b738ab027ba41c10f17` |
| 150.8 | 7 | 38 | 0.04865556978233035 | 0 | `add74d2e44344d2387be6c12e362967a` |
| 152.2 | 7 | 38 | 0.04865556978233035 | 0 | `aebaee4f4f3042e5991434eabee5ff16` |
| 153.8 | 3 | 38 | 0.04865556978233035 | -4 | `00c87a8ef2a64221a27bf1d069ac1d27` |
| 155.2 | 13 | 38 | 0.04865556978233035 | 10 | `1fbe46a1676b44d3846dc239fe926c63` |
| 156.8 | 21 | 38 | 0.04865556978233035 | 8 | `230462fe9f534f659a123978b2c39b0f` |
| 158.2 | 21 | 38 | 0.04865556978233035 | 0 | `2cc9629d54bb4f69af3ba8d0acc8d5d4` |
| 159.8 | 3 | 38 | 0.04865556978233035 | -18 | `56ad7ef99c3b4914b2ff8cb9f41e616c` |
| 161.2 | 7 | 38 | 0.04865556978233035 | 4 | `89d27a92121c4ac4ac223755205fa4fc` |
| 162.8 | 7 | 38 | 0.04865556978233035 | 0 | `9ac053a800214372b514647301682e02` |
| 164.2 | 2 | 38 | 0.04865556978233035 | -5 | `b17d1df1a48342939934048718b6643c` |
| 165.8 | 10 | 38 | 0.04865556978233035 | 8 | `56ced12bd6b5488b8fee3f36aec37bfd` |
| 167.2 | 14 | 38 | 0.04865556978233035 | 4 | `1ffb486473a042c19363268be2c4920f` |
| 168.8 | 14 | 38 | 0.04865556978233035 | 0 | `f8ac9adc96a04984ac3d00e27f71e8c0` |
| 170.2 | 7 | 38 | 0.04865556978233035 | -7 | `a1ed8eaf80d64044b1dfe60836e8dd94` |
| 171.8 | 7 | 38 | 0.04865556978233035 | 0 | `b1fa1416834e42c5b8cb45bab22864ec` |
| 173.2 | 7 | 38 | 0.04865556978233035 | 0 | `4159674bf378418097d292e109f30d55` |
| 174.8 | 7 | 38 | 0.04865556978233035 | 0 | `d279a457af5a4a439d1de6619f908d26` |
| 176.2 | 16 | 38 | 0.04865556978233035 | 9 | `c499801085ec4cccbab4be64a9e3202b` |
| 177.8 | 21 | 38 | 0.04865556978233035 | 5 | `017370e3943a48639592d738092c794f` |
| 179.2 | 21 | 38 | 0.04865556978233035 | 0 | `41b4fa5e50a640059a2c20a5df8a7692` |
| 180.8 | 21 | 38 | 0.04865556978233035 | 0 | `eedd2c76e3a04d0fae1271ba45c89c6c` |
| 182.2 | 7 | 38 | 0.04865556978233035 | -14 | `15a76a3723ef4eda929b8512c4992725` |
| 183.8 | 7 | 38 | 0.04865556978233035 | 0 | `9dd87acf41774233bc65ada91cca9ef5` |
| 185.2 | 7 | 38 | 0.04865556978233035 | 0 | `24827ed892684af7a06cfc027ef113ca` |
| 186.8 | 7 | 38 | 0.04865556978233035 | 0 | `f90114d85fb54b88a96186394605c112` |
| 188.2 | 7 | 38 | 0.04865556978233035 | 0 | `403e1b6cda434c639cb69b9b6af92cc2` |
| 189.8 | 7 | 38 | 0.04865556978233035 | 0 | `d6bfafb2c4be462da67183159aa2c605` |
| 191.2 | 5 | 38 | 0.04865556978233035 | -2 | `d4a813b23ee24b68b70ea1891cf54051` |
| 192.8 | 14 | 38 | 0.04865556978233035 | 9 | `d29ab701ee794931a9cd7aa823c81595` |
| 194.2 | 23 | 38 | 0.04865556978233035 | 9 | `3e5ee85274d3496882a77c8e73521af7` |
| 195.8 | 29 | 38 | 0.04865556978233035 | 6 | `de4ef2ff2fe943b2babbf197ad51b9a9` |
| 197.2 | 34 | 38 | 0.04865556978233035 | 5 | `39168741c6644431aa1fe69355811235` |
| 198.8 | 36 | 38 | 0.04865556978233035 | 2 | `b65c78f4faef459991967e4853e06f56` |
| 200.2 | 2 | 38 | 0.04865556978233035 | -34 | `51086a7f585a4b7db3610ea537e0b61f` |
| 201.8 | 7 | 38 | 0.04865556978233035 | 5 | `4eec93be6cb34b668ddbe56eb089ea85` |
| 203.2 | 7 | 38 | 0.04865556978233035 | 0 | `5ca416592b4d439190737e337a0a7540` |
| 204.8 | 7 | 38 | 0.04865556978233035 | 0 | `ea601801da2b440d8f624a8d3e763382` |
| 206.2 | 7 | 38 | 0.04865556978233035 | 0 | `d0eba5d174834f5194b5876867db7c06` |
| 207.8 | 7 | 38 | 0.04865556978233035 | 0 | `28de9df6ec554c518cf2457c79b8a296` |
| 209.2 | 7 | 38 | 0.04865556978233035 | 0 | `f367e36303414c30a07d6e5f5cd4587f` |
| 210.8 | 7 | 38 | 0.04865556978233035 | 0 | `e1da4c27bad84497bf7c0a1faeeb8668` |
| 212.2 | 14 | 38 | 0.04865556978233035 | 7 | `9080f53587d84c33976a9a13a85d13fb` |
| 213.8 | 14 | 38 | 0.04865556978233035 | 0 | `3bd6c0907f654a62b1c85ab2e745a8c4` |
| 215.2 | 5 | 38 | 0.04865556978233035 | -9 | `856ddfa5dc894bf28370bef77ecd351e` |
| 216.8 | 14 | 38 | 0.04865556978233035 | 9 | `087d2818a79b409bb109cde0673ce00b` |
| 218.2 | 23 | 38 | 0.04865556978233035 | 9 | `e7ffef2199394c1e8417794b31b0de0a` |
| 219.8 | 29 | 38 | 0.04865556978233035 | 6 | `18c43109529b44d3be066d16a37705f3` |
| 221.2 | 34 | 38 | 0.04865556978233035 | 5 | `c57d076b16e94a7dad38190f678c147c` |
| 222.8 | 36 | 38 | 0.04865556978233035 | 2 | `e8d94f51279c42e0bb6aa77a9c3e25ff` |
| 224.2 | 2 | 38 | 0.04865556978233035 | -34 | `5837c2b8911d4e9d8e52ece0be4bc5d9` |
| 225.8 | 7 | 38 | 0.04865556978233035 | 5 | `2929c20a50544888803be611a61c7a64` |
| 227.2 | 7 | 38 | 0.04865556978233035 | 0 | `ec61bd6a9fd14adab8841278ce9ed262` |
| 228.6 | 7 | 38 | 0.04865556978233035 | 0 | `8f9d9eb6504e42208e09e0b18a82e977` |
| 230.2 | 7 | 38 | 0.04865556978233035 | 0 | `704c1ffb9ea3402b8fb23c4a2acb6e08` |
| 231.6 | 7 | 38 | 0.04865556978233035 | 0 | `2a41888522a94f979fedfef2ff00a499` |
| 233.2 | 7 | 38 | 0.04865556978233035 | 0 | `eb8ed287d4ae4d1c8f433f9ad14a9b52` |
| 234.6 | 5 | 38 | 0.04865556978233035 | -2 | `947076b477384033b4dba4a296585e18` |
| 236.2 | 14 | 38 | 0.04865556978233035 | 9 | `40661063f9cb4e16a02cf19840a864ed` |
| 237.6 | 14 | 38 | 0.04865556978233035 | 0 | `dcf0f51622e54380a3751e57939dfbf2` |
| 239.2 | 3 | 38 | 0.04865556978233035 | -11 | `6fc9aa41144a4fddb598ed44c1e7fe41` |
| 240.6 | 13 | 38 | 0.04865556978233035 | 10 | `9b2772e76410424e9f015c69d3b2657c` |
| 242.2 | 21 | 38 | 0.04865556978233035 | 8 | `bdcf6cb02453486db7777a78ed1cd0de` |
| 243.6 | 21 | 38 | 0.04865556978233035 | 0 | `244860e928a046ec865c660b2d5d7eb5` |
| 245.2 | 3 | 38 | 0.04865556978233035 | -18 | `647b0f0f58fc4a7180ff614311f134a7` |
| 246.6 | 13 | 38 | 0.04865556978233035 | 10 | `be5ff4510d3347118516e04c1f7e28b8` |
| 248.2 | 14 | 38 | 0.04865556978233035 | 1 | `f580f83b766d458186d9fc6e6343ec61` |
| 249.6 | 2 | 38 | 0.04865556978233035 | -12 | `77da47991dcd417db23fa6c8b97d3b18` |
| 251.2 | 10 | 38 | 0.04865556978233035 | 8 | `f34b64c0de9a483bafd81cc6da729c62` |
| 252.6 | 14 | 38 | 0.04865556978233035 | 4 | `d16ef4ea3e644b97b4a5ec975e894402` |
| 254.2 | 14 | 38 | 0.04865556978233035 | 0 | `67207ec3b5694b9090c91ebd83fa5b3d` |
| 255.6 | 7 | 38 | 0.04865556978233035 | -7 | `ff270c0fbe4d402eba1ae8e0a0c618a5` |
| 257.2 | 7 | 38 | 0.04865556978233035 | 0 | `63afa729916744eebb3be97f9d12726a` |
| 258.6 | 7 | 38 | 0.04865556978233035 | 0 | `1675bd9dab5a431b99615d9885c7b7f9` |
| 260.2 | 7 | 38 | 0.04865556978233035 | 0 | `c22c00ef695a4c45bcacdd76d42d4c4d` |
| 261.6 | 16 | 38 | 0.04865556978233035 | 9 | `136679528d994e81adb0b837e9eb9152` |
| 263.2 | 21 | 38 | 0.04865556978233035 | 5 | `ca5e1687fb32438f81b281da2cc02549` |
| 264.6 | 21 | 38 | 0.04865556978233035 | 0 | `36c7678c14a84a48a768ba14975c757b` |
| 266.2 | 21 | 38 | 0.04865556978233035 | 0 | `ddba0c772c9f4e418faf6f60bc4f1a02` |
| 267.6 | 7 | 38 | 0.04865556978233035 | -14 | `43beef5994e8459f9ce0818fc3f097f9` |
| 269.2 | 7 | 38 | 0.04865556978233035 | 0 | `5029c702064a426e871bdcb62e97f177` |
| 270.6 | 7 | 38 | 0.04865556978233035 | 0 | `967a3342cef5473789b8b402942dda86` |
| 272.2 | 7 | 38 | 0.04865556978233035 | 0 | `ad1230f78ffa4fa691cd439a9d7c0828` |
| 273.6 | 16 | 38 | 0.04865556978233035 | 9 | `97f5c12fd552459ea639aa5d6634aac4` |
| 275.2 | 21 | 38 | 0.04865556978233035 | 5 | `d41358f8582448698e1648e0802eb0a8` |
| 276.6 | 21 | 38 | 0.04865556978233035 | 0 | `8113d06a31fd4627a7b25e5795e9389d` |
| 278.2 | 21 | 38 | 0.04865556978233035 | 0 | `396325b35e57401cbcc8d2f8b403370e` |
| 279.6 | 7 | 38 | 0.04865556978233035 | -14 | `b4f3d252675e4120b17652388d6c9e69` |
| 281.2 | 7 | 38 | 0.04865556978233035 | 0 | `d8ee8d79c1544db5b43560421b701367` |
| 282.6 | 7 | 38 | 0.04865556978233035 | 0 | `e525ec4b5416488a83a03f88e103125e` |
| 284.2 | 7 | 38 | 0.04865556978233035 | 0 | `a2cb2847e55e4d04b7c3512df06d1e0c` |
| 285.6 | 7 | 38 | 0.04865556978233035 | 0 | `234209b987a544a78b145e0ee9cdb757` |
| 287.2 | 7 | 38 | 0.04865556978233035 | 0 | `31eabe7a4f9142869ae784af3b4d9338` |
| 288.6 | 3 | 38 | 0.04865556978233035 | -4 | `1087fdd859c44e4482f133376025f271` |
| 290.0 | 13 | 38 | 0.04865556978233035 | 10 | `742c9b5b6fc64a9cbfc74a9eca02a5a1` |
| 291.6 | 21 | 38 | 0.04865556978233035 | 8 | `1d3be76855bc4a0ea9259024c93be021` |
| 293.0 | 31 | 38 | 0.04865556978233035 | 10 | `cfa8ca9a118647e8bd01b8940abf3c7b` |
| 294.6 | 36 | 38 | 0.04865556978233035 | 5 | `6efb87d41ec04f9e940b5013edca0f9f` |
| 296.0 | 41 | 41 | 0.052496798975672214 | 5 | `85c0cbfa37ee4c159d041bf843f00502` |
| 297.6 | 43 | 43 | 0.05505761843790013 | 2 | `37585394fcc54ff7a8fad6934a5a26b4` |
| 299.0 | 2 | 43 | 0.05505761843790013 | -41 | `cc160ab4a5ce4a399be071b999272a1c` |
| 300.0 | 5 | 43 | 0.05505761843790013 | 3 | `509fa2be577844388a8c5fdc29a41996` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | 0f344e7a7fc84bd09e7bbd2ae6e1c95a |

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 731 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 1 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 391 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 680 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=731.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=391.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=680.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — 20261229T081923Z_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7bd5598556de4ec084ca3885a4ac400d
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c9dd7d2b0f4842b799cbf00acf7f3762
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ea00bf8e4f614508a2adb5adba42a865
- **0.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:8; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2b2d05d5f9e451e94a73106019a1690
- **0.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 62717d0bdfa84def94ecb3ac174c97cd
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e6be272dba354b3da19e976df88ab9a2
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 003ebdf0bce44f6daec260ef05c85d33
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 85a6aad0a9ec470195ec9a2fb303e640
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 319308c7d75644f39f307344b1d0f520
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 0f6659d2a2cf4f4293eae8736a9ec31e
- **1.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94de8188bd284bb2afee361222f9a7ad
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:28; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5fc0b224ac64336866b34f61f644592
- **1.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6a55211805a4c6a906068d886150f68
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:32; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: 5e7c2b38f5734eb1a579ba33414e995d
- **2.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: 59b7c5fd1f724508865d30e661da861a
- **2.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 2d64c8f9a11349989c0cf446f3f8ac96
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:40; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 3.0s; refs: 45d48d8508b54607bdae950f6aff4ad2, 08ee619ebf9843f8b14942473a8c3bac, d27d224dde4b4f60a676d1fad672889d, +2 trace refs
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 286dac6f68b94a0d83ea3a3d2e7cf903
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 259dfb26778a4404b49e475e9290c513
- **3.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7a75fa3c3c9c4404bd0c540a1071cd81
- **3.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 109c7b4f6a394929bd03cdcf9422220c
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:68; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f46faec161144f1c9a2837306a712884
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 23bfe2a0daf045b2b30379e11e25cc18
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ae53271a168541a5b1241519a7094176
- **3.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fab52be36a874a588d6adf86763b9f29
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:76; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 859cb5b1b48241af921683682e319c9e
- **4.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02a3b9ae2fcb46a09bf45395b2c7ffe1
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 6ace5da3f4ad4a5ab011017ce8459ea7
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f7aa862c99a47c58730f5a176841c7e
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:84; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86edd45846994091a7871846664f544a
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: abe53756d30043278dfe33218c998b43
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 20b8133fb51f44b39e6f6362a6916f68
- **4.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b6adfc37b70484faa3e2b90d34db3f6
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:92; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c303c072a8e4920ab394322f91eb304
- **4.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 854738aaf84c44ac8835a50b534cfc19
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 851934cf40b249fbb4809d9fb5e7a698
- **5.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba4a52b45357484a812e2f8f6d8782df
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 91bee857a9274531b330310170b77a29
- **5.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74aa5fa4b49542afad605907156558b5
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: eb10c5dc5bf34e49a94dabdf44d6dc43
- **5.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 64364af16d9b4f3bb9f52bb3073ad299
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 433bd075b3624f96b8480db9e940f33d
- **5.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e22c1ed293a5419b872d04ed53cfefc6
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 07b20b17d28247b18010a96d1c8d2eb1
- **5.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9f074ae3fac401888dac489a3e62ede
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cfe9100244ca43709462d2504ae20e11
- **6.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95da3c1161ce44a38491fba3afe7f189
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: dcc8f80a0b73474f8c34554ae94b39db
- **6.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 66de3bbddd914be687dc814ba5621b49
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6a64a043b764b43b5810e89e8a8723b
- **6.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5efd11e0f934501a52eebb9c8f68721
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "a"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 4123d5e490424ca09f4da6478053213d
- **6.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a5c033a1dc14d56ae6e72d60683372f
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 68b2d9ea75d1431885b72bad59bd4410
- **6.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2b3387e02d8f459d90c3bdfb43b77041
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "d"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 8bb0a03e6d9040fd8aa002c7c28e8107
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63dd8ab019f344cb99ab76425bb57c8f
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 20fb2dc195b54846a11bfad3f419c110
- **7.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 485189f14e45416da2521885247af688
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 3945367f7471468b8a9ca6c241705b45
- **7.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 96c05f8496c94b1a9d07a5950eb86463
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 375ff6789f7541ad819038f209fce219
- **7.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a32524327fa491e9ae5bd7b1b8c1708
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "s"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: a425c65407e549a99de3cf2e402734ae
- **7.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ff5820629a448d6ac4f32404fda86e0
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 82ca6888f1d54563ba3b13a67a7e2fc7
- **8.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9a62f524e5146699aedac4aa5186f88
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "w"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: 6e0b36054b574a0cac60c9f41c1e13a1
- **8.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ae31421ff5ac4c4bb8d7b4d7740e8c74
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a3501720e29749fc8ece05c3ed650a52
- **8.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: facf1b82fbbd4f08bb0a4912b7547cb2
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: e2041e6334ac45e2bc6164fcf3c7a95d
- **8.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a42ee4e4e84745a69103c6b6bf4d6133
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7fa9461690754679898477eae276d374
- **8.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6d6f0f4414945f08173f65ca97007ca
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "s"]}, {"buttons": [], "duration_ms": 0; visual=unclear; refs: d01e83e25b8345edaca3c10c3db0ac6c
- **9.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cb349440b16c46c4892d550daa669a09
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76422a76f55848859d3d14cea5be9cbe
- **9.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 43c16d76415c46f8b33180675bf9012b
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "w"]}, {"buttons": [], "duration_ms": 0; visual=unclear; refs: 2dcd226f072149b5a46de7c94a6540c8
- **9.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c537dc98037c401b892b1fafe301956e
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 15cb0eedee804446ac09b7cd76d38bd9
- **9.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 93ee7c38f11b485dbbe4381bf03ee486
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp", "a"]}, {"buttons": [], "duration_ms": 0, "; visual=unclear; refs: f3a05ee149ed4a8ba60946e91c4aeff2
- **9.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6cef71b0abcc40e3bab90fa0784752c4
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2ad8d5f103446e9beada3ae4c84931c
- **10.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0c27b70b88042d28efbc48900d2e8de
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp", "d"]}, {"buttons": [], "duration_ms": 0, "; visual=unclear; refs: f5d5853ba3a2426bb75d723da1be8f76
- **10.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4db46c1c7d1a42a39defecf93eb1852e
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 481acbcb15604ae3a7264dbc3fcaf0c9
- **10.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e901b15eea56466ea4c2751d6d51ae79
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a", "s"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: e2193efa6f9c47728359d99893202d69
- **10.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fad789188a7a4336b01b4a55e419674e
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b18382fa7b24f8f9b497df00b1b0a7a
- **10.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4018a2a86b5d4303aeea5a24c011c284
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["a", "w"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: a9ba356d7166450393ba214f87041d9c
- **11.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3414449c44794413bbffd97e64a96929
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 455b1ea387754018b287a62d3d8d8336
- **11.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fed636e379f34f45b723cc4432456c4e
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d", "s"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: fe37625106a14622a7c6b62b0a95fb7f
- **11.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 91d39a73d0644c16b17c0a817a3ee98a
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:228; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f67a8a2dea944de182c6ed1ab685efa9
- **11.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dfcfa817eb874e65800c8bfb7266dde6
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["d", "w"]}, {"buttons": [], "duration_ms": 0, "keys":; visual=unclear; refs: ae1786211f7645b8ae94968829a8e762
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c65cd9be67984d09ac59184afd7fd40f
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e2e8f82740364fa68f8bcb769d5ac2b9
- **12.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a892e6d493a24f77bbada376c49e6438
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:240; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 200, "y2": 200}, "tool": "drag"}; visual=unclear; refs: 9c99b148c70645a9835adb8c70ced0ca
- **12.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 200}; refs: 6d162fe1c93b4e6e822808f273aa9cd5
- **12.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: a5a64b17219241258a787eba7de4057a
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:244; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 13.4s; refs: adcd5349a29141fea7f5ad74639e6537, 676fd433737643249f169d9d8ddc24e2, 751eb53f0baa4be2b95d2d184da7a07b, +4 trace refs
- **12.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a8269eed74104bd1a2503c1effa11454
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:272; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 400, "y2": 400}, "tool": "drag"}; visual=unclear; refs: b5df40424b1d471fbb1f449c2bcd1530
- **13.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 400}; refs: 4d4e78f231e54adea2ee3b408e72b8c2
- **13.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 469eb6260fa84651ba61104631f3bd50
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:276; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 15.0s; refs: 1c26b853f6174634833486047beff6cb, fb111a946375457da4e6d366814e938d, bf71c6ea908c4c27a13d32deafb4eb71, +4 trace refs
- **14.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3cffc4d7a00489faf7cb6031b1c1d76
- **15.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:304; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 600, "y2": 600}, "tool": "drag"}; visual=unclear; refs: eeba8f8d2b2441c491ba22b8a3f42f6b
- **15.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 600}; refs: 03cbd6677d004d9aa2d14c087122d2a2
- **15.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 3e0c3eccafc24a6ca5b8268a79be5923
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:308; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 16.6s; refs: 7d6aa52907364a9eaa417b1bac252d51, fb27ec471e064e3286d05e2532d7c1d2, b2e232361a0142ec9b0506864f26f073, +4 trace refs
- **15.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8b87603b518045c49f63f55177ac3350
- **16.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:336; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; refs: 705b4f1b1dcb43c799612e2e5e89ff78
- **17.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 625}; refs: 466f62b3ef3b441d8823c6b3c76f9e4c
- **17.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: d6f501eb46394a4fbb86b2be07bf8581
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:340; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 18.2s; refs: 05c633cce86f446ea1c2be1893250941, d566def250e749efbef0fe4640fcade3, b19d8792dc1441278ee106203c1608ab, +4 trace refs
- **17.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9315900413b44c79cb684c9ec47c79e
- **18.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:368; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 800, "y2": 800}, "tool": "drag"}; visual=unclear; refs: afe16793eeee4f6d8a8afc147a519956
- **18.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 800}; refs: 87806afeb5b844ecbedadddd262b6442
- **18.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: d8a7ca857f34442a918ed2e11cb5a6f1
- **18.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:372; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 6 times through 19.6s; refs: 9f9d390979ac4961ba20593df2107f9e, 1cf6b7e5832b4fecb45f79a5269daa03, 4270e8f0b83e4a019b88245aac8936a6, +3 trace refs
- **18.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0c5e70595b44799aa7d6f88f374cefe
- **20.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 536920d435674313a0f946beba9664bc
- **20.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7382245c0f1f4965b430e4fd50ee95fe
- **20.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc02d0d7080c4f73afcd70df2df573cc
- **21.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9fc28a13c9a1488ab2e83b3a5ad26fd9
- **21.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e3d8191d28ab44708d1914671f8fc1d6
- **21.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 803e01022a92485bad27f7197ca6f422
- **21.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b0e06973937b46ecb5ab60efa087a88c
- **21.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3134f86fdae4da9936401a8821062fd
- **22.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 509a447c0ecf447397b5aa1331d7fb41
- **22.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e14c30e2191d4a52b1fe02f02798ff38
- **22.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 798fbb2c6829478e86a83fe591cb3f8b
- **23.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 15044bf6edb04b86a7fded8bc1235704
- **23.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b96ab04589e248ca84bf7edfa0ebe8af
- **23.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7ce9226b4044e65a51204cbf31b9a54
- **23.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b826032ca2204a29bf46f084953cbf94
- **24.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d5dfc0e4ba8e412faddac050e3baaefc
- **24.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c407e651e7f44e7fbcb7b999e60eba64
- **24.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 44fa6df7d5134f2b9f8ad15deaee6957
- **24.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 37f435fc1a4d4ed7aa1032543372986c
- **24.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32ee58a213c34220b8cbe09fa91e6e89
- **25.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 794819a435f14939932ee8f8add272cd
- **25.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 90fe98ff2c284392b3be29a86c4feb68
- **25.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e06a2cc7e8d478baf2ed360ee2903c3
- **25.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 59645eee44b1479a864b29c0988a4468
- **26.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a7367f62ea66427c9552e8b866712a6c
- **26.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 23ad9f1d06944ea4aef03cd636a611b6
- **26.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2708335dcb624049b5288ca8fca9f88e
- **26.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4cea3025b8fe4479a2337cf6a4fc4352
- **27.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9a8bb9a477744eda5e24401dc0fa86a
- **27.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f8dc2479986e41ff95677d7627a9134b
- **27.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: e3bf24f2a9e34bd89aabcb4e0e88dea8
- **27.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: aaf8e48730c540ee95277143930d5f07
- **27.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a7bef5402414a06a3bf08d144db4d9b
- **28.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3932293b868949568e9410f6f72313b3
- **28.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6525318fc57454e98ae981927c729c5
- **28.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 789cbfdf6a014daab3cc5cc8e25e936c
- **29.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 03b44d11a44348aabbd1895210d90b29
- **29.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 30ac033a94ea487898fc74f28b6be1f6
- **29.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b0a999eed164900bda31d5a4ce5895e
- **29.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc7f853030934889b4d49337b9eced9f
- **30.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 965e1b59028049d19156f7fd93d70053
- **30.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b3e8051bab7e4af79de3091d9d4b31ac
- **30.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bac4954aca7645aab839e038e46257b0
- **30.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1ee2111de23044018071e4ad099965b4
- **30.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f60bf39944f4af782cdd6a72d4d32aa
- **31.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 69d4e17697d04ec3958f0d9a89de564c
- **31.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ba5d4b370c2b40f09ae0d75e1baca8e0
- **31.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3771ed449c364d08a0a8ce8da95b5848
- **31.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53c5dfec21f44a4eb2035beccf188b00
- **32.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47c4be262ca049f78bfacb69cfa4bd2b
- **32.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f669a82e822c48c1af9cfd069d13ee13
- **32.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fde4a4277d1c4486ba1567aad84c9bd5
- **32.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 540cf9581f4c44019dfec755a72e8aa4
- **32.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf6d9d4834694a2496fc362660ea0aef
- **32.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f00469c11d64c32b8458478a92fea43
- **32.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fb36da2f5e3e47d69b8a097cd67c4d5a
- **33.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 575ff171c3c146e2baa1775da11dbc62
- **33.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f9cc1216db3d4c3bbf194ea92e9a12b3
- **33.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cf60fd5c38c246e7909a6d69191b0738
- **33.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: e9cd204fb18c4136938723c50ecb7e3e
- **34.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d6aabd8ca28e4b48988f8f7675166cab
- **34.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4cee9316c44c4997a57a44bc486db3ba
- **34.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f99605ac541e481bb99f38ab7a849e5a
- **35.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 51c1c387fcf143c08a29046bf68600ba
- **35.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4662d00da7a04cd394002f87356e7209
- **35.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: acd163e86b1145249c32ea7c9fbeceab
- **35.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 648b0b0b5710464fb7929a08ea285b93
- **35.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 83ab37f9b805495fb3058142d67d4a08
- **36.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 5548de4b8cde4e4584b84ff06f645b85
- **36.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c7220f354ef4460e9b33463c513a284a
- **36.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 451e0a330676458185d433e3386942dc
- **36.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef4b595328f14027a682d24387bb40dd
- **37.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e0af7a8532c944b390ecce0415f10f8e
- **37.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ebad185dadaf4e698fedf12c2138cca0
- **37.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f01c683cf28143f49546139a0ce06e05
- **37.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a5bf136ef6604916bc9de04eef159f3a
- **38.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d6607e0e2632491abfca6b293b3d4c98
- **38.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f7fcb20e83c64807ba745a9deb5ed88b
- **38.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 3e4f9321eba34513970556b921b57e68
- **38.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 58035505790147718257c467ea2ba568
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2293966f84cd4498bc12e5b15ae5c1c8
- **39.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dff7b49644f3487783dffda10eec4bc9
- **39.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c21924662b73412cb976640699169e69
- **39.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c0105b8c33804326ad016ed4b5ff2f81
- **40.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fadc75c2c5bb47c59655505ccd5dde56
- **40.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: efbd9f6ac8dc4477b57cd448f32840e7
- **40.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f753dc8749834f59bf801ba240b5da12
- **40.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8bf81fd213e54c72b343ab672eaa35e2
- **41.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 37bed986e153481592c88001325ece57
- **41.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: dc0e28a951f34e8b912a84398c053fe2
- **41.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6ea526e1c3d94ef589c2537b99f8554e
- **41.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5d44044dd2d843b8977ece89eedec3d4
- **41.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b1a1697b1414b2a85b2baa68728680c
- **42.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 808c094acd084ab3871248d2682ccfb0
- **42.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bc2bc154edf34e87af5ccaa9497d4c6f
- **42.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 08a1c94af7a04b1bb856ed3117c49837
- **42.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6f6492a930af49ef96a9874e8b6d9346
- **43.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a7b232588b14cee86065363c559f665
- **43.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 2ac5f99c4660496ea69d4d2a73768cc7
- **43.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0028028bdfa54c08897abe857bc65ff7
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cad8bc9ca3d8449886e8e9a1514ff1f0
- **44.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f9fa8a6cb8a4e94a560d937110a5bef
- **44.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 76d128b777c044889f4299704cc7d5ed
- **44.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 34bc42cf8ce44d10a79542584ef5ffc9
- **44.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5644cb5de8a6481fba538341dc89ef30
- **44.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03b44a0f161745ef823facfbdc27b279
- **45.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 984ef5b2926844c4ad94155e78712d7e
- **45.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fb961f9986e74aa18d38574c559e5c36
- **45.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5d8df12c60c742ce994992d735974176
- **46.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 57ced08d02c74037b07bc6da89e15ce1
- **46.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fbc0a3ac591c4ea6b51d70c846c59996
- **46.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f304feaff90543a781c2e879fd13d718
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 966ad56ac7ce416e953b6f69f21c96da
- **47.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 16959ab07daf4ae691777621c10caef4
- **47.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e2cf9e4d38dc46ce980e83a9ce51549a
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc80ce230f6c447eb187adfb0754f34a
- **47.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 14f7f922437f483cb4385502eca46597
- **47.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d32ba3ea1dae4fe08c02124e13ccc157
- **48.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1ad7109624cd4429a798f0b5fe291eec
- **48.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d091fa0ecdb148d38499d8e4018143e9
- **48.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: edc800767b8a41a3bd980cf91b6578aa
- **48.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 656114585d79488c92a4685dd87e93d2
- **49.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8c6b561d0534e61a3274d480c8efd62
- **49.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 28415eac330a4e2f91cd7c62396557a7
- **49.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7641d01910c64fe8810be6c0211b5abc
- **49.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56e1255fc5df4c7e81238746937c84c9
- **50.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f5b9b02d232d41d292fc3c6748379849
- **50.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41e8f0f5f1314130a3c3a55e65d7db59
- **50.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 4073f736d83c43afb3ec9cf3d32f2539
- **50.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9f8c6ad2352b48f082f66bc4c9183b8d
- **50.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7049b01533b9480ebac1a589c028bcc8
- **51.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b2c84fac72141b1991b339a75f60403
- **51.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c7ce252bf6645cdadfbf74009d8fdcd
- **51.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cb8a1e244a8a49a89d312471cb29805a
- **52.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 502c159679294d0188b28f99f630ba83
- **52.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b9841aed5e1243dfb78d16391bf32eec
- **52.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f08d6e26f3994972afecb8f9a9c728e7
- **52.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b1eac41f0daf45248ad20b9980e3bd65
- **53.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2a812fc5a5ca44969eddeb0dc268b47b
- **53.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 36b9babb18af4202814c34aea20a74e6
- **53.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1dc8b9e570624e7f9f69ba4237b241ea
- **53.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae7c44772dd5423c80e506989d2029e7
- **53.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d16f4850cff840b69779bba98388bd9f
- **54.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 6ba9cde8f13c42bbac8fbfc38c736104
- **54.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0b68c0b95b99403fa40c30e7e31a5a47
- **54.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e7fcc09ba324ed084be9bc77243da3b
- **54.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f5715331808849308f7bb4b8243bcb8e
- **55.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0141bcaab1674d58bf8b827d2c60bc77
- **55.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: ac4564f9fa0c4f00a9f763551f923da3
- **55.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1f9079c32eb54d168fc010d42283eebd
- **55.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 19a2620db56a48f8ba059c93eb04f3c9
- **56.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: df5ecdc63afb47b89cb112ce3f52f855
- **56.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bfc5d54a60ba428abcfe88bc95b42f64
- **56.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b4357b0e88094dfda337b79a9ad294dc
- **56.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5e3c60dfb9234375be377d7c4cc55a58
- **56.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: daf408d6cde74f6aaf0daf43b1c2125b
- **57.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8bbb145605f14ac58e568d5d2e264dc8
- **57.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2110a1890b744734a87925bfb17387d0
- **57.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 18d87c0582d54aa494178656673e6831
- **58.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3d6ff4d2f06e4972866445aefc838652
- **58.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1aa9c72fdbd749418bb5091daab521c2
- **58.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7e070af30dbc4b0ab70933325c3d3ac5
- **58.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 832cb9cce8c34ee5aa952a9380f3b406
- **59.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 66c9beb4ee48450fb02ea904af8d9cd1
- **59.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c5f486609178438f992729f9e52fc3d0
- **59.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d1e94cd8ddeb4a61a044157a2817a98c
- **59.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: add0755a495b480b9d0ec7f9b27cf4a4
- **59.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bcb86b87ff404bddbcfdb28af178936a
- **60.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: e62a8ed26d024c21ad618dbee9e5c4c6
- **60.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b0e5d8a8fe434c83b2782d31ccea5ffa
- **60.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 239674a7b27a4e35b834daa97a5df13d
- **60.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eb2563eaa7e84530a9c0d80a215cb748
- **61.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e966f3cb79c4337b0ba7317b4d87fe4
- **61.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2bc912686f9a4e95b19b4a74b4bcc5ed
- **61.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3aea57a003e149629aae8115fe462934
- **61.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 918a6da000aa4150b1a90ecfb9877d93
- **62.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c31cf4da902e44b283b51f4e56b035e4
- **62.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d67bb5b3d1e143a082f6d0f2123dd999
- **62.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c06c28ff3ddd4e58a0b000bf797074ef
- **62.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f208bdcc24824c528489440b66ce8d87
- **62.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 84d1aa8ffb1142a2971fe9efec5cdf74
- **63.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1250be9c2726484684e8dbdc72da4c40
- **63.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 708e879b13284cf09320e273a74c85a4
- **63.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4773fd1653d548feb42765be96c27a52
- **63.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6436500d72d2451b812aafe851253a16
- **63.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 574beae878d24c9596240cb8350b41fa
- **63.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a7ad82f0f0844308a78f759106f42fb
- **64.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1c98e8ce849456c9ac0fe87e207ecb4
- **64.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 1efef7a86a9843d085bde1f0b974f415
- **64.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 863d00ce59c043459401b26dd2719f0c
- **64.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4587105b79c49a899b0799adb0904f7
- **65.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 389a8cbf5ff242ce958c172313de2e19
- **65.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16396fc0673545e8a6a513940ccc1669
- **65.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8a603ce29d8d496195bdeaa2cbad7019
- **66.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b5740f434d38401691718a5efae47bd1
- **66.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0fdc640eed04b819f703a4305c0cf9a
- **66.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7aa9d9f89d4e4d5d9d0e7be418098f69
- **66.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f9cb3e7de7ee4f5da29b49655dc822da
- **67.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 26e163f6d6284aaea637b5f861f832d5
- **67.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fc37a95552c2488f8a30269baf17aa15
- **67.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72ca9dd4635e4b50ab196ae09f2802c6
- **67.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7dd7568b57f1453ca8d406f839204d88
- **67.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 939f4f93e754468693e70ce5b301af08
- **68.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 45aaa1108b1244df88db1ddd5c748a3f
- **68.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8ff32cce02524824aa767c6aa0d23a14
- **68.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 639769c6844142378e2c1f4b8d0e53a8
- **68.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 578348bf4a584eb392d38c275f60239c
- **69.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 54df7a68975c4ec5935a6def6ca369ea
- **69.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 831577001e0c47ecb94b452619820428
- **69.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 57f972009a274b0aa977181b62afc353
- **69.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b9affb6395bd4297976e55abf5a245c6
- **70.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34711597d1a24bc0929e0a7fa0468415
- **70.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5932cca1785a453490ba9cef16016b36
- **70.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: cbdf574933664d9bb49368827abe6947
- **70.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a5d63f8119aa4dc98d73e92c6cde3e79
- **70.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28b28f111ba94005bd617f34b9e234ca
- **71.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d95aa95da5794e5e9c2b6651f730a568
- **71.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34da329fd5904a99b922fd5ecff54451
- **71.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 794990afed674f90b00d00bb0f7f727f
- **72.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 46101b6bc6824e7ea864991154c9eab8
- **72.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c1b0466c88f4c44a8b1216cc4f82395
- **72.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc9c03b6648b4b0c96dbb3261797bcb6
- **72.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 049125e93a47492ebe11195becbad1a1
- **73.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bb500cbac5914ecc96c84dd2c564a24b
- **73.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7fd1baf9d5214c13af6f1dbd8020cd18
- **73.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b8fa5ebab6044f78ac53021939e13204
- **73.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 379d9fb1539547bf903d5fa7c2577418
- **73.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a462d55cd7ec49f5979772fc240e7b4d
- **74.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 7a736bb5fb334ef3aa5b32ffbd8705b7
- **74.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6304a5abfb034181822135abfeaed0b0
- **74.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 929bc639f559423f9cab4446252d3804
- **74.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9393315009964b368d4bef09684f6a33
- **75.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0bd2d4ea61ec461096b76bb996cb22e4
- **75.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 531fd3f9d31a42598df6c86b144c6b47
- **75.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3f190320773743c9b908014eef3e5eed
- **75.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5eadc0728b454d6993c7f69c505503d4
- **76.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b91c957f922499a99e9da647472b7ac
- **76.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be40a5eeb7b846b69d1ae8289749bac5
- **76.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1229db0b13e04b01b317f151f4b3afad
- **76.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8cb87523d9794781a888bf5c0d98f25d
- **76.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4d11509541241d6a92e7410250d1c38
- **77.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b2f95de323474f0bb99e5c15e8d5fec9
- **77.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1dea735497f748f7958ed27734666b6b
- **77.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: e7a8651c20a647beb5de36936ac1e738
- **78.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8c8ee588c5314a62a536dfff61b1eaa5
- **78.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce3f4065452d4986aac149bcf023aea9
- **78.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f662104f89714150bc1b9bea44e37c82
- **78.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 387c9f60e70a48078d9ebef1670f1b79
- **79.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 799b17c427eb4d6fb76d18643c6b6730
- **79.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 51009ad363aa44e895b1acb3825e699d
- **79.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62b74cbb7c8541d99871116f1c302c1d
- **79.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a282af854834d67b93c1193cd659289
- **79.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34225df6d0e74fbfab64ac6075f291db
- **80.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 600c7cf833164410806eb8beb79f2d25
- **80.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6b16c48a10924db1b3a2b55ca7f99d65
- **80.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 741e849da38f42808296326876383d72
- **81.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e7c66d428d84467d98a2df532f635927
- **81.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc24397c5a104c9fb75adf6ce1630cf2
- **83.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1672; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 87db5b45e6a445309bf05af491fb1f78
- **83.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f5d37b0f8a014667b72fffd40a3d4500
- **83.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 15c582df9bd04971b4f38e998f6f2f07
- **84.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1684; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: c5772bc7db0341d69f68ec8fff5e92be
- **84.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: 22b39a0c5c654fa8984315c9198d20a9
- **84.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 2b48ba1bd1b44d87b3554e124d7990bd
- **84.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1688; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 85.2s; refs: 674ebe709641432d9668d81269ab149c, df239214a75d423187f1da8339d57499, 1dba64d5abe94c288f397153faa5e4cb
- **84.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e697a546269a438ba03e110c23ffbd74
- **85.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1708; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 91702b15d5c947649bbdd3276662a677
- **85.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 27516dc3237a4a8096a7ad3a729cc3bb
- **85.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 569c96609b2942dea9870661d5ad2606
- **85.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e52e88e6d2494ed6bb2e64287b360f44
- **85.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77499b84424f467e9724c45b578a30ec
- **85.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b02c29beaf634cefb266a51c71df60f9
- **86.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 13e0f5d8b6fd4e7695c87f6701267faf
- **86.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47696a99f7994060a1b72476437dbf84
- **86.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 50f2b761c6ab446a8974b3aefb85eab3
- **86.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1724; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 584d2e82d2e34e2fb24b6623cf833931
- **86.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1863a50083844fe92528aeaec30af5e
- **86.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a399cbc95dc4a65bf48db036484715f
- **86.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f978c66dde34356989d561f0e0b10a6
- **86.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1732; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 48bec5f588384afead8cbe62f6320bd9
- **86.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 08e0461d7331472d922d4db0d829c421
- **86.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 182976e34ccb451da30a2ef31a929fb6
- **87.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee8465cadd634e529afc24387cb10384
- **87.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1740; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3aa01d2a591d45af8f9a71db71a482c2
- **87.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 06e485a6b51b4d16a52757e9d8f23ed3
- **87.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 23d70e798f0941d0aab7f5047e2d9095
- **87.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ed3a9d32a862439fa6155965ea2bfd29
- **87.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9917851a3a35421da1e029114f885f88
- **87.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ddaf2b7d0cb44a389a82423a5447b62
- **87.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0b44ca84ecdb485ba0171e5c23bdf0c0
- **87.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 652ed4c28dda499598fea3bcf284e139
- **87.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1756; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e952e569f29344e4962c74885db311ee
- **88.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d13fd4bc608d4711904a0da3aa932ce1
- **88.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 82857ea7f7ae4691848e68c0ebf2fe3b
- **88.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74f16171313d4676b08843351d255d26
- **88.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1764; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9b4f439b1c7b48ac8a53d8218c42f021
- **88.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e11b03b82b7f4412b85b219c3a4252b2
- **88.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5bc6f79caabc4faa9ba80bac5025c05b
- **88.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9440c6f517fd4b9899c99b50c329066c
- **88.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f27aa99e9dd14aa583aad106ad5f0e51
- **88.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17f76ad03a7642b7ac673b2ab297332c
- **88.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 835d0d308ec34709a1c89e9e667f1e3d
- **89.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 21de6b9257c24feaa69e39d9ef22fae9
- **89.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1780; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a2d0d859db074e61840071157f4ad7d2
- **89.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40900e3fd7384763807449027738d212
- **89.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d831ff2dc2e846888328f16ff0c4d4d2
- **89.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a57a0e710c674bfea60a7c11125506ac
- **89.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1788; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8ed219d8290246c2bd0e48a3147120ca
- **89.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 598dd6526c79440cb49ecf5c4eb24390
- **89.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1ac9bb10cec74a8882c3bc73506d9069
- **89.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 192cec880d2b4a8394d56883d83fc1cf
- **89.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1796; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a49bf3c92dd048c5b48dde1fd79ea251
- **90.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3538c9421594ca49402455d3e870fb0
- **90.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31e7cccbee5e409481a085c9d6a2bdfe
- **90.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 63b790c663bb4db8b96280a3a1c2b944
- **90.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1804; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8dcf3ecda3ba4d46a6c6403ca5f229e3
- **90.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1760566a04c94bffa8e93a13adbbe3fc
- **90.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bff3a70eb3e34e7dbd92ed344d54de1f
- **90.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a9adee0e0b24b6e99a032272ffcd470
- **90.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8dab78dd8e794f7ea3ea688846c163f0
- **90.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 846e1892bbbe4092a78a2a210833cf72
- **90.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c2e97b587be14e019b55130522ea8d57
- **91.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1439216ae6d437fa511c7549598a4d2
- **91.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1820; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 41773018096e44688d89ab9946c87c98
- **91.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d31422349f3c4cdbb093de62c98c32ef
- **91.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dda2a1a202b947fcaf9dcc994e3d4357
- **91.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e32cb2407980430c9ac11c6cd7bb5530
- **91.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1828; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4a4031b2865143269b5abae9f8a93a64
- **91.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81ec3337ceaf45a3a71bb94b7a8bc3f1
- **91.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa276f72ba5d4675ad4bf03d880c528f
- **91.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 386d95938c054ff88d61f1d54dfdc563
- **91.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2320b774cd024c4184cabe9a7e27ead6
- **92.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17fbc765fe4141f2856c7df36f793c96
- **92.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b5ec1f744284c3b8b2e405df98fb0ca
- **92.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91d6051a75eb4a2ca2ca4ff3d2f0a7b9
- **92.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6f8f76c7c816488aae51c32fa3d761d2
- **92.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 353b9684ed7a46df95cf0362a7eb8db7
- **92.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2bafd6f9713649f6a3c74a415093d679
- **92.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1bad5880565b4f25a25559b7a9666d2d
- **92.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6c0a89993f4e4b8182a16df4533f4832
- **92.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e42c61b6f49d4002acceca419504fed1
- **92.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 23adc803b4c7430d9a0a7624c7c3dfb3
- **93.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 127d34716adf478d9978741dc6c18f0c
- **93.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1860; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 109ccb822ebf409ab967180bc538d6f7
- **93.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b15fbd698af04c26bdb5a956dee86765
- **93.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: efe6025eee0f4a0f82676c067ac6a2ec
- **93.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e21eb0b9238445bb965735d1c5298e5
- **93.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1d6eb163224e48ad8022c5e29f5fc3c9
- **93.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7a65dfaadea4f148213911446ecf8e3
- **93.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9356e7a69edc4c7881bedfd18c1b3115
- **93.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 67af47ad0aa143348330db18416ea401
- **93.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1876; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 055b76986d23499293c39d39f0cbc1d9
- **94.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94617d1c6c434ad9a18edf530115e6f2
- **94.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fdb068c03c5b4269b22431ae352f79a7
- **94.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e08f22aef27b44d39bb4074bc05f5cc8
- **94.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1884; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 00b324ec27e6494192b3d16cfa487336
- **94.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7313f002036f41839b1c0daa76250ff9
- **94.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f52cfec0f18843f9aa376eef5338e6fe
- **94.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: afe3ff5de93c4adbbdd9515b8460788a
- **94.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1892; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f9ceffa47e7546dba57ee77bce8a905b
- **94.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b366550759fa45c6be092b4806f8e61b
- **94.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 41963c400d8340c4898e860b7326d2de
- **95.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 835df64e371a4629a1b4f84b76c38872
- **95.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1900; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4c5dc555c58b4842939abe7ae76adc50
- **95.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee3673ec5aec4f738157564a8eddb069
- **95.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f9e4b2df82664af781250caf4d05bce4
- **95.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de9708633d32432fbc9eb8b547cde6a6
- **95.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1908; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0823bb831b9c4627ad25916a68fdc39c
- **95.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1cbbbba12e02487c823e2968ace51f25
- **95.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eb5afba9b25f4f3a841bdd70e9cc8cee
- **95.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 759940c3c4be46548c5acc3c10194110
- **95.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1916; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 67dc4dc74abf4661b18f7772aebd83b5
- **96.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 412dc4d35a914799a0b93d17e174dea6
- **96.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c785f37102fa424f922e76b1436d9ce7
- **96.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a4a0699bee0440186337d14bc10d74d
- **96.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1924; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4aaa0af1e6c446e6847c20c19df6957a
- **96.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a09ad3377b074b52b7172fb389f76c50
- **96.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 96a0fb666ed84de7ad223a746e2364d8
- **96.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6221fbf34734c93b658d1aafabf8e9c
- **96.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1932; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 725b0722914a43629cf329974f67f863
- **96.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bbbbf040c9a741b1a329d39beeb93a4e
- **96.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e085ca59d884acca15d7a0cf30ee0ed
- **97.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9eaadae1909c461c86dd447ba45b38ab
- **97.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1940; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 863423547f56427e8d226ed228066cc8
- **97.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c725aa947d0a49348fb0d93e7f797eed
- **97.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 030f346fb6544bc9a228240e94383d02
- **97.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f269f979bd0e4596a76123cd86c6f30b
- **97.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1948; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6dbe9c9cbf61461a977faae8967f1fe2
- **97.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f47d678b37ac413591fce077486f425b
- **97.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71f171e89cd247eba7687bd217f65243
- **97.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 398f8d58f189436a8c102b1c0e0e3c50
- **97.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1956; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0c6dea2ccd5448ee88fbd5b506c8616f
- **98.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68cd3527cfca4652ac80a8711eb0b349
- **98.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9de0d1e296414ce0845d97d9336ce705
- **98.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1eaf618e3d31494e8a5b4b8396606ab9
- **98.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 92146695baad451d95c14fe7099ffa23
- **98.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62f3eff7e73f4897823763488620239c
- **98.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9ad1cb4714c4f31818ef90a8ac77b66
- **98.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 266de8d670604ec2a5cb12b5b79d7c0f
- **98.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1bbbd7b635de4c23ab3c40ecf39a4efc
- **98.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 709f88189e83435ab615651606041d70
- **98.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb0be790651c471ea274bcf456c4f240
- **99.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2079f46124a41d7868d125540b84965
- **99.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1980; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9d044c98765e48bba77dbc0405c28998
- **99.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f2c33a004d074e2faa73841d3a9de4b3
- **99.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 273989d157b74972aa76366a3f311ed2
- **99.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6bafa81246c40258ff66bed182b8641
- **99.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1988; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d07a1cfefd2846df92293b69368b76dd
- **99.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e65e7876130a45b59ae016761ae5298b
- **99.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e57fb530bf04482a8c7256ca8264d5ea
- **99.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1b943087943492883338840cd6eeb1f
- **99.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:1996; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2601a43a16d64bb69048f2cb25e74809
- **100.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54d22596da8f4c8794261b1f16bec82b
- **100.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5043f7b23cfb4c018babd721b59cb6c0
- **100.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eb9d911fca504f49b197e572fd8ff4e7
- **100.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2004; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: bbfd574906694592b4d8102ca8239acd
- **100.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b4bdb7ca9a85470f97fa2a283627c131
- **100.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 813e7af288bb44a082074d3b618104b0
- **100.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f28b4fcbe5b34415b65ab91999df7f1b
- **100.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2012; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b724d2501a164314b0ec3010e6495599
- **100.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4dc7e634e89e46db8e6e2024c854ebda
- **100.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc13c79c39434d30a5440ef5eed3a614
- **101.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 957ed54dbad44052b694adc553862673
- **101.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2020; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3e66ae17b40143039fc7cc44708c7d78
- **101.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bf07097c09ed40e2bdbdc65af8cc352e
- **101.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ccc1badc7764419b303d638c7c8e6cd
- **101.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2cbd7a4c0df44102981a1715186f2b6d
- **101.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2028; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c7b4e106ebc94589a50a96066779f48e
- **101.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa8c66dde53e45999441d73886a65d90
- **101.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6c6a31bef324d0989e9b47047148471
- **101.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa1aacc9c3e54828bb33f037c1ee5f83
- **101.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2036; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f16bd717d4ae49609d53be3eab990be1
- **102.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 24dfdaeba0cc4217a4906d8f915300a1
- **102.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0be818903ed444bcb905404268064100
- **102.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a209bcd14094ef69f70f7ba14f21f45
- **102.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2044; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: df120428be7e41388638792df3b7bce8
- **102.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 383ff883aa7145bdaa732dadc5c7712f
- **102.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b295b8e151c3415da46e597a2a91261f
- **102.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd948625a08b4dc5b623a14e0d443b14
- **102.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2052; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 780f9a896b394cf7ad854f1634ca20b8
- **102.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2f0ef3a0b6c42aab55d699cde9a751e
- **102.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: afede23521e74f3a899729059bcb8358
- **103.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a8439cb2e334c6891c7bbfbab1af378
- **103.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2060; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 63569982771d426384b7283f29120fbb
- **103.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 132393b8c2604318be2adb375bc62883
- **103.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 73e5cd751df249b89a774b67ac99e324
- **103.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be11c5cd46124ad0b043943457a97ba9
- **103.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2068; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: dbe14145af3d48d0958d3ef83af23aac
- **103.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a1c40151c8bf421e826b3090205fe1aa
- **103.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae69fe4df5a341d1941b75b19eb4a5e4
- **103.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 456769d82b764dd4b6796baf95586297
- **103.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2076; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 27fd0fb8f0084795a493431ca8ef9ad0
- **104.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a04f74d0dc524e838f619db425110065
- **104.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca551626f1444eef9e1c93304bc51529
- **104.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 576b76bf1d81433f92776d910b6dbb6e
- **104.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2084; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cc80e6306fe640d4af43ceb9d8c2e3a1
- **104.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a60d0d1655b49b1a010de3fe3354937
- **104.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba7ce2407d5342c282ace242246b303c
- **104.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a35c77b35be4ff187b8a765a8b8c843
- **104.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2092; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9d873a9aba5b472fb47f6912489c64b1
- **104.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5127279c8c2741dbadb9262023447a34
- **104.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e22bf1e80a34bed99b68c0c496bc238
- **105.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 756659fd8b41490da28fa6606ddc7bc1
- **105.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a2767dfc1491400ba8728ea10ede8431
- **105.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5212ebd22f04446099b867d110db0dc9
- **105.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7b246d9af8ba4f909657b450b2256dd1
- **105.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aaa908e20e154ebb8ded7bf6271eacf6
- **105.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2108; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 91e3013a19924ed28682b17a0528fab7
- **105.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa29e0261b5b41af9f73492bd99df80c
- **105.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9fdee00edc444a8681eb81037c766498
- **105.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3ef1947fafe46f1a8e0f1e1672565d2
- **105.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f22fd9a858ca40d09825f4fee75a5858
- **106.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a53f6c0b40dc49a99992f8312125c459
- **106.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5805a9ad81cc4a60a4dfa5048c80df97
- **106.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 389a12391f694d269fa32ee6fdfb3fa8
- **106.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2124; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5d109ee0357b409fbb7027661e7e05fb
- **106.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72f2dba7547d4035b0ed2571dbd3366f
- **106.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f4eed174e6c24210a90a9fb74bda3fd1
- **106.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c417f978318a44e7bf1b6280e0a7bc12
- **106.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2132; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ba67aeda29f049b383470038efff650a
- **106.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 00c8d42f11714beb8e9bbdecd36a7e69
- **106.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cadf575c0131425daa5439acb4625ebc
- **107.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f1a1ef143bca4ccdbd247fed11010afd
- **107.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2140; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2a5487c8f6854252a0108d58f1f8a60e
- **107.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 312f154628d5417593d5585c43e200d8
- **107.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cefd925883c34698aa4e464d0dd1fed2
- **107.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2cf7ff55db094a71927e830a06d772ab
- **107.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2148; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8bcb4f256f154307a89e082a80541a82
- **107.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82e755ef2a0b4050a63bf50816e9b8ab
- **107.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 556f3cbb5d3e4711b5d86d2e55841b4d
- **107.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 17d4d3bb32bb4d6c889ab7f05c1c0210
- **107.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2156; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 87510da729894cf4b7f673c91a622c5a
- **108.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 292baa5e00f7406d9551c535b0c70280
- **108.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a50873ec76834b28b0c4d68a318b1f25
- **108.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7c5a7b498cf94942879c840f1a8f19c2
- **108.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2164; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f8e52b22c4104b30a798f5582bfc7d18
- **108.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 077260b23b1249339308d67f304294cc
- **108.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9dd830fc0aac414d8f537f70532d617e
- **108.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0114e4dad92e4c9c8fdd5ab21efa66c0
- **108.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2172; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b553650004c344869b1ac230ec522604
- **108.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 257361e9d4e64346b0dce88fd54c93fb
- **108.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b335f5e5dd2c4205979ff6ed274218e8
- **109.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04c2bf64381e4ffbbc4a7a5c09c2dc98
- **109.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2180; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 51585ccb9bbd44b0bb9143b089c8ddf4
- **109.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 44baef9e144b4e1d9030deb50437a06e
- **109.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b4369c101fd4fae8940e495bcf92733
- **109.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5b045bb727af4b96b1804c615b76de14
- **109.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2188; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1eab99c0f7d246d1b9bec598c03db9d1
- **109.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed3316aa12184713bb453fc3b8341839
- **109.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7e90c19aab8c46b8a40a317ebe8b6123
- **109.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc7f3dc12c594eeab0fc54d4a9438bd1
- **109.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2196; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a068546285c245729f084de3beb37e80
- **110.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88efcafc82664bd6b1d4a977465d9655
- **110.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a5aefcec9ce4413838eb19fde6d7f0a
- **110.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 87fa75a92a37491e940dca430f87fba1
- **110.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2204; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7bb564eb0173439ea40d5933105848a6
- **110.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 478f743a65eb497dbf5848f419ea0ffe
- **110.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c8c60fe64f5649dc90b22301683939a3
- **110.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6522e5dcf14428da123c15ddeac71af
- **111.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 554eb052137745e8af400898932da9ac
- **111.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec07a8588aa24d43a784bc74d9f91897
- **111.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bbe28213a7134310aad88b66863bb80f
- **111.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 121fe54391ff43908d592bc40a824698
- **112.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: c19b432e7f8c403ca64fbe0aa9ac630e
- **112.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 69b1dee481714ef0a5f802f4db3126d9
- **112.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 977618cbe41b404ba9c199d0a533b6dd
- **112.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e05ab2273005409f883a5dd787a5260e
- **113.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 991081ad7990407fb27350bd0d59ea4a
- **113.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 008e440e1d404395b2bd5378b3f38a1f
- **113.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9e53a50e40214d369160ac11e4c7a74d
- **113.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 034c7a3c59f040528917598f6339555e
- **114.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: defb1a06a9d84f088e6b24588e5ff8f3
- **114.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc218aec63464c86a86f4032737f2ffa
- **114.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 22d07ae028c848e691412e3deb6763c2
- **114.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5b7331a5332341e282736d769c8889db
- **114.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6dc9965e228d48cb9d865d5f88cd142d
- **115.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 833378cfe895459e8611a12167c7915a
- **115.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 10510b06dfbe4af1a40f3627ba8281d4
- **115.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: ef4cefce66994966a4e6fd069a03a72a
- **116.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: af604dc8314b4e7c9edf8c74427fb16c
- **116.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2706754f852c4b3a8a8a933832229344
- **116.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e90adbfc3fe94e4789bde5b02debc6a8
- **116.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 99ce45f940744b2983f0577f3b0e48f0
- **117.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c7ac0290c8cf4be9959d4edde36dda74
- **117.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5401c648cbb4434ea5d7052cb49885dd
- **117.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d27f33079685403d82f50922b05ca52f
- **117.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1777a9daeb024a33868cdacc4bbb8a95
- **117.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d32f9d6dc4f41a29ed06c432985a556
- **118.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c923cd2102e3436c83309387a641f2a6
- **118.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ac746faaaaea422f9a821a30065aab18
- **118.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36ce1585244d451aab29075ddae04a3b
- **118.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 982501f192ec48bc8c62119bb431bf4b
- **119.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d4b007dc189d41e0b55393c848e52a72
- **119.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3a991dfb0441480e85e5a2b5a090958c
- **119.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c1d6b6fc92974e3aa48c4b87097eb9be
- **119.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69350da5458e4392a381c409595761ae
- **120.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: efc1d4dc8b1f40d485e70513236dc321
- **120.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0d0de45d216422b9f7cd8aa08a23968
- **120.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: d543c295dfed468aa8a60848228fd7ab
- **120.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bb7b5cbffab043a2a5a12c3b2bbc87fc
- **120.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a3a0e3ae1ae64bc3819225df241af24d
- **121.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e2712513208c4ded994927f42d142a71
- **121.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01538df3b1e14f8eb08fb0592d47e414
- **121.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 77ab3d8b787943faa93492b802030a94
- **122.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a6036284349243fe841c87c75fd07c0b
- **122.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f962fc7c2404fa8954d6f87dfb161a2
- **122.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8bcf66dda0be494e93b0448b9afe584c
- **122.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a8b9a7136b84aa9a11ec6a60d4720f8
- **123.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 18b8371a358243e48ca99c965129dbdc
- **123.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 61a68dbd6eb14b26a6e9bf3362dce355
- **123.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e537b29d3a8343dda1eb7bce53a70d01
- **123.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0848986ff4b64002ab45f74c4cf20a96
- **123.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d81414b001440a9bb3170044ac56d12
- **124.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 332ca9230d9d4e2686c77dc454f3a62b
- **124.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c5685b3b3d40428ab394cc1d93000ef4
- **124.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5eb822ab028448bbb27c44af290dfe05
- **124.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e73962e7e1ed4da0a2b3955016039822
- **125.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe33dd3df3dc432bb274940d27d6011b
- **125.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 345623f3f013465e9304c98f8dd15a95
- **125.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b4267a4c51c54a2799707951b2247b38
- **125.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e115f917266433db4ddda28f2859333
- **126.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fb434b2c171247a9ab7a79a312d1b20b
- **126.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6efb39d4a62646caae716f4374cf55f0
- **126.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 269007ad177746deae1ee3f0ad843739
- **126.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 22dcc091859a49bb97ad5ced8b0a84a6
- **126.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 312062ec63b44d9c99e598e5a7c9eac1
- **127.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 430804d9fb24417fb491f994ecf5c0b9
- **127.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a99eaf80f28a458b9226f887ce44df39
- **127.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 51cb0a2010804b3a8f0a5d3c935d1152
- **128.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b4a451836b0244e1941c60cd4cdb3a54
- **128.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a870ca846b94ef6a76d56639d13c9b5
- **128.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63da396cba324f8cb9df7411602ea5f0
- **128.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5aa005ce52cb4345a45e2d7e52dee6a4
- **129.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: a36eb179a12648519a3c685c022a06d7
- **129.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2e54a4ceca944a17b3bedf787afc5e68
- **129.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 326c85afab094fc7971ea9832aa46d08
- **129.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7842a569b8944cf18682cb6b0c3121ec
- **129.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e733507353c046cea607696baf26ae8e
- **130.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f9d973ea00fa4e4388aa94651dd982b3
- **130.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 81c2bc98f8424748b04dadc1b16ec55b
- **130.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dedd4b109b0d4019a2395037c84b7c9f
- **130.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c6b7ac29bcf4a4fa3106adc1144e674
- **131.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f83a56d47c14113833e43ebbf07655a
- **131.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: de18bc1378cc4967a415e49c8408320b
- **131.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2f9666185fa3475da49aab38ee657efa
- **131.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b87de428d0f54dac998ed39a87d38e68
- **132.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8765197958314a76a5f73eacafa9356c
- **132.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c58e044385914c32a61e84efdf2152a8
- **132.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 27d49e9e095b43afbf2c59840d475bc1
- **132.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0c9b85195c484124b026a248807c65ec
- **132.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 621388d8e1ed42939636d6a8f096ba84
- **133.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6582b269c6b34c96be32a26e4ece046e
- **133.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3cc2e46abfa41098ca283ee91328c2e
- **133.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5e8d492b3c4342b29711e7d07315cf2c
- **134.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ca10cb6e9e234804ae4c3fdb62c460e3
- **134.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56ca0c72d0f1424ea127d790b8d170a0
- **134.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9003220d69ae43e1bac349f98cfd1092
- **134.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de3f790ce30947f5a83046d57c5b3003
- **135.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 8085d7a98d244aaa8c0148bd760e0588
- **135.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2de9f2784e6b4f3fa3521a3f05e834fe
- **135.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 389aa28538a14f55977fa272342c6eb6
- **135.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b0f3ad44723414ba9064880b40f1a42
- **135.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f31f3be0e68142bca380672a67bc8954
- **136.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 288f068969104bf3943a2a18d19ac100
- **136.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f0bc8c7b370f412eab9e804a7059a20e
- **136.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4709d64d60cc419b83fbf5c0fed36314
- **136.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bedf947da9884f8b9e6c7bc17d9933a1
- **137.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b65dba1d7c914e54af3dbfd114e548d9
- **137.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 3a6b557ea76b482f9487a3d78970daee
- **137.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 75b00c96ee65413ba53103532edcb926
- **137.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2487ea74d1884ec09ea57c021b4b0d0c
- **138.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3ed7124db784df3beebc6717bdeac59
- **138.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ec59d443b404f35913dfde4ed1c4550
- **138.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: d97548449016458eb4f9a98e1d107fba
- **138.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 125b61d0ae234200a999ba5d22d656fe
- **138.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eabaeabefc104ae991dc9bca0297f4e3
- **139.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 74b5b76426bc4233b65d4f438abc35af
- **139.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3519a7a0aad40afa18168c264aa4ebf
- **139.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3ff3836744ae49a28fc823ebbcfc390e
- **140.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1783a7fbe7db42269da53aa56d1e3e1c
- **140.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f24e6375553d4a7eb267aecbc0c6ddea
- **140.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b0b9f736b7346ea96435d5cd9593de0
- **140.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e0029bb42b6242eab3c01ea122d420ef
- **141.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8ef1e0498334479c91a184eee9e6f74d
- **141.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ccc37ef1b05842b5b96a1ed3966b9a3f
- **141.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63b1fcc91f8a4a34917e87d2d438743a
- **141.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ab14b74bef542beb4f630f023f7d89e
- **142.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 864681bf919c46b4af06d1bed30e801f
- **142.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2848; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a278a726951d4152b77737ad28fd2dd3
- **142.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 82fab189c4054b949692bcccad8078e1
- **142.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b37c63d4625c4b9fa2566f4c0c1be1d6
- **143.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 52622cfd8755402aa88ed338411f91b5
- **143.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64d99aafb3844c97b57514b907846404
- **143.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2872; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 415f343dbf824af3b5d3c70e974f583d
- **143.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3ce7e78e94e642b5895951f6193138c7
- **143.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 605f3a31227543f3af06b1e2f8397bfc
- **144.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a15bca2aaf2048bbbfba7b7a2320afc7
- **144.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 698f9f6b7f3d446488f90bb8ed3acdeb
- **144.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2896; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 40e1bec577ad4253815f72806a9451e7
- **145.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 72f126e8a5794a91bc641370d806bbaa
- **145.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 667d12f1def8452c9366db0b1ccb3a59
- **145.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c26f41d1a6a4488a561f94e5116b2bc
- **145.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 349af4c173b84c7ea6a5033c2682db76
- **146.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2920; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: fd195e83de9641eaa70ee9b7542396f5
- **146.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 245d677d080943d19410ce321eab7063
- **146.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 30752f0a3a9947f2aeedb84153510be7
- **146.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b8a653761cc4e0fba3857199aa7df7d
- **146.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 545800bbfa2d4d9387800574caf1fc94
- **146.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2936; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 814d83c743f9493f907fc2efe7d8b590
- **147.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2fb2851437204a949937daee3f59dea0
- **147.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 947acc021a08480cbc73b793ec6ff35f
- **147.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f1d9b873b41340feaf2205962f7f7da5
- **147.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d9ff28aeee54da9a2375c0a3cf0d5f8
- **148.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: cd2837447c8a4a22b88b1380bf440827
- **148.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a5ed42b948b744eb8b1033f3be811ab5
- **148.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d5569b7af0d64d7798e3dd9bd0a753ab
- **148.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92d9f94f44f449ba8b2c1a12ee6f1a74
- **149.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5db1866b69df4fcd9a615d3a2123b693
- **149.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:2988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c99dabff03bf40d5a970e9c961a35171
- **149.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7abd4f9f739a43519282f33e6441c343
- **149.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: baffb8fe6222444584aedc3656e3df8d
- **150.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a42d6ba90c594f36b34589ac9078a789
- **150.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6749f3cca5304ecb8e92529c2c4a0fa7
- **150.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 84de6d01a41942cb8009b01b57f23a29
- **150.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2c6d21d427f84448ae36a14ef98fda7b
- **150.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b0b1e4882844b248603e58350f3ae4c
- **151.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 58d9606272914edba5fe4a9e729a7f99
- **151.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a3584074d914b6fa6e229bcce4fb2c0
- **151.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d02b9f70d98049c988c8383d040eb564
- **152.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 169939c706e44972985aaf84b61e9389
- **152.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4cb7902f28b545dc97435cbfdd5536cc
- **152.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 788086dbd6fd448a8d69ed2047f18767
- **152.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7092f3b162974d908e08d7a97810a526
- **153.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 40dd74c01b82471dac80f8b810a63642
- **153.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d81d1d129f05467cb1585864a2bda794
- **153.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a14c1d3c9204e9096711528da1e3551
- **153.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af383f4f733e4ea1a1178983777a2022
- **153.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51d114a898a144babc10ee9c19899a2e
- **154.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 45634401cc514684a61863e8624a6bee
- **154.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fed11477072d4e068ccdc2da9420e62f
- **154.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6cec0250acab4e4d8a7e086ca4cd7f3b
- **154.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a724f708738b415987cd9e1180aec9d1
- **155.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e843866c364b4817a7453127a25fdc3e
- **155.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 503b656a9a654c68a8003d833155b451
- **155.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4a324389968e43aca34805093ae10d78
- **155.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21a0db3681734e7ba0d3a93ed95758b7
- **156.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 42f13f33433644e5a1fb45468d94288f
- **156.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: adaa9c00153d4d149eda7a9a5cf3270d
- **156.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 51b96bf2ce954ad3a14b3db460e299bb
- **156.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7a5c767148e247d1b7736b060cabafb9
- **156.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b23d540c21b141548b711c7177fcc832
- **156.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9bc3208ab9d460fb7e4976b1e3ed1e5
- **157.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c34f7b2723c64945adb84edf0d7c6eef
- **157.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3144; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: f0bb906356694ee1a2e7e2e93cb1f992
- **157.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: b355eb9814f4451b9dd53c6771cf0ed7
- **157.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 5448285714dd4e17b7c78138917c9853
- **157.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3152; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 158.6s; refs: 722c55d6f58547e99c1b45f06bf895f2, 56940b24b2ff4fbfb5a06a555015cde8, 1f4a0374de714bf8bdc1c4422d24b640, +2 trace refs
- **158.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd4f6067c52e4ff19007ad2190cea480
- **158.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3176; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 36b5ced2784b4a22ba877e134fcacc41
- **159.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fdf7c031290e434c892391e821169414
- **159.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa2276f1323943c08ca6b90abe4de6dc
- **159.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 370999e48b2642e5abe4463546e80afd
- **159.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d99207e004004713b2a010aba588359f
- **159.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3184; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6682b1a47f3f40228cf7bb92abf12690
- **159.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53709ab103334d258ce4fc9921374be2
- **159.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 086debadd7cb4df7b608699700c1165a
- **159.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d10042b97947406e90e93da5a12fad42
- **159.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3192; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 88a176fdd6004a9fa5422c4afb32d433
- **159.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b7fd9eafcca46079c46d784db13fc9d
- **159.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e962742d66c6442b8585bc2a6155c5d1
- **160.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94ba2298e82d473fb8b05dc71449715b
- **160.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3200; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3e6c5ffd6a1040ff812d3f30ec08488b
- **160.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: abcdca5a89ec48c3b8edec3528707a95
- **160.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5548dd2837bf499b878818ee6c92f825
- **160.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef242b2d76b244c0888e424d553f03b7
- **160.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3208; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8ab9a1ebf6404d94be59b18d421ebf4a
- **160.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21891e146a604dbab7cf0c141d062820
- **160.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f91952f2bc5f4a5b987f44538694a69c
- **160.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 238f221bb0574f8fac6f8cb66218b8de
- **160.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3216; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f72f4f5a90214da9808137d5fd889eaa
- **161.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d5cde57db29421a9b6aaa2c6ccfb24f
- **161.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77796fba516d4f96831e05cf6cba95e8
- **161.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 87ab7ac9de8440b5923e72f32d559143
- **161.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3224; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6482e0c5e73d49e993572b5dfe742f6b
- **161.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 050516e073e2426aa5abaaf1c0f9302c
- **161.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3228; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff825a1d826a4206a1745aa492c2440f
- **161.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 120f1f56d0274286870dabff75eee82f
- **161.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3232; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e9ba7049554243daafcfd7527bb76de3
- **161.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ae7f0e559584b4a86d3113329aff7c7
- **161.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f4b24bfe726a4cffb7a714fc52bbc75c
- **162.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 359a8edccbb6437ba0e11e406cfa9330
- **162.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3240; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2fdcd41184994451a6e8cc529e5f3e85
- **162.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd9bd4ca655d48c58b691b9a29e6e677
- **162.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 090a0edcd5684a30b9bcf419e6ce012c
- **162.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bbd0a6dcd8764999af1dbeef95ea3dda
- **162.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3248; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: da2accfa9e6b422b80e12b6e6a270c35
- **162.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 661f1308c23e4d8e934d6249c5928323
- **162.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cea9dd6958924aaeba1282a3a11d1e73
- **162.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d9233b56a554f9c82d5e17360cfbf74
- **162.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3256; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 342d634c80c44cedb29573adbfcce7b5
- **163.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 723988c08ed14331bfffa48668065d41
- **163.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3afbff676f84efc8cf27555fa602d68
- **163.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ad52a4bb54fc475f9298850318ca93d5
- **163.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3264; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 017d90573c89445b99cd325993b13940
- **163.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8aceb614ab53415db22d7dbb0ba20713
- **163.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 99420594345a4dcea1b1b01163b9e4ea
- **163.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f7a1682f46944299ad1834ff3e1aa9d
- **163.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3272; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5657c1d81c094164aa46bfb2ac5e8f27
- **163.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 143d74a3045f4aeb8f63f8f009580723
- **163.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7954d2ea1554a7aa6dfc8b805bc7510
- **164.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 54a3245e294446d3958170b91ce71c19
- **164.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3280; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8fe7966f88d942be863e3d245c2ab791
- **164.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd3c2c30518a424389897ffb87f6e298
- **164.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5a419f3b40348558cc0db281b2e73df
- **164.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a78321975027429892879ef1aed1b97a
- **164.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3288; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 209f4cb7787a4978a78d452f1c88be73
- **164.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18596c22d5a040c4bc022c174f79318b
- **164.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 58301f3702c34dc799a40290ba27aaaa
- **164.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d85fc473dd654a1ea25bb76c3b0600bf
- **164.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3296; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c4f875907bef4845bb2b838f4bcd8020
- **165.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39afc227f75a4cbb84b9e096eb53ff58
- **165.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 27288886ea674b418db6fb678b057cc6
- **165.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24ae9c6d34d6442cb53339ae543a94b6
- **165.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3304; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9b1a081727ee46f38d91b30a3f0fb043
- **165.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 31a3c5fc8dad4d06afe38abd7e844da6
- **165.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 247ef0b2850242b1bb67be4ac86033d8
- **165.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af222498d47d4005a58d5a8eade564f6
- **165.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3312; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: bc06c8fb403742b094b076e95066908a
- **165.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b26b435b02e946579165f866506591c3
- **165.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dd8b35479a164894a4ce305da7a6dec5
- **166.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f311ab4d315747a280fdb14bee87445d
- **166.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3320; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 14f6e3c8ac9e40df99071996c347197e
- **166.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f5d889a3b5f4e439567c03190fd784d
- **166.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3bba3e59a8a54a6883ea19af6d580579
- **166.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b14dff9c5b59447e8728a64cd3e0b7b1
- **166.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3328; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 61aaa2bcafa0456aaf19c6094cd37292
- **166.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c21eba8823e40a2af702f577cf92027
- **166.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 99f102cba7db411f8760a4cd0f4b3069
- **166.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8e7c490a80e40c69a89b15bbd065bcb
- **166.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3336; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9efae4517b4c40e48860623300c16805
- **167.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 07dabf8c5cd648018a99ebf01199d555
- **167.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d83f2b4d45864fb2b66adf26f523bde6
- **167.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc45d9d328ba42339bdaf63c112766f7
- **167.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3344; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 42a29c815e974807b7e8a24681bc3f37
- **167.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0218fcda55f64f96abda1e22831d2c7a
- **167.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3942f0529cd94c65afe7f38ea048b7bb
- **167.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 517ee117e2d84b9eb9c01117881120d3
- **167.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3352; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b4d989b8ab5349cba585732c4c921ac0
- **167.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0833ccae4f842eea45b8a596a2dfde3
- **167.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8586464f79574a04b1db49ddeb32c853
- **168.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc7317abbe4c4be8b9f63552da40b1ff
- **168.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3360; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: fa0dec3a75524d3c81ec8d2541222936
- **168.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0252d5178bf14199b3a3700d70ede828
- **168.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc757acc5d364a5f9669e36c9762adbc
- **168.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2bd1e2631199406dace4ac9565fc9345
- **168.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3368; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b9a3fc266cdb4112847105fdad652602
- **168.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7e90bd059ca4acda19e62734b819448
- **168.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3372; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 537598c7df9b4a359df4ef283f8ba2cc
- **168.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ccfef4cdccc24b688c8c38db9252db44
- **168.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3376; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5671d33f1efe4cb68bf7f07248e1e78f
- **169.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 056c9bf2123e4dd28f6f3fbcf6bb9fa7
- **169.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ca219ce25484306bc3a8e204e4b9501
- **169.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61a737f8d2434f79af1fa98f71a4d851
- **169.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3384; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b7726e78574d4be387da43da40f0a4ef
- **169.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 564f5ae1f4c94437b3d1c15566ebc4af
- **169.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b72d963ab835461585efcad585caf5c7
- **169.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 654533845cc3489a9f0894981122255f
- **169.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3392; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3d32130b593845b7a1d9f2dde3fb3eec
- **169.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fdb792f66fef4b97a4e397b2bff5d570
- **169.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31d57eabadc14f079a27d8bbcfba70fa
- **170.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b391f07e2e4a4f9c95f7b4371e366e25
- **170.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3400; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: dca428dbf19840b9b4be523170d5dacf
- **170.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 660f9b7b1d834852a4d17f510b3a76fe
- **170.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b868af985364a9f9347500952ee7789
- **170.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c851927320649afadcd51342f84c50c
- **170.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3408; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: dae090c408bb4738bbe08a7e9fc50c42
- **170.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f21b74bf9b1d4d3ea7ed20639937c41e
- **170.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3412; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30736c5cac50443c90410eb504cc8801
- **170.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e11d7d90b9594501a2e8c859e09f7a24
- **170.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3416; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 42aadb880bff4042abe4a382bbd13f99
- **171.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 668193a4d340479193ede33990899313
- **171.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 846ca32b9f6141b29809a80201914b58
- **171.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 807a49051b7248719afcd40eef8b1775
- **171.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3424; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a6aa99a9090549748ecca301daa264a1
- **171.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2305243868a9403690ea9156af14d3bd
- **171.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 184461416a4a4d8fbf507f6915304dff
- **171.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ccf3085ab7fc4043b11471d6ed8317f8
- **171.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3432; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d06317ecee234657ac6c17954892472c
- **171.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b45a047e94a42bf94f17d755cb72cf8
- **171.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3436; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6450955594e4b89973eb053155a8fb5
- **172.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c161971d1f840248568b85d071b7474
- **172.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3440; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9b5ba9c7904c4c3b9ac68a7e8fdafbfa
- **172.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2fa82116f85c4b998172c55d93526b64
- **172.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6a5780b71dc42a4801c226f378ec707
- **172.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88b9d06d3f6445f08ddf60b4d3f64bae
- **172.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3448; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d1a2e6c5074b4e29af26a855bb94c6ab
- **172.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 098c6bdb69544802972125e29a96380a
- **172.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 01f8f50d52d34d388d82dad11cf0ec2e
- **172.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 50130adec5b749edb844956aee563302
- **172.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3456; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a999af9d112743d7ae55afb09aa56be7
- **173.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c51b5eeb40e64e77860443af06089cd4
- **173.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f060dd6f030245ba9a5d966958f40c17
- **173.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2c4da6c7a14429297cfe5750b723927
- **173.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3464; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: fb069f59118b446c858b5c27bc8d32e7
- **173.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 575b5d22055f49f492555231fb41aae4
- **173.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d266b257af6745bd9b30d56f72872a96
- **173.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c06cbf84daf44be99b5c427357524635
- **173.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3472; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f4631dfcdee14605b0c13aa4cbaf6ed2
- **173.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3d34294f00f4dd796ddc9a534de48b9
- **173.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 649b9ba5f572456da07c457109327e09
- **174.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa36fb4b4ffa4586b0f8e6ada5c07ab6
- **174.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3480; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 48c4df348770404e80e2452ac6484c3e
- **174.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b617c1514ad043ddb12e4325b482fbd9
- **174.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84857350209c4e18ac150c24dacdbaa2
- **174.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5937386265e8495ea296dcd21e6c10eb
- **174.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3488; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9c7d91b456de43e2a4e7a043ab4ea084
- **174.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7767b2ea7fd54a6c817fa25cdda087f3
- **174.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c23e336fefab4656a0ec9542bbf0275f
- **174.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77d9acd078a2485e8b2e69da156ad098
- **174.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3496; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2e395015a0094b50af6cf0e2a49a3315
- **175.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 45d93a07fc4c41c88a67068b181c5733
- **175.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d8fad9135f7849b8ba4aa11c971bf070
- **175.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3780738a9127401cb1e8bfb00985680f
- **175.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3504; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7f29fa46e094434b848e3d0bc0a7d06e
- **175.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa2a5e13956b4aaebc9466d85cc1cf5e
- **175.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ab9af70a7b5417da5257c0c648b3c15
- **175.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cddac7b4456f4e70ba7229cde5e3f7ee
- **175.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3512; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d98aa9afd0e34c9ba3c0c0cfd33195d8
- **175.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ae083f923eae489e99ea4821194a7b0a
- **175.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cf55aa0a86884a498fe016949b84d9c6
- **176.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7cf100e5ef674fdcb1ce3c14ee61ca96
- **176.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3520; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f115199373404a94aa6401c3691b13fd
- **176.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ce54bb3ac2a449187df763b923a19d0
- **176.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 882db713a74f4aed9c3eaf4d9176b474
- **176.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b320ace319a5400a8f1cf612b283cbab
- **176.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3528; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 7a8bc709f3cd42d6b5327584a4d52776
- **176.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b036d6621ca439fbdbc0459cb174d03
- **177.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9ac5d3d39fa4604bda4efa153a0353e
- **177.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b89542736404da6a4785aca2bf5d438
- **177.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6042cb67c5454eaf86a3f45c5da31909
- **178.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0ed5877a92424357a96f63d5c98ffa4a
- **178.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 679924f463fa4a9184ec6d592ef2ed09
- **178.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13b002ac959045369825976ddd5a9334
- **178.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 07c7fec6ce0c4c1b837de324f3a254da
- **179.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 243afdc3e7ab46528dcc99980a684558
- **179.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 56282f48c0cd4387b6b57330bfd338d4
- **179.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 504b411e52a04d59b2195d2a305ab027
- **179.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 554a98fd26774665a5fb1a0781857ace
- **179.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a0da8189e7de4542808522fdb21cdcd1
- **180.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0ff3d71beb224e8995d3b6b161302795
- **180.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b3601517409d466080a4d6980988cc05
- **180.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78628fdec89b4303a5a22ab211ecdda2
- **180.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 06f478adb06c49d2a6e3125a184483ad
- **181.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c94c333a2a84753a9d0a03ee7431572
- **181.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 701321732b3d4f5ab6f7903cac8f4a52
- **181.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6bcc7139128c4ed088269a39b3f31b5d
- **181.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6496aec167144640ab18601023f9679a
- **182.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a65abcb832442938b0f951519689e3a
- **182.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b04b18ccb08348518b8e07230e77db09
- **182.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 38bd95f65c4145aa90f7b4b7b80b269c
- **182.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bf80323d0310446ea4decf162e34a23e
- **182.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7cdb42bdfc4b46a2ad924c72bbacedb1
- **183.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0956dce9215464ca25cfcd0b8387b50
- **183.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2499b9fbabb245c692e0dceb114f8a0f
- **183.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d6471b5b3eb54161a16c955180cee75d
- **184.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 32ce4cb20d8745f9a341c97d99f154df
- **184.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b50747f70a204b9ebf5760f0425e67ed
- **184.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f4475c4aaeaa4c8f90fc85cc339cc10c
- **184.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a9ba92a4dba4bee903f5f6b1133b0b2
- **185.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c5d297c943c4455b98dc004b01e5be2f
- **185.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5105190fbba44702b76a06dff46642c5
- **185.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c86afa7d30f84b5d9a2111e6f20aecd1
- **185.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f5fcde3984d44b2aba71969990a30597
- **185.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 22927ec290d04118a89fd2a72ce1d3ca
- **186.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 828d8e28640049eaa21aa7dbcda31dc0
- **186.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9bc5858fac56474cabca3c0275b65d51
- **186.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90016700701a467a8e0ae0a8f2a776a8
- **186.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e364f187c1c84a65a16d59f5c59a34fc
- **187.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3f0cd9b0b8d44babe577beb0759dc6c
- **187.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5dc425eefc694ea4a530b0515e53bf60
- **187.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7685f60f699b46519d42481f89150af8
- **187.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 910b3653edfb46a9b0f2f140d665b066
- **188.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 99e829a6858e42f0aa839b08c9cbd464
- **188.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4bd27b98a271456d9e92790e9bc9d42f
- **188.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 08bd6d52d8e84c8caec736b139d9c291
- **188.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: de49f96302304153be5c6fc8d7799665
- **188.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b1dc2d4479f44068976bde76749ee13
- **189.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 416633a14ca04600aa18305c0471c596
- **189.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cf5df9d514e648c08b343235d2c0df09
- **189.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9953333a988b4ffcbf5c550722384d43
- **190.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 221462f22c2547e68fd7799abd29c3f1
- **190.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 320a6f98aed747318be6b63808f02b4a
- **190.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9efec015b60b438da2631ac1df28ccee
- **190.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc801e8cd058466c8cf17f56cd5b2b85
- **191.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d5aa0fc407544953b5e40594a41c61df
- **191.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 69519948c8364ef7b65f50207e0e0be0
- **191.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bad26fb22e83461f91c9b65d0344443c
- **191.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 236e727ce39b438e874eb77bdc59716b
- **191.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 72992c8b1d164043b89ec6be7f25728d
- **192.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 40b54f10c21a42369e5bf4dc8d895b94
- **192.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d43f46fa25e84d05abb6dbfdd3a81b87
- **192.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74e2ea0cfa04498cbd74dfef01d1b202
- **192.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9006755806264d6fb0c1c875a0571ee8
- **193.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd0b0be392d14cc186de32563386254d
- **193.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 3501429a56ac4d05923c63bd8293a706
- **193.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e12a0359beda4aa78516e094a93db64f
- **193.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f84e9893ec264d9aad873f9a6329aec4
- **194.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5621987753a84e9f95928322655d2df0
- **194.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a5e99703c1b94b9ea178a970780989c2
- **194.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6d7ae7403d67415cb5106817b4c5f919
- **194.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cb11727d53174caaa0c9219c934e69f4
- **194.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 934cfdbe9296488bbee65aede1ab6c06
- **195.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 434e3580dacf4c20a0563622ccf1c81d
- **195.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 20ee77ce5d7f4b3a90f816f76610ee2e
- **195.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 54265df51ddd4812ba589a485f589cfc
- **196.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7f3151b668654fcda2ad9dea91ff7382
- **196.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c8d727359ec641cdbffbfa30814b5b02
- **196.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 897cc489c33f4da2b01a602b716eb3d4
- **196.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f68a23c1b335410597a8632af4769de9
- **197.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: e0c92571580a4318a9c1a79b1ebea45d
- **197.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 39da85086f424825999748603556471c
- **197.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f744d66645f4490da59e7feab3bd6a81
- **197.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 24c52bc5a97c48f88a08ccc490a1640f
- **197.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b9bd15e13064edd98ff263fe3fb426f
- **198.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 496a99f244f54d16abe8a61b481787e5
- **198.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6b447ce6cf72451da18ca0968164ec6b
- **198.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 86d5ced1474c4f0c8d78460600d8ec76
- **198.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b20283de9cac4567b895dca304d13164
- **199.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18f268d5888a40d3926c115e5d842616
- **199.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:3988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bb1f9da1b18647309e8d687fb5031101
- **199.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 57dde19dbbca403bb43caeb2324e374b
- **199.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf8a2e70585f4927a5382bb23a072043
- **200.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2beedb0f70f8448cb1e09b71fbbe55db
- **200.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ff29ab63e59d4a7eb08cf3be8c93d9dc
- **200.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 417aa8f0b05145cf96251b06020eb6c7
- **200.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e1a798ccfb334549a68df1e55613110a
- **200.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 86ea987805794820a229cb13d413c0ca
- **201.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f182756d80ee41cc80fbd22518e15a38
- **201.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b63144f8f514655a49115af97fadb16
- **201.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6ff858a8f9094fb2a3ee13016b622274
- **202.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 83cf997fefeb470f9aed42556f690881
- **202.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74297ed79fb64c44b8387948f7842b5b
- **202.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e5a9729ca6ef4b8eb53a706ae759dbff
- **202.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1963ac14cc1414daac6d1cb7569a70a
- **203.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: bf529f5a834c49bb82676979a174a9e1
- **203.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d14783ee15174b3b91a0cc4a72fc3f01
- **203.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 06585719bb0b4230a0e73242dd5392a6
- **203.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 16511f83be404a9d925ee1d3335537fd
- **203.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c7bcaeba4634ec1b8807447be89f88b
- **204.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a9d97087eb214be5bf64db3e37e95d25
- **204.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 237683e8ca3b44f4b4db877dda90a1ec
- **204.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d92e6619c34c48b6afe4bd658fb04d0c
- **204.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11e8cdf34d434bc991285c09a1424237
- **205.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2ffc8915a2d437bb77d904c4b2856db
- **205.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2431407770d645f08eaba449b19ac7c7
- **205.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8d88a5417b344b59ab825bdb5007e469
- **205.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 30991c88c68947d2a902e40f4c5bc98a
- **206.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff354fbb9d6d4560b9d6b75fa7646268
- **206.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a079783dcb54d66b3d1ed589b2df580
- **206.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: ae2ee8da12bf4333935c5d312bb74584
- **206.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: edc04350e4eb4573b415e159fe47f4e7
- **206.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f58a6ee2ed284885960b1f874641b092
- **207.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 947d9fc4549845809284e8aa086c0ea5
- **207.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 690b7c0e7a414591a648dc6d053ab2fc
- **207.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 1f2a1861b699425aa0e409c3db53a491
- **208.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: aee746b7253849c4b295e1433b3f893b
- **208.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a30a1f262064036bc80d6c33f8326a1
- **208.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8cab1743be2a4bebbf4d4c9f527d0179
- **208.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c7147424395447d8265d60ca5866edf
- **209.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2be31ffb5b2f489f85c99293d2302d42
- **209.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8c203cabad454f88bcceb914db8b860f
- **209.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0bca8db5cfe477ebe68e8395073c47f
- **209.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4ccda59840194f5fbf749a8158606a10
- **209.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fb46e82a62b5419d925898e2b03cc2f3
- **210.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: d52620d5fba844a08d8bebdde19c0389
- **210.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 748acde82bcb465fadd75c4c97a15b30
- **210.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dbeab6c5c56b450c86ce49abc8d721c1
- **210.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 198a7d6f938b45d9b0dd8288ee335129
- **211.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1b0b7588981462bacf8d58b904853e1
- **211.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2ae78ad7c6574c02930b1dfdc45d2607
- **211.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e31f403b085544149ef38618d8c6034a
- **211.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a61b43944d0416a9c0d09b90611748d
- **212.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 60ebae809f9f411696b0f68fd18462f9
- **212.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: db6520a060fa4679b69fd8e2835bcbf3
- **212.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b2ba9c7eeedc4ac08a90f5ffd6729b29
- **212.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 78df5561342d4a6f825f09f28b6e0b7e
- **212.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e35610fab724df48e8a8f1893755a9e
- **213.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d501d22cccc478f9bde385458e2226e
- **213.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88d64637e102429980b48f6243ef5a1f
- **213.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 61c967267d894483825f5db449270086
- **214.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8aa2c4bc11794998ab403827aaabb7ba
- **214.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de697074b388452aadd158242c2d4875
- **214.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c8b3fd74f664f13bdbef9f93c456d62
- **214.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dcb70cecb1a14abe967d4e58dd3c7002
- **215.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6a2b918564f7462f8731081037790899
- **215.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a27cea43f72c4529aae47bdd9fdafd64
- **215.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bfc5564ae4dc46efb57fce9963a7b9f8
- **215.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c140d33f87146e4917c087acb1532dc
- **215.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4f46299075e848baabe669f6517aaddd
- **216.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: d561bbc0f72d4757a30da7373eae85d5
- **216.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6eb304237a514f0f9b804edb912d3583
- **216.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83a2940af36f430cb67944fb2e61b035
- **216.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 01951a7212e34e1e822b76f66b9d8326
- **217.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a29d31d5dc9b43d185342386282382a9
- **217.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 12a65dd0a0534035ac04dc38ac0f70f5
- **217.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3f1ab385303f47a8be68ebe61d9f07d5
- **217.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a1e02245c2942b2aba59a4ff25ff626
- **218.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c00f09379604e39be7c0854004ff595
- **218.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9fd59ce9173d42e0a6c071388b1f67fb
- **218.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7bd40b10604d4f34ae060d26630da898
- **218.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 077c9c43a6ac4bb0b3336b44a9eac7fd
- **218.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7da3e50422ba42128fd736f19dc4b003
- **219.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de556eedfb9843f6b49624c813a9c0ba
- **219.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41b22a729fc04562894e804676ad5303
- **219.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: acf6a334f01e4e6a9149c600aa84728c
- **220.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8198c14891cf44159963f0b5b9657463
- **220.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0d576a8a7a94fb2b4f449d61ff4fe24
- **220.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0005761edf4c4785990c01c076769633
- **220.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 239a49f0557e4c42951bc1c54a77099f
- **221.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8fdc1516d89b4e5cbcb510484cef77f8
- **221.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 93b746640a3b4ca59135e8d239afa138
- **221.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01573da4816545afab525e244b4f688c
- **221.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f4dbb6c5cb34376b1af883142b43613
- **221.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9bb9ba5a066245fea50b85e12c7915f0
- **222.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: bfdd6100f8ef4e8ab30845bfd99eb063
- **222.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 51345bea150c4e4da8b27fe8259a3896
- **222.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e9b438845c48440a861a791810686f36
- **222.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fafeb20c49534f5dbc3b3a2d54b539f7
- **223.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e4f49c3cfca546b9a8368ce187659914
- **223.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: a9dbf44e35144f21a0b96bae857f6e24
- **223.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8315f92df3c84765bebef11f7cb167ca
- **223.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2953282b5eab432bb6bc7b9626ed916f
- **224.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 856145d85e1a48e68cb2459e6698b764
- **224.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df581797d67a4d549ee6989afa9b0b03
- **224.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a2334e39fe4b40bfaf3fa65432c7ee29
- **224.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 716c9bacce134c2db5bdeee76fe264c1
- **224.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d78b54614974c39a81e484b26f0e667
- **225.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 591bd8171a28482180309bf2dc0d4d9b
- **225.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 395b6f2a6e774c5489123a71756f3394
- **225.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 02727c3dbc6b467cb79f2e711bb5883e
- **226.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 532e7ea6e5f941219604084c54e660a3
- **226.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87a465f39ed944d3b95fa5bb2d5e2edc
- **226.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 029469521e7f4e5fb48a8e0ce129692f
- **226.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 98b0ef94bc3b47c5903108f1546220a1
- **227.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 867aba2f87b745f986d741f0b149c337
- **227.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9cb56e56cf4940e59bf9f60dabe5a5aa
- **227.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88e16f71cffb40fa984ad950e558c433
- **227.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8fb2e54ba95449e58718c2731feb9b6f
- **227.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 80fe0dedb1df427a877776db56ccd977
- **228.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 6ed149e65cb44de4bef975c890ed671d
- **228.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 86a883a3bd9b471a85215506579ec025
- **228.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e8a1d82b76f42e39e9c18579ec3bc07
- **228.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e55540649634fd0b1f9097b017802ae
- **229.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5dd1ff90b90f4882b4f802c6f52d5698
- **229.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 003410c2177544fe92a7ccd801876635
- **229.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 664e47dc8ff843b8bb2601ea787e8e7d
- **229.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d512c99e24434c7d8da80c72e2efda68
- **230.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8436fefd7a0e467c93a4c1b01e5da722
- **230.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 27c9142da0a649cc8660a963aa2313d6
- **230.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3908f2407ee44dc4b889065eb43c9454
- **230.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 94ee03a67ee04544b9a615ff8bc1329e
- **230.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 07fd7efce1c84b5688bb30d226d9d397
- **231.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 37a3a362e8cb411c89b36436b7bbbdb2
- **231.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 289f7a86f273465fa49ef2595388e6fe
- **231.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: ff60a5e289814f0e94e8fce03c9eea3a
- **232.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e20d6445e8fe4156bfccd0a4bafa44ed
- **232.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aed14142e8754a32b599a2126fe9212b
- **232.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 38f458c9df934c4bae632034684ad999
- **232.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33e1758fbd1e4b34be0569a7f2401718
- **233.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3f62ff721f7c464589db23afe7177f1d
- **233.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9fe9766ec0904d689eeedefee1e1fc68
- **233.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e2c18502c1d4445b77aba217281ae25
- **233.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8207cf78860f4567a6458bc010b193f7
- **233.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30add14fc5b946fbbe526c8596f3932c
- **234.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 03d51ee98de44bc79294e3e041028cab
- **234.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6aee7c13bb2f464b8bc47498833269bd
- **234.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dce2ba2569244bd5a104c79ae6c01cdd
- **234.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66e0bcca23e24a1a9c31edffdfaa05f4
- **235.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb5d64b77e0d458abeca40f15c3173df
- **235.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 4d8341b139534e67a7b42824e0ec2584
- **235.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 68ccfc4e175f4d9bafaa08f057a19cba
- **235.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5cb3345e56404a6aa44fd9feaf6af012
- **236.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 59375719b71b4acd9465f02a2d54be18
- **236.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a3f56cc87d54615a8b7e75438f64105
- **236.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 9251380ade1f427f96224edeb1792ed0
- **236.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f5560a04afc7492bba4bb5c56d468d0b
- **236.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a14eed48eb174449888990f169c008e1
- **237.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d6155a75abc4d809271830aa9be32e5
- **237.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75829679393941c88df73806ab63597b
- **237.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: aa0da6ca415e4e28ba143148acce6a6a
- **238.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f4ae82cf486849f682e4e91835b9a60e
- **238.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c57f393e49e4bb481c5ef5fad49e20b
- **238.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea4225cd4f734479adcd7e88321fe650
- **238.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 746286b59f4040009de9f24e8e3b1557
- **239.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2cc2089232854cfa996a1b61d3919989
- **239.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7eda1520030c4032a3be78a6634da40c
- **239.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73917ecd36e44367aefe76ee37484614
- **239.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 613b0a789de14b049a5cbd785cde8feb
- **239.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d785ed74c53412995f46a5e6e49dda3
- **240.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 60433643a7074d519324ae4f57d1e444
- **240.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d55fdb50099b4535a7027f13c84b89c7
- **240.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83cba70198574395b0e140fbff9b0b03
- **240.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f8441766f1994a0fa296eca9250f6730
- **241.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9b6aa5b688a41fd95526823093a47fd
- **241.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7e275e4552854153a214537849c88c59
- **241.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e800ef606e1042c5a5f3c5bb38d572d4
- **241.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5cb47e309d3a46fabbce18175f261784
- **242.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86d6502f85cf4d2285cd7a77a7b7a534
- **242.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88a52fcaf79c4f199edc449b4bf59038
- **242.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4848; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: 7989f98a90c449e6b9f29e584dbdc0e1
- **242.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 625}; refs: a748efd46bb64ddcb66942feefe0415d
- **242.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: be00f24ce7024a3092f1a4cd93d1448e
- **242.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4856; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 243.6s; refs: 9ad87b99cf9b4daa8dbe44914de10b7b, f1c7e5e9077642ca822b158dac445994, 602873a976a448faae0b729a4ca60375, +1 trace refs
- **243.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5aa3b7a79bef428d971f5ba6012cbf2d
- **244.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4880; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b9ee62637d794876b59f0ee15d332efc
- **244.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7e2aaf53070e451880c31a6a800e64eb
- **244.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4942138851c84a0eaac70edcabb6450e
- **244.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f47cd591dbeb49a7ad2d59bb11912361
- **244.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d97ca7e6534c4584b200a5f31d348af4
- **244.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4888; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8883d06306a542f9b6fa91a9bb99ca35
- **244.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53ddfa8089f949f48e4ffbd3412d9b2d
- **244.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 46217322e8e54032bba7ca9fc7e4bbe1
- **244.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4fd697775d2e4080bd81a060a94ef5bb
- **244.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4896; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 210691639e8e4c00a0616f402aa59e89
- **245.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51d14102021d45aabc6f66bf6b80a21a
- **245.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4900; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f3c73a76c47a4bc1be4eebf30235c0b4
- **245.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df5ed4ca0bce4ac79a19f0783b391ca0
- **245.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4904; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4572615948a347e7b231c15220a1b131
- **245.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fdaf99c0108464995ea48ee5610f54b
- **245.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ed7f2ffdceeb479f81dc2435b84985d8
- **245.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 828850cbf2a14f42bde405f7d36376ad
- **245.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4916; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a094e00a06eb4364a5bc1cfc77eb8422
- **246.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95a43e6e7acb40eab66e3ef7e6f2ee22
- **246.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e8090777691547099af36b9b3bcb7bfc
- **246.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d64d3af9acad48ea9daeed678b8a8991
- **246.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4924; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e5e814733b6e425e9c76506df9164faf
- **246.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ecdfe4a36b4241dd9363c79e1ce315cb
- **246.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 347124c4c40d4fb1b6fbb98ce53f8448
- **246.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 73867dddeeb54d539969d6bdf6f25476
- **246.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4932; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 50b20f5bcc314e94a6387bb25f76ac45
- **246.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e8e428d6611648fb816c49223705dc01
- **246.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca91c5f41b584d39aba015c21ff7833e
- **247.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 331277112368467dbb69b2b43511ebfc
- **247.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4940; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 30c1044b651c41d984b1d2cfab0d7f60
- **247.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d24046998a3a402cb343d391ee78487e
- **247.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 83106ba98a5049d2903fc6f2c67171fe
- **247.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33ee6fcfc3794cf9aa69773b2ee72961
- **247.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4948; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 82feff951af44546b981f67fe779bfe3
- **247.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af7dc479cbc84afcb5c2b89fa67a382c
- **247.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 01472860587a4ac3a70b384155c6026e
- **247.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7dec956b1ce4b6fb80718560d4e3c7f
- **247.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4956; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 59b363e239c141bd99672b49d1c15e03
- **248.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e9f669b083484c85ae7c1ef0d0cd31a6
- **248.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9bffd69972444e0a83e838a4ed4b0c53
- **248.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a41e28bf4eff422f8d61aa801bf8e77c
- **248.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4964; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9187cd9726224de6846bb3b5b49e89ca
- **248.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f185a6a97c0d4612b83a33165aa7390a
- **248.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d4a2c65c4924790909a77833ccd0c89
- **248.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 858f167fa0724491b749f8022b980f81
- **248.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: fc27172201c1486f9e1d7086a66b9631
- **248.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 659c2689eef84b0390b3099c0bc95d68
- **248.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5d78b0b48fb34ab5ad28b89bfc57aa3c
- **249.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d63326802ce94d7ca102e44514cf169b
- **249.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4980; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0e02ac9919ed4dd9bcb615524d016097
- **249.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc1b866ac13c4e438464aa3e2c01200b
- **249.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 45b65fd5c17c48f99761f530fffc3952
- **249.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6cadd5221cd941bf870aef7042bdb863
- **249.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5a617a1a01d74491acf1fd31e7c93d0a
- **249.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3841b5bff4541b5a6ce45dda7a05103
- **249.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 25d5458ae4924c22ac3b252919f6d3fc
- **249.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e3909f93b0fa459cab51aca4f1a029de
- **249.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:4996; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3336c21e04a04006ac33034049f21ef5
- **250.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 312d1718b52f488d89deb80ae53bc488
- **250.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2911f61cca00470595bb2bbbea2a406c
- **250.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18fe5ec9bffa47259c2c504abb1afdde
- **250.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5004; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 79e370d2d9914ae397844ef8ac14f1b2
- **250.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 45b2e373d2454ca18b7241a43749460c
- **250.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 73540ed61b3c461e927b5ba2e455577f
- **250.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 993fd5162eb9440392f9641f5167ef9d
- **250.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5012; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ff015d4060f04b2595edcb9812bc1512
- **250.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a5f8554111854b029257f5e248275530
- **250.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b98c6ba1fce5458caeb3ce438ca6f0be
- **251.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cf4fe887d9a84e5494ef1aaa765cd315
- **251.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5020; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f528d7b6b92649918e3f70e1068fb88e
- **251.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 838a6dc53e51478ba3e553eeab9e50c7
- **251.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f066b1033c34a0d9f394b2f0a4e6389
- **251.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ce9f39a919349d196f50517559d2662
- **251.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5028; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6b96d21850da4436867948800dd48e75
- **251.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b95f159ac6a4926bd64549e0c9327bc
- **251.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 018acb7156614bc39918c57fe722c5d3
- **251.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e28557c162d7429688e1a10a1b14a5f1
- **251.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5036; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c7b0636335b9415c875fb6e707a506fd
- **252.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b97a9ed3bfff43239319a8b0cd531d58
- **252.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 318b39e5fbd34cb0bec97bc9485cd271
- **252.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 071b55f0fab64ab687b60f2d484578ee
- **252.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5044; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cd010de0b2dd40c4955fcc1718c35755
- **252.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 543f6b3bbdef43f684c46285a51418b1
- **252.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8aae1beb6fe44666a9cee426b1f07396
- **252.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 87fca66917ed475cb735c28038af9114
- **252.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5052; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 032e1dbeac5844faa222bad29a040a5d
- **252.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0d7222ae72f4cbab6c784bc7ee98183
- **252.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d003f14a95924b08802f012f8a53a9c9
- **253.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91477ec5933247629ed142efbe80058a
- **253.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f7eba2d998c448d081e346098fbf7de2
- **253.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50be6c0010e3474dbf2373f14b6a9452
- **253.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1cf93485c41c4a24840918bb8893a897
- **253.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc76e2e173aa422a99ad2491ddd7bcd1
- **253.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5068; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d2a8511798f34e55b145c4d147098622
- **253.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 25e3f1421362449ea3d57095228bc128
- **253.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1aca66bc0a0e460b8faacf4837845742
- **253.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 85436d781e174eeeb64f9a2d5f4370af
- **253.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5076; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2df1354f12644b6890526157092b43a6
- **254.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6cef3d7d83bb458abf32f90f75b760a6
- **254.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 36f0bffa2a57447cb91bde7924c3659b
- **254.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1b105be597d4a28aeffbe01d0cd805b
- **254.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: eca4669f548f4029bf825b8f89f7f6b6
- **254.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37276875efb1422f8c641f077e7192f8
- **254.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35a49c9b8b6f41538c23546da069d935
- **254.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a0545d2f5d94692b7954a628c67f397
- **254.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 86258f9fd82d4c82b7c5875fc24ceee2
- **254.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ed08dd603d04374815e15b84685dbd2
- **254.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 064525d6c72c4a21ae21868eac5d17cb
- **255.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5129164380dd43188d5ce518e43c0b79
- **255.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5100; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5d024f13c68c4d7db567c4990c07a50f
- **255.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69bd8fe4dbfd472bafb27cad3cc1fd2b
- **255.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c16c413c43ef4c56a0f4bd8773fce4cf
- **255.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5340a6cf0fcc447cb53259dedc78253e
- **255.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b161445ca63e4653b93934b4e301bcb1
- **255.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68787cdf6d464ed7b938b539067a9289
- **255.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 985751e274ab4a80a1aa17da2a8a2199
- **255.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1be7cb2ec458436ba15755a52e907af3
- **255.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5116; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f9b1e5d78bf543f99347d95f50e681c8
- **256.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 43b64da9b9b0466ea51dfeb84bf3d5e3
- **256.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 02de5a2f4d114c80a3b786ea0d8228bf
- **256.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8d342c63fff4986ac263751886afff4
- **256.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4afc77460dfd45e4ab3cb3bd54754770
- **256.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e1fc21735604ff39b3e1a4de408b602
- **256.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 46f3a12c22b744a689b7d42571a352ce
- **256.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e16bcd9bc3149e08e0879e17081ba28
- **256.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5132; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 31bb618c42a249f6a38a7e62a8d2b4ce
- **256.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5549b43e18f4c62ba0b8465a0aefa9c
- **256.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d25bd2de7a7e4b63868a6e27a2349d53
- **257.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41b16a4bd88849ca8799ebc95544e528
- **257.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5140; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1b343a16490a4339b1e12052ada16350
- **257.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8791080f5506410ebfc82115974ec535
- **257.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b7d73ba609e4e33b4c5763e1d35514c
- **257.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 759771af2242405f9ded578999b289eb
- **257.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5148; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 18021f4e7709480bbbcd0510e98832b1
- **257.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3eb5389066634409823ec9a2fa2d8372
- **257.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d128165f6013482e85be247c8b89de46
- **257.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a26104fea0c3451abf53cf79ba51a5f0
- **257.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c15fb230cc2a4de7b45d6707a3544398
- **258.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dfcd342345a4472aa8bd5771b1dfbf6a
- **258.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a50f53443c54f66a06bf427721299ff
- **258.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: baa145cda3c24431a7d5e3331fb48b56
- **258.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5164; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0fac9db56c25463aa2ef92588c004528
- **258.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 855c61040f4d4529982dfc95f4d37770
- **258.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce5666e614744d299d4a57f9d9a1511c
- **258.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ff61766461a6465abd940a456d448667
- **258.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 81c14291dae84dbabddb936c955e60db
- **258.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 561113fa7d5f49ae87d4a8965a440d5c
- **258.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 61d467b491094233977588dfdae601ff
- **259.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fda3d45a8708456d8e17de21e1a16834
- **259.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: fe9387eee37f45d498896ac641a6b84a
- **259.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c72344aa994495ab32856fb8275e8b5
- **259.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b2d76ae3b1134472a5e62e59c147e7f5
- **259.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f691d6433ba0421aa13360c8b4398cce
- **259.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5188; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 88a0964fdfcc4661b1764928d63a51bf
- **259.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b9e073f5b8d84f678bd65d48d87efd93
- **259.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d945fa67439478992d2611942015848
- **259.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e732b953e6b43c289d91e9b38533ef4
- **259.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5196; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 81644fd7020a4eb497130cb6b83e44a5
- **260.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 142c1146f56d4ebb8a24249c589cc43b
- **260.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a0e4b13d0e4944d4b222d5937670e382
- **260.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b64daef3142840ebb5f8d811ee88279f
- **260.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5204; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 432d1c103b1045b98154881a1d280b05
- **260.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1bd4d6c846044e84a095f9e466e28189
- **260.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: da4dec55ae3f40338eca9c0d7eb4caa7
- **260.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f9684d350fc4bd4b7a020fdb6b97f53
- **260.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5212; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 82214f72308f4a62b164aee8b3ae8f12
- **260.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af0a0f83bebb44ef90101ce762d23ed8
- **260.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9b23f8f3741a4bfe8d304f5869af31e1
- **261.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d9da1b800a494c8aaef2dae348c05c83
- **261.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5220; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 70591bf2f67347feb189041f438c203b
- **261.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e967a406ed744970be69a0b62e9e1a3c
- **261.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c206bc306cc64b42a1e6a4dc30df7f19
- **261.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28b8f2658c654c0db04cbfc4442bb7ac
- **261.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5228; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0155e16a59ec4d08b1558dc5127f36a2
- **261.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73f9f832d24e4719b6063b0e105ea405
- **261.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65af9afcc1b44f8b86c172100dd190ba
- **261.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6abb874e5ce4762af0103b3d871b42b
- **261.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5236; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b9d56784bed4431fbabf230d390b82e4
- **262.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 353602b30a2940d0b70316264774549a
- **262.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5b03711ff5c40148c5bf33c218ea7c4
- **262.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 73ac5e1f0d6a427e9edd10c1659c5fb9
- **262.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5244; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 99101c2a336240a4aaebd0d383f4e703
- **262.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2234c1bbc78e4d808c526c74a05cc9e4
- **262.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca3da5d1b24742458c9537588889a19d
- **262.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 999ac48c7c3b46e9912b89e1475e4c04
- **262.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5252; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 03a01ec60b8d4fae8ef6defe49ab85a5
- **262.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60bc7d423c3a428f9e0b51bfd4f11461
- **262.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 992d5bd5cdaa4c2ab5803c39ad4b8613
- **263.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 737862a9efc64ca785ffc5fabf6adb13
- **263.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5260; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 61b6410d63354d7d9a08c478ac8d4caf
- **263.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0cb5a6badf9417ab8c8c05fbb87e53a
- **263.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 07a22ef51ced4ac48a9ca3774fb6ea98
- **263.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1552847e25e74fd196de778dc5188c2f
- **263.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 4ed02a549b4742789686862d58574be3
- **264.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5716c85b0d774f0594c22e06bd28b020
- **264.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a7236e4d1eb54aa8b0bfbc03c564783b
- **264.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fb288159414946579087878cce822250
- **265.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 0f7f0ee144d34c41b72c73b4ed746550
- **265.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 10561baada7643dabbcad16e5f006519
- **265.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 062b6a1998d74a98878431500a0de45e
- **265.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 80bc1c4c0eda49eab58de64c607f0b37
- **265.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e898b1a0d754b45b10f51055c406611
- **266.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 829e972ee96c4f24b148a140d827f4df
- **266.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 33e1b7fa83e34a169b411cba2b57b31a
- **266.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: afe930ca220144948f5e36e827382af3
- **266.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f3b6768a5cfb43c09254c5eff3c2c84a
- **267.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd6431f1bd17445a91b19a71176f321c
- **267.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a296d47f4dc14803bb2683312f6e4f08
- **267.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f06bb45a287344a9b33ae3b34b4f1e43
- **267.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02ee70e82d8f4338b109d9b6f76d9148
- **268.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9b696f8cd318446f9507b4b6ae32eedc
- **268.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 456f652ad5a046a3aa3c288354e922ed
- **268.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 14e0ba36d0cd49b4b085864eae2dc391
- **268.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b77b41cd22fd43f7b25624a52ef4ab20
- **268.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 958c27fecf324ab0be44554f86051c03
- **269.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec3be1f1ec3e4bcfa5462fd9de912633
- **269.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb7d1be042d9435690ab93459f752fda
- **269.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f1b6d625971642e1bc1ec5738a5e1c11
- **270.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5ee17ae14ab94521accbe18731885dc9
- **270.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 404d04acc55f4c34b9a7bb29c94d4869
- **270.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ddb3db3addbe4795a5a5e12d72edafab
- **270.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 299f3ad865154d5ea503c7be403ff7a2
- **271.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 97d72b78393e45df9b0be97c61e0f334
- **271.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 48a6b44b4f5446cc90954ea014d8936e
- **271.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 452a9b625eb24da9b46f7ddca87d2e8f
- **271.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 236a656761444d30a950f881b0c276f9
- **271.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9298ee61a4f446e9a52137b98ae6b1e8
- **272.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 47cbef3520f4463b86e097fbd15614de
- **272.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6b08999132194c119ac5e9839affcca3
- **272.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e5ab2f6dafa43939bd2db0ba5926c4c
- **272.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b43a9b8ab3b4b44935e3ef2ec24be0a
- **273.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12da82706bcd4c7a950a2c3629bf7c1c
- **273.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fb960463fd954f6f94941b20fe7b91e9
- **273.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5c06e6afc43a43dcaad9cd88d372f7db
- **273.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 89d6e9ae65f54aeb991190d822ddad56
- **274.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 300e373767fc4547970986196a40467c
- **274.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc7f44828ae04a35a58474d591ed010c
- **274.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 17aa7b64895949afa8143d2b47e1bc35
- **274.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c36eb4f5600b452aa4eefbe0eebecc62
- **274.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e68563f424f4ebf9d02b1dcf6c05eed
- **275.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c54990d53501481baddd5e54aa22e971
- **275.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b2fc0c799a744c12b97ab054719e5a34
- **275.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 79ef3072b490433a8d470dc3061851ee
- **276.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ab24191526e045fe8c2c21a2100555b4
- **276.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f072378441a4629801f0cfeacc65216
- **276.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c9cdc7e26264a77a08f5fdf04e7d25f
- **276.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 13cf28068c3e41a6b05fa5fa38869c29
- **277.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: bbce2fca72f841858333506820d5579c
- **277.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 14ffd23b99de40a69d29c9bdf7aa5f54
- **277.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b5cee3f298e746218660520fa6477888
- **277.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 67e6d639e82c47118e162665a60466e1
- **277.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5c8ca6bd0cfc4feb80fe2b1508d322ab
- **278.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 80431a03452f4769905ccaf8c99810fd
- **278.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 072067f3c6ed41ccb0891be1d308159b
- **278.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3cf1ab044ed4b8e93c6d1e5adec7a97
- **278.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a85c08baffc4435394db00ebe48b13b8
- **279.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eff69285fe91453b85d1fc53613a2cad
- **279.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5592; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: fe460cfa11994bab9e7d7e18b7eca512
- **279.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3aa3aa9aedfb4ab591321093b903aba7
- **279.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a3a87bc065c41c6bbb04cb333c313bb
- **280.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 972243d486e140fab32a9d0d868153e3
- **280.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f5278d2d990477389ffb66858d1df58
- **280.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5616; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 691377f40f764e429ddb34d0b6326c5d
- **281.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 96e56f3712f946e4aa9dd3ff419c50e3
- **281.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 85b657b5640a42abb02023e03b2900b4
- **281.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d74b0656cee47619582ca1b8559e42f
- **281.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31798620d99e4ef1ab97e37515f36431
- **282.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5640; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: caf84e4049bb4a8bbc3c34e3d766a6f9
- **282.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 28356b577c0f4298b52416e0f69fdf45
- **282.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87a5308302384feb95ff7f8fec1984e1
- **282.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7d599cf6386d4fd98fb64418928581d0
- **282.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32bb3cd0dffe484f993be16fccd69078
- **283.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5664; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7e0f48496b0649b190b89c6deb7e2f29
- **283.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8f91519756264644bf1bc5cf22f382e2
- **283.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3d45dc1d68042239d7c74290d8d2d10
- **283.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef924e8b0c57430dbdc5b64becec0ee2
- **284.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b17a9993e3643a8835962d276480a53
- **284.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5688; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a3333ad2c8fa4fd78026c0ea41029e9f
- **284.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b2d3fdc5fc9a4c8c89470dcdd158d10f
- **284.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c5407e651e3c46fabb3ea24a24dbed87
- **285.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5da39fda11d24158afddef471a82cc66
- **285.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d025694de4a14baf9e09e1a1df4d553a
- **285.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5712; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: cc4a479888df4fb1b1cd360931a3d90a
- **285.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2941d59f523349f3a0b5bf0b5b21f1e5
- **285.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16d83d9eb3ad48b59fc7af25f725f35c
- **286.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5724; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2695a37593054104887e85146c3736a4
- **286.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2ba8f6178774c519caf68429d8f40b7
- **286.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5736; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ed6bdca095044b11885d6a1f4fd3042d
- **287.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b5148c6d503e4df2ac513864166205cc
- **287.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b6a89a23b7044d0994b7a4655be5f7e2
- **287.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fdf5e8333cb340f3829b7381311641e9
- **287.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d1880a812de4a6daf19ea4d96bbaafa
- **288.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5760; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8926fe943fd043e5a9ff7a3076551100
- **288.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fdb0437321344870b2191d4b45f00c09
- **288.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 371234f0c72c4b2186d8bf78e4bdccdd
- **288.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18a7e866b44941128ea3efbb263550d5
- **288.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 484870ab2aea4d69a27f50020b1c9deb
- **289.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5784; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dba6d14b12f54b598c62a5d1d518b111
- **289.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 939e75eaa34a429db1dcce72d020e9d6
- **289.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a539feba587e44088c698e228c9a5d11
- **289.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bb9b239f8b76451ca4cc4370a8e4d2ac
- **290.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6826eaff710344b29bc118dd2337f8e4
- **290.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5808; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 3091f0e50a11402b98c196b32ff1fb7d
- **290.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4c823855cd694280a668a2cee281a42e
- **290.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e361e3e156343cfa715d182c57808d3
- **291.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5820; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a43fbb66552b40068befdcd1769dd050
- **291.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c37f114bbe9a465d99a0a5d0301fde1d
- **291.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5832; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3dda4c2eacd24566a66cb51c803c79b1
- **291.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a43f3b27c55041f78f0f74a209fd6f1a
- **291.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a7ceebbe0462462fb793eb44c00daccc
- **292.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 671642bc03794f16ac4c529770ce2885
- **292.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f4c632220224e38b5a0e35e3e1f3faa
- **292.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5856; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: df4efffc2d0a40a99943b9dfcd28b1e7
- **293.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0db0acca323b4db7b7833a6257f72271
- **293.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 122f3f17d9594452b8bd5e403902389c
- **293.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e534fe30ddb641c28249896cc051aff9
- **293.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0be0729790724706b90b7127ca62ae6e
- **294.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5880; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c1171adfe2664b4c8b9556db97a4217d
- **294.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 80a84c5a28c841de90bb5d6ebdc7d1d6
- **294.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2e903e1d04c4785a508490247700ecb
- **294.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e0d20cb8f76402aa1de29f7738b693a
- **294.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1994d1302d8437b9f0b7731c7a3c71c
- **295.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5904; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a5efea03a7b447ebb769999fcdc4c6b5
- **295.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f7836f3b11174e5a8cc1410931e4b139
- **295.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc75013eb81e44cd9760506516dc63e4
- **295.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de636051f8e44828aa7f3f0bb582ca02
- **296.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 384388fdb1784ada86c03aadc6e1b4aa
- **296.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5928; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4a5e3af9b3f149a3bb976ab374074512
- **296.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 93401d35662c460db39a2658f994694e
- **296.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4350dd26ca8148f2928fc5ec868908bf
- **297.00s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30ddc467d67f491cb8426f19cf51d747
- **297.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 27da3b2da7b7497a87dd70daa8fe3eb4
- **297.60s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5952; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: b1018ff932cf47f4bd6840184d6cc1fc
- **297.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a6c9fd0a5566463886065246b4f96b8e
- **297.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f5d739065a6d4544888d10cf55251ec7
- **298.20s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5964; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30b05258f3084eca98b15072d42df711
- **298.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5fd255f5986e40b7820e43d82a524d7d
- **298.80s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5976; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 82a57341e172430d83fda135bbb893e5
- **299.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 87c83ae84536445e9ad8949e82f2ff88
- **299.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f22ddcda2da940d691de37c3f54fd6d5
- **299.40s | G3** Final behaviour source=gamescaling; obs=gga-1:asteroid_capitalist:5988; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50abfcaefa114a1e8432aa08adaa377a
- **299.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cbf6ed8490254ec59ef01742791a2df7
- **301.09s | G4** Inputs released during interruption; refs: 4cf2a62839da4e48bedf9b8b171990fe

### blarglike — 20261229T081923Z_r01_02_blarglike_blarglike

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 06da7e950fdf472386cb5e7cd1cc510b
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b6f6980289b644778822288a438cd2c5
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9aa2226aad0744d8b347f1da19017712
- **389.87s | G4** Inputs released during interruption; refs: fec3c0a54d3249c2aec587bbcb8fb36c

### cavebots — 20261229T081923Z_r01_03_cavebots_cavebots

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 71daaf07d81643708ec876b2ce7619a0
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 989c0c14ba05489991482366f7cd7cc6
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ee8d416888f4285afd1d5ffea4776db
- **0.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:8; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3367bb9a88a7474487d255fa26ebbaa5
- **0.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 06f427581289427f9c08cf8f24de0c02
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5c6f35c982554faea1866f328b0c5fc9
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5342b402c3e1409da2387c7f5080b57b
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 272bf319753741d5ae2dc151953049f5
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 423b94fa74eb4309b064772232273034
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: cc564e55c08c4a679bb95397370a644b
- **1.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 210f63453bcc4cf39696fc1ea1ca8874
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:24; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0aff0e5155ec4d5cbb57118b868d7432
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 493a93af6f50419294aca27f7c3b7d13
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 151c00cb7d9b404ea7de47a50c3620f0
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56b4dffe659442b6aec67a789627ffa4
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e71eeac5307e4e8687ba6efd535e770a
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f1ac2f33321f46fdaf213fb55a4e285e
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 4fb6bff6b9a04964bf274155f47e3041
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 067216ff59c84d4a96d58c978c383d41
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:40; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 97d71aeb238f4f1ba33c9a0e6f84c893
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab23b355ef0c424283d90c4205a75451
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 2b93f47f51ce443c9ee26ae42d441b5e
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67c22a2325cc44bbbc7d46bd2f348fea
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: baaa7e2e6d6b4d78a98aacf86bde44b1
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89ab65c59b184e5290bf45e7b5c2f00c
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 525b1a24eb47403fb3fc06dd535e6a9a
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49aaa05fdcab4e3bb521c94f2bbfde54
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 96659bc72258452ba555b9c1ac866606
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e66e4b38f9c4417ab5f2d240abc6667
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 7f9d3a4e057c443d9647256293a8c63b
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cb707d25d513455ba1e2909b51f84d43
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b79d46afe5c34226935b4cdcd84a9063
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 98849007ecc5448da8e081bc49166054
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ee03f71c045c44d99eaa37c0d85cbe83
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d5624390cc9c404882035e982cd8385b
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66b624a106d1431480e55c8377da8368
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86d2411e693345feba4700aca142f6a8
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: fc9a014bb6fd4863a15a624357e49bcc
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 755eb68aa10c4311a2671a5e7aa0e4f6
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ffd8e6807880406da342a682257b0b2d
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c4135d1d5782490e9e5cc7963d95e911
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 54e9e52412ed432bb8b8eb03f5182c93
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: caa1f15a564b4dc5880220f9b7c61626
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b4cef319cbd4a88a854a8b69672bedd
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f7984e15380b406787f0ea0d22bc68db
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "w"]}, {"buttons": [], "duration_ms": 0,; visual=unclear; refs: b77111d149a646ccacd7df6b6fb3d29c
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5816e24caf44410ea78bbe067d270a20
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c920314a59645868ed2905312276e27
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e6d64a19ece47ef849fdb36c2a9bbf0
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 773d828facaf421ea9bdd04e24e356e6
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29e63345f3f84e128361b60895f41789
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 785186bb8647498a8d05fb8490f1cd74
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b8cec38d4e24927be1c089d46e5e98c
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "w"]}, {"buttons": [], "duration_ms": 0; visual=unclear; refs: aa9810934c874ccd8cbfb7f22b938246
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 099012c74d27400ab0033896f72c14db
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 15acad3ca90a40d5bd97bf668a6f28f0
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e9645ba372d846b2af5ed350e11ba397
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:116; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 180, "y2": 180}, "tool": "drag"}; visual=unclear; refs: ab868a01b0f3408e94295fde4167e616
- **6.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 180}; refs: b5f731adf5f94e6f9c5b01a28f482d17
- **6.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: b7633d9b45884f799a636d370f11a1dc
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:120; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 7.2s; refs: 57371b5044a14333bf4c3f033685371e, 709401390dd04be0ba5329e70be1c03a, a832c116b49d433796d777e3e88850be, +4 trace refs
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dcc4ae973e854d47ad9efeb90d4f7151
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:148; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: 19d3bfafc31947b080060bb99b0b9482
- **7.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 360}; refs: 8493c933da694707afb2f9dc4765d4f8
- **7.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 9d72c734e4e74083838b35dc9f2d8d91
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:152; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 8.8s; refs: aa40dfadc6ee4f5f8ded37df0c592820, d33790ac6cbb4e5fa3fd66d591cb564e, d43f3c97ff6544489d34d6398a5f4441, +4 trace refs
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e9fc6ffb56e84534a2a2ffd10f110938
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:180; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: 383638296f5d4eaf9ddf5e6b15a97bd7
- **9.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 540}; refs: 38146b3f577246dc80225426bfe2856a
- **9.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 903be08665924acea18048444a665ebd
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:184; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 10.4s; refs: 7d274215c4c84c9fa254224d3d25b148, 6187246cad9541d4856a10d63d248c15, 1969fb691bbf4fb8ac4109ddd0497e3c, +4 trace refs
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b9bdf67129d248ad8fac69c1933806f7
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:212; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; refs: 2f9fe9f6b6854f6a88cb3097f8828c4e
- **10.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 562}; refs: e53eee878f4a4c3ea0684f0bcfce9afc
- **10.80s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 56d08c9ed8ae4428af6d466b6d1592a9
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:216; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 12.0s; refs: 1bdde4f71d7e4f40a35ad7ec1f97d7d1, 6a8ec20a5ccc4b67bbea7b25f69c02c1, 851f9f08316e4fe69c90ad729cde5344, +4 trace refs
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb427a44b8a24818993eb3338cb3e69d
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:244; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 720, "y2": 720}, "tool": "drag"}; visual=unclear; refs: 1673f54f59c64d76b01ca97ecc7cfac6
- **12.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 200, "y": 720}; refs: 74347592b6a042b2891ed717ee3de497
- **12.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 9fe81a5e4d0c41ceb914dc4f9e809583
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:248; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 13.6s; refs: 4d8033007e44469d90eaacd99e173585, 0ad6f464fa3041529ed581526f13a7a6, 2eeab4b7876841959670e5bbacadf2c5, +4 trace refs
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af70bd511cc243229d318536a154cc32
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:276; action={"params": {"button": "left", "hold_ms": 200, "x": 400, "x2": 400, "y": 180, "y2": 180}, "tool": "drag"}; visual=unclear; refs: 033a104260d440779c475407a28aa00d
- **14.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 400, "y": 180}; refs: bf5546eb0eda435eae7225f7979e42e1
- **14.00s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 76b9cf556b0a4a3492e9cfdea76ea2a1
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:280; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 15.2s; refs: 13e375d4119f47b1ad9ff4dc1bd50e39, c672ffa0b9d04ca194859084fbcabe43, 1ff65e57eeef4ac9b3879bad3eed9829, +4 trace refs
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b2bc5d2dcaf4d6cbf02199d16ecea93
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:308; action={"params": {"button": "left", "hold_ms": 200, "x": 400, "x2": 400, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: ed7468e5c7f34771ab72905a39945a4f
- **15.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.2, "x": 400, "y": 360}; refs: 43c63083b54541f394e4f9756b68e65b
- **15.60s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: f8125336c1f5422198be992511dc1fd3
- **15.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:312; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 16.8s; refs: c4b249283b71496d8b7908c6317ad06b, 2cb91fdcf1a8478baf70fad9b5095e29, bad95a9859f14f76af7467f645efeb30, +4 trace refs
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 11f265dcf4f749dbbd0e768e7cac5884
- **17.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 677e5d084f03488c8d4809358657e8d1
- **17.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bbb3486220d141ea805d1b4d12140f45
- **17.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d3b7985a42174f0493fb118f3c78fdb4
- **18.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9f935b84c8614addb69b3b8317b71a18
- **18.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c670b4bd23684d90b313dc6f199a360f
- **18.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5db0228ef9ae438c9a7e30f783c245a0
- **18.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 398f79631b414ccb9b774b06661de1b3
- **18.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4779a9d356384183a531293143904eda
- **19.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c8dc5c0c017432ea5618a8b59d7a8d6
- **19.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 169a015a0b0c4c99b2b8f209f1649390
- **19.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 2fe1627e147e4b5288fac29437c62a64
- **20.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9a3f12920c4546b78f63043a7ef9d883
- **20.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed1498c4f1f540b1836f11b23f0d6007
- **20.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7ccf17d2f04d47dfb6a3befa7db1aa86
- **20.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1f8d6443d3d34f76be485bd93350f506
- **21.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1af93c1dd8f44fd9b17c4d30f33ebd47
- **21.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b02c6455daf641c998a21a951f1e555b
- **21.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b816951136c4e52b1cd88a46a017b60
- **21.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec1448a21b5b4b5e909cfc09fdb5e269
- **21.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2d5ec1da2e0440e816c3ba79bbdeb38
- **22.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: afc4e18aaaef4303bf04ae8a43e7b10a
- **22.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 70ede1fa95614e24a293efaf03cc08db
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b61f722cf38c46ee86b2425a91539b11
- **22.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 066b2713a1cc4d749c6b79058ccc5ea3
- **23.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1ef31bfce4442efbc486363f294bdb1
- **23.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a73b607617814fdb911d05b468ba00a9
- **23.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 074cba466ea34b978d7a6acfa1227466
- **23.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7808a5d96824c2581eca6ffbefea802
- **24.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 74a067aa936e45b9881becded34f332b
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 372c162c6d704aeeaa653a832bbe1b60
- **24.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: e557f0932d5f40c8be3d7306d3341d14
- **24.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8c4e8eb855b54c799c73e05b09bf5dca
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: caa4658b82014ffa811a5e95a84d0270
- **25.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eac1fa368fa548d1b17119f010c510c2
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d21d125cce94bf3ab4df23c2c5267c4
- **25.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: dc6e4f0f3cfd478aa8e4c0955763aced
- **26.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e603ab9e7c424382abeefe39d6e2cc30
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 530070c5dddd4377bb3df4e3b1dff1fc
- **26.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 169d56909ff5478dbd5a590f190068d5
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 898013be75ea426e927ab2948f65d7b5
- **27.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: abcb73da3c1f43fcaa48232222b016a5
- **27.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fc85375a5340406f960b9168c680b5b7
- **27.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0bd738b80228494f937938fb3a6320ff
- **27.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6fd38e6d3fba449cb74530d146119060
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c41168730a6f45ad9ecf229f8d56d6dc
- **28.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cb6d8722acc54487ac72879c8df67c86
- **28.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cfb315e6fba247fd9b9d5f6e44fd75ed
- **28.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 615a5851134c4b60b1658a888052ea2c
- **28.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4efd16eb13214eadaa86e9aa2b71abbc
- **29.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 52d6703100bb46fcac1687238b7ba828
- **29.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 44d90e338a6746f6969e538766a7dd0d
- **29.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bf8ed851d5f14431b7d201c3552cfb53
- **29.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6bedbc66a7dd40759d1911e207aa05c0
- **30.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8aa02cec1cb94cd3bff677a7dbfd0597
- **30.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 835e917892e646e7b11338becb3727f6
- **30.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f731189bfb594f74a552640738476c2b
- **30.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ac71cb198dad40519e2b9d3b0d75dbf2
- **30.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65e0620604504761a25adccd19e9e464
- **31.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 83484867f62848049783fb089a1a21c3
- **31.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7cdb2030cbfb4adb821148c4420bb488
- **31.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: fa89005394d542ec84f852386398e92f
- **32.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 32d85ab514af4ea88e648722191398a9
- **32.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ddb7c1ec381f4670a48cfe3061ee700d
- **32.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 90c6acb77da94ac882fa0ec09c7c1a71
- **32.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc64e913713046af9179ee2b93a709f4
- **33.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 51bd6cb137334aaf881fbe8c90a79e3f
- **33.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5a872a34c832400d87ba7a7441de0356
- **33.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38c5f444dab744c89da69e24ee382b7f
- **33.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec0e732ea2604c5eaa98fd4e4c01f259
- **33.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c7e2a76940454d8092a4d40f3b8f57a5
- **34.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 00537ec8bd844d989c15fd1044a1bb74
- **34.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fc6f1a5ce2cf46939c5157b437094cec
- **34.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c24eccfecf2448db848c64f82b803a9
- **34.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 27f16d7b93e24077a72b635ee41ef5f4
- **35.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 09954ff5d4bd428aaa4af50ffe43e724
- **35.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 653e168bb3934a95b0f73aed9563b584
- **35.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e83d5e7bba7e40359dc0423836d06ecc
- **35.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0be0ede224f9466e82298f77e599269f
- **36.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c09f8948a6e7465aaded775f64890e58
- **36.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d59702381454b008f39f6910cc9780f
- **36.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a4e305720fd044ada981cd5ca4ff54ef
- **36.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9a938541a8be431c9d8fcf87d5164de9
- **36.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 811815c3b45246488251f6365bcae1ab
- **37.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8013925f33b44ccbb485d5456aba183
- **37.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: db22656d119f4a138346b55763f29dab
- **37.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 17f0dc971fea47bdb198e24657ce8ad4
- **38.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a60ab2fd57b74e38b1ef578e7bb19c02
- **38.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec773c35be164b9f91ee34168ef008fb
- **38.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6126162028d24efe9e12731d766edd1d
- **38.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12a5485a064a4472a22d09d1ab885918
- **39.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f64d4b3376dd49b5b51fe81fda7efc56
- **39.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 38feab1d50824a7ea88bd82768ca15c6
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9163a8216114c5b95a79f5485e50a8b
- **39.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3cb9191edbe44fc2b1ce0d8f75e01e88
- **39.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bf37b64cd9c94feba6a170b18061d8ef
- **40.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f079e3c705e542578289bfc65b52e367
- **40.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fd756d6e573a4de2a392df7fe90b3167
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 328370ef15b04eb2b469b2819c06a752
- **40.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a05f9109aef24d949b3e969a46a89cf4
- **41.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a8cf856ad874183af0ad18038b591e6
- **41.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d6816d74ecb74c5abcfebd4047865ab9
- **41.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5d8a3b5e5f264826a93f2d8c7c2998a0
- **41.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a7cb03c904c4cc59598f4965085903b
- **42.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11d98495ffd44ca7bda8514556662741
- **42.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d937454976924aeab835e2cc58626a71
- **42.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b79bc99cab24438c8c409aff3579b41c
- **42.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 424de14e690b49a48e9f1e4f0742b12b
- **42.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65a503fe7ccd423d82ae41fca3ea8de4
- **43.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64b2d9eed5e54ed3888440c90678403d
- **43.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4acc599f4eb04343905d2b08c0e68359
- **43.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: cd08868dc95d44319c3951396e059aa4
- **44.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9a476b752af74cdab8d6496606291d9a
- **44.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78477a03a24a47a8ad1a8fa7f871cd28
- **44.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 12feea10b9134e1f83894bbfc835f1aa
- **44.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5ade535011954ae89acadc0c331593f5
- **45.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 4e813ea4cbda47d5b1a3eb83ab00feb2
- **45.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 95b5c85ab91a473884be43981e7de40e
- **45.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 30f32f8ee4ad400f8e89e18d3d96ad98
- **45.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a96b2f10e3c34b7887ea57b1d4956bc3
- **45.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88573eb2ee6345a1b7d41720c350bec3
- **46.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 036695426baf44ae9606803bec752c3b
- **46.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 54cc654203ee4a32ad9b0eb0ab437051
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f8206d6cf0ce4a25a9e237c839b15d95
- **46.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 58b43aacef90430a8005e104199bf30c
- **47.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6519a39321e24ba8abf8577b8d8ac839
- **47.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 5df8935f7957408ea395ebd6bb5d770b
- **47.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 492af21ed41a40b5ad48fb5205a6224b
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e2e282729794603a615ea01201d2c07
- **48.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b0d1b892a15b45dca9760936f84a870c
- **48.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 150a819ab9d14ca78a32d3377fd617b6
- **48.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 94026811e9414acbb6c7e5edb75b3a8e
- **48.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cb82f00d04464161894a0abce952f9d8
- **48.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35e24adedc9c400b9cf5c770f7ac8be0
- **49.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e452e8a4502e42d78de992f6b2100bda
- **49.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28cbf7c721f748bba51f855abd98e6d7
- **49.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1c6ae6d2363847f6b39cbb93520a65b8
- **50.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a5f3c1af6b304f19b3dc0ee84d719907
- **50.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81e90d67c2d14b14ba51e6ceda1b40f3
- **50.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a560eab627f4c108efcec9aaa2308d4
- **50.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d3d1ef4b3cb4e7db3afa2e10687ed9a
- **51.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 68e1cb5716304c798af297cf6c02b343
- **51.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 612231adb40e41a2a1a8ce19b0c30994
- **51.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2905d69461574ef78006271afde933d7
- **51.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0c4570816c340e29dcbe2792605e3c6
- **51.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ed85c4f675541579705540f044693a8
- **52.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: c034bb90201e4fb28bec6084ce6f813d
- **52.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4ee5f3d53e9f4326acaccbb316706966
- **52.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1bc5c1cfb4094b28bde2d33964966e6e
- **52.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e4efe46963c843a7a4c43922a3011995
- **53.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b81c3ca0e8c41bd8cc6994c9ad47ed0
- **53.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 5ad847e4aecf42dbb65e9a54a8f6118e
- **53.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 82ff739d1a1b4b229fdb877e9851d12f
- **53.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f6d3b9fcf50449fb44d734b9ffa1800
- **54.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 56cc1c48bf8241aeb68e4221d5a2e4df
- **54.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 506a0b6e2ee449f3936b2cb614a1b505
- **54.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 17f44009c2cc47e5b244277767857cc5
- **54.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 519d4c59f6914ae686bedbd270f655cc
- **54.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87d9304f933143a58194bcc435d11f25
- **55.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7fe056d4daf04123af94f325e3ae1343
- **55.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e98b54049754e28bd1e317f697d7914
- **55.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1d3902cf77ae4511a5c523340dcbb792
- **56.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d3e1cd83593241a9a21e330389418027
- **56.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60e41a9ad4b64024944d2fb3c2a2cec1
- **56.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 98b2fc06db0f4a4291a272ab6609b3d8
- **56.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: faa9db7f73804c01a2e08862c5545f1c
- **57.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8a458cb3860c4fe49246757e0977799e
- **57.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 606aaea3fa134a45b0059570cb38abcb
- **57.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d9e769c5a6e466d8e5869503f33c5f1
- **57.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6db3301e35d7462490418f7e7ef9b08e
- **57.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5ddf34484c04d72b39aa00cfcd3bac6
- **58.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 2d11bddedfb248fca440c556628aaa8a
- **58.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 64a1192c44d74c189ddef5e047310cfd
- **58.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14c4fdbe5ccf4469bd88f389a60b75eb
- **58.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b86d3f45635546e1bbaa880ff62511ac
- **59.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5dbcac57e4c8405a9bd314b5bd1492a5
- **59.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5cf27fa2c329422ab227dbf6b24fa95a
- **59.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8e94ee2dbfdb48e381afec907c27cb0c
- **59.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 06980d1b94b64f79b6e54a6190088fa0
- **60.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 527c3427b1ff482691dc3df9a330f4ae
- **60.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 426155d2c1a34f7aa9e0538a41942de5
- **60.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: af4a9f96f4444c58a786b18c7ff713e4
- **60.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d71231958aec47eeb5acf8b40457c0dc
- **60.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 689e0d961c6b4e2db6be9f9df0f85525
- **61.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 55bc83b1abdc4f11a3c83f2502784252
- **61.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47bd3edf68f7473eb10f37a3cdf923af
- **61.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: a48b047dfb644160b383dd57949a04c1
- **62.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 475e5951b38347798a92ba211b9171c5
- **62.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4bbe022725fb4fba9979156b27c584c2
- **62.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4ccf810b33f54f4d9ab4f9c72e820e93
- **62.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffeb2afd26c34d48a1bd0fc2e6dff9e2
- **63.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 50d8e1ac4d5d446486c05d4b93016b1b
- **63.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1e7d36c879414c16b576440ee8e825c5
- **63.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed6e793e9ad94703abdea9dc8ae48a8c
- **63.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76fa154cc1074496b0371bdd2eb699f2
- **63.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 23ff08511ee140a1946d627f6996fba5
- **64.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 9f0ca09c70e64c4fbb3776d870686ae4
- **64.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b05c5b7519bd4dd698089168a470b698
- **64.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bac7e0cced004a9fb6124ee327569317
- **64.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93d63cc12f6c4848b2478b73395eeb89
- **65.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c63741d20d9e464eb0d135e8f060f1e7
- **65.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 182235e6294d4ec29ac9d2c9927ac02d
- **65.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 58db2c1b8deb4410b6906cc6fa8e135e
- **65.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fbc4cb24f7384830b0a0787be62ada48
- **66.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 200b7b9857674a74889554f94056aa32
- **66.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b1840dd3ab4475a97a553e35aa2d7f7
- **66.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: beb036e06827490390eb3292431cc424
- **66.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e8c5070df68f4c25b28511be1fdc0e2b
- **66.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6481e7947d054c8f98f1211f4b35897e
- **67.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6829f71072ca459b85939ba6bd0e7d14
- **67.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3ade0f27d871482a80f4681781552073
- **67.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 8341949a01784c42a70697b180b85d7f
- **68.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6c72251abe814fe7ad194a545d1c4c81
- **68.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1356d434970d4226849f431a2d49a19e
- **68.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: db93e77542644ac59abfe4535fa2232c
- **68.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 206e678fe90d494489ef6ae74a054d16
- **69.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 50016143977140a9bb38eb60d61ec9d6
- **69.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: eac7a0f295044a72882c6a7109c0c869
- **69.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8fa52a8b61d643749fd217d4098b8f23
- **69.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d5380216960f4add9b8ea0afb03a6f5a
- **69.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f7f66050649448039aebab3df2d1d082
- **70.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: b66c51370e0e4b11bc14575ca75e32bb
- **70.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4d66a4baafc34ad78b7636d1f6d25377
- **70.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 06698442d492450aab02c7a99b0016b5
- **70.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e48758e1b40141e090cbd5b3cfe5a0d8
- **71.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b29020628158473ca952818fdb9b571d
- **71.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: cb235a945d1c4b67a96bce285d65b288
- **71.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a45ab9e7124d48dea19885ff8c0949fe
- **71.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b950fbbb571c43bf8a2ba2f6e9f63b88
- **72.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fb0d5ac1afce4cf19dfa4edbc3ac2a45
- **72.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0fd9fd9b1e84460ba5e56c54fb7fdc52
- **72.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 03c5be4088ed4d7a87fa9efa176f552e
- **72.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bf0031dbbccf44c392f57f49bae6f335
- **72.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f5c5d7f0d9f84463a09d494f70b02c00
- **73.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c59bcd87256474ea13989fc01e5981f
- **73.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b0349608e9d4fe89309c392efba92ae
- **73.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 492e1ddb5d474138999b9f262a79f1d0
- **74.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e5b4b9520510466c99a09ed20a3091bf
- **74.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df3ccf01759046a0aa06defed1083772
- **74.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 61e837b1bc4c4be68fc80ff088e9f8ca
- **74.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c9e378412c034a16bfc513f7c2265252
- **75.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7c1c9999afcb408492a5da42326e8b15
- **75.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8769285ceefd4282b9d655ecf446d975
- **75.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88f6a31c8009493e84cfeff2812d7b6e
- **75.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc5ea6c6a2cf4d709cae4f86d55cf752
- **75.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd88cde96b2345609a0e84969c72871c
- **76.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2c92060b951b4325880be60fa094e7b9
- **76.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 13ee6d08f8934fb3b65c2e9a8161d859
- **76.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a30f4a78996642bcb517ce6255ea46b2
- **76.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3dc1fa367aa4ed190b7e15e5b0432dc
- **77.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64589a83ac6d47e2a74c8728ce743054
- **77.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 4f53dc70b803455cba3f3fd00bcf627c
- **77.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 06fe0d4bdc7b4c2ebfa6c2d93ec47949
- **77.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3d152cb158e4354943ece0465ffd1e6
- **78.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c78d7c74f86f4a99b75ae8a0c37354e2
- **78.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3720ab0e20a4f489105d52bdffe17ae
- **78.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c5802ac6d5084c0c814a67f33c38675f
- **78.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 24217bfe171747809e6fb505b7ad26f7
- **78.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7231b0ef99424e889ae1193eea52e5b0
- **79.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cdef77e9a60148adaadc0cb874b250d9
- **79.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: acdd0c90bb1e4b3cac8881bc4cb8097b
- **79.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: cdb41ae7ed33408e8f8706b48bdb2c83
- **80.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f63dbe3dfb344de9ad7f15b48cbbe179
- **80.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 965e6401cf204919a7c7a1aebb222cce
- **80.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2468f476cd74998b807848a68ce0172
- **80.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9be61b4e87554e46871b4f7f473f6444
- **81.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: fb3b7d82b23449d6bd23ca5bc61ba0eb
- **81.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e656d0f0dd814215ae26d016ecfb9a6b
- **81.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7fbe32d1fdc749dea797ca28755d6a4c
- **81.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ab434dbf2f5444688eef972a5ad9ec37
- **81.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 055d38a7789740589608d1eb97796d11
- **82.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4043b9112eed4eaaa30131fdb4d75117
- **82.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7dfa26d0395b472e9faea0d774bb2852
- **82.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6ce883eb16e946579491a06b670728c9
- **82.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d6b569bd47b4c8d973fddaea9b0af12
- **83.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77b248480bbf4cf6b011ed832f62ed3a
- **83.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: bc82f2c9d00c4370b1dbfe98ec1cec0f
- **83.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0333796d80fc47f4a25a6be7c0a142f1
- **83.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 25271666b23043beace38b842365d3fa
- **84.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ac8311b92d14294b092fc31dcc05743
- **84.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c38faf36785f4de1b8cfd9e6846c4b23
- **84.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b10ecdee7b624a7f8dbe635b81aa53fa
- **84.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 85797a5188e14dcba607fc58ded47d9a
- **84.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f9d2ad1d773d498f8bfdff24d77dc8bd
- **85.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e4d62b68a752490ca6d10f853f118ea6
- **85.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e0a9062860224594a1dd9b5e782a3ecc
- **85.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 01868c86362c4144a2c3f4146d053179
- **86.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c442c1a6881d4c62b7b2a6c50f582804
- **86.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 10fce23722404ea4a4053026c81a88c5
- **86.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af480d5433cb4165bff36b35291bb897
- **86.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 445fdd76f76140078b3976cb5602ccaf
- **87.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: d624d0f2b8d24aecbc59d34dae2a736d
- **87.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7b9904b530574fe08330c4083294c170
- **87.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ddf9382ec38f441884a47bfceafbd18e
- **87.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d028edc31628439cbd4f7f6ac21f7020
- **87.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 299724ff6a45421eb7d11087e055d13e
- **88.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f0cdf18dbd9f445ab6ae5b412a86c007
- **88.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b2c2e658f1d44428b018496d71fb8e5d
- **88.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 34076d79d2ad4df0a097f8b08cc0f47f
- **88.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 32efba1e5041410fb1c7e0aab09767d4
- **89.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95d16ed95aa54e3aa609ba8686cc837e
- **89.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 88f04c0a764446268d18cf9cb65548fd
- **89.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 06146474966a4921938f72199b0c23f0
- **89.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d648b50c3334ad79cfc0f20cc93acd9
- **90.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a0413e9265a458a8be715ab8e77b7ea
- **90.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1260705227d4a988813e5490e4ff2bf
- **90.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1053627388ff4ad7957813b1aecbb1c1
- **90.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 84c8f0283176454bbc4536efc5cf1c0c
- **90.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d19daee1b13249c28814e5210be37203
- **91.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9eb7c0d82604f928835bbb9836608bd
- **91.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34e736b14d4d4700a1f5b30f874139fd
- **91.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: f1b415b42f534b70be033a2adde18bcd
- **92.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 837e1b03ed3f4cd5b428e50fda3a6818
- **92.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 48b92aedf6c64b5d9cf5b560e6d00c9a
- **92.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fd0112f76378440f8cb6cdea48aa0d1d
- **92.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9e0c12e14865467aa827193f0d24c16b
- **93.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 7c8ffb5001064a2babf2be229b57ffb9
- **93.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 55c7a6b40b4f41168e3272f259a5437a
- **93.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 43685fe442974ad79027306535e26e9b
- **93.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0d8dea65fab143579c4dc1f5b9b90451
- **93.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6759f4a0b84d40ff9f2a2c22a09a42f0
- **94.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3b52562d31c745e28ca80d5db21c34bd
- **94.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e08c83f728cd4f3e87c38cc548463f3e
- **94.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: edf89893c6d746e780a0c62939ce6f98
- **94.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad58c675fe474099882009bd191d21ca
- **95.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aaea1c47c3144713aa4be61cb7626ed2
- **95.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1900; action={"params": {"button": "left", "x": 800, "y": 596}, "tool": "click"}; visual=unclear; refs: 576102d37ec248f195c315bd05056f60
- **95.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 596}; refs: 17b64923dbab4455abb78b125013635f
- **95.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 38eaf4be4e6a493d9f47367999e7b93f
- **95.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1904; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 96.4s; refs: 1f399736273c4bf89769b52053dac085, b8c6fef187194da4a48dec34ebf39f48, b89c7046a9c74e8ba6410278e45cb487, +4 trace refs
- **95.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e34e91864c034b12acd6ba0a744d120a
- **96.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1932; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 581d81390a414b38b43f1a10e9aac7b2
- **96.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: df5f8572ab6d4668a18e45c86f85a9f8
- **96.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9db297a1b47b48c4bb9b7ab4ce6c1bb1
- **96.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce053e53cca14bcc92f06bd6eb7939e5
- **97.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 68a06a690aa7452cbf1ca435b4744876
- **97.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1940; action={"params": {"button": "left", "x": 800, "y": 336}, "tool": "click"}; visual=unclear; refs: 91b5e561b52c401ba9d0a82ec1324f46
- **97.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 336}; refs: fae60bf790954bc3a07433330e28a93c
- **97.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 66259e1228c344aca4105d52beb56ae7
- **97.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1944; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 98.4s; refs: 9a07363a2acc43fd8d65b977c5ad19ed, b062295be7c24251a1a29b07cb34c4a4, 49ade02968f04563b8b058f3af74f33a, +4 trace refs
- **97.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31304a8912604265972d7b4d390e3508
- **98.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 3660d50745a747a691ccd51b7d2aed2d
- **98.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cf19febc76be431e9c0f295c05865d9c
- **98.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3867ebfb861d49cf84197bd7b1ccf98e
- **98.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9b23dcbf009b424c9a07f8f0dd508786
- **99.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df6c6be96f3549388668534ca9d50f59
- **99.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 25e7210d28cf4bb595cae41cf96f0d59
- **99.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63a8980386cb4615b5ef795061132f71
- **99.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:1996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a70187db32749d8b9591f600cd54126
- **100.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc89f6366171407ebe9dfac65b76ee74
- **100.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2008; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 6ed5a1287b4347058b55ebf5ad358385
- **100.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e894e0bf8819486789dccc0b0b6d53a4
- **100.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53e45ac534f0437a98d62370da6e20a1
- **101.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2020; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47984d43cd84443aa5c08ce1644102ea
- **101.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ff16b05d3ef4da398a14c1eabcc8fb0
- **101.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 428f7a82e3964704b4a2fa78c914e59f
- **101.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c3ba016a5f3443d597e18300a7d56f07
- **101.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5dd6ad84693d44f79f334011fad563bb
- **102.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b229b4b92624185bf19d989dbe7d561
- **102.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 957934e53f8746038d375ff19fcec933
- **102.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2056; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 43523bf66bd34a6f8bf1988f92d1ba99
- **103.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0f81c47cba964d7e84419d96f074a360
- **103.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6365249e08734c0c8214934bd002760c
- **103.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9fc5df45236d449298a20abb68c3362a
- **103.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 919ad6fee61f4ae6b6fa8fc3dd6200c9
- **104.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7ff5d168e88f44728c16f53cf5511119
- **104.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 89a9bf9e571b492a8d7feb499d8c377b
- **104.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c60cc48d833f49fd89908bc5947139cf
- **104.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3d036439cd94d219cc689c89f35f434
- **104.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2d4af1564154f20945d647d0a2cff82
- **105.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: ca3d701bb9e345a89a1813fb325fe14c
- **105.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 274fc69cb1c0441a8e90cc121fb181d6
- **105.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7feeeb3288f455b8a4c4b7522c519ca
- **105.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 599c63595ec2403b88cb793669962fea
- **106.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a6ab947858c4fc5a6f9a288b4bda3b0
- **106.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 704202ea5bab4ae0b673256c5201985f
- **106.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5700fdc88e564623a606ed783ccb4c2b
- **106.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 504cf614317b4c259ee917ea2a53346f
- **107.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ada6b7910e64b3588931070db69b674
- **107.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7af53dc0cace43609e1282a015f22c00
- **107.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2152; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 56924e6fc3c14ce785774123c0b05618
- **107.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1b5cdb4b4e0742a8abcd824fe6f8f790
- **107.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 41ec6fe164164a2986987dd55eeeb70e
- **108.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 571ff832d1724ad2b0dec5d16cfa505f
- **108.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75318f2d1134485e90aad3655498a7dc
- **108.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2176; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8f8c9675915346d8abc6fbbb416572b2
- **109.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 33fd434c7c684c0a832f72190469dba8
- **109.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f17480806b7e46a3a4560c19e7e32407
- **109.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3cd2e7a8c1944be88c9dda571477e0bf
- **109.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0f263d8c2a2453e8f7ebc3adc96c616
- **110.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2200; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 8507753030bc4fd3b9ed8a588db993da
- **110.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4c33330934924cd1bdf979fe56e923fe
- **110.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 10fd8989608f482fa49c3526aa03d22e
- **110.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47c13cd8de2949a9aba01f1d309c700c
- **110.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b287359d6284f7191eeae0ddd7a548c
- **111.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2224; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: acaaa75ca52041cf917eaf63b35c7f50
- **111.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6c3e37895eaa408dba5e3d42d875c214
- **111.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f117fee30e046a29ebae0c1878e9d75
- **111.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8bd2c78fa0b241d2ac0bb7a0bef9b99a
- **112.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91c2cd990f0e45c68288e31862b935ed
- **112.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2248; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 94f1e19a4c6548e08a064b2d04bc3b57
- **112.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6acaebfb216d49d8b386ffdeac622812
- **112.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2f4f7695b8f4c3886d8db136fd4c55d
- **113.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d35e99b605d44ac4911f8a7ff36c0293
- **113.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cf0d8d9e4a3b4661aecc00d10386939b
- **113.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7a10dc6130ac455a94972b656b2af11d
- **113.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b2fc3fb515604a1bba35bb713f48d905
- **113.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b8698df338af4f13a14f7eceb7f8339c
- **114.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 094b66b1aa8d4225ad8b571da695e68c
- **114.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8bbd8ee8fc7648118abf2268adcafbb7
- **114.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2296; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 4c16803c464e436183274e2a240b71e8
- **115.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a95517d58f7346d9bd5bcd65ee807be0
- **115.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f9931cacd474a7c9cdddee71422f854
- **115.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2fab6bcc2fea4f21ba721372f1783e4d
- **115.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 614407e2624042d58db62127e110694e
- **116.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2abee87f5a9e48bf81be29c04b546116
- **116.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 89ae4cad0d1049baaebb16a7ce558689
- **116.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa9c0f954624464bab07e3a39f15bcd3
- **116.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a04619eef22d4305b40bb907de645c9b
- **116.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35f16a70549c462e9b051663f13be514
- **117.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2344; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: adc25630afec489d859d7dcea8614740
- **117.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 596046354ab1400597f6f650a875cf1e
- **117.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9737ce516283486a944653bbac679f75
- **117.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a4070c072754574a90fae48c97d2cf6
- **118.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 122bdbefe4994014973518a5edc06158
- **118.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2368; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: ac490906ae244b9f91e6378ca06c465f
- **118.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d3af97800c304fdab81e404a8929ede7
- **118.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f81c0add6c640f49b15df7fab080343
- **119.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 169982475ef548438cce24fda8525bed
- **119.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 626f52d87986419cba24accae7080c0b
- **119.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2392; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 633ca864098345ae843ea76d99d2cd20
- **119.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4c22c0c453b843dd837ad07ee42cb249
- **119.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 009898480b2e4ff2a886cdc10bbd0088
- **120.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1253ebeaef34c88972c40bfe73fe842
- **120.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5572345f79a847f38f269b2509aeec3b
- **120.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2416; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 201c0d7e416a43298f971b6e625bcb3a
- **121.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f1b7fa34838d4e4f844c4f69ae05d107
- **121.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: facf1e594b36490889682549556a9e43
- **121.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72a73090b8f5463ebbac9780395fcb11
- **121.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c384773cab474fc4a4bc69150a27bd33
- **122.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2440; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 083799db3239495fa8eac34024a6c40d
- **122.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c16f6f4b7aa64f2a8e7cb8a87eb78497
- **122.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ab144a660611433cab556a50f12618d0
- **122.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b12e2584c94e453bbf7f258bb4a6f5ba
- **122.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9baf970fe9c249e681e8620136475212
- **123.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2464; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2112985fdb2443fdbe42c9280fe5460f
- **123.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d8114350ba6e48d0830f4a7ff044e9a7
- **123.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d8d98db250fb4ab4852b2659457ae5f9
- **123.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b7caa36a3bb4d73a44a5da2688f4068
- **124.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d53a9cbbb2142b1aab2525122b8fbd4
- **124.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2488; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: eee9864100c447648e27cd423603f45d
- **124.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ed395273ca6c4bdaa534a04af484350f
- **124.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c11ea1b248724234b978d88b57b4cbd7
- **125.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66aefb36a9d94a86bc1f254579d755bf
- **125.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3597c324249422286998b6f47159f40
- **125.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2512; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dbb5698f25af46c9bb4b8b773bb1c36a
- **125.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d3465eae89744618807354c5900d64b1
- **125.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a6e46ac18f84c23ac4b38f566c25832
- **126.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac03cbcfc13348a3b2e3586385b5aac2
- **126.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 523c115a7d504ec4a835ae1977b7fc08
- **126.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2536; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 7887a7fe01de4b1ebdc602b0ce1063da
- **127.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3106069bf20b4f4f928bef7a20518f20
- **127.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e9b3ed5441f34645b97caa0ee3358692
- **127.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77a8749c37bc4142911248f8b20d75c3
- **127.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8b5cc530eb564b0db5bba11a0234b025
- **128.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2560; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8f62b0cecebc4093adc8db57cf887d35
- **128.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c36e2db858ed460ca46d3cbe51d38752
- **128.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95af0dd34e514fe4ad1e88d8de6fabec
- **128.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 742e7ee1e84e4825978084b0c8a81577
- **128.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 62e6ac15860c477eb6fd93cf516add44
- **129.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2584; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d300a8b7c0024cda9578499c0bab5ebe
- **129.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0eae752c69a94ebd8afcf3c865a363d4
- **129.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2532c5c9cb5b4b4a8a58021bbc7f3adc
- **129.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9da76098fbce44b2a72886aa492eb3c5
- **130.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47c0850443704c8e8e1305c4f6adc179
- **130.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2608; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: cdbc32b2b9d94fd3af872a2b3d4ecc76
- **130.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 661c3f47527f4d7cb50fcf4ca19be202
- **130.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f26dcd2ecda240aaa398b8d7bce0c7f9
- **131.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71c54aacb8a4400b8e5f989b361cb7e0
- **131.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 07d69e2a0834498b9f5061593b8e7653
- **131.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8d0c35c75a5d48c99ab31cfccf7e1616
- **131.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a77d0109b4874fd1be421a976228c1a5
- **131.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9cc7eb02ca5344f4abc77543c64a319c
- **132.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3d8f45b6d989463bad3de9164e3e2f61
- **132.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4922abfcf0c5471f94242c66839501b0
- **132.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2656; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 8cc1e037ebe246db97fd3e049bb88fd5
- **133.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2a4960c91cba48a89cf57c19c8b942c6
- **133.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d5b77acf2a145be8180a9ac989b7af0
- **133.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be5ab03d904446a4802f5578c024b4b7
- **133.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92ca5858651e417d8adec27405720237
- **134.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2680; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 681bd30a71ba4567a8bf107117e148b9
- **134.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 970f2bda243d42ae98cbe1d2b29b23ff
- **134.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6705dacb50704e2ca70b69a7d38b66e8
- **134.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 235ac06f8d1b4c55b9cdeaba4ad952f4
- **134.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e8365f94ee0421bb0dcebd7023dbd1a
- **135.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2704; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 551900f564084f1585709835f24aa289
- **135.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a8980d3c82d8433ca93d20abff1fba6c
- **135.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d63fdd3b60c433983feacd578e905b1
- **135.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e3956271f9884e1a9ea1b7a64c08e9f9
- **136.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7bdd31a0ccc54dd092b24bc44db00e4f
- **136.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2728; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: d75fbf66d0374e01a22b855a8e01dd39
- **136.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 994e4a3c13cd469aa9bc3e49dfa069f0
- **136.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37a967a252f741428d228fa34dc76d45
- **137.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 122c227475e8410f9dbf58009ea4db6a
- **137.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78b68b94f82a44ccbea2af9fb55f6c89
- **137.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2752; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7d07f6c4339a419f8c4fc2c66682730a
- **137.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3a5c18a1ac7441bc9424ec9605ceaec6
- **137.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 59364d17621c487080009958280f2bb3
- **138.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1e15135e76140078752ee8d87f3085b
- **138.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1891191ee9ee456e8314fedfecaee6fd
- **138.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2776; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: dc6666d9c53c42bcbcf8e0bc1a90fdba
- **139.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 64e3d908c89944079777e9f6205a069b
- **139.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 45f9aa57dfd3410baa78b37ff7a7b25f
- **139.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3d7c19fe8b6940289138435b93787b5a
- **139.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 100dd3d9ebc041f88f31fce8458eeec4
- **140.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2800; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fbe81651ca404668bcd8b972733a57a6
- **140.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7fc6c0938c284ac48fe797a8626f3efb
- **140.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4493f01884ea43ebba0356ef1ef9d7cf
- **140.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2812; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 79835a7afc8a4af3ab1c49abb829dd94
- **140.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 998ce829696e405c9d21704669adf274
- **141.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2824; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0faca175991e4cf58177909498d26a3f
- **141.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ea4f1f6bd69d41b4a406928b733f94ff
- **141.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0758c35cc4b44c72af5fe4160c63c417
- **141.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2836; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7edc7a6db7cf46eea759783ae643c786
- **142.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9975bd2a72714104a8febd97c6d5673c
- **142.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2848; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 5c921ba74c6d4f2cac462a3e4227b7bc
- **142.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8c4222f2d2214253a9f11b6622707d8d
- **142.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 994ca9ae3dce4903b42ac080b96b7efa
- **143.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ed8486b38764035b8fa745a3022de9f
- **143.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e6c6819327644019408e79ed3eb9941
- **143.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2872; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d73013a831b04b0b9a8ed6b376af6ca8
- **143.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ef540a9f33f0452e846f6a4d9bcc8497
- **143.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: abd34ac578a54696b1c6669a29b48a88
- **144.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 134ab92d81c44fe29a7b4c68b3e0869b
- **144.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e825e261f5ab48bab7025c2ff954f777
- **144.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2896; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8a4d64847c744778868ad0c8ba8df22c
- **145.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 908ef58f513b40688e8620b9785e58a2
- **145.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 483cba02e911444a9a5c2f5a3d3cd80d
- **145.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fec976589a2948c090b29c5588762988
- **145.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a045f7d8e7ee49739001f818e8ebc131
- **146.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2920; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 777b06d8ecd24cf5bf45e1bcd263d485
- **146.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cc581e36a2e24a3e9624b692f39b1fb7
- **146.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c578b8b011b8409493c298d85c523a95
- **146.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ede7595812714fea9f3d421ed9b78338
- **146.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fdcccfbc06f6482ca0cb7f00e4d123b4
- **147.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2944; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e3f49d03a9424edda06002e4006dd8f0
- **147.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 910d0126f6014d70b6524c7aceeff890
- **147.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 64a61609c96a4a4d93f98ee6b8ab8b08
- **147.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63c340dbe0784246b88ef754306e2a88
- **148.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c2a699f084044deb551d6f88e164400
- **148.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2968; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c4366fc4f0a84cb09c479b9bd0607521
- **148.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 28a486e2eaa149b887a0ea6b3f1ebadf
- **148.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 976bcc5db94743549921c222a94419ec
- **149.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a3bf50282914422a4880c5457b55805
- **149.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9af34649471d449e91e806ea085a00b2
- **149.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:2992; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: d6d3cdeef9fb4dc7b3ed0ecf3c05f57e
- **149.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c8cf428191194c4fa71012f31bdc4466
- **149.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8f0abf4906484a589b6ade93d6d674f4
- **150.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c30daaa6c97b41e0a02623f797dc1568
- **150.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7694b52a059c4cfa91d130c966a3cd9b
- **150.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3016; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: fbc42ba97d37422f9cdddc9b27bd73e0
- **151.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c74205cc60624d2d8b1fe29f270d7bbf
- **151.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b8545abaff64832a557dbbb64d4046c
- **151.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44484a74e9d147fc9a355e3a1fcd6e52
- **151.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 340ebb85b0f941f6b25ef3401f5804bd
- **152.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3040; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 86826a2c972f425382d5fc1674a0f6cb
- **152.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fcc7dda1c2b64f6187dfb90f8accf559
- **152.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7102084672444edbc10e10188f54dcf
- **152.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e9be174beeb8481f9552b9ebe3ce26d7
- **152.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0766293a2832491d8136d92b161c0cbd
- **153.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3064; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 0a4cf26872a24e7082d292a9c768d1c0
- **153.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1b7d1288a0a74702a275d78e0e0b3ed4
- **153.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c0711a511ed422b85f1db87297e609e
- **153.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1d2c4be3a34b4663b88081b80ce788bd
- **154.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc7408203a4a47a5a4d1ad31feff62be
- **154.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0a1718ab34764690b5c312ca6bcfa09e
- **154.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 14f80d5e9cc34b9d8e98bf6cfa7ce8ca
- **154.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7559db9c5c5748d4892d22a507e3b282
- **155.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 10277eaa7a5d44e8a2cd2801e0c417e5
- **155.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 00a2a14c400b473eb7906ad4a79f807c
- **155.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3112; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 075261d3b04a40e7bca75c83dab2ba7b
- **155.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 16451d9258554160b9cb31c740891279
- **155.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e8085038b749454595f8c84341fb434d
- **156.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0ece2457724e417b8534d3fdd0299e04
- **156.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f1a0f55aa5c44bbe904caf3926657eb2
- **156.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 25f1d93835c84c809d8ee4bd992bd467
- **157.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 491d6fd5dd6e43eb89f04b471388a2c8
- **157.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1612803ffd8e42f79958818f9570cf1b
- **157.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e1822987f3c941418ef10ec96bf3d111
- **157.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c883b57214024b658cffa0191039b279
- **158.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: d2e683b7d72441f791dd03b8c55ccaa7
- **158.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fedd44eba9ea4f7ba868507b385fed26
- **158.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 792e8adaf12f48128e547e3428b3e747
- **158.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57bfb672325a4049b8b4d084e1eabd4f
- **158.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: edc4f71ebb5a453b9f5e36b7acfb5b71
- **159.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3184; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: e9336b591c06458ab204ba1ee9cc0261
- **159.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e426f7a5dcb94018bde9438f7434cf42
- **159.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bddf5f33411440d49c34d1e11d358e24
- **159.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e5f91f24d61e429db04ef2efa34c4619
- **160.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e511f06d3d741bc8031ebe507ad83a7
- **160.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 25a0f4fa36a4409288ae98ff220ccf4b
- **160.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 13ecdec911364c3896c4f9194b0e70cc
- **160.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c53852bd05e4a7ab26a11cfe196a30a
- **161.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0bfedf8670d44f06bc8f2012653d3d7e
- **161.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e375d5c235e4f2d90676ce7d942fcad
- **161.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3232; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5d4f073d68214a28a0dae19e44d56c65
- **161.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b5ef806941f941d88dc23dc02585ce34
- **161.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b9e3c86c89e40269433c37ae4cbf7bf
- **162.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 901610609ae44875b39c21e54f6bb7ac
- **162.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a04eb3ce7fc4ff3992fe888fc5f02f8
- **162.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b8d62646f1064f13abff8537432fd6a6
- **163.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2f20d3828435421a9c294787938ea328
- **163.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 89b4dfa0fa194eeda99c75c75eba000c
- **163.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad835992f6b64e8bac19bb917fcb1b02
- **163.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b7f6918792f493e8f6c1b29573b94f6
- **164.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3280; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d4589a9cdfc24419802d6acd8a8c7169
- **164.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7a2d12259d6f4ec58e9353e62a00459d
- **164.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1cb4de44c8264dbf8343b490e03df8dc
- **164.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cfd3ce3e5e2f4cfbb22595051ac2649d
- **164.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: feb7e345d45045ab87e21243b67f29f2
- **165.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3304; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: d15f336bfe0b4382a133f7e6a3788c0d
- **165.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e7d0ab54e57d4d6581a2d96dec465b59
- **165.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 851f50f6eb1d4eef8d6f7d5272a78a6c
- **165.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c94e7037c6394a16b693a6e66b9077d0
- **166.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1259ae799075479a95020b1027d38a93
- **166.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3328; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7b9486d81e674f16b9210a228af1bd54
- **166.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ddcef081a8f346dbae5a3bc476b73882
- **166.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12b2693c36f94c419b0f744d156c35d8
- **167.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 549a2bce8e3a4505a297c6b3b8e8f875
- **167.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49a570666f2f4c98a7349319a3813549
- **167.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3352; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: dddead9543ae4049a19ba3d027bd49ae
- **167.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: df67a2696f0c483a822754fa5df93717
- **167.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16ec3e2313e444bcbb09194c19aa3288
- **168.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3de230568e24fe98f2a8bc99d73163e
- **168.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b02645f3fbe94bfba31bccd694388754
- **168.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3376; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: fae494bb59f847328fa70864361473dd
- **169.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 65733ebefa3b4763a830b214261b31f8
- **169.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 13f5af0c1cda48a6b7de962e89870f0a
- **169.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b7174b1eb3540229729a61759354d92
- **169.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 19b99fdb1ecc4a378ecfa89903aa45b1
- **170.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3400; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: f19ab78407784b1db468b28a584f5b20
- **170.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a73795606a7b4d00ad62dc7c4c4242d8
- **170.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8029a61760b54dbabd1df81657c2ce72
- **170.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3412; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fa05d7fc586b40a6b7bf23e69ee6fd5b
- **170.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ea0b4c7eef64a48bfa3f7fe8b77b3b7
- **171.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3424; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: a09a8533d6284ee99f7cac3a0c58cd26
- **171.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 552fecd3910147e282f9889eac2346ff
- **171.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c0830e06e61147298aec390855b2ad74
- **171.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3436; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 36b52ad0eaa840e1aa7dd3344f818ba9
- **172.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 619893975352450eb175a1f32bc20070
- **172.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3448; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 675964ace4cf47c7a5d0537767aeb16a
- **172.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6facda2fbadb4e21a784093e8b0db90a
- **172.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d6641380c374d71ae2c600fb17f9148
- **173.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bdb8df9ad77448d9a40fc845c6c44d9a
- **173.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6ca49a20227a48d9a930c7f6dfd37547
- **173.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3472; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 10b1c7055bb4478da97d09135eed272d
- **173.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c11629b0fe764ee18e8fd50ed8f6f7b7
- **173.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a8e41c3344543d180e9ca8d99abde2d
- **174.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 264d91fec16645adbed5d5ed422d8eeb
- **174.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 201b7d7543f346c08bd57651dd09fad8
- **175.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: fe0ff09d2a3d4aa690b12144fbe84251
- **175.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 03ffea7204f447cdb0f2e5e7841acab5
- **175.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0759384a457b42c8b0ebfcb57b245d35
- **176.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 105588fcbe0f42c69c16df35eca750ab
- **176.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 857c5202e6c145729f6e81c6540e4316
- **176.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3536; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: b760dc0b99c448298426254d06a3735f
- **177.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 40b3b8ce9f044b398b4badbbce3d3033
- **177.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d3e0a01fdf54b839bc36414f5202e79
- **177.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca6cf8bb71894e5f9bacdf0591022a9e
- **177.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ebb82f5a5d34a6ca708d083cdc1b0c5
- **178.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3568; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: d0086d840cd84695b1e401aaed6c44be
- **178.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c657c57436ab42889a24ee1b5db9fb6d
- **178.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 66e4026f28114ec2984a3ee1887518f8
- **179.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 89636c4349d045568688c7d03c209c24
- **179.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2651957a731f477490d4496348f50e30
- **180.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3600; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c86ac77986d34dfcb4eee6a7a477cace
- **180.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6bbc01f1fd2443af90179df45d4a5129
- **180.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b76eec540d3641dc810df42dcc7258a1
- **180.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 20787118058e4cffb0f76597925a5d27
- **181.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47ea44b73c0a4bd3a1056c7b0c4a9022
- **181.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 2c7447432d3a4aa9b91b820fdb0bcefe
- **182.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1f902ebe508c4f9b816ce1748c7f0a4a
- **182.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1546a3b34f564692b645753c64b9f35b
- **182.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 752f63aebeb94c2fa10b496bfd851909
- **182.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef1f0091a95a466db5aa5e33565f04ac
- **183.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3664; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b5b9538601d14934b0d76428fd293c03
- **183.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 725218e1e7fb495ba55ef98526dac8ad
- **183.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70a1741efc704f46a8e2362aae3d7437
- **184.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af3b50955b124616b20cbd0e460716f7
- **184.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f738093f10ec4414af4d2eda25dd6f83
- **184.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3696; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 38accc18e68344a291ca314fbda89d9d
- **185.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b8da9ab8cd2349699a836f6ab90882c9
- **185.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57c35a39697544a180eb93057a1c53f6
- **185.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea8339baa81d4d969d95afd41ff48327
- **185.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 99bac50f8e3042fea36f70133374331c
- **186.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3728; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 06a84f809d2144ec966d92371552a1d9
- **186.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: edda2baf50d7484c81b87825ed18dec2
- **186.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d0d6faaf04d45d9b778bd4ec53d2c9e
- **187.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 08b3e89d08fd4fda98ffea77eaabbf04
- **187.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b94e340c10984808958a2a4d4c55c9da
- **188.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7c25bcb6859545458ebea4cdce174854
- **188.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: dffa5d83aeab4539b374dd921d8eeafd
- **188.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6831d3aca8d64ab486089dbd1047c6dc
- **189.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92bc3dd9a6434456b7d3d4838319b252
- **189.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 03ae408211d74fe69b75da9fe6cf499f
- **190.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: e80e172705714319bd8eaa5d4062864a
- **190.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 41a3887576154bc3a032b626af1a9379
- **190.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 93975dd61a834d0c906e33470a259950
- **191.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8079a172ef8a46c39ca3d5ccbe09b7e3
- **191.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b275c6d61a045baae7ea896a932739c
- **191.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 9f7102cf8c514aefb21d3636745bac0b
- **191.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5b5e871c7fd0433f8b1a3519ffcb71aa
- **191.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 233b8678d7d64eda9ec0d8e380cf17a2
- **191.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3836; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7114ce5e9db2476bb91426fbf3d0f234
- **192.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fcb82db45eb54bf594194d629f8d4942
- **192.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3840; action={"params": {"button": "left", "x": 800, "y": 596}, "tool": "click"}; visual=unclear; refs: fb657844caaa426d80b7d9d3b13eb133
- **192.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 596}; refs: 1e652ec6c5bb4eb1ae98c8212776ff9c
- **192.20s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: a8fe35c40d964329abca4a36b0a4b6ed
- **192.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3844; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 193.2s; refs: d033db5108bb427196a407b9d447ed8a, 734245bbd1a84407b2d0f9a7aff4ae42, e9ea452d870c4fa2a833b510808ee140, +2 trace refs
- **192.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ceee156b66504ad79f1ded63349f2abb
- **193.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3872; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 3cced164eb7d4bad8a3a2e3a73f5283a
- **194.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f8a6a6abfe254b479638783a4ffb3daf
- **194.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6ebd3b6c29784828becbe8d22680bf5f
- **194.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a5afc7e02e7e4b9094c1625319a0b577
- **194.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6e138ce124848e9882da98821997a47
- **194.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3884; action={"params": {"button": "left", "x": 800, "y": 336}, "tool": "click"}; visual=unclear; refs: 82d8b14665544d70851b1321ddaa6d51
- **194.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "duration": 0.05, "x": 800, "y": 336}; refs: e6a2a064792441d0b11a645b11836127
- **194.40s | G4** Action feedback: running owner=gamescaling; actual_input=true; refs: 392277c915904efa990519522e4095fc
- **194.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3888; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 7 times through 195.6s; refs: 9134b763cfba40959a37899748943814, 36fe02a459444053bcb5364aa374c0e8, dfc675fbab934ebd9a3bbcca21544745, +4 trace refs
- **194.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d0710e9b86334a70a3be8fba7da8a71c
- **195.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3916; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: 1ac8bdc48d8e438fafb01cd454f42b25
- **196.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fe19380f50784da09c764d91b20c511e
- **196.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 131a12cc0170455183c2c0ce5eef2354
- **196.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3920; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 196.4s; refs: 50aea076bb044d85af631a9714f11a28, 990a9a5f157b4da2be1364d58fa8e0a9, 770f05262b6649aa952dfefbd18edd6b
- **196.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c95328f8c9674e70b746dd553a02f676
- **196.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]; visual=unclear; refs: a0de450494664642b59369e4027961d5
- **196.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b5c8deb7e14466ea1e34512324b0dd5
- **196.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b4fc14b9c4f24ab697a9129645508bb9
- **197.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12c2b014b1b342d98170543965e52dee
- **197.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3940; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: ad9ba83f3cbe49e1906ef58443de35f5
- **197.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1955fa967b4641a4a554f67f48856bc1
- **197.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18f629d074b8492f9245c4ce03cca21a
- **197.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 09d3064330634dc2a5b0ac3cecdae02b
- **198.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3960; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 67eefef2967c4820884967fc0702bb2f
- **198.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a1db047232d141488425e85d8edd4737
- **198.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 79ee0862ee77498aae7ed1d40094b006
- **199.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:3980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0fee10bbef704798b91e9f27dc843d89
- **199.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75dbba6fba4543ba856429023f01a2a8
- **200.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4000; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 6bb4807ece7746ad9292290a609d6cf8
- **200.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 34fa762f698546aca55551d1ddb8562f
- **200.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 96759fd4478b45f8b647148fc085f9f1
- **201.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4020; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 96aad529e1be489e9a91eddfc858f966
- **201.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1c1825eb75f64be7a7c390275a06f18f
- **202.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4040; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5ba7d0bea1144513bdc4704007c2af2f
- **202.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2cbe7c3238f74bac95373715a625acdf
- **202.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fefa7e2871694d0baec631c8b9de6a8c
- **203.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e7de8ac5d4744d54a09d6dfd8d17db76
- **203.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ff5b03a3f3a8473aaeb7d0f048317ce2
- **204.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4088; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d010d10ec9fb4020a2e8b4b915972ee4
- **204.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 51b2e4f836bb4f6e81cc246137457eef
- **204.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90664a445f5541618bdec10a6760d8e7
- **206.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 146fa62dace040638fdd895f5d0a9df4
- **206.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c88f2bbb0d6249a282078bafbda262ec
- **208.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 0c68dc102faa49a39a95aa00eb9368b9
- **208.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d4cb73639346486a8f5ceb1d1b451b8d
- **208.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f0b9065d4594594961802f28ef0f1a9
- **210.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 471442d24bfb4c038b0442bf6cf1ce94
- **210.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: be8329cec0694641819a127e9d57af7f
- **212.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4240; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 0309442fb7c14c998f2340669f3e3f35
- **212.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 051b79717bbc422684aa6c5d98f5c3b7
- **213.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4272; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7d16bc925378471b841616dcbb83d744
- **213.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cb23ac1083354242bb38fd41d12c7c4b
- **215.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4304; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 911a71481f7c477ca8f04a14bd34e049
- **215.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 978027bbc8534c48b60a206893a0d347
- **216.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4336; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 71ec9d0aa6f64742a40cba21bd35098e
- **217.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 25d8d9c30b22429db237f66e5bfd7f19
- **218.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 72dec1517292445a8ab78fbcf006f4d3
- **218.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bf92b6e985ca4b1c829aa2eac5075f1e
- **219.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7294e5e9f1f8443fb602d3651cd26764
- **220.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bfb603d7696b49a8babaf77db4962320
- **221.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4432; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ab7874c7a6a24e83be7cd374c7d6a5da
- **221.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6eca91968b844b7cb40ab976f990364d
- **221.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8031aead2eb54ec28510efd8b0dc1faf
- **223.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2d8d573f06ae477ea73981309d57e087
- **224.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3224224e2662455b97b3ebb6eb00424e
- **225.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a9533936a7464a3ebf2d037f095f18d9
- **226.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d39b6ebab165446fa084b57c2c120d3d
- **227.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7bdd112e90c84931b963d718efddff54
- **227.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6178853d971a496b9fb421b316ea4743
- **229.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 28db3d878b744cab98b68b3826ff4f7f
- **229.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 099808b30d8643c5b0e8cbf08f54488f
- **231.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ac51552a2c7942be97cba3a70e492f81
- **231.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4772ec9992b943fdb69cd4c645e5af6e
- **232.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ea169707d34f4c1c931a5b04f9e30276
- **232.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1a47b122f8b1457a987be238874ff5fc
- **234.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4696; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a5555f4ffeef417890ae253212f43783
- **235.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c52e3956eed845a5a1c2b8e019a97f2f
- **237.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 925777c74c9d49e0836d8c2dfa714634
- **237.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 148690f3242b4764a255b8b4ef5c962c
- **239.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7b549373ca414874ac1dffcd8f763553
- **239.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0e69a192fdc643499f33d7bb4c1586af
- **241.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4824; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 991bfa2d7c0d4405bf1c1bfe6f085e23
- **241.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 72c9587084f24ef9962e46d9a431ab32
- **244.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 97a58bfe1229468ab28395dbabb88c6c
- **244.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4c70e2a2374c4d9fbc65d5f3802d5a91
- **246.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 9b2c2f8fb3b248ee867827cb2236b1fd
- **246.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ce9095770b02478d96bf4353918db364
- **249.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:4980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dee7d85ceedd4b4e885fb95c4384ebe3
- **249.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ce516b047b94486083279b750bf526e7
- **251.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7deb9ed5f58446d8b238f5446ad21dc6
- **251.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9cf75b8ac9d641e287301665b381de04
- **253.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: e9aa30de5cd14556a7d221df4c1d18d8
- **253.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 63356c9a5be3410c9e1e19b8b4999e2d
- **255.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5112; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: ce64d8484dbd4de280b1059a516660a2
- **255.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cf2b3aed7cfe4eeaba564dc5edb09c97
- **257.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ad4aa98f88614048b443140901eaccfd
- **257.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a90f0cbc91fa47a98132531d8493b7ce
- **259.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 11e5370dd036427d866f814b429ee703
- **260.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4074a009ed2c470c81996cc04887f5ff
- **262.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a701e3d7ab3547b9913c68f7071aed21
- **263.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e3fb5accd2784daca3c02202be0f3809
- **265.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5304; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 555023205093400ab76f66f991d22976
- **265.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7d401852a1944203affcc069a6f520ac
- **268.00s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5360; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 775c1f4823cd4efcab3835a9b1328505
- **268.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5718faa10def4249955485a109477945
- **269.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2e8c10bea63b4f709208fce39e2aa191
- **270.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a260000857d244819b24ebad9f6307d6
- **271.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2c60b2b569e54e11bde4ec8a76f87ca2
- **272.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9c89325826f649069f5613d36be80450
- **274.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5488; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 9dc2da8a9c524e9cbfe66c55526177be
- **274.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e6e622d90ba34d1d92676682dc522b19
- **277.20s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5544; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: b630110aed2e4e3da2715439c6706d3b
- **277.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d8a8c1ff477e4729895ee5273693159c
- **279.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4f2d1a0fbe054e43bf850583f88e925f
- **279.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a8dee3e107b54dba98cec036a56f68fb
- **282.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5648; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 8e22f1710a5b4fb391e91e2fefa9f153
- **282.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6112d92d60164c0c9ff9dd3f00b5f739
- **285.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5712; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 33248d48671144bd9bffebb8bab5e979
- **285.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1f3672c58ace4460b709c8c20f2684e2
- **287.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 05849ecc09034473bff2ffbb1f092727
- **288.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 80afe84757a4441aa71bba6f0d20591d
- **289.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 224e11c0584142a597bd35c222a99790
- **290.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 45edb06c7cce4301af738187df13eb24
- **291.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5832; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 471f5477c57a422baaaf07291db9ca3f
- **291.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c65e0ff735724695b66941e3eef270ce
- **294.40s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5888; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 2c3dad8091ed4284ad697b28feab4f61
- **294.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c75fc7007297494480be56147b5af96f
- **297.60s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5952; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 3e83e850098b40e6b218762f3d132b25
- **297.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3ca9b08cfd2d485c9acd32759414eaea
- **299.80s | G3** Final behaviour source=gamescaling; obs=gga-1:cavebots:5996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7c998dea03fc4a198714bbeb356a6d09
- **324.67s | G4** Inputs released during interruption; refs: e07cb366e8944b5e83850a0ef80275ec

### off_line — 20261229T081923Z_r01_04_off_line_off_line

- **0.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8bf61b75594c4a5baa59c8d5e2ed6b95
- **0.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: decd5b6f5eb947e4ae981135384fe75a
- **0.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe1e82b6520345f589f7f75b57d9d4ef
- **0.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:8; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 003846ce8a2141d8a686a8b565558f8a
- **0.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7dec1548dc2449f58a46c0de09b3ead5
- **0.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 383a59289d204e1b8ab9509f8f927870
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c37e7444ade496987b3221e821fdc8d
- **0.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:16; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae7c1a4a6b7d41d89f9a61bbe8473cbc
- **1.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3bb34ce70904f4dbf6ab0fa3c2e08a4
- **1.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a61e0398d56f4f67ad00e4a9d67ee313
- **1.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a0ff92a70d84447fbd8ab0956eb5f4e8
- **1.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:24; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 98775e812cff4d009d190141441c22cb
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f5e453f511f4b84ad275ee8b8cf3ec5
- **1.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 7a21685978cf41a88e2599503f0fc1ca
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d93298acd85d4e84ac3416e6111378f4
- **1.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:32; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3186e9a1137e430b976e6341b8a1a3c8
- **1.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac14eb33713e47c2ac6ccb1229a323fb
- **1.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7e21c763e86144cd99e6d355835dde02
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c72d3f9ae0d54fc89a444732d9f4d1dd
- **2.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:40; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eb18bfbf174143cf83b670da94006813
- **2.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5092700a6a884ca1a4a7877cb80ffde8
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 3efbbdeba0d44265b5e92151fec6b530
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1307185763bc409ba0848289174b8058
- **2.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a265e43f32b4204a14f60d95603aa60
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b218e51cab6a44eb86117bdef9c8d722
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: ee79aa6c0cc34214a387a5ae8472db54
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e763e1dbe7ef44189903a2918f279e60
- **2.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9a8360a650d42ccafa68667e5b73cbc
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a656ab85c1a4c6dafdf275724a9e770
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: bdba3264d3d647fca6119cdab64f821e
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc75833dfc7841a5b8bdcac2ab1703ef
- **3.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f0a7c12c94334f778f958e8deda510c0
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 157909ffb01b48fb8b861889b9db8879
- **3.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 30f7e2ea2dd24f1b9c3752e976b0bc4f
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c08e14942b2c4a78a42e0a89af9af755
- **3.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dee682f1bfec4bceb9cf999a0029a488
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a05cb52b7914c30b39e578b82c46ff1
- **3.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d835c3df552f451a9ac5e1e1f2ac1262
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3026004acfb407da15af43a515ab2e5
- **4.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f81d6fc02fd4df4bbd695c6a42a0e5b
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1987679f33cd45548cbdbbe411d20e29
- **4.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 507d31395fc54ac1b2d1444557e3f254
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 416bc41ff3484359a8531e18be4771d4
- **4.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5d7cf0ce07ac445599ecd7ca86eabeb0
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c10c54f625e94429be2fbfec49d751ae
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f619a73cd10543eab697b238146ef1dd
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1e82c0629f54252bb1ab127622a06e7
- **4.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30cd4ff3477b41cda1e9f7e3f5ebef52
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 284a74aa541346718d786666f4ea940b
- **5.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cf6cef354ae84fcba9afae54570c829e
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: afa4414aa2a2435da34db8f84c289448
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cab2d3dc470442139350081d760a6ba5
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7fe527a7327e41fa94b8dc7ecb9f47b4
- **5.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 9801265c1d744bee80fc4da9bc2fb5aa
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1bc94874294d4f87b39612a514636eed
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 046dc0eaffd1404eba55d7cf4a65a13d
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28e07123be8e4119996e6122e441930b
- **5.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 44ad28bb8da445d29d1ecd0b07783970
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 859256f0e5ab4e78843cc9a55eaecc22
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8983f111c86e47f8a8fe1df9e1abbda1
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae7b61b192ad4262879850e693c6dd05
- **6.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 777f24ca768c4852b14e461df8f95259
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4460cef662a403c919655a17c5b4026
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f0b5e0ceba2a4b778489a777542e29fb
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 99a8784bc5a04af288a0a5d24ec72af7
- **6.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 13b013701dda4cc889d3444dba663a05
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 24c349a5c8f74bb4917238245676ba35
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 308a55e6df6f44929aeaa3ac9823c32d
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fcda8afea885433884dacaf7b3502dd4
- **7.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 4711f17996db483baaabd13e8c153f4b
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c31a626b52004500a5ae75247a6d6f5d
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5f35452c02d40afbd2c81d272b164df
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6cb23b168544e0db510bd328ce5662c
- **7.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9bd63ece2e504b1194d0f817d6105fee
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9be1dbca733d47afbb1026daf1df2d48
- **7.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 710eb3b911904c6cb352b98912b179ab
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4544987bfd5f4d6a9480f9a23e7331f8
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7228357b41a34b8ea30333634075ed85
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 64130498ebc54e96b077fc140e22d649
- **8.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae8db8544aab4c35b6a0cbbc3bf0b965
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 85ea2e188357433e9d29e31d8baaaf76
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: d48efc323eb14a079f698c78161acc34
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14ccbd4d20ac4e82a97ffe38e4e7a3c5
- **8.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 415c7dcf32d04672b2c4c5ab0cf60224
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a4b0d8a5862f4290b791446912ef8b48
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 677f906251c8452c826b929e1fb64836
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ccebc93b207547739868740b1feee0de
- **8.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d28e8df539e2440eb2c03abd1fa9ffd1
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a4d1c8a0947f4608983bf4adc4ea0f56
- **9.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 71e96d1e14894e47a9df7a75c728a416
- **9.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9434d735b13349b3939042629d8b13c6
- **9.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4ce4b91ad0c94aa8bc7b911feb96c1b8
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb36ebfc993d4ad4960bdf912c4e29bb
- **9.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 49ac292551464736b4d5dd1697de1ebd
- **9.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6c497f7478a497aa4d2817ef742fb12
- **9.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c74e902a2a84bc4a078f51417c91a68
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7c8bb00d9dde46ed91150fbff3223763
- **9.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: eb19208b252a4332b2a9135e5d8059de
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ff7d9b1d10e467bb35d04ff600a33e3
- **10.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7b9b3d4d7acd46809fa86ad99eb77548
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61a7f9d094234db1bfabdfd694b62c7d
- **10.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 7fc612206d3f4e2b9f0e561f2641d439
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 61fc34e6d2a74873b01492c74c8398a7
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a9bc214f976421f8781600fdea42012
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cdd602f0bbe343449db5e4154da8cb88
- **10.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 8d93b28ad7d14179b851879dedde8777
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 822d0f3449574ac590290e156958c3e4
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0352612791e24ae799b6b23eca2185f3
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8baa22be579a4520a5e5e5fb6a045493
- **11.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c0316e1dcfcd45aaacb8b98fd671806d
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69241e2ff2e94a718d88ddc8d687dd05
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8bfe128a68c0490887d96587f738a8f6
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45c4657a6a434eeca4dc9f5f12726c76
- **11.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 49e8fd4993364f35bc86401d9c453b88
- **11.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eee26c345ff646639facee52b9da6af4
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e90ff3b88a44436a0ed8bcd950d064f
- **11.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d9284b4e84f4c66abbc657a9877a2e3
- **11.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 38b28b9f809a45c3b2a076c8b8d34e15
- **12.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: daf9aa089c2643aa9e3cdb5ac539a1ee
- **12.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 918bc761810d4cea97d84d8abcc1eb9c
- **12.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d21c04820eb443998c706176de1e871d
- **12.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4e361d08998248c49ff0ee5f726704d6
- **12.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c103748a2084df89a0017eaf1fdaf58
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4bce00a5ebb44ec686ba92d3ec680267
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d1639a8e5f44f6f9436920d40397720
- **12.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 4c0f1879c2804394b36a5f72e82bb1e5
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d86b35650154547bad2d17bd46c993f
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b7a2cc1463774108aab31f57bf0b255f
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5c863fed9c4444bbc570777a97f3e00
- **13.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 4dc7fe5c8f2c452a837938f165e908e0
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e59ecf04d94a40ae8aec05df0c0cc04d
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44725a1274c9465e857274d93ec00245
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5097485636354e7a8c7121482bd1379e
- **13.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: e0e3fdd9c68f43be9c1c07b100157802
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5ed1016fb9f41e69f9ecb73da129262
- **13.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9050e5e07ffe47e0950051d086dec251
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f581ab118a964b988cdf81c5a1f26ec6
- **13.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 02632231852b4193934fe4221a5e07c9
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6016e2d6a5d94397a9e8febfbb7c0180
- **14.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e438f14d29884185b52b45c061357e8c
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a6d690cb4e94655aea830a2c7506e33
- **14.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c1507cdbf69a41b89c88b14fdeb567a1
- **15.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c44a30548db04c519ac2d91e00023f3c
- **15.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 537be3e73c724a049c27a28303423f2f
- **15.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bfb1f7ad1910433b94ed72ec47106faf
- **15.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: bbea0dd5ef3f46fbbe79f5b155bf02b2
- **15.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ca18237e2b74af9b000f3e245e5c191
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ed1f7fdeae74268a0971a2a3e550001
- **15.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 714492f52f5948df9512a4fc76366ceb
- **15.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c6b9d1a3c5db467b9c71788c11554887
- **15.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be0ca132c59e4a48b9958e1015c4748f
- **15.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e665f4656cc34b02a5ce41894a099c44
- **16.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1adab16e447f4c4cb9cda29cddda97fa
- **16.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 93025e470843400396bf730ff024d71c
- **16.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b7ef2d486ed4c0abe90df0536722587
- **16.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ade3c60a6cb469fa572daf0e57e810b
- **16.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c4eb3bac7cbc42dfb1975567c80b96dc
- **16.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 5c805c309c1d4ba586c4018c97fc2cec
- **16.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 918e8acb40364445825ca7213870681b
- **16.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7df587bdb9434917ac0bed6ec5af540b
- **16.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64da20feab6a45ddac63d8231ab4b09f
- **16.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 338692290952415caf9bbec8d67b8dbb
- **17.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a693f84e0d8f49ecaef4313ec6d334b7
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c675e60a51a04994aedcf61db40eee01
- **17.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33939c6216df47c69e20441e97dbfa41
- **17.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 27f596c602f842459a4b33924aaad57e
- **17.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 33953894b7524ee9baa7c892652acde7
- **17.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1246fed5678d477ea541083e85e29330
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc870056ebc24d63a0995265d0d94a08
- **17.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: ba111dfdc4ec4e8d9a3aac8158309d37
- **17.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9794645b42b479dbd1d715611e92f50
- **17.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5c49785de484b1684889a5e6bbe1b9b
- **18.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a51ab2ee868f45fcb61e7b52e690f9b5
- **18.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 67ac926fba4547f78136088b23967e3d
- **18.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f87915d9ff954391a234cb50916dfdbd
- **18.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1bfabe82ddb64fc7ba9089bdef324874
- **18.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3777cb51da674d43b690603d0bd4fd04
- **19.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: a8c6247e142f4f61aa43140114f2f732
- **19.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 44c2d5f014d34e3c8ba657b66107f718
- **19.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fac7b8eca87149469809e74218ec182c
- **19.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c2882042b3904018a05b60f2a13e6267
- **19.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75abb2be4155486b9a27b855ddbedfc4
- **19.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 80818d69f4e0459c8eb8f3a81ccc273e
- **19.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c58db4b1e6734e87824d1ac52ab150e3
- **19.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3f6c42d202864e8ea80af9383029bdee
- **19.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45dd9530fe54440cb48ecec73354f955
- **19.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7d55bfc526af48bbbc712b9a72935ebd
- **20.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 99ad4ead820242298af9ff5b729d69e8
- **20.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 324dda0a6dea420f96f4bf212881ce7a
- **20.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02754b6946d44b93b406d4c29ad9d474
- **20.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 13069802f0814b21bbe53fa8655b9a7a
- **20.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40abf59352ef48e48eb2e1ec852f3c54
- **20.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ab0a9ab5c0f142d1b3293cf788ac2dd4
- **20.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5179f37c81514dec8d04f2bb2895c9e9
- **20.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f8f9b930668745059bf63cbf63442d9c
- **20.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0771a9c3b86948bab445950ff4cad95a
- **20.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba8375e7e7444b7e9620d7d1dfd98a09
- **21.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 22d2df4403d841f4a1511774602ea73a
- **21.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0624b56d5f9e40f391b9e2003db160be
- **21.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18248b42cb3a499eb924e99f4207ae3b
- **21.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 137a4952689f4fdab82dc3bca0edec04
- **21.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02408f27b68f4077bdb583187805cf73
- **21.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b6cb0cd0bc1343a3b76b49fcbeda13ab
- **21.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c85a16ed0ae41258ccb1ed58e5680e6
- **21.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e21ccf1f43d4dcbbcfe2837cab4d6d5
- **21.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5e065d2702543e4b6b0f19a66b57778
- **21.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ec83233ccc4a40108515dac0190b856e
- **22.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7becdd7f175e4dbcbae49e9d266357f8
- **22.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 42aee8c76f114b1cb5fa08f034424f8a
- **22.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0a2cd0e41404a0bb25dfd54f097c966
- **22.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: cad9a92c8b7a41d081c38942434314e7
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 907b4ed71e8f4d429f45e46167e32fc3
- **22.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 096ca60679e54b7cbd17207a8a6817f2
- **22.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e574f48c0b04875ab1d3fa7392d2c50
- **22.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 6d18bfd992ea46778e27e8da1398561b
- **22.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 769e642b824749cf8807e302dbd18f28
- **22.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af4524a541db454e828a61c223544a85
- **23.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0103fc62a1614d21a0be44b3cfec42fe
- **23.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7def66676ab441d5a63f26d9c04fc594
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9bc33ff9d92646eba8ef5b01dc47cc28
- **23.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e42a5ad51e914ffa855fd4bc857f4178
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7be07ed2e63e409fa2a39d32bc1acf7c
- **23.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 806b5c4a50054dad8003ff20fe927e0f
- **23.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 44b2ef70e15042d197946c7c046a8f4d
- **23.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 56753e96d5da48cb9156cfb6c7042a51
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1955711f134e46f9871cbb913ed8632a
- **23.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: de71147346534683a91dbe04e00e1370
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b39c182a2e82495299a1eadd9a1bc893
- **24.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 83a0b80e16394373beb7e2f531e797e1
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ca469539dce4bd6a49df47439144e60
- **24.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: e5d0538246b845869458096c3a470b91
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0294c03428d64352a1bbc58f8eb95bc7
- **24.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a0e3f0cbf6744a238a5dd5b121014022
- **24.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5607d22bf4cb4202ac056f20ebfb49bb
- **24.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c3d31fcebd6a4ca48be1579148ecbde6
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8b7f80e5e0c4f1188e15c217097dff1
- **24.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3254884306d4c61ba083537513d13a5
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 625db86d2d5f4ccaa8dfc2d6f484088a
- **25.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: a9c373e6e5a946d4a6e880a06beeb563
- **25.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dd0ea8f07cef412caa9708ddf3d02e4a
- **25.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 42090318ed29441f8f39083e1ef86140
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 299a24cddd29430fb354859ff1fadca4
- **25.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: f7e714484f2f4b4a8ad13673e0fe9bc3
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5a2d24fc3814e5f8a9821e42fa5a9d6
- **26.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63de5af3c30c4e7684ef71440ee21991
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 068877371e644975bb0d5717fe62570c
- **26.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: cb7a5d53b02741bf818affb3cab71a3f
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b21736afa3404bf8aa91582d61ff6604
- **26.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2311f626563455485f885f854ffeb90
- **27.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 22c2cbda25754347b0ab5d4764ee076d
- **27.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: c1e24788bf444fdbaf5d5bfc9baed465
- **27.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1271dfd7347b4f37b2d518865aa8f42f
- **27.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd733a1a254b4805b468c2e0eb49f1d2
- **27.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7fc9f3b9cbf643f6af2891c026465f9b
- **27.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 0b8720ab951a4d85bdd61e19efc75944
- **27.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4fa4b869ee5a44159655142c23313762
- **27.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ce3c83038914d02a4ccb842d72c6888
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d0a74d9d4af443778c2a78156a93693f
- **27.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 6308107ec06645009eac8180dee3b0f2
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67dbaae766a74ebcb23c92f8c3b13b60
- **28.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e3887974808147d1b83097d525aca49e
- **28.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce04cad7e49544d5b426c5b46479a80e
- **28.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ae90dc589d40495d9b8d8601f609c78a
- **28.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cb5929b1bcf440298a22fba2ab3e7e90
- **28.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2444379484e6417ca69e131f5d925033
- **28.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9f1080b0ef6a4c82bd6455b5ee8fe20b
- **28.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3a195dfdc1ce41568428d9f7e6b1ae86
- **28.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3d43d862f2444ef81794ca75caa240f
- **28.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f8c50074fd0b47f38044e421fe385448
- **29.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0c0611c7584470c89772e34d328a955
- **29.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 83835689a8f747309b03b3331863691f
- **29.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 218557d71a124c03b0a7dda2154ade07
- **29.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 81f65cbe2ed0453eb706d5281d64170d
- **29.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dfaa195b19804168808f14fefa2de3ee
- **29.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 458e8f0c4faf49f0a51fc840bd925493
- **29.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40149138c31a49f3903ead37f467c861
- **30.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 195bce4eb75a44ebb8ca16fa3117f511
- **30.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 898df5b2d8564442897261f323b5c033
- **30.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 765a85643a0b455bb72c792fa3cca9f9
- **31.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9a38273b93d34fcab6927c5822c68897
- **31.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 525b555b4a67491e9afd66a0acf14019
- **31.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1d54444c1f9f459fb3ecc157b812559a
- **31.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bfb26e04d99c47958c37d431b9d9a3c3
- **31.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e58e1a17c5f94ed58f32e6ed013a4c00
- **31.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e48af8ad679640988bc57ec32dfa77fd
- **31.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 426d1d4083a44f4083f3a32395f12c94
- **31.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88ab7374ea5e4c69bbd1956d767861f8
- **31.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d140ff1b86a5485c978d9777ae303c2c
- **31.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eac2645db5d8487293ad404b40578e41
- **31.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6c479ebb500e4758baa0d2550a92160d
- **32.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 183aa3b2399e43f19e4f2b529dbfeb7a
- **32.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 25c67620875c4e81b4086b0e59cfbc83
- **32.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3c2763e10e5422b95f391df5dcbe94c
- **32.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 866675ecc81944a09242b432413a846a
- **32.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1eaa157564c4d149f826c5a7c825e07
- **32.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 99d300df83c64a48ba10b821f0f51235
- **32.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be32e374eeb0451f845221af40209c49
- **32.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7378ba80a8f14f4498afbc949230b700
- **32.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d67a8fe3a6fb4889bcfcb3c9ad65b62a
- **32.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2be99cfcad1a4a2594092201cb72cb2d
- **33.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f2510dbeb39465ba86ee50fd4238f02
- **33.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50bdd4e9a17640ed96a930d674762e87
- **33.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f43aac30b3bd4ce3a9ec14ecc3dafa9e
- **33.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 14d784fb03cb4d788e64540b3446fed2
- **33.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fcc0ffc5d5a1455085372e7f5c302cbe
- **33.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8be355e1f4614aee9efebc4f1a71e756
- **33.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b047572b6b9c40d4b722e3b402d47252
- **33.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: ca2358a21f40493d878d930af7b58cf4
- **33.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bbe37d1a8ee7437a9ea7718df27f7aa5
- **33.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: df77444aacca474bac64dc25f912307d
- **34.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3676a818537640bd8c32e3ac43dfae78
- **34.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 119b11ef954747c1b1d506370f623d23
- **34.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1759cba0a2f4e35a84705bd0a488ed8
- **34.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a6a4c9e086f4fb882c264fb1c0448d6
- **34.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1613c1e8b09b430483ff6fbe1e914222
- **34.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 5446796f0fa4443a9da4a53e530b958d
- **34.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 743111bb7fad4a4aa2875f161845ae7b
- **34.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c6dc50eb7d054ee1afa220ac42256354
- **34.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 80fd9b1bb1984b20adab2937ccb69e59
- **34.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f8332b7e2b1c4c149359334375dc71e7
- **35.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54be94c02df64554a0e7e665b23e241f
- **35.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c67a56a19eb4b38b1bab61fa96f21c7
- **35.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2197d8c1dd8248e4a1694c8e42ae2eb5
- **36.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8b36b1499ecd48f9a9af50680eb8a417
- **36.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 62dedf2a332544debaba306bd1d717ac
- **36.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 625e18acf2f845b6b351212146920c09
- **36.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 229b3ba6eac245949a1eab2b9caeb574
- **36.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec88e0299b634622a71129c038acbb5d
- **36.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: cc25bf5e3c334277a46e8d98b6b80df7
- **36.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7338f45cfdd43aaa8c30c904d1f6392
- **36.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e2b21973310c4c5181d321fa9ae4e35e
- **37.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49d16f84a39f44eaa54b9117f53c1247
- **37.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 9e4849c280d24ec993405efcdebabfb9
- **37.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e63d4609d4a249f8b27149bfa3a37292
- **37.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b095bdd6d1f44bd3949a8c0f9bef2f46
- **37.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c164e9950a7438586992b64bd82db20
- **37.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 0403eda6b04044c2b455cef43ee8201f
- **37.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ba8bba6e6734fd0a76b27b4c9fc8f30
- **37.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1548ed2b71994b9eb422077cd1393505
- **37.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0890f655abcb4b8ba631af6dfc10af5d
- **37.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3b669fcbe4dc410682c5afd1b99470a1
- **38.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58058c71251b4fb18ea024122018cc7e
- **38.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8247bdc8df404d7bb61f0f26d6c1ee6f
- **38.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a823263b1076454ba2d81439bef6b275
- **38.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 390103cc123147bb9625dbca77db2f56
- **38.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 611973792e5c4dc197d8b66900a4ae51
- **38.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ece6a20907847c38454f3b5bc49bac5
- **38.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64477a9c5e684ddd8d7381f038b23772
- **38.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3e76f352eb6b49efbe617847e052e59c
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 194f3340fe794c3393b70de502fc160a
- **38.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 49121a43e5fa416184552310d5bccea9
- **39.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd995ea641cf4b1fa6dbe94dfaad8340
- **39.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f687ef953553461981f5358fbe2da5b5
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 422a18ea624945b1bc71885ad943b4b1
- **39.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 393bb7d804cc41a0890b84e36b39f1ad
- **39.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1924e0cbfe764db382c60a6381669cf1
- **39.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: fd4a42def6a0408d9a68471329b061bc
- **39.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f91d4a750ff843c0a049b8dd9658c59a
- **39.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1af4fe5275d45fe9a76e7d2ef3dabc4
- **40.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 443a5a34057c4cea8f6b39773d29b44c
- **40.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 33f32b84cc5241218a6793e556e7afdb
- **40.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 473ee839105f4ee095b27ba7ca1b980e
- **40.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7df41b6b63c946a1aeb781b315bd4a46
- **40.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:812; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8e95756a5ac042b7be646aff30996352
- **40.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca705a0407f84c7cbf1b8197a7d1ab82
- **40.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: c70d0c6cf7c64c4493700857e9efac41
- **41.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 898703e0172a46aeaa5e4bd22e4202d1
- **41.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:820; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9dea633de7fa4df9a9bc88a843fc3868
- **41.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49fec1ef1da94f7c8071df3735770996
- **41.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 16be89a0b1ba4a86bf560c9069e2931f
- **41.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ec55cd6eaac410caaab1b8936fbf74d
- **41.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:828; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e797b3eba52445528d5198ad04874fee
- **41.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 42f856acf8034aa8856dd5c58f2cb1c1
- **41.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:832; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 76643eb80270407d838fc6f7d7ffd299
- **41.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f87bf3d3e264ea482fe30c30257cd55
- **41.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:836; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c590d92ab2c8440b89e8a57a90e1a11f
- **42.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dcfca501978b4e50bc6ce4d4ecbf74ed
- **42.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 838f8c1056e64227a3a6af15acc3cc59
- **42.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a0edbcae78e4451399c464ccf1d405a4
- **42.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9988270ad7934c6580b4e94cbf34f5cf
- **42.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 490d43d9174c447bba32287a98a05467
- **42.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b43762fec1364a6a84e89060fb516ed1
- **42.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4bf1e3c80e34adfa14e43692fda51be
- **42.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc52445500084b708eb5cd5aef5f7dac
- **43.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb4f20272d924b3b92a57a8eb21fe5d3
- **43.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c47b4cee434b4fe085314088e8a546dd
- **43.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d5e9b25b95e34f958a362c2c73a1bc51
- **43.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 96eabd3206924026b55700fa5cf092c1
- **43.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c3d9154305449588284cac847565fa5
- **43.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c0a07b7c970c4901997eb7a20116bb61
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74fb005b527e47949c07b3ca5df5e7de
- **43.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7b81ee704a874eb69a4d209876251150
- **43.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bd4632a157d74a728b91254c503c1faf
- **43.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 541e2478b7234c94a293b22915f16d41
- **44.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a11d0e515344bcb99c3090f5277cafd
- **44.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09faa0eced124d4bbf9f5ad0833ecdb3
- **44.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f539ef2fdb3740b9a49730880ceef8a2
- **44.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7c994623406d4765a909b4a155222c1f
- **44.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5fd7c5ca93e74d6e88e48fd25af9c694
- **44.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d8385019394542d4a4759179ef900066
- **44.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1f5e66ea40e42b4a5a8c0c6981696c0
- **44.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: bb180f46885c42158ac835baa472bdef
- **44.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e98b84a84093422cb6ab3cbd651f3d00
- **44.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af7979d3901a420b9eac73593af32235
- **45.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 462af92277564af9abacf95dc6491fbd
- **45.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 7a5cf47ab2ca433f93ad2238c8467511
- **45.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6996aaf9d8dd44de9260fe93a4459a56
- **45.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 04687d4d45794fb2866a3bc2fe879f01
- **45.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08a577f581724f769aaadd04927e1eee
- **45.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a544458188ce4072906b9eb0fad5b45c
- **45.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c856caa4476e4a079228a0863e5aafc5
- **45.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1f1e2aed4de54f12950b78932bc2e3ba
- **45.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9baa32f0ba554b179dd42766ca6f92e2
- **45.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 88ca37e94bc4440282ae8ae53c6c73c9
- **46.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dbd7c0be5e1f436c9a6f73da4437f75a
- **46.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d20101d7e214d5e945f4a3a94c34a76
- **46.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1db8ab5cb5b84b628c6573872275b402
- **46.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 228035497cdf4665b93040180008afcb
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a7e6557aea24461f853875211f1647bd
- **46.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9ca65f594814dd285216cc7c31d7cd9
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 619bfd8e4b5f4aafb81e1fe2669ad0ac
- **46.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 603acfc9db824e319e76243aade6dbb2
- **46.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9af45cf776b44bc9b0fd8c6ec9f11bea
- **46.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc8d990e06ed40069f24862fefa80832
- **47.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9fdb13c53d214d0485cf85078c38425f
- **47.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 77a8954045844a9eb5f94e81c34d835d
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65f5b2fbad984705ae77106f337f5cb6
- **47.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1c2b6a557bdc45d095134e686f9e073c
- **47.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f9be308bffb84ad5bf2f49cff5148807
- **47.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 53be964cd1ff4c3cab920a2bce56655b
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4f8f8bd03c84c85b2f36c58eb9e1daa
- **47.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 79ced78b010f40bebb2d2b5972c94f9e
- **48.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 17d80674235b447d80d8638955808c36
- **48.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:968; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 76002aeb0abb43809a0998115c7da3c0
- **48.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 78185f3099be49c7965b2ad941819ca0
- **48.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b55b80b81c74b1f9f4d6766444cab33
- **48.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:972; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 610b177c767d4b9693ae736bfbdb8096
- **48.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8dca85023a094c468ed8a9928617f163
- **48.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 7a217b46564343af98cde7c7b9140f7e
- **49.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70ca65e6a4fb44f9b5f2da11918344cd
- **49.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5bfd70bfb12c49b2ac340d732a178c86
- **49.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4761911dd4ea4d298fffb51ec4af96e0
- **49.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: d9ea1fa9eca94d1cb6cd06f19741f96a
- **49.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81b15dd73c744f12a58211bce78fa89e
- **49.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:988; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2fcd47aa48d14628b1a04296903cea33
- **49.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa6e846805be42fa8e3084a057a54170
- **49.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: e2b647e7919840b9b7be6805fb974c67
- **49.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 599c11d459904e049cfc63e8d7829877
- **49.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea02f623f277487cb7b081b04ba509dc
- **50.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a166ade48a874995a26a2bcb8d63e0e9
- **50.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: be2c6182762a4ffeadf3f3f6ec391816
- **50.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc3ef44dc0b844c4abc81dac460a217a
- **50.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b37aa7049734024b2c639acfc56620d
- **50.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1759f56c73654865bce8db8ceff22267
- **50.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 31fed93afa154eabb2504ddbeeed3fb0
- **51.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 800a5e9bdd55411e975ce0e0c24e1c50
- **51.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1020; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b6558392e4fc412c8bd5e1c02deca87c
- **51.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3475fa674161429d8faacd5522dd74ce
- **51.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 7ab7a134ad2b49b09f6a894f6682b5e1
- **51.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6ddf6b34eb304cb297cf4da3009c4f98
- **51.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: efa1dd2400c84cb9b9c2394a6bff6f93
- **51.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0dfc79d5c4c34e7da6e8245987f58c91
- **51.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: dc9418ae9f85460e8c2a51edde204cab
- **51.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c621dd55d3d467bb08ef5f07d17ff8e
- **51.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1036; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5242edf2bff4841b485c9feaa8dfb2d
- **52.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc97497d6b714bf9965d956f6632dce4
- **52.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1111b8a246cf46799e6dd36df923a87d
- **52.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ac31c7e623b47f09f186f3e01a8fade
- **52.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9e40445fd04e43778c7919da80584cf2
- **52.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1efee1602b1d46f2b6a6345ff6c857b6
- **52.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 657bd41fa07940679e4a86c92ee56966
- **52.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a63a912c531647c38eda6309ed781552
- **52.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7ff62a4c93145f7b9c4c85256354d8c
- **52.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 23f6e5ae87894b4d8aa95fa3327e8579
- **52.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5aaa19f06e494ef0b95b9ca57955251a
- **53.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9dc7e7c69524e9daa83795eb357e870
- **53.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7ee049f200744d21a195b3fce9fa83b5
- **53.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffe0456fa393408c8d80a0435c83aca6
- **53.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: ad29217dc4fb49f8b046812c660b1586
- **53.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c969e8cfab146b6b46b8c56153d9b07
- **53.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e71a5c2c562642e187ca6d49575cd02b
- **53.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ccbcb20b7bf44f8f89c2b2d3cffca9be
- **53.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 73335735b4e643b3b57ba0ce5a0ba7dc
- **53.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d79711e9c4374a28b3461400378ffa06
- **53.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 763411a660ce45eda46bd593ad67d804
- **54.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2fe9f4fe5fb94a9ebdc8d81ddec6158a
- **54.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1088; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 474cae73e4404e0ab7f609448911345c
- **54.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53a622d162ff424884c4bd3acbf84421
- **55.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5729492c8ceb4d01a1a7530cbf35d5c1
- **55.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fdee662f8ca74efba94173591cce8e8e
- **55.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 44a3cde22d9a4afc8dc95266f0e9a5ea
- **55.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7ea5df817e0546dd938e866d3ef9842b
- **55.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa274ba646474c5894fe38648373e6e5
- **55.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dee495d02dcc42bfadcdf577a5900ff0
- **56.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac0a52f7ba664089a8b1933a46f9116a
- **56.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1120; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 9df082d2d4104650abcf64a124c8587e
- **56.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a84e5bcb4044562be3ae7c715c0cccb
- **56.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c2f17dc6110445983523688677c3c57
- **56.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84376886efdf4b3c8e86c6fbf3586e93
- **56.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: cf46b5d0d63043efacd1ffc77f472606
- **56.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a690136596284f1f95124fb0d33cfd01
- **56.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4fe598eba6434236a18cc8850c272704
- **56.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6550269b20b24bcc91a3bc4d898e4d98
- **56.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2383532261514997965b5aee927eb817
- **57.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb9c08c2ecc342f5bf9d3860fbd7cf08
- **57.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1cf34db04df94c64a505636e83f4ea7f
- **57.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5fb19637702f49f99d6517b4f8030b35
- **57.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f821464043464525b0a36c6c4756b576
- **58.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fdceecc982de41c58d1306f68753db2c
- **58.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e4905d26b96548aeb756b7f1967e559f
- **58.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5732c5deb7b04069af292a811c5c0ea5
- **58.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d7e871aa6b343679dd26fd7086bc444
- **58.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 36c5557fe7414c77af957049d55aa113
- **58.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 607b4a035d5b40aaa49bd16ce83ade8c
- **58.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 46a904909ac14a968a384a6fb2002aa8
- **58.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: efc1dbcfa6304300b30c47967408eaa5
- **58.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: fe9f8787102846e6b397253b0d155836
- **58.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ea0417bf907b4307832c15c056f931f6
- **59.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 05da7993dbc148718694b4d7330b91ff
- **59.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e123cd3f787f41418d138b34f30f0f73
- **59.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d0f9975263fe4289b7fe41a3b2a5c294
- **60.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f08a06d09cb3405db4d25f75c32aa0bf
- **60.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f72c3a3e5bf04621a69ae3072d318160
- **60.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: afce448f739847009bfa6d1b158288bd
- **60.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6dcc75cfd3604b55a068b0cf1dd6913e
- **60.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1204; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 68cdf0aa7155423ca38271b4a4270d6e
- **60.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e77efabae704efb874ca4e9a19803a9
- **60.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 41b812465c1e424f86f20340bd32292d
- **60.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0508772085fa403da8a1354e06859e4e
- **60.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 7a4223e090124d0e9c0d384a59910706
- **60.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 426652be64cc4419aef073731cf9c835
- **61.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 144430d27ecd4ab8a236ec0dc2c5a66b
- **61.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a32b52eaa995408bb6b4ee9cbd18cbd4
- **61.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2ae7106019994f568cc4829ac5676df7
- **62.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 01aa998eb7344c858ae08afad3106b4d
- **62.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aab85f0f2f374b419df149772a554a3d
- **62.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c9ed9b7bd774139aa403a1c1921eb25
- **62.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a28e1a8d25fa46a288c46b48317f1734
- **62.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1248; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 11b0b488f2a647018c3a4ebaa916e108
- **62.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9efd8d9c771a4ab0b0a0c8ec9e227f19
- **62.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 093454fe7abb4791a9e8c87a67b7a4d6
- **62.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 26a7705b325b4da194ef08366906fadd
- **62.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f963e54bb9054ba3841dcbd654e84fc9
- **63.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16ba20f8d1ce4cdaa0bc3267c44fedcb
- **63.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8295f75c606428caf9b3521432f6a10
- **63.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5b8f1dab259d49459903fdba2c33eb51
- **63.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 90e88290fbba44b3b8388bdd61b15363
- **63.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2284e41087e549dbab928148c54fe93d
- **63.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4dd7ec222e414e688c1c6bd9c5862732
- **63.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 029fd944e41d428dabf0a3acdd11a616
- **64.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1280; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0022e1f8f45f40b48f46729f7655b150
- **64.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 032bd6542b75429f8ce8ef0a0a952f4c
- **64.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 642bcd485a7c4e88bd1581d9712d8d00
- **64.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78e4888103cd48c0a82356eb987219a4
- **65.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1304; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: fc3fb6e9943c42e6aa329b1a2728ea68
- **65.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 326a1fcdbca04923bd601f862e42e9bd
- **65.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 037a277913ef446f8b9f514a71890aba
- **65.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 52c17ae1b10343dfbc512d1ee0fbe793
- **65.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7b11394ad1e4d0eaabcdde61822da5f
- **65.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1312; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 7b564a9895934c2c9f6ae1796d58d480
- **65.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7d5089f769449bc83f05407d875a5b7
- **65.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 052cbec3443e45eb9ccd1783f18494cd
- **66.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd0f370079ac4a439368ddeb39d9e16e
- **66.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: d05a02b282e24b41b6b4750aef663015
- **66.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c68d5661a7d942be826e783079ea25f6
- **66.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e24c277b2354f01ab71b0df8f0f8c45
- **66.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ccbec7cc8f744fa2b607741db713ce31
- **67.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1344; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: f2a54b3d4f844c019609d1a914c1fac8
- **67.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 50a19e4cd3984bc6a4de1391e66dd5ff
- **67.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 852dac626d7f4f7f9ebd366d255c3e59
- **67.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1f1b4cb69d9247978a13bc40bbfbd074
- **67.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3995f4f393a2455a81ee0d1b9da87074
- **67.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 1d9883c32a3f46dda8a6803064f383ee
- **68.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc8f7eb3dfea44028bbef4c5e5d72da5
- **68.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a144b75d573d44c4902757698445f33e
- **68.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd6fc2ab6df84decbc53de5f8c8d7f71
- **68.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1368; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 965d0d948268438bb0704678c1e57de7
- **68.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c0b7c42ba3340e7877c3d5d71540608
- **69.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 945a266e8b4b4c4381a27bcd64c9cb05
- **69.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18a9254820264e2ebe529f2c1d9642e3
- **69.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1392; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: adada67a2bda4ce98eead8fa61273ab3
- **69.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 698cfb482cdf47d7989cee7a1837b17c
- **69.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82a7adee9365496ca52643306fbce796
- **69.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3ef6268ff594829b64f6ce803c08dff
- **70.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7fcd71996ed149ca900510ee6d922420
- **70.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1400; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 41311356c402412eb8ed3a4bb2439489
- **70.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 44a0f81a6c074662a9cac491ee0e9ad1
- **70.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 32cc82cea472420bb94c7ad5b16b005d
- **70.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0eac06ddae54fa4bde26c6569ecbd6b
- **70.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1408; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4fa80cbb574c484fb642a2bcdb1971e2
- **70.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef1d0a16fc1c4894be5ba0a1ac1c60d4
- **71.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9934b482a3bf413bb0aaf7ab27f048dc
- **71.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 93eb8d41acf84f02a8ce278d328edd54
- **71.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1432; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 082741735eba450fbd04d2d864659b44
- **71.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5113e527924f4135b36928ca39b2e4fa
- **71.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 34ce9df0d9254b0e8f6c373b1d965532
- **72.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e98b9c56dd154a0cbc1c2acadd7e8780
- **72.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 42a29a7e5d7c4438885d30041d0f975a
- **72.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bcc84d30f4d14b59981cf04eacc274c2
- **72.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9aa9dc55c51544c38b503d794fca96a8
- **72.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 954091df5e924d04ac51fa20bcc5d5aa
- **72.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9985a2f9c8a241a48d26473072fabc72
- **73.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3ab9c274867a42d3a31315792c485529
- **73.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: fb236f196b5947dfabe0d1543428112a
- **73.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b7bf1e1fc0cc44e88c1e73aef8a5e0a9
- **73.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5596afa2e3f74995bdc0db0596ee91d8
- **74.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4cb8cd7958b5475c9ba5d0b48b7fc975
- **74.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1480; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: a86f3930e3614dd9be4df5c1dd1f9610
- **74.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ae92fbc5aa345e8b8e9b8d93b9cf02a
- **74.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eea805f33c744cbb92ad60e294d6bfbc
- **74.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 884142e480e34dc895914c8c5b0442fe
- **74.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e026d4a7133c4a5190a25e6524c09ca0
- **74.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8857b9a2401540a583b0c049e40c2a9f
- **75.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b7c60e37c8c4e7989410c241884d1d1
- **75.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92e4b861ba21419d82dba4664d8ac2ca
- **75.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1512; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: efe9f6f0b4254d4881dc60072ee335aa
- **75.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4ea7ece1ebd2421aa4cc53c0f2d4385a
- **75.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d1338d8afdc3407abc8d4d88a8069778
- **76.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2504f7a7a2014dc49e808904cea27563
- **76.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f33b622d01de4ec5b86f2e3c6ce95b0b
- **76.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1528; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 650cdf7a11ce429eaea7092e26175ebb
- **76.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2e6aa4f0aa034de7a6a7efedd075c1bc
- **76.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 852d292fe881460caa7a9b3721888048
- **76.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63c946fa6a0d4a9db8d8cb04d9b59926
- **77.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a49c2b7216c4f6aa86440668064f6cf
- **77.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1552; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: afbbdac5bf024308bda5e8139fd6cfd0
- **77.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1de9990277224677a0ce019916f00467
- **77.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee657bb333f14d26950e86a2a685dbe4
- **78.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7dff51eb54fa48049b7aec10c571b791
- **78.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18b6a60cdeb640acb0d354ec592e8466
- **78.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1568; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 43ad766058504da59c9f52ea4264631c
- **78.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4f17fc1692674a1392987ef68f83027d
- **78.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: caa8f75293bd4aaabe299841d262e001
- **78.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1861e17b25cb4cf097a18b670e7f4c9c
- **79.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3eba7b4784be42a5a62eedb88c537a86
- **79.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: ffa0732d15784e4bbc8e7066039bea4d
- **79.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d713cc3049ad4848b3dbb56cfed41c23
- **79.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9126728db37a45dea1a4514ff1f8d687
- **80.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91115e205c764bedbc815f73a76a2261
- **80.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 757f94ec2f28408d86a2290abd0c0a94
- **80.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d2f6d9e8087f477fae188223db6cf770
- **80.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a928527446ee480782fa92e23b7c15c2
- **80.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5219771c1e4d4e58baed6ec9aa330495
- **81.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 998b13d910174577b656076924c0a0fa
- **81.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 27afe2692c4a45799bd517274bb802c0
- **81.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 232a15c860f04594b2c14ad6ceb3abf7
- **81.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78bff6add4374db185c2e9d44e2147c5
- **81.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a2fe3b6e21e47fcad2f7a04aaeb5057
- **82.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a510d0bdef24f5a8f5382407824c362
- **82.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 38e32b58a0274dcfac51974f9fdc7c30
- **82.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 90baa65739094de2bf69c49ac62cad10
- **82.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c702dd4b81246509aeb75eb1138a1a6
- **82.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bbfcd211e1c44481813ffc14573bbc0a
- **83.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f1762b9239e748aab97bbcda77a13123
- **83.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fb2b8acc4a56421fadd37ca036d835b5
- **83.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 10638d0c01114ba3b905e90ff5514589
- **83.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3855d60845054d6593c20f0d73c7006e
- **83.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 54bfc348486f48c384b4f88fe48c11dd
- **84.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 57fdf9ccca9d4b24ac5b91cbf9f5dd9e
- **84.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1688; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 93d1f42fddcb4009b3aecb174bca0b11
- **84.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b7f9355ad1164e739338f812520728e2
- **84.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94c42cf24e1644158df5cf9a530d7098
- **84.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c615fed47324de1b67a7644fa7ed0a6
- **85.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f84470ff14842bb9e4bcb5c3edeb807
- **85.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 15636c05502f4e868c4d61c72bbdfa88
- **85.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9bfe4c382b6445f1a0ca6116dd6e3bd5
- **85.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e892f5db8c94d31bcc2fff94343fb46
- **85.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 51992146206f435ebc2e011ef68cf88e
- **86.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6ee9ae1bcda44ee79a14a956edab4ac1
- **86.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1728; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: dd9a0090af154ae9aea372b49b7f8526
- **87.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8bb3883ab1544d5ea47de2e409536ff8
- **87.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: da93ed9e16cf45bfa65f074f914fc9e4
- **87.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ef05a191e554d1ea6b9ff8a9f87cdce
- **87.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3ed00e9729594a6a9a7be4a6bb9875b6
- **87.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: eaa52b1d66ec4626903a2ec0bb5ac763
- **87.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 85051f2c3c194dae8275c910d83dbda9
- **87.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1756; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 68c37619a2514c288b3fd6abcafe78cf
- **88.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0bae5b889e8b4794b61b43908021e536
- **88.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 92ea4bdee9fd4b4d99a398771fd320ef
- **88.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ecc7b5211744a27947089778baac66c
- **88.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3df5bac0e19c4c9ba1ce140318d7d8ab
- **89.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c8ef8db5cd44342a06f56872a746dfc
- **89.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 9e38ec38ccf349e8bf2d7b6d3660669b
- **89.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 718c3ee384cd405695c357046b2cb6bd
- **89.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b648cb5cd7e4a94b2fe2c1cd084b2d4
- **90.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc45e7ea2907453ea9bc868d3ada2a26
- **90.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 06bf249ef6b343f4998a894edf1c3e06
- **90.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 286488ae95e546d1892a3e00475b5b19
- **90.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bb9336bc25a44863b0a28c7d17b940d8
- **90.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ca3c4279cf674ad98298c300c54b13c2
- **91.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e165808adbfa4c2abbfa0b69fc986d19
- **91.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fa17c1cb680a4979b222e74dfbc20e21
- **91.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: be394a768a024afe938933ab9adaa25a
- **92.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b1be41ff6074488bb2913f6698c18fb9
- **92.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a1dab68581194008970a055ae03a8c63
- **92.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aeac633598574ea3bc9d6864a65a62dc
- **92.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d3f09a56388a47a593190901be79598a
- **92.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1856; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 5c6d5ff5648e4a89a90737f65760d87c
- **93.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6790897c1be340f0b17652d620b1c30c
- **93.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be8047d7931f4c5aa61f0313d0a90376
- **93.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c3540dfd4fd4714a620f67fd6c2f708
- **93.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffbcec25fc424c8aa70805e936634586
- **93.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1872; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2f29a8191c0d4b6f84398f69b2999ed8
- **93.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1afa2336c2c4ad49ecfe568c98ed81a
- **94.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7aafe4b8534c4c38bf3aaafd69731991
- **94.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba24db727c3b426b9d1cd1cda57140d5
- **94.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 37b84d4ed53047ee952b948eefa08438
- **95.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d038eae1a5eb4faf942f9ca7c6517322
- **95.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4ccfea65dc54fdb8428acf8a7612fe8
- **95.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 504a5375141b46ebb10961e39be4abfa
- **95.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6235450532964260a85e1d47eb24f9dc
- **96.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1920; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 21d9c4ce53704bf9a834d8aa9a98da01
- **96.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8e3368d1425d4759af2e7d7f2069c1ac
- **96.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a3a607698d74c069603a3204bdc1f28
- **96.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35b1cfe015594187b485cb74da2b691b
- **96.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bed716a03ff440e6bd9f5fae0b5222af
- **97.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1944; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a4d8ec2649a9494f999f6b3aacda140f
- **97.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7c50d51ac1254341a1672f0b3bc965b9
- **97.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d6d6648c02749e1bbc66fa2230e26ea
- **97.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5edb7fa18c3d47a5956c9af4d7bf4e2c
- **98.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97576d5cd98e4d96be7b490fde4d39fd
- **98.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1968; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 35bbb7432934467a81fe5c897ddc6b6d
- **98.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bf90ee907bfe444f84f69c3e0e0b210e
- **98.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb9aba13b34042158dbeb4d716f0ebd2
- **99.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b2e0579c246248339892f6073f9e986e
- **99.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 67a962c1722b448f9392e24e6e6e81a5
- **99.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a6f4a78dc8f845b38fee1ae39bbdda13
- **99.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 031a9e8ac5a648d29b26c54e0c9d81dc
- **99.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: abb73a5bbf194526b8ad1501d0205534
- **100.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 724153e038a5471d9c6fbbd06b9eb528
- **100.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a92f1f48a5f64417b6b34490634cb2f8
- **100.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2008; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 2791167903ef4a76a3d0abad687ffbd4
- **100.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f8b9a0be77494baab21311e1fd6c5d50
- **100.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a68c76b6dc0f48b5ae4854836be94fe8
- **100.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac933be648c2412ca77a3c2ac8a5e036
- **101.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d23b45647da4b808b0a640c1b17e874
- **101.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: f4d0a2a96232406ebfd6920dd532ec9f
- **101.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7c71543679b54451a25764e017484e56
- **101.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4557ed851ad84199a04124bbfce7b957
- **102.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 12a389a0a8514f9bb2406d2103caca37
- **102.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 506f89adc2314459ac5e003c87dfcff7
- **102.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2056; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 6ad565f7c36342b687f42a559fafdbd8
- **103.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 96bd684683864cb585933eb2b6cad732
- **103.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b769c4e3f0c413a965d3a1d457d73bc
- **103.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 41894a6609874a369e72ddf43cd9a2cf
- **103.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 93fbe949639d421598e1c78ed2706926
- **104.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: d3bdddf9b98a426cac551c819bfa4813
- **104.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 27405e836df24b02bc6916b521357cac
- **104.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c951f8d2daee45c08f99743c6ea95a0b
- **104.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57584c5b7efb423dae00c99528977abc
- **104.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 36493f834ae649e0af7db4a963208808
- **105.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 830d0efbf8c94f0987471383fa9045a4
- **105.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f5ee7dae38cc4e6c9df641d1254da681
- **105.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 42bd09f342224061b53424ba4a945e00
- **105.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5b11b26b79c41fdbe7df034939e8596
- **106.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 212de724a3d04f3485ea8fe13ccfd9da
- **106.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2128; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bd0122ec67d34786b058cdde1daf787c
- **106.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1028d450579142d7b1072fb989330e1b
- **106.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: efdb7da20e9e4e57876d92e2aed9f6ff
- **107.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4d2ff357f3d0427eaad8b8be72b94f6c
- **107.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dacf1ba30498465ca286d465bb0296ed
- **107.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2152; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 3165d0db9d7e47819e73a7a677b9317c
- **107.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d9b5918d962a4e4abad08b952ca5017f
- **107.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5ea37904b2447cc8b6746ddb8caddce
- **108.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 411023edc13942ab9e5a1a850ceb92cc
- **108.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d35525614adf44f2ab004ea4672d8f26
- **108.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2176; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 83b0660c4b65413f924290013c5184ee
- **109.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 91561ca9a97045398780aaa8348295fd
- **109.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 66e67302735a45d886ebc36dee097681
- **109.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad166381eae243ea847786492652a6a0
- **109.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: edc108bef51b4c798229d52f55476eb6
- **110.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2200; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 095cf91b97ec4d999c6fdd11d93f88aa
- **110.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6f81d78ffdf64b88b0b617f89ac3b010
- **110.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d527662f0ebf49f1afca4dd348a9a58e
- **110.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b18d7d8db600408292227a7dae3067fa
- **110.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a30c2b16b2354997b1dba6cfa7d2bd42
- **111.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2224; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 3433f251434148a3b77fbb4d475a0024
- **111.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 929feb3b13bb4e919277e68c0b43f5b8
- **111.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cdad1aecc01c423ba70a3646943d61d2
- **111.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 849f31ee3097462fa0741d833ee02185
- **112.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41c8b516b69d4334a1fc83b2f891650a
- **112.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2248; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 88076dae532940628605a44b1bec7dab
- **112.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d1b20e53c6a446ad83da8b1af164cae8
- **112.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dccb831151e14df8809779460f3e927b
- **113.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 641e0ef8a8404896993808319ab60816
- **113.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f9f68ef2c5548319c3af1cd3487c76a
- **113.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 6f2688f2f3f747c4b93de3773e10c3ce
- **113.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 71c7100b9e654ecb8286290ff67fccb7
- **113.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 30df26b1ab7644c88473de9e6265595a
- **114.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57a9f997ff4149eca471f50645558ec5
- **114.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92b01b91dc9840d9b2d7aa1d15e81977
- **114.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2296; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 4514772a8ff84ce7bb3113bc83c57ff2
- **115.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2d9fb1a8b71d40cbb7c3ebb66083fccf
- **115.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7198145545d645f996edd2c6a493af76
- **115.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a3d7b5faefe941c896b7fb5537d3b1cf
- **115.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 605f4fd0692b4a86ba6b36d27207b531
- **116.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: bcd50a596a55449c94791a6655e566af
- **116.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 33c2e7922e524dc9afa6afd875b8f994
- **116.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba9e56acfedd472fa97f6a7ce52c0c27
- **116.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ae8a4bd51f24d1e904cb02199d528f9
- **116.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 98708592c0784b43be87b0ca8143ce9d
- **117.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2344; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: c839eecf89e5452e9814fa1af2c7f1ee
- **117.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0a0a4f0b69d540f0a1f4b028f89fafcc
- **117.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c27bcf8a9b434073bc574942e2ddb40d
- **117.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cad59714d1834fe4af1635d3bbdf7fbd
- **118.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61343eefc1c8468b862789c3b9cc96a1
- **118.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2368; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 76ff8b91df9e485499bbc652c17a13e0
- **118.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: dbc21c2dd38a4381bccd4daa796a560f
- **118.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f474da311d544df5b2b705fa4e5f4e60
- **119.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 656afd0c06474f4fb35260d3b13f1159
- **119.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7da39d40ff94ae3ae4107fb965d43eb
- **119.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2392; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: fef2cd293d2b49bfa571296d429a0fd0
- **119.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2bf34dd420944e31bb3bdd5f428b4ffe
- **119.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 79c0172eec2d4ea69ce5b04f4c21daaf
- **120.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aae06fb5585f4dd19b40ca7c632d9afa
- **120.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8329a297250a456c9346fa5e3b964efd
- **120.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2416; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 86a7083f01344ef9b492a22473c93ac6
- **121.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: cb23265595aa46a2a50f200f13ea91c6
- **121.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c0392ff7bf0b4f118ed3c3e2af49804a
- **121.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c4a3ce752744e1ab9bed88ed753b741
- **121.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 98181996b84c401884755ad22db55390
- **122.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2440; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 56513089497d44f89a11cbbbc23b52a6
- **122.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 74d1999131e1498cad53d69666b12d4d
- **122.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ec306dac57a4bd6b80cfb4216d68485
- **122.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5cb66432ff7f4c9abbd6b19f0ef8fbb2
- **122.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a542c357a85406e9bf697434553d0b5
- **123.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2464; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1ea3ac96911e4643ab145aaa20925c7b
- **123.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 52b87317c4bc4683ba7130dd1429de5a
- **123.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ee428c77c524a1dbeb846e53fa7d89d
- **123.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bfdcbd93282b4c3882b565c157206072
- **124.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8acf922dd5de49649d3702c06c930c8f
- **124.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2488; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6330b086c30946e7ab3e871f9bb180f5
- **124.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c417caed1bd1458f9330efa3774fbc9b
- **124.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c49020a8811d413794aa117a1c944dab
- **125.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6c97fabc53845b0a6d1dcaed262d23e
- **125.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4aa70f7eb485435a896bf00a986a9c06
- **125.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2512; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: a9971d2be9ed4102ba9547a1b67a0937
- **125.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a9420d2439d24f2ba11ab55aa81104ce
- **125.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3762130483be46d79b7e1e7836d3841e
- **126.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 00d594d02e5f457099bc57815be63185
- **126.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ce317d0b64d4c4a88d080aea8a9fc91
- **126.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2536; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d03a78e3a50041c39395e77a5c40fc5f
- **127.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a81642783a694f98aa3df7a3604f69f3
- **127.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fff96fb61a5e4348accbd3a3e63ae9db
- **127.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 55dc11c310c9447e81f8f53dc52f1cdc
- **127.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2acecab4f9414b679e8f939d218fa8e8
- **128.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2560; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: f30256d82a624fb8b204280566ab0315
- **128.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 11a2e5ece07b4cd9858db34941d53b02
- **128.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb51c13189bc4e96a7c1718e2041e8d0
- **128.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bbc7dc85205141608cdf3a4857742be1
- **128.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48a9505b46ec4bdda3bb62492c860ae4
- **129.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2584; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 83f7abfe201a412ba29b8cba9d5c0645
- **129.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 61cdb748f98b43a2b17019af455cef8f
- **129.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ee6ce786c0941449f59212c499d3801
- **129.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee130ebf3f354a848e4529f46d37572a
- **130.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0dd2f77f7864422a91f0e7999ed1de72
- **130.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2608; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 054bb7ee67294663999676cb901ceade
- **130.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a428857d8f93456c926ba35238d5ac31
- **130.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 552e9021a25d4c679669502569509e37
- **131.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d09df3a23e5d45d3b5848d5d801ddc40
- **131.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a556a5b6887f4defa3bfbeeb6881a4aa
- **131.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ffc7fd09adca41a7bc1d61e1dee86001
- **131.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: bba3e33032484add87781aa5cc4c7fd1
- **131.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28c98f3bd2ab4d4bae4e2564a8eea063
- **132.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d577656f3cb841d5ac37ed7082e8e8bf
- **132.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb83a61b78d341768aa94433a63fb8bd
- **132.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2656; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 140c1791bb2d406d958208746b19150f
- **133.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2de002c53e3c4826bf4886cc1ac5e7cb
- **133.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 331761d908714da7b0957b066ca429bb
- **133.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 897134c217044e658ae06d348df34169
- **133.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bac63fce399f459d80aae58dd3a6ec4f
- **134.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2680; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 68e8f76cc3d649349c7eb0ef78e05f24
- **134.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5b47dbab27bf4fe599cabd686c1605a2
- **134.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67fa0c1b24b04fcd8a9d4edb09516d66
- **134.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b9d2961d29547c8af23bac17d91b5ad
- **134.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9a6fa7fe4d3494ea1de16557d8e7ae4
- **135.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2704; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: f64ced6885224b0dae44603fc449b3cb
- **135.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4924d040173544418029579b60aa11f9
- **135.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ebef14e6ce04a0d9316902d23b2d95f
- **135.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 026c1c3c3fb44c27aca4b81264270a8c
- **136.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d81a46c79e654aaea257366712cae444
- **136.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2728; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 319f7774d0234d4b90583c6b7f50f459
- **136.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3215a9e70d9447d79af407a9020084b7
- **136.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a3604aee5214b5a807f394e154e68cf
- **137.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ee3686d4bf34bdf8c12c13c285ca90d
- **137.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ddbf0dc5a4443c983aff7843e3700f8
- **137.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2752; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: a390fe15dfa740a4bd5f654ce424f00d
- **137.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 05a295cdf6954b7a91ef457c988fd60b
- **137.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7d95460b18249ed91312384c506b458
- **138.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba6ea2a9300a44c2b63c49e0ac599b88
- **138.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3124b71f688413fbe75fa38f9719f29
- **138.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2776; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 82e1dc0600744180a482ea13a46ec250
- **139.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8808e962ec304c2d829c1672f8e556e6
- **139.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6447eddb352a4697b62f88976ec110d6
- **139.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f79ac74aa082402bb1691df6f13621eb
- **139.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f2c967e1d754bf19d68856dfacff197
- **140.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2800; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0b68157cefcc4900a243141d32caff83
- **140.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1a69c692806f450fa3c4f061dd8d655f
- **140.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fcd04b16023a439bb055cc0de337bf5a
- **140.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2812; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 317ecd9ec02944319f4a05bf5e53b908
- **140.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04b54411049e4fcc8b2da369903f073e
- **141.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2824; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 7a633dce558342ca9ce51b593289c564
- **141.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f731ee0c2aa74ed783d8c06e98429f3c
- **141.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4dc9c538eda49d78ab1d635dffce8c2
- **141.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2836; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aeb77c5e01f44d3ebc0498c1f10bd527
- **142.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eef9fcd3ccd34d16bdc03479c17dd112
- **142.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2848; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 98f30d5227ca473684ea4227a16f6beb
- **142.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 72991fb2c4cf4e01a85e48a2acd6910c
- **142.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e0dfa6ce4f74405b223838bf2c7d9c9
- **143.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3fc50077726443d895b27b6b9d34082d
- **143.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f44aeea02be44f85bbcdfa065b272cab
- **143.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2872; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: f2fb489fb9ce477e8881d27d30cbdff7
- **143.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d896ecff17e44b6a9f73997f51ea883d
- **143.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 702c4dad3c624023a62fadf55b8a7b73
- **144.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b257b434d8247f6b8db3f25bc4105b1
- **144.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6580f767a81483e8d5e43ad52397694
- **144.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2896; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cd68c9da42bf4b8cb1d0cfa397da5754
- **145.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3845c32b6b3249a4be87a3fd1efc5f28
- **145.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e9f86b0c96414fa68edfba214cfe96b5
- **145.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 42b6f8a7f18c42bcb8368750ffc51f07
- **145.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f8543625d62f42c1b855a9d1d87841d7
- **146.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2920; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 29052e679b7c4a41afe1060a63d3c5ca
- **146.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 545597d6c2b84b80913f96a8be7bd82e
- **146.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6767ce65a86f49bc9f88de51b23ad670
- **146.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a35a4f70c0ea46c9b443a002a5f8581d
- **146.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d5bdb9c7b58a4ed9bd2b0fb9bcb5b805
- **147.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2944; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ee378b11c83d4686b2a1080751577aa7
- **147.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8b33db8d7ca44a3983b61f56ff6b375a
- **147.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f25d5aa71669488899d531c25a007248
- **147.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 19b797e74f414821b25a709d374a4a21
- **148.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e36d138ae7af4701aaa07a04ad52685c
- **148.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2968; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5f5d82ee719143c589a17691268d519c
- **148.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8cc8d4cd97464b8781c813e5384ea2be
- **148.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c547317616db4a21b3dddfa88123a845
- **149.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57d53fe5671242508e48bd64079872a5
- **149.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 114420e924ed4710826fb6f7b8f6faf9
- **149.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:2992; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 5d47a5fc188247fabf490d22dd2b39cf
- **149.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 429a2c18f916479b9967b0b1f388c335
- **149.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a30187ca3ac47f093a3cef4159e32bb
- **150.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e230d0a04a3409588f3687ae139b77f
- **150.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be8568b3ae9e4695860662fd0e8ee687
- **150.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3016; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 485d438b218844c1951026a72e0e5e62
- **151.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 192c3067a81f4f1abea9ec5367c4057e
- **151.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af55284ff68441c38e8fe03984ad6493
- **151.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4bfd9fa7c4e24a09b50712b8a3e59fd5
- **151.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01ede89e50b24911b3d71931f8ad4326
- **152.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3040; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 74be3b52fff2428ebfe6c9d7d33e00b2
- **152.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e369e290312e4b2dbdbb0d8c8e30b8ce
- **152.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a51886d6377b4f1891be0e8f13b3d025
- **152.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 54e2b6ef059b41d8aa5723d0d6cdf858
- **152.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e0ff2c58181b464f9fc608c2c9c6bf8b
- **153.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3064; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: fe85692ea9274ed4931aef58cc24290a
- **153.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 07520f22a51b4c78989477a9db18ac64
- **153.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 245073c62fc448799d3bfaa7b393765f
- **153.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3bf856116834426797842c901c0ed2d3
- **154.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec8ef067c2a848dcaf3e0ac7f6a9ee83
- **154.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2c26655df502436a8fed9893b51dd9b9
- **154.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 45ecf7835aee40ec9eba0d9039be780f
- **154.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac75a53ab24e4bb9816fb5263e2f1ca6
- **155.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0176efe24c8342aca973f0d22ed0fa79
- **155.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 62f22af1637e475ba1e4fad431f90d27
- **155.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3112; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c541cb128b8b4ee9bcff57685a74eef6
- **155.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 67df7d6c87a74e63b9a1742820423373
- **155.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fbb93301e287497b8da87615cbc02630
- **156.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 841f8053b1a84b668a70dd0c1b943c0d
- **156.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9efb4e92ea5a44c6b1fb0a30731651e4
- **156.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3136; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 2babaabd8c5d46739881763c02b83b4c
- **157.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 208ab86d06294492899cb0bd74934d35
- **157.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3546cf36ed7d48298561e8710f652a4f
- **157.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9bb039d36574830bcf3ccbbec5cdaea
- **157.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a83d70adf1f740d6b4b9440b46452f3e
- **158.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bd4c1d54967e4a91a02c1b1c1ef971a6
- **158.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 749922878fda4a66a880540111dac9c6
- **158.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 128131ce860c4942aa416f213cbf4396
- **158.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b6cb24e325eb47f19a71a59c94d1642c
- **158.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e237527d2f064ef1a82954b8f62c57b7
- **159.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3184; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 84fe7ca29c11474cac3f34bc5a0d189b
- **159.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 51b2be56a28f487b8809f96bdee12e38
- **159.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68b91ceb43674558bf2a77bd687a8492
- **159.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fd7dd3b8a8a243bf921f3e06a768135e
- **160.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89fccd119f0b45ffa9ab9cd7a3e1645c
- **160.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3208; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: b0c20c04dfe941599b812b4773353c35
- **160.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 562fa542d35b4ed5aedb116531dd24f5
- **160.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2fb831a303a4baab46f8b093a12bddd
- **161.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8108b8bdc88d4f2aaf0d17fcc72e7bdf
- **161.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cab0d23e01794819a068a2e55c7f62c0
- **161.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3232; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 2299ce56063a4befa42254cd07afb59b
- **161.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6fcf4ef57cba42c7a59805d62be61bd3
- **161.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b73e172db7484dfdb32b0fc57f487449
- **162.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09e52cb5c438480ebe026c920f256b9b
- **162.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 11976ad9f29e4269b1812fa2f08c43cb
- **162.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 7b50c918c47b48d2b1ecc23433949ad5
- **163.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9557adcac97a4d6297ef5b12e7accf3a
- **163.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9eec42b33c424ec38b0382111eff3d24
- **163.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 49e3bced4b2144d786388dde19852a13
- **163.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a93a4eb9d62406aa1dc1950c2c28b3f
- **164.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3280; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ad552b786c3b488b83b23724042b18b4
- **164.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 073b1915ec06411681c4d605e0963d51
- **164.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7d0e72ab94c4e4fb77a14e1fd4d1c4c
- **164.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a4ab3cb10054d9ab522397c559485c2
- **164.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4392ba53fde54403badf5db4fb389668
- **165.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3304; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: ad7d4890bac043288c4abf69c67ecd21
- **165.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 17d0238df6004d869e8b2a89ad5105be
- **165.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28b78f0fe22442e8848a12af45eb683d
- **165.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 491b384d07b24068be791bdd0b26d2a5
- **166.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 463499f833d649b7a185f2b0dd625dbe
- **166.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3328; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: a05dfc075673450e8d51ccc8b0a15c1f
- **166.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1755ed3f880e4580bb22b50c4a99b923
- **166.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 579ea4dc211c41aebe6c07c84dd3fecd
- **167.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9817fc146474d2ba2cd3c112cd374a0
- **167.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c2973293a044707bd009adca1047673
- **167.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3352; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8aa35caa5d104ce5a14e0b8c749879b6
- **167.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 37af8b34a3484fe487195f1b4f319e25
- **167.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 48ea4e831fd04a789ac07cee57ee7fc1
- **168.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72ad9f4312a248049bd4ac08953d1312
- **168.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 530472de46a240b3a79ad401bcf19841
- **168.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3376; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: d18fbd0fa4304c6b8d1e633bad5382c0
- **169.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e2e6a8e4ba4643e18f2ec6f4709bd6f4
- **169.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 739c9862a6554d07b59beb77a5c68d6f
- **169.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9948fb7ac3404d20ba7602ceec79fada
- **169.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8ae1f689dcd40a78b6bbf90fd8745f6
- **170.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3400; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7bd11e6e76f54f98af3a064de36ffcb3
- **170.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 26fdfea7efe94071a72ce82f0f0c3c50
- **170.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 92845bada0dc4ae99899efea918d3e1f
- **170.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3412; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f99d627e1a134f6ebd5b475903375fd5
- **170.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d699efa9d05483299ae5b7c30369bff
- **171.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3424; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3a33acb84c744d75b599dc492be769e1
- **171.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5f3955b75f35402a8ee30eeebf9c5b0d
- **171.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 30c4589202c04fcca283b797cabce995
- **171.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3436; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c0aec5172b044c99c3d670868ea8a93
- **172.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 003bd996bbee42a9b112a50566d379f1
- **172.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3448; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 9c5030a968c64748a3b1da2e479831c3
- **172.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c9deea302d944e6ca111fd62cff6e23c
- **172.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d6fa53f4a6264e299555ae5d5520e98b
- **173.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ebcfa81a57c646669298af2c419bd0bf
- **173.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 421f744b506c4f1787f572de39ef7f23
- **173.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3472; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: fb8057978b154c88bf67b5d930195888
- **173.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2f86bca06386408a9cee88be79fb480e
- **173.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 385f95ca372e4677892ccdef4b33b124
- **174.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe67b175f6204e069eda353902f4cf12
- **174.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f1a768785234808a15d72695b9146ae
- **174.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3496; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2c03cb36272f4408adfcefbddc4aced7
- **175.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8a9bb26a0c9d446b9371a8ae9801dfb6
- **175.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 561b89dfd45a4f6392acc386042a5267
- **175.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18f833dad14747d0a13293dcebe486a5
- **175.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 50857df5866b4f06ad72797a2854e38c
- **176.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3520; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: d7136fa95fe04c58a96f0b1dda5b6eb6
- **176.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 344360daf2df4101be79b272cd5030d5
- **176.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a171c83ae738459bbc2feb432493ad83
- **176.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aad76514a17e499b97d1436219568d5f
- **176.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2fcf702429d749e6a8bae130f1637a8c
- **177.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3544; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 72e58bc447e948919e23fae693943b56
- **177.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5a8923779be843a3b47f161d5cbd2da1
- **177.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec814876320e45a49a859d959d51acdf
- **177.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a5f34df59716413b83574243271c1f52
- **178.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ef5c3be318a490b85635eb0b24e1e9a
- **178.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3568; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8b65a2d5e4354244a92f51b75b54fa9c
- **178.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d600390147de47ca8b47781fd6f0ed7e
- **178.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 614800d91e16425ba1fd0e8f5f3bd705
- **179.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3580; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ad16f7face74d34a9935b9f4f63add8
- **179.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c8019dc46ab4341925d13ff8d625114
- **179.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3592; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 782fc98c786e43028a9919c4236baa4b
- **179.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6bf7c756137f4840af5a92a1e8ab839d
- **179.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20ea3e80b35741489a75e967b2b7207f
- **180.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a5526f0460a45d6bbab42752ad447e3
- **180.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aedd5b29bb8e46639bebfe12a61068e0
- **180.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3616; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 83e4e9dddc384743a46223f86efc2c2b
- **181.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e0deb8e8573f4e3cb54da709f31ec75e
- **181.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ecc880db21c447caa71463f4e68350fa
- **181.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e791f6d9a03b458b9d542aefd59c184f
- **181.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d856eca7dcf4b2fa96d0e7b56cd75a0
- **182.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3640; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 302cdc7ab26a44d18060da6f6281790a
- **182.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7463de3e053149bfa94800c45bce7243
- **182.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a25a5b034c24dd7b50837c4cd7ee7c5
- **182.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ffafe9ae434345b59d6dff019341a090
- **182.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 792a30c8fd09495f81ad3a8b0fb06079
- **183.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3664; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9208a92466a840d0af6f39540e81e111
- **183.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c04827b5fba9429ca4025ad2ffd0a090
- **183.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce9681fa9fec438e84275b634c3700a1
- **183.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9e91bf9750ec452e997a4ee8727d3fcc
- **184.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d9cd23c98153494e9edd5a453c5f0858
- **184.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3688; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0e2a700beae04d7d9db2019925c6b3f6
- **184.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b98257a242a04c168e706fa1a223d8a3
- **184.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b30f43d6b263438a942c6a0ee45126d1
- **185.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dee4ed048a6f434783c911f26472866b
- **185.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dbab02d7abd34e0fbbb1926d9f34d3dd
- **185.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3712; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: faa3e9a00c3848ac923d1e91c7cdb8a3
- **185.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c8752f6b1c15462fb0563325091e4bd1
- **185.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ab79e11e4be4aa18855dfa648d05a9b
- **186.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3724; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f46ff8d1ed34779b5979903ccd4c2d8
- **186.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5402af4e0f444c34aa3a6ef17745dcad
- **186.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3736; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: d1224edfb1034847bd67a70e67dede2a
- **187.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 195a317723c4440192d79b62b258d1c0
- **187.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b59cf68d44624abd94d36d9cb779da2d
- **187.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb32672d80b744b5ab9da455da4eab8a
- **187.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28590f29ea114f3997f084adf24c1c39
- **188.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3760; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: a1b8b7ca0eed45cbb2b170d87321ea2b
- **188.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 837e40fb4e5f4ab3bee82217bc0a620e
- **188.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26b917c0c9dc4e7683ef83ba1616daa7
- **188.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8dfafb7e55f847868a0c890c491899fc
- **188.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2381098659a44bfb5d99c397b4b4d1f
- **189.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3784; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 086421bdcc7a426a84220826199529a9
- **189.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5e444d1d3b0445f09e29f542bccc1ecd
- **189.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 387e743a8be048979970fd66ef3c6305
- **189.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 04cfba7189ef417d8e0ce3402cccdca9
- **190.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 22b6e33f662e49babe43e3f7ef7e2382
- **190.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3808; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: a0d84d20831a4ece87cd8e560601674f
- **190.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a43968921b144668b6693a7534e50064
- **190.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eba8f5aeaf1341a98071331d5488653c
- **191.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3820; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ee3516553fd4284bd8223217cb6644b
- **191.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a28a0f3e3ef4a3cb94e1e727978c253
- **191.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3832; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6dc65552cc0c48bcb627f6bcfc357fc6
- **191.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 74f524fec88c438ebc79bcd4e0ffa873
- **191.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94bd64ac1d0b4921a41b909b69f90c95
- **192.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b2d338fc1c74416a3c2b08ca46b27d4
- **192.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 490cabd9a5454d3b9b77b496976b1ee2
- **192.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3856; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f4fdca4a909a476386bcebb2323a66bd
- **193.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f4c0fc5a9de945529a55c5ee7ea687a4
- **193.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 819ae82db20043f891e3fa9d90a77695
- **193.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7bdcad0fd33b4953b62b1e5e944e71ce
- **193.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 491bbad0d60b4ab8b4e9e1ca2104cb07
- **194.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3880; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 8658134b5e194e46bf24323ca9c7dad9
- **194.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0d9db020c1d54e37a0843e4bd3031e12
- **194.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6851bb7c262405a9088c7aa7cc5bbc6
- **194.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7fd44f0ca4a417682b186d661438d8e
- **194.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ad3bcc91f9f419c82a7a9fc38bc8de3
- **195.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3904; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0bb9633a1f644da797dcbbeecfe56e0f
- **195.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3cae3d86e34e4512982fa5afa765e544
- **195.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dbeee2ea42144fb5b8683a0f934fbefe
- **195.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0dfbd21ce24346f188d45befa669f055
- **196.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d443ffd2d1754ab88d6cbce9d5909fd6
- **196.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3928; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: f576091b998d4a2091f04795be9952b9
- **196.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d76adff4cae747038cea62c055e25ce8
- **196.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b3db9239af44cad93c016fea4704d42
- **197.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 726e335f92f147b1992c02617ee7dc62
- **197.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc20d52aa7364cb6aa752b9372eb4e67
- **197.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3952; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: c0f893ad2732468fa8ef47a64467d197
- **197.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9a6e6080e41246ea922ece6286c2d79f
- **197.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f74d979854c4ff2971e5ceebeff4c88
- **198.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3964; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e2b9d6b89173492eae73d553c05334ab
- **198.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dbb954578d834e758ac13b704ab707e6
- **198.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3976; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: c38f7818b911477ab1c18f2ef18b5c71
- **199.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 38817996b9674261a1aa314038071c39
- **199.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e3e5c00263743fc906f4ca6dc6999a9
- **199.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:3988; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 987ece8bd6f54f22820e269510b3e312
- **199.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 635c1fd09fa8452c99c54d06030fe369
- **200.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4000; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: bfa11f1d5b2f4334acdd486438c67afc
- **200.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d6930754d0b042e68f626666b96b4e79
- **200.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: febefe59f3ae4bffbbae6efaf47e5b0d
- **200.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4012; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 704d00021a2844e88979b778f868833c
- **200.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f53d93447324fe8a1258ae6a6755265
- **201.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4024; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 8acf12e579f64e7ea325b78aff4d4594
- **201.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 632b87e302c74955a3efba9afa437fd4
- **201.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81fdd0b491b444c7aebf9733ada88bdb
- **201.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4036; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c2dd367b02544128ca47e4bff40fa85
- **202.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1237683825f4862bdc34d308a44893e
- **202.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4048; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 654dd2b0b55f450aadb4afff236401ae
- **202.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a80afc9c6c7f456f87e767e494169dd3
- **202.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7945be46671346e59853ada11239a5a8
- **203.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f2c498574851447dbe26e639375aecf7
- **203.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 52aabc4916be44a5952bd34e74ef893f
- **203.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4072; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 702342aa37fe41698bd5c3f6708cbb7d
- **203.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6c668abf2af648358240f3c87b3b36b7
- **203.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c423cd9918646589a610164fb439359
- **204.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4084; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eeeaea9d3e7d4371a74af33f66831d7a
- **204.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a812d87810304493bdfb45e1fe587b5e
- **204.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4096; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ca13efab13634dccb01f52b1138d5e16
- **205.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7ca4495ce6f440ff9d53bb8d365ca63a
- **205.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39eda912c1dd4928b3cea18abbc594e9
- **205.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b6e20007eab94db0ab3531e2b23b06b2
- **205.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 06738ab8d6914fbbb7a5ccb2c01c9085
- **206.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4120; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 85fc75391fdd4a688ca98c36b0a94f06
- **206.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 3152f6d9b36e439aa2876a5aade3b904
- **206.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f406eaa71c5d425aafc40ac358e0a0c2
- **206.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 501cd444da2c43d08ca649691f6f5da4
- **206.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e3c3e4a253d4aa2ad2b14acdbc9af8b
- **207.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4144; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: aa363c3449ed4b2e807c074ff2867beb
- **207.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5b23ddf5460447ec898e0a712d450034
- **207.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a4e0b545905f42a5971c1f6a99705dfc
- **207.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ad61e1ea671446b9442003d07ea4d81
- **208.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a385ad99d8c4109b53ba3d1ebc1cfd8
- **208.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4168; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 427779773ece4542824be99a2e6c5ac2
- **208.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 82e25e012a70421586c55f87953bf715
- **208.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 275a3421177b47f4aed5b71692cb3f27
- **209.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4350056d2ec9446185dd305644091712
- **209.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3da954ee145d4469928884cbf5a69465
- **209.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4192; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 087a87d585c043c6853c3326f4249bbd
- **209.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c4885bc6ab814073af16e3ccfeb7cc59
- **209.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 85353b3d6c274c559c8f601c13eb40c6
- **210.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a1cee342e0c2429b954839069501eb30
- **210.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5650d911fef24fc198d4c5d7577e3ebb
- **210.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4216; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2c899e3b34654f6c9d9790e0ee2f2aa1
- **211.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f8f75f5328e5482faf10a6e2675c4904
- **211.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df07ccd0bb4d4c589086f4a32e820160
- **211.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4228; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86a696dcb53d48bab013d524f15730ec
- **211.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc6ccf5cb8c2405b94c7f1bafac187b4
- **212.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4240; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: da36e82f4507474e8bb02d6e0b4b785a
- **212.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 15956dacf21b4e6384f073b5750c77dc
- **212.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dea4a647fe4140d4828a665c6efd8389
- **212.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e9e11b57f82b4fe689dfde9eff17352c
- **212.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01664e3e1bca4c34a8d147662a4d9eb1
- **213.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4264; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: b38f530750ad4dd18c6a3b5c7bdeb57d
- **213.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 893e4c7dac614a5cb8f77be9ab339d42
- **213.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d2df094f4ad4f7ab7a8df4a90b3efe4
- **213.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ace0c5bf1ad4e32ad7fb3a3ad871238
- **214.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8257a9e3d5ee4c96af87e22114307163
- **214.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4288; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e3ab8348322e41469f8eba5107ea1399
- **214.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 34520c604a7a40759ec724bc1742bc6f
- **214.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e71efeab780d4f70add92c9604df6bfc
- **215.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 646328430a8b46dbaa8996f39e2db528
- **215.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 116ad65a3fc2460d8176d8214d0d7be0
- **215.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4312; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: db3a0ce66f0b4739954b55bcacf40695
- **215.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 013adfcd24dc477ba17b64531b82c1d0
- **215.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af9a86047dc84937bd4663ded7988643
- **216.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 316f55d362284dd1af544a071eed7343
- **216.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd32cc783c4743d1ad9d459045db6010
- **216.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4336; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0389ef635ef74658b6f8140f0a1dcea3
- **217.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: abba4d6c0ecd45ccbd8c938258faba35
- **217.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ea95a83cc034edaac94cfe089f5d2ae
- **217.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e0d4feb1a520496a9ccea1ba66568387
- **217.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c5395f9327c46aea027d43097d0c731
- **218.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4360; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: b177880cc6c14bb292fcba89da335c98
- **218.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 54015f6b2b6e4a9a8a549a7c4aa6f61c
- **218.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c44f896c44bf4083b166d6b04eb2fd70
- **218.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4372; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d367a88f7dd407bb4e76b59c80598ac
- **218.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 20e105ab44b14099ba134ea2e2b1fc0f
- **219.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4384; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: dc9392aabf8644fb8f7aa8b1a9b2e33c
- **219.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 17543d15485d48c5a78429c4975a14ad
- **219.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5910dc9455944be8dc8d1ae390ca4a0
- **219.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8e7fd7309d684f598d1060957a6f0289
- **220.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c50c82eb4d04f58b10fda01a14000dc
- **220.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4408; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 4bf758f0fb9643928e0bc2741b6637a0
- **220.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b5f1451ce03c47188c0abac8a9129bc1
- **220.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8dd12d0d146e4b0b90b4418e8ac21925
- **221.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b41150b7442b4fc999534631e31ad3a1
- **221.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1fa94e64b45f45b69a3511c713def416
- **221.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4432; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3f992c7c3aff4bd88c8fd224f42b36a5
- **221.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: acf62c8725ba4f7f83ce8db5a8bdfbde
- **221.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c504fb96a8e41bda0afd8b224335eae
- **222.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6bb397223e7648fcb0d2d1e50e76bf72
- **222.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 225fba9e168c40f8b81202e1f99314dd
- **222.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4456; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: ad57c7936e7d46b3a7f34fa02ef3f143
- **223.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7917ced8643044ca85d583ee2f886843
- **223.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a920977e4c0648e9a8049d37eccb31ea
- **223.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ffef8d841014437d98bfca79f3a0ab03
- **223.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6b531fa2cc542b2babbb9dbae90d557
- **224.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4480; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 19dac6f70a20472f8ad3bd6727b9232b
- **224.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 171dd04143fb4471a6ec9e98bf204a00
- **224.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d56dcf04e11453e90e9db398562b8b1
- **224.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 82de39daa67042749f2f059857fbad40
- **224.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28b8187d7ed249d282b16be865e48a3a
- **225.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4504; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 9b9c6202739c476996fd334fb1adf649
- **225.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c299d3f9f2284c4f8d84a7c8b92d343d
- **225.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53ee2758fae1406a9f30a667051dafa9
- **225.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09169560603244bd8ff76cf4c101f0eb
- **226.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b7890d6a8f04e24b6267399e59b608f
- **226.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4528; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 539d5b483460401bb8842e4e5cefc821
- **226.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 073d15f26302481c9240e85959f5e3b4
- **226.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f5a7d54f8d541c3be8a970df59c0678
- **227.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 61cb58cde4c74237a9957ba9b93e5f61
- **227.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 432a2dd1de584c3c8ea9000b23eaf3b9
- **227.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4552; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2d7e5a7a30fd42f3af9439bd1ff4e347
- **227.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0232efb2fda2488eaabb279d0694ebf4
- **227.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 058bb8c9b3824b16902e3eab59f838f6
- **228.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9cd636f0ca8441a39edf202bee6a0d7a
- **228.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef24c956113c49be9ec20775bef9649c
- **229.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4580; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: a90fb37152e64e638a41f8168710964e
- **229.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 83e90f2400fb44caab00e08510290b8c
- **229.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ed32759fbd544e3b6ddc4e38924443f
- **229.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50c2ec776954402e8c638ab7ab31deae
- **229.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b42504cc101041e3a98a084ce8b51457
- **230.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 60b22eb779b74a65bf256b8dbf6f6b5c
- **230.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 949fb9df407d438b8c2dfe03bd3949cc
- **230.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a6ae3f6693054367bc47b296e9c777e4
- **230.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b794794752241db82a63a30a81060bc
- **231.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d01d0a9899543dcb1b1e6e89eb408db
- **231.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: deeb2615fbe04671a3733ab2cec6c09d
- **231.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ce790b6b38d844a79b949bd4c6bc0cc3
- **231.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74c206dc60fc4658ada52defc05b4bb2
- **232.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75b0bf076dfa47aab26c657469845093
- **232.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18c13a7142184b659df07374f01b6913
- **232.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 10a0d72c9df64014904e2faec83b6ad8
- **232.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f39f02e4bd704459b5bdd9ea42c91f96
- **232.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4e339f46675d48d0a706a6f3695591de
- **233.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f47fc47c82749cd8ed331164a48024c
- **233.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8abb9539b32847bfbf6773bd456b86db
- **233.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 9c868af9c77647ac8fc694cdbb674636
- **234.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e03be90de5cd47039b1400f26104ee8b
- **234.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eac0dcbb873f453ea215cd4c47cae997
- **234.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2985300e4a524e27a1cfb5d14542e71d
- **234.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f24a2ba678f442c98b5f775c4a54b79
- **235.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 86a7eebb82b64adcbd77e968db974229
- **235.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 83568b03afc841ffafa5eea68494027d
- **235.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a4609ccd38246dd91d68858042e2632
- **235.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3b76c8d6fe4463f9c4d42ae0931110e
- **235.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eea36af21a30430d820810134aff37ca
- **236.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: b82d2827b9bc49f19b4dffbb4aabcc4c
- **236.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ec9234824ac54404a58b4802e0a09896
- **236.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 425435eb7b8b42578101857fe3ac22b7
- **236.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f2f464ec9ab948f9b74326066e8a4b25
- **237.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7dea738f347643ceb1821820f81e2f7f
- **237.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 436d46efa48245bbb1ff91508bef8c64
- **237.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: edabb9de0dc94952aa87bbb72b5260fd
- **237.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f8e6c92e5c3346adae0703cd61cfe357
- **238.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ce9cfde65414238a2132e4ed0338cc5
- **238.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd00adac6be34435acf4e37611163f79
- **238.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4772; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b547f418f3d34704a12107de90bea933
- **238.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 717f0bdbd8124e38aac76552d621614a
- **238.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46650db4e5e94a4793183aa5d7edff5c
- **239.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50badc4eb53a497e8c36afe1b29bb12b
- **239.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47efa1c7a9fa446aab5178ef7c52e581
- **239.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 174c4e459e2e4bd69eb00010113333b9
- **240.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 9c04fa4e38c74b75ade817f4f5e9a7ad
- **240.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20987f678f364955ac37248955c7f478
- **240.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 40110a12daac4e5a94575d478f8171bf
- **240.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de6d7c1032474923acb85a04686dad0c
- **241.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1e70c53ab82f43ca8043ebcd7584eb46
- **241.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a25f95f91bee4f33b7ef610dac99f5df
- **241.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76a1a7f7c60442a593f24408806569de
- **241.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ecf2bcde8b641a58552ba110b35a3ba
- **241.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a90bd83e4184d0391f00e5b480615a6
- **242.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 49e6b7ec79794fc8bc2b9c463752fe8c
- **242.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2bf5b6009aa74f43856f95eac805e709
- **242.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec1a08854a584835b902184ff8d68c91
- **242.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 952a749ef5ae45c4971472576576fec5
- **243.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f321427187cd4325ae9c60837723ae83
- **243.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a9e43bb1422e48358713cabd7e2f07e8
- **243.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 87ceea19c31f41e69957031a196fb473
- **243.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 767da88749c04feabe2864ff78868988
- **244.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7fc9e846f5734fbfb702524f68df2f3c
- **244.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78712fd3fa86452a82092279264940c0
- **244.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4892; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 8ee7d415787d4142bf89c16d510ebbdf
- **244.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 422307ed37754d4fb3d1727b0d81c488
- **244.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 41deac999946494aaeeebf9b7287b358
- **245.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2548e8f1f33347c7aaf13acbca5497f5
- **245.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ea0f209443364619a89109e2f25389ec
- **245.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: e494061bc59b434e97e83f4e2658d30c
- **246.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: c883d8e351984336b764162b92278a07
- **246.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ca7cb484e194d2eae214f4521ab13b8
- **246.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eddeb231f4484ce7a4dd40f9af38bb4d
- **246.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d51ce2ca179b4a33a4b13991af0bb924
- **247.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 93c3248c220a484ca56a52dee0d8868a
- **247.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5b0f6f3593da4dc6a4741743018112f7
- **247.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e5f48fce9d84edba87f3aadd2c2bcc3
- **247.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 74bd3cead91242f1a264aa3ff2cf01d4
- **247.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5517b1647b5046c085996e69dddb138a
- **248.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 5b43c534f9b94a15b53c4fd297ff7a3f
- **248.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8d98904ec039421bbcf97009c1eafbd6
- **248.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5cc17b97571b4620bd6c75a93f668463
- **248.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3905ca57d1984ea3bffe044ae39db1a4
- **249.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08231c10b19f492991d6428288b3f526
- **249.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b5f595ccd60c49baaf7c9da1158e38f3
- **249.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f2afbaf002fe46f0bd8ea6b922e342ac
- **249.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17c0b100463644d1830fe90c61c359e9
- **250.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e53e4d39b744425b94a07a39abb9e44c
- **250.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 70302649b69e4188b46129b9628fd2c0
- **250.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 688d4f3758724687a6179dabf13da62d
- **250.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d7d49dab031448548fe93516243cb771
- **250.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a6fedc245e5d4d7c82fc75bc4df692c7
- **251.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f755bbff23d94dccab3dd8ecfd332e75
- **251.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ea524a2990243b291216c1c58f2a5a8
- **251.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 0f746157dd8c435da155f347b3b84153
- **252.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 63352cdd991644d58341c8602a87f61e
- **252.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef722a48bfe741cf8d7818e62b229b08
- **252.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b9ead4b6294840c6aafc37599c5c7d44
- **252.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc8fa7a5233c416e94a9a4423bfa9135
- **253.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 85682dcfa288480bbc8493bdd928326b
- **253.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: db65a96bddb14285b5b98f2943801abb
- **253.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1216f19487354dbdb41edf2879e94ce4
- **253.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e2bd622a9941488092aac0518cec9de2
- **253.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f88a565d86644b9fbb1530b8d2b7932a
- **254.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 7efe8015b927473c8014e2ec22fa4759
- **254.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 57457ef76f2d4a0e9f0cf444c9d0cceb
- **254.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39f8909f43f6437b817bcf72ffbc60c1
- **254.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 98ef807de5664afeb613bfca5258937d
- **255.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe0282c52bdc4d17a828abbab7c2bdbb
- **255.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1cc2f470f5954ceb9fd8698ebe79372b
- **255.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 6c1b8782c2b24cdab9b34ac8c5b13a15
- **255.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a90b1fc7ff744354a868852f493e634a
- **256.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a485a65d86b14b9087c0d64ab0f3868c
- **256.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89f35b83f2bb4c8ba9f628f41d775d80
- **256.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3942d032d77f4739a58b3ff1364ee73a
- **256.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a2b5841449ea46dea9fd9db9846a52d3
- **256.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 839b63916a814500bef03789c60b1f0d
- **257.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 05e97d1b19dd41c2a6d55b93e7b8c0fd
- **257.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd5bfaf4dfcc45cca8dc041939564208
- **257.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 17a9d63303fc46b1b33e2c4f4a093572
- **258.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 784d0d23b71e4ae88b88d260d724e015
- **258.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7fb64deaada49aa8d49670028be7006
- **258.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9e1b53b415b941ccb9556845608d6b59
- **258.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d22b3449bdb3409c8532f6a2c56005e6
- **259.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 0fae1a2bca264716966a549b313e1281
- **259.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: fca4316967bf44f9a6928cb6415ab25d
- **259.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82facb14d03442d8a84221fa161cc4a6
- **259.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a06bf3ab035a4c598fc6c233062d5049
- **259.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6be734a3ee7422b850c823c63cbb5ab
- **260.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 76f20293342b47d6ad3cba8e7522ba1a
- **260.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: f39458fa6ab94e6680f2908b5f9068e1
- **260.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a1c3c8042f30473096ac8a7e9edf7026
- **260.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66983fc3c68f4bc98ed1621ed51f1b98
- **261.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 05d94df2239947ba9bc8659dd6ad04d4
- **261.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: f6c6140d96ea4d438070bfe96ec3046a
- **261.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 30cebf41c9b74efeb891b8af2b95e085
- **261.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fbbe63a05ff8458dbfcd95e75518f1ef
- **262.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe1f849c02f941b8b566ad17461aaa06
- **262.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 797928b46df24a6c9d3de3790f58300f
- **262.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: faed9a16b4a2492998c048c9b8c00cfc
- **262.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 7c612bbca2a842a19707bdab290775e8
- **262.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20edd0b8b374480aa6a33311e8043316
- **263.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 02c23095ef0e49c9babc6310a2d59344
- **263.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a6a4f26737142d68b1d6b3cb7ed15af
- **263.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 062558e93ee7434cbeb55f3eb32d23d4
- **264.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 52a7347d3a534e568ea0639c4cd51e1b
- **264.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e88d3adb92f64bac9b0913aebfd24698
- **264.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ba0af88e8644bee8acc3b9b54668e94
- **264.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2b753c59fab41669bec4edecdf459d5
- **265.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c6549333840f40749e45bfd123f59c06
- **265.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 50bdf825f3784520b86c4905a9b53037
- **265.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 24a642fb55824f7b8c794573d29ee415
- **265.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 779c781a4d9442f0b4d2849002d4f337
- **265.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 43e4dbceddf545449c1bf7141f794148
- **266.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5324; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 2c16225cb7864189871b8c27d78be75c
- **266.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4ee72e435e814ccdac39aeceac5b4a77
- **266.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8322034f24a943e2af2519b9e52ac289
- **266.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b8c06747e404129bd46094f9b40bc4b
- **267.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4684b5006f114348a00f5df5bb77c7be
- **267.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a604e748e37e469b924c017858cd5039
- **267.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8a371c474e1d4086991029098ac2b141
- **267.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7aa2ce17b40f476484bc1bf4a5ed5e28
- **268.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea49d2200f854a749f038b467f0c2cb3
- **268.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71a6df0eedfc4ec0a7d418a04b30a4a0
- **268.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 48acf52ceb7c4907835958bd93e5612b
- **268.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 65438ebb73e74b1cbbddc58bd45fb5d8
- **268.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a74b48aa19340e1a978c1e5d3a8ab15
- **269.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e289145bce34110b2319de02435f454
- **269.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6021d7c169714b53a9c7090c45ee6b3b
- **269.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: 0b6a14c5f35e4624876943eb3fe24db9
- **270.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 57512d81da0343968b4609d37800fe46
- **270.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 984cbf8942a74719bb1dca29b2a851bf
- **270.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d14f7255b98d4d16a02bf877b8d0ae58
- **270.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 65c6f98169a74540a7021f49b923c266
- **271.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5420; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b1dab332308145eda2dcd01518f0f3bd
- **271.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 15eb26b47822491cbc7cf28c468fb26a
- **271.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 04ffd12557c547269f113e66b730b904
- **271.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 33cb2bbcfe11433ebc1c0c270d17a029
- **271.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c50568d8844a44aeb22eed079da20352
- **272.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: a1f375e6ffc94c56a44f00abecbfb5c9
- **272.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2123207f58e94a8a9a08058eeca34f40
- **272.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 291939db862f406ba2b0d773d22d84b8
- **272.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86a7e369492142e58d6318fcbe7a41c5
- **273.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 694f6f3abe7046deb060f4258ea61a70
- **273.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 673e2cf280534103bf47c06b0a8413f8
- **273.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: e40d43bdc46941c79369d92066ee8a32
- **273.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f8dccd8651e49bc9b63ede37bb18776
- **274.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a8a99c0fa5c45aeb664286a2e99ba8b
- **274.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ed4c8768a0a04113837aaa98796c2ad5
- **274.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: 50ca85c627e94016a9f51857c5ff6a96
- **274.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 5a3fb2ca74c74e2bafcb02fb37e8e9eb
- **274.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a42f359f6c845af87147eac0e7b0f97
- **275.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 286a30597e5b42399eda41c50423b8bd
- **275.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b6148e767334fd484544f1038e99118
- **275.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 36219b48779642a38af14eb2020ff0bf
- **276.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: a573dcd23e7a4012808e9119797baed3
- **276.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a1eaceeec9194cc8af2530e638573556
- **276.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eb3c85f45462465ea809f4221d0254ae
- **276.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74c5222a22554d75977b54f0bb142ac0
- **277.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 75fa92b7ddc14516bfb7911ea0b278a1
- **277.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0d9d9395170845cda5c3ccc326f45cf1
- **277.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f778b6781ced4d89a6fc7a314e441735
- **277.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7daf3af38e714cbca3917d014a7197fa
- **277.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9e741f37b884c64bb3bd49b33424fa7
- **278.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ed3dad2dae3340e498be0f75470f9ccc
- **278.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 1bff466c3cf746cebe260a45b1714d28
- **278.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a10cc6734084e9fa3a337e757145433
- **278.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a0404cec10e8423b903dd755776212f4
- **279.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f94c5728d8de4c268da80de595d8a82d
- **279.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: a5251bf7af4844e9adfbddfe7d67e5a1
- **279.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0ca0fe1a8e5e42a2b691dd219dabf62f
- **279.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed76863553ee49b4b0ead09b25c755fb
- **280.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09439a9b611a4fd389778bdd665c473f
- **280.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a43ce166759f449ca08dfb2fc676a190
- **280.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cc3818bdf7544212a6603901baaabf94
- **280.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 99c3182bed3e431cb83bb03f13a4fbc7
- **280.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b21609fd521449e08daccfac12d08cbe
- **281.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7a3f88c7dc014caa8619144e9720ba46
- **281.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1539a3dd46b54d49a8602028ef18b5bc
- **281.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: d459ebb3062f431898c8b508d6a90ec5
- **282.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 91229a8bea57450db44d53e291d86deb
- **282.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 842a32c786fb4f83acee640362c4d091
- **282.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8538cb4df34b4a688f59c03ee0159ba5
- **282.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a4366db728094f48a1d471532292a17c
- **283.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 6f33051a4b464bc88358b29303c6f514
- **283.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ae77ce6c39ca401194009f3ea4f0d3e2
- **283.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1faa8436d3d84ac5bbd27ab7012829b3
- **283.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 21c977b287c94a64a210fb7c500ae6f8
- **283.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b60aec78381649cdb6115e1396c785fc
- **284.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: e2966f1cddbd4905870a29b7801845d5
- **284.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 47fac0b0c12d44de8561f17143171ad9
- **284.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a070d14a233b4b7992a8edc4dfd7f4a6
- **284.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 60d939aa6180432e9ac7eae809f4f60a
- **285.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 203010e5dc064e07836d4422a935ecc3
- **285.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 86eb97f2bb0344c593cb9fb6e64ea5c7
- **285.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 0032bb21d0a04d388090312cbbea389b
- **285.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb55995821854e55920d08adbdbf0b64
- **286.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d0ed471738e4f10a3378c32061d5b7f
- **286.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bd518ab12d864302ab1c0673483c1693
- **286.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 7c0fa7b66ee442a6982fd4667b4e4172
- **286.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 11a87128945a45edb13306a46dd9c828
- **286.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 035dfdcd90aa48b7be34dedee42cdd03
- **287.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c4323996d37b400abcaa02c8a1fd345f
- **287.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 279e79bcd36546d9963bfd008df43431
- **288.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5760; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 4dfc71f01b064afbabe2683e7dc95c59
- **288.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 428ad6aa7756497db06b4d1131239199
- **288.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa278ad52eef4b8b8c2c5c693c5dece5
- **288.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 15d0d1a43dac41dd85edf02d05091e7e
- **288.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 342060242c644ef38b82232cfd8052cb
- **289.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5784; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7244e7c4667c43c4a4e45fca906d3dc3
- **289.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 8b75a0dbf1d945329eb306a01ecf42ce
- **289.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f80b965397c3493c85062418669c8d81
- **289.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cf7081544078433491f80c59b58bb56d
- **290.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3ccf0ec3466c4acd849364eef173a738
- **290.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5808; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ece2143c6ef04dbfafeb04fb679beb6f
- **290.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 074e22fc78db4387979d747fcce5320e
- **290.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: edab70e1d709417d8276c4c34dcee312
- **291.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5820; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1c2d981baa8f469597368d0bd50b064a
- **291.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1793b2507e844176bf9367fdbea1a58f
- **291.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5832; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: ead19fde2e904facb77f899759c03602
- **291.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 2928962a8641442aa3e8e868e3f997bb
- **291.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de91f385181c489185ae916d637e670f
- **292.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 591cafc751574e9fb09632714ff0d7ae
- **292.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ff202c2e0b941088ec4664010cb4c6e
- **292.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5856; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 23302d1daf6e49e184e74474668f990f
- **293.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: b3f57b270926430e94b881fe729b2163
- **293.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3910c888935a410281be4df4f1bd903a
- **293.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ed389dab6e341ad9cf08a3443f68380
- **293.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc25e6575127411eb82107c8dc22fcb5
- **294.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5880; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "ke; visual=unclear; refs: f1098b22892a435da90f512ca6ef64e9
- **294.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ca553f7109e8476f844903e68b25aa6d
- **294.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f66645723a143a384dd4b5260802421
- **294.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d81ee9d572134f1cb68a1b44674d0e91
- **294.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 00463e2ced04482dac01031a45cc9816
- **295.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5904; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration; visual=unclear; refs: bb27713f6cf84b3f938dd3ad37c54e6e
- **295.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: d4951fd3981840f399387db807ba0190
- **295.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94b59a8cd79c449687e691daa84fad56
- **295.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c58e14caa26441bb5e908b119b89575
- **296.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d9509ca4db5e4a7f83fee9e2b604930e
- **296.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5928; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4c0634ce4f1e4ddf89bcb05ca8f29c63
- **296.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 637c7e8d6c9040bb8e453a3b8422201c
- **296.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67af3ca955724c45ab88b20a2517555b
- **297.00s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0ad632b72d24030ac45eaecca8686aa
- **297.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b804c2e5b1c646e4b60c809e618aa433
- **297.60s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5952; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duratio; visual=unclear; refs: 3cd2873a7de14b89b3ced0f055df018c
- **297.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: 4edfcb5246624a5bbcae126e5f9d48ee
- **297.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02444c1aec93494598d8532990d1373a
- **298.20s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5964; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 676d4ad112154bfb9fa3518be1e9863a
- **298.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e8f1a92d49a4b2ba58080a4bd226c59
- **298.80s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5976; action={"params": {"steps": [{"buttons": [], "duration_ms": 100, "keys": ["Space"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 98d4aca554c14d0da952f687fd8b0289
- **299.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "canonical_action_index": 0, "canonical_action_slice_index": 0, "canonica; refs: ed48b7888bcf4c3a9426089c27e61fde
- **299.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a561f38f73a43d49e0e114fa3ca09d9
- **299.40s | G3** Final behaviour source=gamescaling; obs=gga-1:off_line:5988; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d8f65d131ca4215976765b1a77e1e2c
- **299.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 629843e3e2dd45bcadb8514d6accb1d8
- **300.34s | G4** Inputs released during interruption; refs: c3f5ac45de6743539fd6ef58096d036c

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 2; Not applicable: 6; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `unavailable`; classification duration: `1.028s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `118.971s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|

Codex reported 0 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


