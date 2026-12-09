# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.47", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 89.38764093909413, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `24a8ab31434c401fb56c5b2a232ff023` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ed290e1596ff4d588253ad04bd0b4f36` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e9e0fb22ea2345388151755f29a6ab6b` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4298dd8609074a8d86791dd5badafd8b` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `71f7fd084f4e4fa2a4b143100ed7b2e8` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6c7f695de3144a60acb2c6aa8d4aa5d8` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dc46493d52d74546a72a20ca49b38542` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `61387b044e684da8b77454a576451a2c` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f34bbd9b94714233a840aea6bf6bb83d` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f13a553d2141496b92b5bc5e6a011873` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0cfcdbdd8fb34aceb6c685b40f13737c` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5f03e8db773741c1bdb51f6e1f99ccaa` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 56, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 67, "motion_identity_observations": 45, "physical_input_events": 269, "semantic_identity_observations": 66, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f06ad6df3f0f46a99b37bedd24d8a5c7` at `15.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `523b8d6b309c4559b4d5e8463761195a` at `29.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `64d9832e7af24cbc9ee834db2ff7d374` at `29.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `42b7dc0dd8344d8f9714ecd70323214c` at `29.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4bfda381af5e49cb866d1c57b6f7561e` at `29.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `96fd7562fed94458893992b5f352d695` at `29.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5f0199b8fad24b2ea316abd88f69d223` at `30.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fda385628ecb453b81c983596661e9dc` at `30.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `95c53c3285c84005b128c24a2eff170d` at `31.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b9f3bfbf250646898ec2bb2b303eab97` at `31.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5781ed7d18574c9e95178da48d5312b8` at `32.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9cdf92fe92064d8f8ffc8942076a1e1d` at `32.4s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0716_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.46"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6218, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [7.631369378068484, 25.673597331973724, 22.34863401693292, 10.813342212000862]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 5, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3029, "prompt_tokens": 100777, "total_tokens": 103806}}, "bytes_written": 22583014, "dropped": 0, "dropped_essential": 0, "events": 6156, "finalized": true, "flush_complete": true, "flush_duration_s": 8.295592851936817e-05, "instrumentation_overhead_s": 1.3271451883483678, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 18, "saturation": 0, "serialization_s": 0.22239805886056274, "total_instrumentation_overhead_s": 1.3271451883483678, "trace_bytes": 22583014, "trace_writer": {"bytes_written": 22583014, "dropped": 0, "dropped_essential": 0, "events": 6156, "flush_complete": true, "flush_duration_s": 8.295592851936817e-05, "instrumentation_overhead_s": 1.3271451883483678, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 18, "saturation": 0, "serialization_s": 0.22239805886056274, "total_instrumentation_overhead_s": 1.3271451883483678, "trace_bytes": 22583014, "write_errors": 0, "writer_busy_s": 1.2347833157982677, "writer_terminated": true, "written": 6156}, "write_errors": 0, "writer_busy_s": 1.2347833157982677, "writer_terminated": true, "written": 6156}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.075074, "p95_s": 0.0856, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.015255929666240044, "p95_s": 0.019425763050094247, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.110516, "p95_s": 0.1283, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure or response parsing failure occurred during gameplay.
Value: `{"completed_requests": 4, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 5}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0b43ea01b3f54891ae24d9fbecd18641` at `80.46988839400001s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.31724920694250613 s; successful requests 296/296; stage samples 1180.
Value: `{"recommendation_age_s": {"count": 292, "mean": 0.28792579198249757, "p95": 0.31724920694250613}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 292, "mean": 0.28792579198249757, "p95": 0.31724920694250613}, "inference_s": {"count": 296, "mean": 0.08302493476445749, "p95": 0.14275420596823096}, "preprocessing_s": {"count": 296, "mean": 0.03609735042177695, "p95": 0.07944618596229702}, "queue_s": {"count": 296, "mean": 0.04049945518616713, "p95": 0.08471107599325478}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 292, "selected": 2, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 5, "responses": 5, "unmatched": 0}`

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
Value: `{"blarglike": {"decision_count": 298, "lifecycle_samples": 298, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 260, "completed_programs": 5, "completed_without_physical_dispatch": 0, "cpu_opportunities": 298, "cpu_suppressed_by_lifecycle": 36, "dispatched_actions": 262, "effective_actions": 261, "physical_inputs": 269, "selected_action_decisions": 263, "selected_decisions": 298}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 5, "interrupted": 1, "started": 7}, "terminal_executions": 5}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 16.580988, "p95_s": 25.673597}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 8.096666673896834}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.27272727272727276, "lifecycle_s": 59.4, "observed_s": 16.200000000000003}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 14, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 8.096666673896834}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0716_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 7.82690752891358, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.012725195963867009, "provisional_before_first_decision": true, "request_id": "0c4c235072664fda8ba91fbd97610a61", "stage_timings_s": {"commit_s": 0.1808292780769989, "eligible_wait_s": 0.0008103519212454557, "inference_s": 7.631369, "request_preparation_s": 0.00022426096256822348, "route_to_request_created_s": 0.0006687559653073549, "scheduling_s": 0.011375630041584373, "validation_s": 0.0004844799404963851}, "validated_objective_delay_s": 7.825326989055611}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 121, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0716_r01_01_blarglike_blarglike", "guidance_event_id": "677a91d1601b40338d47f87004ea648b", "guidance_request_id": "0c4c235072664fda8ba91fbd97610a61", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0716_r01_01_blarglike_blarglike", "guidance_event_id": "51a69b451c2b449caa8d9e5e22f72a82", "guidance_request_id": "0c4c235072664fda8ba91fbd97610a61", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0716_r01_01_blarglike_blarglike", "guidance_event_id": "3ff84a9b74ae498a90c08571ab1ba28c", "guidance_request_id": "0c4c235072664fda8ba91fbd97610a61", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0716_r01_01_blarglike_blarglike", "guidance_event_id": "5e4272f57d504d94a91cd8214976e375", "guidance_request_id": "0c4c235072664fda8ba91fbd97610a61", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0716_r01_01_blarglike_blarglike", "guidance_event_id": "39bb0e91be50418880b7f0c5a317c4be", "guidance_request_id": "0c4c235072664fda8ba91fbd97610a61", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `677a91d1601b40338d47f87004ea648b` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `51a69b451c2b449caa8d9e5e22f72a82` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3ff84a9b74ae498a90c08571ab1ba28c` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5e4272f57d504d94a91cd8214976e375` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `39bb0e91be50418880b7f0c5a317c4be` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `292373b339f74646a6261ce090d38aa0` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `16e5e620f4d9410389886e79f8cefc57` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `db8d5b060dbc46f39fb3d1fb235be7b7` at `7.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `04c34faec22447cd860d8dea34db8c62` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1aca0065579e440bbacfa4a15bf89c0a` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9d9c082a3e0c4a3b8857329ac54d6455` at `8.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3874459e8c084c6d8a587859a3027073` at `8.6s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 88}`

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
Value: `{"leaks": 0, "reward_records": 89}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 0, "pairs": 0, "reward_events": 0, "score_samples": 61, "uncertain_measurements": 0}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 385, "malformed": 0, "scene_transitions": 0, "trial_events": 385}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 222.194 | 0.009645115167305698 / 0.012807028950192034 | 298 / 0 | 262 / 36 | 0 | 0 | 262 / 0 | 257 | 0.23440866305985872 / 0.2591742279473692 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 296 | 220.703 | 0.12060170329956187 / 0.21380858693737537 | 296 / 0 | 2 / 290 | 21 | 0 | 0 / 0 | 2 | 0.2529338144813664 / 0.2686867479933426 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 292 (100.0%) |
| Strategic LLM | 5 | 3.728 | 16.6167355 / 25.673597 | 2 / 2 | 2 / 0 | 0 | 0 | 1 / 1 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 2 (40.0%) / 3 (60.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 255, "hybrid-cpu-explorer-async-vlm-v3": 2}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.009645115167305698 / 0.012807028950192034 | 298 / 0 | 262 / 36 | 262 / 0 | 257 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 296 | 0.12060170329956187 / 0.21380858693737537 | 296 / 0 | 2 / 290 | 0 / 0 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 292 (100.0%) |
| Strategic LLM | 5 | 16.6167355 / 25.673597 | 2 / 2 | 2 / 0 | 1 / 1 | 0 | 0 (0.0%) | 0 (0.0%) | 2 (40.0%) | 3 (60.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/292 | 0.0% | no attributable action-effect or objective-progress evidence (271); recommendation rejected without an execution outcome (21) |
| Strategic LLM | 2/5 | 40.0% | valid guidance was accepted/influential but no attributed action outcome is available (2); no accepted, applicable guidance influence record (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 1 | 127 | 127 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 2 | 142 | 128 | 1.0 | 0 |
| 60.0–80.47011085192207 | 0 | 0 / 1 | 0 | 0 | 1.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `3ba540426f224554a1191b14e701adee` |
| 1.2 | 0 | 0 | 0.0 | 0 | `bb4094d1e99b493ba82bb8fe7c36988d` |
| 2.2 | 1 | 1 | 0.0 | 1 | `3dfb48ba8354407392121503875997bc` |
| 3.2 | 1 | 1 | 0.0 | 0 | `b717d1564e9440fc9cf2d0612b9a497d` |
| 4.2 | 1 | 1 | 0.0 | 0 | `59c89a1f9a8f4f1e8e34fc10c17fa231` |
| 5.2 | 1 | 1 | 0.0 | 0 | `69c253c78c734b7b95d44a2f4db2ad9e` |
| 6.2 | 1 | 1 | 0.0 | 0 | `f97f313ca59040ed840a964e04cd905f` |
| 7.2 | 1 | 1 | 0.0 | 0 | `0539b3196ca24df6af1937c7de74f976` |
| 8.2 | 1 | 1 | 0.0 | 0 | `404ba813e025479588323c4673419aaf` |
| 9.2 | 1 | 1 | 0.0 | 0 | `6825c590afeb437aa27432aba215a924` |
| 10.2 | 1 | 1 | 0.0 | 0 | `58e4cc1d31554050b59f1f77f23b40c7` |
| 11.2 | 1 | 1 | 0.0 | 0 | `cadd2e050a904ba1be931e93e8faf8b2` |
| 12.2 | 1 | 1 | 0.0 | 0 | `0f203fa7d4044738bd12a6b5ab697bdc` |
| 13.2 | 0 | 1 | 0.0 | -1 | `ab4ee7f0d8e54f9b91f848f8e3917fc3` |
| 14.2 | 1 | 1 | 0.0 | 1 | `793b2e9aee274e9ea8daf160171efbde` |
| 15.2 | 1 | 1 | 0.0 | 0 | `a56f783553404621b2857f620bb0c7e6` |
| 16.2 | 2 | 2 | 0.0011098779134295228 | 1 | `3f5629194dd64a4c84be80c829d38abb` |
| 17.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e6159d9fa7e549f6a234b31fcec25a9f` |
| 18.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7e37f6cee3ca42efa6c0fab8416dae5e` |
| 19.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ad901e87dc5743eba0fb2a9b954d2469` |
| 20.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d1ffad121e86444a8e02de769f7bdb2e` |
| 21.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e86efa5dca1b41cab095c1dc069c1fe4` |
| 22.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9b9b95a9cd2140ad8262e41c8e1e2805` |
| 23.2 | 2 | 2 | 0.0011098779134295228 | 0 | `62a6b92427944ed38a00c9ad8d183e3e` |
| 24.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ce6c12a50240444e8761c3484fe6a1ee` |
| 25.2 | 0 | 2 | 0.0011098779134295228 | -2 | `ab541968398842dfaf9e7e056d154fdf` |
| 26.2 | 0 | 2 | 0.0011098779134295228 | 0 | `9433109c1a0944eab881a418610511d6` |
| 27.2 | 0 | 2 | 0.0011098779134295228 | 0 | `f4ed370cd86f40e69eea94a25cf76ed6` |
| 28.2 | 1 | 2 | 0.0011098779134295228 | 1 | `97a02290807f4ae1b0594eef33687683` |
| 29.2 | 1 | 2 | 0.0011098779134295228 | 0 | `7e65965c59d04203a6d9a649e181ddef` |
| 30.2 | 1 | 2 | 0.0011098779134295228 | 0 | `c87beb9f461142a6abe433bf5fb34dfb` |
| 31.2 | 1 | 2 | 0.0011098779134295228 | 0 | `53d3061fe8334abca5f0f02852db5f5a` |
| 32.2 | 1 | 2 | 0.0011098779134295228 | 0 | `f56a5d16491a4607a1f3a1de852f612e` |
| 33.2 | 1 | 2 | 0.0011098779134295228 | 0 | `04c4c186551f427f9e3fc3d06a9e49b8` |
| 34.2 | 1 | 2 | 0.0011098779134295228 | 0 | `6af1455bd36d48b99d0313edc41ab905` |
| 35.2 | 1 | 2 | 0.0011098779134295228 | 0 | `4612fdbe83be40b0a30160cb46d93c88` |
| 36.2 | 1 | 2 | 0.0011098779134295228 | 0 | `12790defd62f41de86249179b0643e0e` |
| 37.2 | 2 | 2 | 0.0011098779134295228 | 1 | `2ea004d1f2594885893c7ebf86e45e61` |
| 38.2 | 2 | 2 | 0.0011098779134295228 | 0 | `bc4ec54768144951a67bba8d7acbfd9f` |
| 39.2 | 2 | 2 | 0.0011098779134295228 | 0 | `0c387cfb02a44e7a95162edff93d9948` |
| 40.2 | 2 | 2 | 0.0011098779134295228 | 0 | `eea5b13e0e324501974d4fcd01ff9a19` |
| 41.2 | 0 | 2 | 0.0011098779134295228 | -2 | `e47369762e0d4e6691bd144468d428d2` |
| 42.2 | 1 | 2 | 0.0011098779134295228 | 1 | `4e02034bee6742cfa620c914b29f937c` |
| 43.2 | 1 | 2 | 0.0011098779134295228 | 0 | `6f467012b096442c8fbd8a1a710ff70a` |
| 44.2 | 1 | 2 | 0.0011098779134295228 | 0 | `6cb5ec9763ae4e71899ea4a6d6ce4ba7` |
| 45.2 | 1 | 2 | 0.0011098779134295228 | 0 | `15748233e433443c8518144123c50abd` |
| 46.2 | 1 | 2 | 0.0011098779134295228 | 0 | `9f9dd30589f34e66832f1f2d5b025519` |
| 47.2 | 1 | 2 | 0.0011098779134295228 | 0 | `0cb5c5e1882f4284986957626dda6a0a` |
| 48.2 | 1 | 2 | 0.0011098779134295228 | 0 | `5339b707994445e5b9952a8d16cab4dd` |
| 49.2 | 1 | 2 | 0.0011098779134295228 | 0 | `66b407b18bb94a1dbc72a0311a857d3a` |
| 50.2 | 1 | 2 | 0.0011098779134295228 | 0 | `f8b201c15a3746dba4a426a34b084568` |
| 51.2 | 1 | 2 | 0.0011098779134295228 | 0 | `334df54dea464086b0e007144c945493` |
| 52.2 | 1 | 2 | 0.0011098779134295228 | 0 | `146490b14c3547018bb57693ceae4d2f` |
| 53.2 | 1 | 2 | 0.0011098779134295228 | 0 | `dae7ee66a68e46ddaa96014941685c52` |
| 54.2 | 0 | 2 | 0.0011098779134295228 | -1 | `17b11d185f924234be29e3f29535ddb1` |
| 55.2 | 0 | 2 | 0.0011098779134295228 | 0 | `1245196e35e7493eae925306b2206283` |
| 56.2 | 1 | 2 | 0.0011098779134295228 | 1 | `73e3e96c87424a54b88cd208230a0ea9` |
| 57.2 | 1 | 2 | 0.0011098779134295228 | 0 | `6f41f47b01d14a4480d2e2a84573c8d7` |
| 58.2 | 1 | 2 | 0.0011098779134295228 | 0 | `11d2dca706ea441f81933e6ab95bbb3c` |
| 59.2 | 1 | 2 | 0.0011098779134295228 | 0 | `6b398b3ebe54454bafe36a9d11384b5a` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 1 | `c91aa4094d1f427da4207db3eb6ce012` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 453290bddfbb4549b13584aa0773f65e, 6eebf4ff744b4521b7aa8547b3d54542, 3dacacca9201400e9b235bdb98150dd3, 11dacf6863ff4b44b202d491e0edae8f, d95fd33089f341cfafe918ed86629aa3 / action:2ddac5e22c8f2383, action:88dec47c43791522 | d077090c66364028a29440efd9867f26, 6289cdc9b90348f88b998fbec51f1a45, e6a91bc071d746c0862ce166081c8ff4, bf12b109f3f948769869fad2325cdb5d, 4b84cae9552c4a08ba731dc2f97914db, b5f9b8ea08c84ab5a61326b3135268b8, 74770063a07c4786b5a4e2f37386fb91, f1925f999520474bb44dae4d999a09ba, e22f6ac974f84b4aaa54e8308cfbdc0d |
| repeated_stagnation | ineffective | 0.9 | 3dacacca9201400e9b235bdb98150dd3, 11dacf6863ff4b44b202d491e0edae8f, d95fd33089f341cfafe918ed86629aa3, b019071667b24290a25d43198ffe385c, e5308c986c024e71b8a74390a777f325 / action:88dec47c43791522, action:0d44223ff9a2d01f | cbd8ee6f280944669f91220bf6e76d5c, b5f9b8ea08c84ab5a61326b3135268b8, 74770063a07c4786b5a4e2f37386fb91, f1925f999520474bb44dae4d999a09ba, e22f6ac974f84b4aaa54e8308cfbdc0d, d3be1910b775466ab9c0bcc04cf270ca, 87ea62ceee3f411d8a2f04995a13043a, a85970b0d36c4f80839d44cc7dcac468, fea358bc91884050866ed418bf582f1c |
| repeated_stagnation | ineffective | 0.9 | 3dacacca9201400e9b235bdb98150dd3, 11dacf6863ff4b44b202d491e0edae8f, d95fd33089f341cfafe918ed86629aa3, b019071667b24290a25d43198ffe385c, e5308c986c024e71b8a74390a777f325 / action:88dec47c43791522, action:0d44223ff9a2d01f | d99801d001f24c69a91d4acad795984d, b5f9b8ea08c84ab5a61326b3135268b8, 74770063a07c4786b5a4e2f37386fb91, f1925f999520474bb44dae4d999a09ba, e22f6ac974f84b4aaa54e8308cfbdc0d, d3be1910b775466ab9c0bcc04cf270ca, 87ea62ceee3f411d8a2f04995a13043a, a85970b0d36c4f80839d44cc7dcac468, fea358bc91884050866ed418bf582f1c |
| repeated_stagnation | ineffective | 0.9 | 3dacacca9201400e9b235bdb98150dd3, 11dacf6863ff4b44b202d491e0edae8f, d95fd33089f341cfafe918ed86629aa3, b019071667b24290a25d43198ffe385c, e5308c986c024e71b8a74390a777f325 / action:88dec47c43791522, action:0d44223ff9a2d01f | 5dc2aa33714f4fe08bac0a6ab949a960, b5f9b8ea08c84ab5a61326b3135268b8, 74770063a07c4786b5a4e2f37386fb91, f1925f999520474bb44dae4d999a09ba, e22f6ac974f84b4aaa54e8308cfbdc0d, d3be1910b775466ab9c0bcc04cf270ca, 87ea62ceee3f411d8a2f04995a13043a, a85970b0d36c4f80839d44cc7dcac468, fea358bc91884050866ed418bf582f1c |
| repeated_stagnation | ineffective | 0.9 | b019071667b24290a25d43198ffe385c, e5308c986c024e71b8a74390a777f325, 65e1ebd736344cce8657bd0ac1fb0731, a797fbdd8cdf4d6bb362e8e4ffcc399c, 827786fa69504878aa154f1f344d0e75 / action:88dec47c43791522, action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 77431db53f654da9b39a92065811d871, a85970b0d36c4f80839d44cc7dcac468, fea358bc91884050866ed418bf582f1c, bb6f4af6eaf94301905f91093e189a02, 1c57c21a08024f888246c41db2a8d600, b395e5eab0d24ed4806b4f14bf6b2290, 02ae511511914bf49bb1234375ddfdbf, c5caa09cb24940fe9281cebf9380cffd, 155224fe390f4e33b14d36ae2d1e0307 |
| repeated_stagnation | ineffective | 0.9 | b019071667b24290a25d43198ffe385c, e5308c986c024e71b8a74390a777f325, 65e1ebd736344cce8657bd0ac1fb0731, a797fbdd8cdf4d6bb362e8e4ffcc399c, 827786fa69504878aa154f1f344d0e75 / action:88dec47c43791522, action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 7357da76dfeb44cfbfece5e63d8e7f7f, a85970b0d36c4f80839d44cc7dcac468, fea358bc91884050866ed418bf582f1c, bb6f4af6eaf94301905f91093e189a02, 1c57c21a08024f888246c41db2a8d600, b395e5eab0d24ed4806b4f14bf6b2290, 02ae511511914bf49bb1234375ddfdbf, c5caa09cb24940fe9281cebf9380cffd, 155224fe390f4e33b14d36ae2d1e0307 |
| repeated_stagnation | ineffective | 0.9 | a797fbdd8cdf4d6bb362e8e4ffcc399c, 827786fa69504878aa154f1f344d0e75, 5d219a9672814d39b4b4a038180a6e87, debce1025d684e2f957e4c1b08308d9e, 84feb893e0ce474ab217e5b844d43b72 / action:2ddac5e22c8f2383, action:88dec47c43791522 | 12dbb8000fee4628a2b2259bdb191689, c5caa09cb24940fe9281cebf9380cffd, 155224fe390f4e33b14d36ae2d1e0307, 98cb545bfc874a7599165c2bf5374087, a2b70abab10647fca0d2143a3ad2f51a, c65910de91e7471496fa2447ae50bce0, a2974d277b5c49df96a48f8644f5f7c7, 6a3e5741f8544fbea45641671d19e6dc, 01dfc9ddcacb40bdafd304375fb15dce |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ac6f3ed26062477c9ac64dccfabde1ff` / `gga-1:blarglike:528` | bd980c0be5344d4a9831f54c0947528d, f3ce6c6ce53a4d3eada3d7acf24c8138 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d7c9c8c07f2a4614938680564100c9fd` / `gga-1:blarglike:556` | 3aad4c30b9c94e85959f3aa8413492d7, f4b531bd79ff4e4d9175edffec0a8c95 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `eb1c3602bdfd4655a1ef8dd38c7538f2` / `gga-1:blarglike:628` | 4423aa4b120d42bbb8fd383de2ec1c70, 2bcae60ff52b41e18e6cb92a755a169b |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `74481e7b319449e096b793544f2cfdd9` / `gga-1:blarglike:648` | 70426a4ae55d45829faac634b496f007, e4bc298fff294b3e90cfa00c555ea66a |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `9e2aa0a7b5154434b60c1b750f71b7bb` / `gga-1:blarglike:688` | 328e4cb2d73e4a57b828253383539a97, 77236c43737e483588d337898fca1e5d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0d0ebad474ce44c79eac4214bb46a2f7` / `gga-1:blarglike:696` | d6116746c38f4f9d9ee1600445e6e5c8, 9582a55d959f44dd83e57a51857aefbc |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `32269ce5c607407c93064d18a679d033` / `gga-1:blarglike:700` | d1033539bd9c4120a987ef9378386f88, 4ab2643a33e8489cad63dce066f4be3a |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d21b1f6ab8424216a392ada09d672de7` / `gga-1:blarglike:704` | 76fff55d07d74795b06166a4a3bccba8, 16358fdb752443fab17c173c4cadfa45 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d8dea128789e40f29ad54d1f32b6e359` / `gga-1:blarglike:708` | ac67a7c51282493c839daa34dbe11ea6, d123d2a082204c4493e671b2c5817941 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d818fb86de254d829037ec7cde4dc8f8` / `gga-1:blarglike:724` | bd876bd677834e65bf779ad6eb4cd633, a27d66efcc574dd0a9324551bcb0349b |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b78e06136b6a4ff8962525545f6b9894` / `gga-1:blarglike:756` | 8f604aa90d9e4b658d9477d33d2ab085, 524338ca699a4ccebca6072462e0f37f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `a1c0c644700b4fe6b9e108200fe4c6e7` / `gga-1:blarglike:764` | b61aa1275d7b4f3aa0776523e1e486b0, 6b4b48d83a96407998495a79227ab2c9 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 5 | trace_explicit_signal | 1de4e3ea2f3e41bea434e004cb16194e, 4888a6633f2a40d386680a1de0b6400d, 1aabe96f512d467299064833dc75d31a, ff2d9207ec264c948470afafc69844bb, 49b71e22345d429d843ef45a7ed87cfd |
| objective_misalignment | 5 | trace_explicit_signal | 1de4e3ea2f3e41bea434e004cb16194e, 4888a6633f2a40d386680a1de0b6400d, 1aabe96f512d467299064833dc75d31a, ff2d9207ec264c948470afafc69844bb, 49b71e22345d429d843ef45a7ed87cfd |
| stale_guidance | 1 | trace_explicit_signal | 0b43ea01b3f54891ae24d9fbecd18641 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=292
- **Strategic LLM:** insufficient_outcome_evidence=3, invalid_or_erroneous_recommendation=2

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 7 | 2 | 2 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1, registered_indicators_healthy=1 | 88 / 88 | 84 | 0 / 0 | 2 | 8 | 0 / 0 | 0 | no_objective_change_observed | lifecycle_state_not_applicable:uncertain=54, no_compatible_confirmed_baseline=4, unchanged_within_tolerance=84, lifecycle_epoch_or_applicability_changed=4, lifecycle_state_not_applicable:success=14, lifecycle_epoch_changed=2, valid_measurements_unchanged=1 | 6bdee1a94940448dba471d01aa1dc470, 594749711e6d4a9c8499d5d0327ab96d, 680285ca3b4749e79836779960949086, 17ec3f3ca77c42229c3c7c9d56ea742a, 94972b6566ee482383b1dfece42f6cc5, 5869be0c364540e48bdc4663dcb6bddb, c57da70edb3f47d9a5077b46ac90b1bd, 0c197594f8fa4f63b663f35a373419e4 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 181 | 6 | 81 | available (122) | no_positive_active_gameplay_evidence=117, two_frame_activity_or_title_transition_confirmation_not_reached=117, no_confirmed_post_dispatch_gameplay_input_interval=111, feature_frame_not_fresh_valid_or_same_episode_scene=90, current_terminal_loading_or_overlay_evidence_blocks_active=19 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 79 | 16 | 15 | 68 | 0 | 8 / 89 | 24 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=16; not_sampled_within_assessment_budget=65.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0716_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 01fd2f90a7cf4e7183c555eb7585eef8
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 668460ace7bf41939c964d9bfa07a1cd, b8115802ff93438580a61c031b01e305, 4c5850665c5a4ebb8d10c8c4ab15e550, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 155a00d163b84036881d31226f615dce
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 52.6s; refs: 6bdee1a94940448dba471d01aa1dc470, 680285ca3b4749e79836779960949086, 94972b6566ee482383b1dfece42f6cc5, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 8ae231f924b04d3eadd584c3a0c8c168
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 24a8ab31434c401fb56c5b2a232ff023
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 2 times through 1.8s; refs: c4a123ab575e47bca78c9b34406d679a, 8f6a6bc156f54ffe8f88b8e687ee1361
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4d47a6d36580411891fd9d41e68da5fa
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 3 times through 1.0s; refs: 2304154dd42841278c1fd805a903ebea, 8e73f614a97b4ea982159dc3d33ad448, acd950cca1514c6c97f909a373431313
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: a92335bf6d7b4154a62b0e6920b317e3, 2ac06ef0cce2413b8c140f4b4dd51a08, e0465eeac6874a8e8910194385d64b30, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ed290e1596ff4d588253ad04bd0b4f36
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e9e0fb22ea2345388151755f29a6ab6b
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 03920f37f1014805a724faffd68c6a19
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: d424f322058a415aaf78d70903d4eff0
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4298dd8609074a8d86791dd5badafd8b
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 4ce29192d2eb4d39b9fe64af908f8e6a
- **1.20s | G2** Lifecycle title; obs=gga-1:blarglike:24; state="title"; refs: 3ff37bdee47d4c9980451a141d7dcf3b
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 40f7769ecd314422af90966148c5785f
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 71f7fd084f4e4fa2a4b143100ed7b2e8
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: bdbb2b8f01904ad183927b3cbb588c15
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 074c89ad3add416f856f87937f85f8b4
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6c7f695de3144a60acb2c6aa8d4aa5d8
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 3493fb05564844a0806dc0e09bc397f1
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 5489306240f64374883ec458087ddb95, 1a32f8381ee04bef9fe216ab111c305f
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: ed39f554ed3641368a613b8baa3eab8e
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dc46493d52d74546a72a20ca49b38542
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: a0327c50f9e7489983bbcac94c82ab8b
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 02147892f215417095f9f3ccab3a8d82
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 61387b044e684da8b77454a576451a2c
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 10f07591e4ab4403a7c3f48885cdcace, cc4176ae3a7844b6b68b97728b51761a
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 5e298e3ea3fa46f8ae417838c5ee8207
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; refs: 9bd2cb8e52414bc6b3beb9ddbb4bce87
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: ac1a405a441a48038ddd3c90542a9960, e0a4880c34b14d3f9c703ad0a3e347b2
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 31c2a65d411a4f50baa2eef2fccc969e
- **2.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_identity_confidence=0.0; entities=[]; entity_count=56; refs: f34bbd9b94714233a840aea6bf6bb83d
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 3a963a65ba6c48a1b51e96682774c914
- **2.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:44; state="uncertain"; repeated 3 times through 2.6s; refs: 64b090975fb44387a0b470d6eeb77e3b, 96e4f4e3945f4a2ea2e005b73a29e319, 19ca6f4775044b19a8f914171c47d24a
- **2.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:44; refs: 491f7587b96e4c4eb3520eaa021c7c86
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:241, identity=0.12, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:241"; player_identity_confidence=0.12; entities=[]; refs: f13a553d2141496b92b5bc5e6a011873
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: a0fd4e59579f426b9cf3e3d44bae10dd, 0fa903039bad42c58783b85cb99d8e35
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 221b4e1ff8f54455ab2e5e9f44ca67a1
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: c3b9f99f218f4f33beafc543b1f3c08b, 0dea658fbafd4ed8b49b16786afeea52
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 3bbcaa6e744b4e1a82d5a6ae9fe0c55b
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:465, identity=0.48, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:465"; player_identity_confidence=0.48; entities=[]; refs: 0cfcdbdd8fb34aceb6c685b40f13737c
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: e79e22ac857b4cbd970b68bbfb6f029a
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 78e2ad89cf6444c0b52b569109527f55
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:465, identity=0.45, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:465"; player_identity_confidence=0.45; entities=[]; refs: 5f03e8db773741c1bdb51f6e1f99ccaa
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: af9f984fb7c34945bfd951679b64891f, e74181d397b74389ba44fbb573d8cc47
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: e6a91bc071d746c0862ce166081c8ff4
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 5e454fd349dc403e871039a4d168e0bf
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 8.2s; refs: 30ec306aaf7d46009a0b882e690718db, 7856c035ee4e4160a99dd7e6f24e8c55, 2d827dbe13144661a329d7589226a0e9, +25 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 71c0be5bb3a3438ab6385b8f75dec318
- **2.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c5c72e0c19364e38af5c253445958d78
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: eff087fc1b9c44f1b4c892b25f262ea7
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: a6199852b0e04c6fa8a096c736b7d385, 2f77469c2d3a46348803a9b5ab60e91c, 18170e0902674a2f821b5c1b1e7ac6d8, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 1ec36174178e4c7baf18bf042db9e2b0
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.4; entities=[]; refs: 11be25c7f04741c58778c1d3213434c1
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 26 times through 8.2s; refs: 744e3e9a872f412eacc8995a9bfb4477, 4b34f5ae25f04846ad3b51bd58cab67c, d4f4f95d92cb4f929d43f0b750997e95, +23 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 8 times through 6.0s; refs: 55f6c18b0f904600b9cc7bba2eed13d8, cf9d6844ea934b7e81f00a7dd4cd295c, 8ba699ba219946fbb864b2876764608d, +5 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 6d4ba88d875c42cfb3ec0297d5e904e5
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.40, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.4; entities=[]; refs: 6ecfde571be54e7fbf4792eff05517d4
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 1492f6b605ce4649a22170910225ea6c
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:711, identity=0.32, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:711"; player_identity_confidence=0.32; entities=[]; refs: 0e0ea67b8b5142ac8bf641843677d4ac
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: c2e16ffbc4bb4b8ebe651549ec94ba33
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:711, identity=0.32, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:711"; player_identity_confidence=0.32; entities=[]; refs: 2a104c58da1b4577addb8aee97eec10b
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: a06006d1f45d4331a7083a64beab726b
- **3.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 57f2a8c11b0446ca8e0b5ad7a700048f
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 2ebc1a694e2a4817b91b9eb72340c182
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: e83019e282fb4d45a614eb271d1bc3d0
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 5214604bc8bf4c6290c371a218d27493
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 30d95a83095f43379cb97e800ad283f3
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 17b5dd7fb97e49808fac4ef4f5df12d8
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 7b7e3098820e4b1ea9e248f5837efe50
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: e18799c6bc8649ce8984b10d0d584456
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 247721302a4a4e70ac3283c4d6dc741d
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: f94b13b141314e319aef409e8336190f
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 28af1e1044fc4e479b9a61e3aeffb763
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 82bfa143cc6d436ea6e4ad062bb03150
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 3d7644f9d46f4a3e8d9496c814b47d79
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 266336816d8e43789da0c36bb7780e15
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 59e3914eda194f2398f4a062fd2115ee
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: e11bd5a8bc174e9baa5c2c2fa61bbc36
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: e42923849263434ba59868ea72a650b9
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 3fe182cdcc594375b48b63cd37e642d1
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: b37f842211c24ba39451dff4210d391c
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: e803b0318e18448cb2e8919185530eba
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: f33acf11c05b4392967e5c777b27419d
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 1cf433a7e804415d8b9deb7df3ea9274
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: cc287f52bdc541dd9b4bd075a74e2214
- **6.40s | G1/G3** Objective refined: unavailable; obs=gga-1:blarglike:128; reason="verified_lifecycle_transition_completed_entry_objective"; refs: 6cbe1d05c17c43d3a195034f5b442ee2
- **6.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:128; expected_effect="produce the documented effect of ArrowUp"; refs: 6c43e9883f68462bae1436d46ba9d7aa
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 67c098ffc0ef471fa85eb470bf6149f8
- **6.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:132; expected_effect="produce the documented effect of ArrowUp"; repeated 9 times through 8.2s; refs: 43eefbec50a44d169a146aa4a70f2e7f, 74d996b5a87044dda99bf0b4b31dabad, af88e4277e7e4e398946e39f24425f37, +6 trace refs
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 4bb88ffa9a694ec791c8077da48b4fd8
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 65194277206345b79a1a742143225f08
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 17015bd699634acb94fc9e84a6784882
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 58eb5204cbe242db9ca3438d97144c89
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 6d2130dd9bb842879ce9c3d092fea962
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 331c4ef2095748a7b21a583b00751ac6
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 33b62a614ad54488abc60c4554cd3d01
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: ca60fbe0cf354329bfdfb1bcb9e76adf
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 7cc7515028684340ba984cf665f0318e
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 001abb9a35d2479eb08349371cc7dad1
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: d0ddcdaeb0fb4e608fac29a321796691
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: f43c7b4ce0ce4d01b9b8ffb4fb36d045
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: b7b74a7ccc784d4ab3ff2262190bf583
- **8.10s | G1/G3** Objective refined: {'primary': {'text': 'Descend through the turn-based dungeon by gathering nutrients from flowers and batteries, then taking the stairs down before the battery runs out; score is fl; obs=gga-1:blarglike:8; reason="The primary goal is documented, but the current screen is the start prompt, so beginning the run is the immediate objec; refs: da31e2922d27452aac2ab9765df71722
- **8.10s | G1** Objective validated: Descend through the turn-based dungeon by gathering nutrients from flowers and batteries, then taking the stairs down before the battery runs out; score is floor number × nutrients; obs=gga-1:blarglike:8; refs: 1ba0729c80e14a5c9c40c7822a4fbf86
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.2s; refs: 48a3e4b55f2a4fffba918bd009d06e94, abcc3d162e3848c2901928e00e4a090b
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 450d0346ad434729bd41a6d22f464820
- **8.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 4eae9f21b38b42e6846ae2e4ec0fb72c
- **8.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 11 times through 10.4s; refs: 36406dbddd1846dda33c4274797a2514, 8f38606e01754d0bbc6baffbf674ec70, f7c6cbe796ea4efe8bd7e72cdbf3451e, +8 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: 511ae84804a3403db689ff346a3ea0c1
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 10.4s; refs: 35eeacbe048b4f43875066c4a3b0a3bb, fe7b24464caa4f96b7fe51e6abaa927e, cdaf13ad7392450388bd204bc3f45ae6, +8 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: be42288f590d480999078e43f05a4684
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 4f8c0456739c4b56b420559437547bcb
- **8.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 3ad25b801b8f4232955e82e0ce603798
- **8.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:172; expected_effect="produce the documented effect of ArrowRight"; repeated 11 times through 10.6s; refs: 796fee1d65d748bd8905d8425b52eb68, 7a534e1dfa434168a24a175fff809b78, 85260fd1b8a941d2961411b5c04056f6, +8 trace refs
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 48018dd9627640738a0cf92358e8721d
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 96526e58a5774d4bba0ebe7c0148368e
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 0a6b16ed7eee4d3cb20bf6be37725d94
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 21eec9279d344b2f9c93a0ac9af6f6fd
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 288979c0cd204b12b9645d63cbc2842d
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 3f741a18c45d45f9b1064235b70e9b65
- **9.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 205fd85cfd5e46f5818d25e6147288fd
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 3c1bf7789f0a4055b02608592e84a2d6
- **9.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: f8355168764b4925917718bb64ea2816
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 99a9e02bc6f240baa9a5cf7fb2bf6b85
- **9.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:192; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 529b4131cffb457e94826b3393b4b6e6
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 7e4d94843a0443509a725a384708427f
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 6d7bfa80e97144eb99bb83c015903d04
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 4720836f30134779a18580bb7472b5fd
- **10.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:204; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 3137b0b94f5c4087bc361cb8776067b0
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 718b71ca9ded4d22b19655cd20682bd2
- **10.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:208; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: e9b087f3f21b48a193b843b477d9e100
- **10.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:212; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 88be9471cb6649c0a3328de010cd5b86
- **10.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:212; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 5ee375edb66a4e07962096a9c45d52d8
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 7dc87f587f954ca5a4f80f6ef1ace9b2
- **10.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 0f531d16dc054af4beb1e4e8694f4ed9
- **10.77s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 258 times through 79.48452000599355s; refs: 9548e2530bf941d7a6874257bc5bc8a1, 8d710e57de034030955b4b25c55d3d35, 888daf95ba8b45d0b5f333dc528a9cc7, +255 trace refs
- **10.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 37089e10fa0e431b905d5c5ea64c82f0
- **10.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:216; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; intended_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 39af187eeef84f48a87fb30cf213b4a4
- **10.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:216; expected_effect="produce the documented effect of ArrowDown"; refs: 3d8533abe67b456586a0c4522ba40564
- **10.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:216; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 12.2s; refs: c23e5dfc85844dfc9a13cbe8259ad82d, fa1b03466b61401b8ed54b61054514e3, 47e32feb3999488f938538175ec10250, +5 trace refs
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: ba5979a96ad643d49055db8105133030
- **10.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 396afe3ee80e444fae2dc4378d241b9f
- **11.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e5fddcc066e14d7ba8ac32d103f83711
- **11.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:220; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 18 times through 14.4s; refs: 6db1fc298ab2480ca77e083c748d6ea5, 4638461b1ce040429b8af5725f93df07, 45662827ea5944cfa2232649563a4d46, +15 trace refs
- **11.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:220; expected_effect="produce the documented effect of ArrowLeft"; repeated 19 times through 14.6s; refs: 1ffc0f2d82414add87a60233566f7a0e, df00a10d758f45f8837f2c49473c6ec0, 2cca64ae4f634e728d10474bfc4ab6e4, +16 trace refs
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 06a5b0568d9e4af6a10b6d23e149d456
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: f827c1bf8f144681be239e7e531192ea
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 0bfe641cbf8b41a1a12fc6de4ae2e8ae
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 095a7cb195154fb085aa5540fb3ed1eb
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 880f6a62c803443d89efb9f2dd93f4cf
- **11.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:228; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 8528570e7dba42fda126372355ad72d7
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 2c73734caf4d42d6a55de7269812e1a9
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 33a0496854fd40de9a65493c45cb12c8
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 40068b04808b44fc8b9d207507222783
- **12.00s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:240; repeated 5 times through 49.6s; refs: 848dfcb69f3941f18ba7915ac810ad62, 5a1a8a35d79c4869841bc26331bd7a88, 4523d80fb60348f59f02de130827e41e, +2 trace refs
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: d8f9aeb861f0493bb8b58426a7f219c2
- **12.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: 3e482fd89cf9480ea62fc2d068c908d0
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: b2594f7e65404f48a62da0a204574f44
- **12.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:248; state="success"; refs: 43c57b6a1a35455dbbc8f072be975545
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:248; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 1b773a51ec9b45968d0468ec05fa9a34
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 1bdecbedbefb459b8f93809a69e7c804
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: f7080ea9a2d34fb68c4d7ff2ccab4856
- **12.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: dfd87ec7cc424d4eb566df7392b18005
- **12.60s | G2** Lifecycle success; obs=gga-1:blarglike:252; state="success"; refs: 8f605cbd1344472e918b38ef72b0a74f
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:252; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 13.4s; refs: cb3386e4487a47d1ad10a4b996719e35, 06f4fdefbac945708e249c81cdf98b82, 9f9a6aff9989407b9cbdc72bf3301eef, +2 trace refs
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: d735042feef64862bade86b7125600cd
- **12.80s | G2** Lifecycle success; obs=gga-1:blarglike:256; state="success"; refs: ad0f20b36bb3423095a7459d0b51ad1c
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: e1d7610966054300be92f4d7c87982ce
- **13.00s | G2** Lifecycle success; obs=gga-1:blarglike:260; state="success"; refs: 08dd4d6d4254460fbe2aac22bdb6ad3f
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: af1fcca7e56e42b6b6e7bb152e2dfbb6
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: bd19b3d2605f491f95f82a87366e430d
- **13.20s | G2** Lifecycle success; obs=gga-1:blarglike:264; state="success"; refs: 4d3866eea8ed4274b16c2e0cfe13296d
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 0bd9125d9ba347d6a994c89849fb87c2
- **13.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:511, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:264; player_track_id="cpu-provisional:gga-1:blarglike:511"; player_identity_confidence=0.16; entities=[]; refs: ecb2fd7efa114b7285c226593fc51723
- **13.40s | G2** Lifecycle success; obs=gga-1:blarglike:268; state="success"; refs: f9f88470ebe641d9819576d89afe3f0a
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: c1d8ca6cb9fa4837b3253a8bc8936ef5
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3668, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:3668"; player_identity_confidence=0.16; entities=[]; refs: 254cbf659b3749ea97b882e2f7bcc626
- **13.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:272; state="uncertain"; refs: 803c289a95c6401083d31f0d8060b8c3
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 14.4s; refs: f786d22959e54844b3acfeae9015c3d7, 4c62bc6c3b9e4e3bbb7a7311c6b3b13b, d7b4cc8bffb649fb8b8cf2cdfbc13ee2, +2 trace refs
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: ea6c6b22d6f54a6280a5473f3d7e2ce6
- **13.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3708, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_track_id="cpu-provisional:gga-1:blarglike:3708"; player_identity_confidence=0.16; entities=[]; refs: f2015848e40740d28da85a1e35acef60
- **13.74s | G3** Tactical recommendation selected; obs=gga-1:blarglike:212; changed_cpu_decision=false; visual=unclear; refs: be0827a4106047fc82fd44ff1f6598dc
- **13.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 835930a0a74041da968634912ea4c308
- **13.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:276; state="uncertain"; refs: c71da59adf15436c9dfbc2ec625e2358
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 5598d74fe2884f728089e628d9690d15
- **13.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3708, identity=0.16, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:276; player_track_id="cpu-provisional:gga-1:blarglike:3708"; player_identity_confidence=0.16; entities=[]; refs: af3cb5a5eca9478da2e011de261340ef
- **14.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:280; state="uncertain"; refs: ee49302f82404ecfbf20317401a34ee0
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 4c378134c36d448a93bb4a38b1aea78e
- **14.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:280; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7df2ac0a0554438cbfab5a685a387b60
- **14.01s | G3** Tactical recommendation selected; obs=gga-1:blarglike:216; changed_cpu_decision=false; visual=unclear; refs: 4d6969d1e96f4de7b4af10f0a8f9ab6b
- **14.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:284; state="uncertain"; refs: eafe5e74e5ee43faa3664ee9be1d486c
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: f532cad198fc4cae90ddbef7bf2f9b24
- **14.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3839, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:284; player_track_id="cpu-provisional:gga-1:blarglike:3839"; player_identity_confidence=0.0; entities=[]; refs: 85c421db8c30491aa1f410c478bb4d35
- **14.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:288; state="uncertain"; refs: 961ea9a31e5b48b88bbe04b8f32f78cf
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: 39ef2790faa4446a838f390d2df2563d
- **14.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3850, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:288; player_track_id="cpu-provisional:gga-1:blarglike:3850"; player_identity_confidence=0.0; entities=[]; refs: 099a480aff5d4aba90a4e46fa4fd858b
- **14.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:292; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 14.8s; refs: d8f4cde59e63451c87c5e759ee9c678f, 54466e4343ac4950a12d16a1154ea0b7
- **14.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:292; state="uncertain"; refs: cee525d18d494516952f281a2e2992c9
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:292; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 31 times through 20.6s; refs: 2696ef1fdacc49928e5bafd44314af20, 64baf7fb32e942e19354616eedbbd258, b28654c460624793a77e9667e69cb306, +28 trace refs
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 58c160ce13b241aaa6d70eaf5cd9ec7e
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3929, identity=0.37, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:3929"; player_identity_confidence=0.37; entities=[]; refs: 491fc387e5514dc38850ae20b6c1abd5
- **14.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 969f275bc7c34768ad1d9afe376a249e
- **14.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:296; expected_effect="produce the documented effect of ArrowDown"; repeated 30 times through 20.6s; refs: 1c57c21a08024f888246c41db2a8d600, 5adaf90f2ee44f5e8bcc7113427720be, c731b1c0dea0460390a7aec7420cce2f, +27 trace refs
- **14.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: a2f71ca640da4bcf89adaeb0a65ed3ed
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 8c55ba4c402746ef8df0d5b267462d65
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3929, identity=0.37, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:3929"; player_identity_confidence=0.37; entities=[]; refs: 33fb935c36fa4e63ab25ff3c589cf95f
- **15.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:300; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 29 times through 20.6s; refs: 826246578fc04dd4b475147576881436, c9e40f81b5a74589860987504df5e07f, 2397d366e6994365b380c5e55ffc575d, +26 trace refs
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: 8e5d7514cbdb461797cfc2377d4152d7
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: bf395ff4e2a148a3890cd7e58d84dd93
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3929, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:3929"; player_identity_confidence=0.67; entities=[]; refs: f06ad6df3f0f46a99b37bedd24d8a5c7
- **15.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:304; state="active"; refs: fc5760b1e163443ca3bb82a13e490d66
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 6348d67dd2f546e2ae500b6ae874d22f
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3929, identity=0.59, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:3929"; player_identity_confidence=0.59; entities=[]; refs: a6bd5ac2e35d46a791e19cb22f961624
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: c49816b5945343dda09ffb0e94080ab7
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4129, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:4129"; player_identity_confidence=0.22; entities=[]; refs: 7afced89e1df47419583d95144c6168c
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 28e478a18f844854b51088fb5809c59b
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4190, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:4190"; player_identity_confidence=0.45; entities=[]; refs: 6de876603513454c9ac995dd8c37a808
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 1a6a5a28c3b44341bed1abee2541b65d
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4190, identity=0.45, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:4190"; player_identity_confidence=0.45; entities=[]; refs: 744a0e863c5945bfaf8bcebb2ed2c1a0
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: 1fd531f687084ed2b98c799ed2e8d569
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4281, identity=0.15, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:4281"; player_identity_confidence=0.15; entities=[]; refs: fedde5b0014141f088b7c975b752d423
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 6c3d942f77574dadbd113325c75c7130
- **16.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3774, identity=0.38, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_track_id="cpu-provisional:gga-1:blarglike:3774"; player_identity_confidence=0.38; entities=[]; refs: 0d3568e257d24d96b78c1136c2ceba17
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 2d40e40859864bcfa526ab8746c96d3e
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3774, identity=0.38, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:3774"; player_identity_confidence=0.38; entities=[]; refs: 79dab3e58b2f401db964844cd21da97a
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 6f0221d91ebb4de98653b7a410f08e92
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0158f82ffeef47099a6a2f183b961a7f
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: e6563343937d4247beaf9ad6705e035a
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3774, identity=0.38, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:3774"; player_identity_confidence=0.38; entities=[]; refs: 1d6a9afe4225468a90d4f4a3796d4198
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: f7777fb8b6d64454868a6afa11e594b5
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3774, identity=0.38, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:3774"; player_identity_confidence=0.38; entities=[]; refs: 2ec21eec34c148f9a63f836392a08df4
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: e9ea85a825a440b78ce814a48b11cdc1
- **17.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4f3a79ac3ddf4932a9b13274d4616116
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: a5528b21a45943bc8fd357869a60e61a
- **17.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5cca09adbc69426ba875b7fd45313c2c
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: b29949c06eeb4781bdc7123d7157ace4
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.23, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.23; entities=[]; refs: 2126c4387a7343ea9cb23c13b984c54d
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 4a105f56ad154dafa2da51b76f911d42
- **17.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.27, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.27; entities=[]; refs: 0e45ec62e5514489aa1abdc3a6e3d5e7
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 34ca01d8f76f4fa4a1aa84f9ed99e89c
- **18.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: ba422e5eab8f418483d4a455c6f296f3
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 9fc72a4e643e4044bee9cb4a65c38f2d
- **18.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.27, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:364; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.27; entities=[]; refs: 3073a99bb40e4a0d8675895b1653dc7c
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 8e38c2e8a8534c8b8f312a299e915feb
- **18.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.15, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:368; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.15; entities=[]; refs: 0bf504a1031347a1b41cdbb846df13a5
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 85010536b72a40258808ae055ca0d901
- **18.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 13c4483fe9d246e1af28509f42d5b613
- **18.62s | G6** Learning update: action_sequence; obs=gga-1:blarglike:288; outcome="repeated_stagnation"; repeated 7 times through 79.4914349860046s; refs: d077090c66364028a29440efd9867f26, cbd8ee6f280944669f91220bf6e76d5c, d99801d001f24c69a91d4acad795984d, +4 trace refs
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 40cdedc71c334ee5b47745aa887794e9
- **18.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: b86e380286124ccab08793d0fbb6191c
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: daa3478caea6476c9cd079160220d8d1
- **19.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 7b347601c89846459cef877b3383c45b
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: c23e64039df44fe4ac4da55349bf8576
- **19.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:384; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 24c294f269394c998e509d7c1c60af5b
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 7929fc28938e4f089cf10309bca8e503
- **19.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 23cdbc86b2804505bf5b1b231208afd4
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 8ebf29a0aee94f1ebad48740c1774d83
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 270fc3d5b4ad48169ca9f481e0953bc4
- **19.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:396; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 43a79063cd494f169610e6a6ebb00d02
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: b6b3e0ffdf864fabbeb8e9687b0979ca
- **20.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:400; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: b6c74ff24367444e820c088ea186283b
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: 0e0579c17aae498f91a0858620f2aaa0
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 5d9061f4e4c94d1e902d6fa4c8b36938
- **20.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:412; repeated 2 times through 22.4s; refs: e60b51aa35ba402dae39e8b85dfc572f, c927769dcf094f46b45a9bce7046d1ce
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 318874488abb4b9b90e5a9479cd13ffd
- **20.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:412; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: db6776dfbbbe450d9d8b63f9c5e2b86d
- **20.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:416; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 24 times through 25.4s; refs: c4c50cc50e064cf2b1a9dc507556cb99, 7261b2274aed44489cc3444aa6952de4, 90e87f2cfb5c45e4821927546e91b98c, +21 trace refs
- **20.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:416; expected_effect="produce the documented effect of ArrowDown"; refs: 821eaf56c8fc410eb5ff0e274ccf382e
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:416; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 24.4s; refs: e06ad5c6edc64e83ba2cf349fc6547bf, 89bd0c61c3de4fbdbd97d9a6c1758703, 6b731e1233694a18ac0c690b8d68db7d, +16 trace refs
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: e2e6cea0d70c4875805c9955ef8233a1
- **21.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ebd6b98f9d894401a8ed240340610015
- **21.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:420; expected_effect="produce the documented effect of ArrowRight"; repeated 11 times through 23.0s; refs: 87039c9ba3424c339c01c00644925cb9, 625a2963eb3748f7a961f167c26a02d6, e67200d0231f4f5894d369e6089805d3, +8 trace refs
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 6d7d6b7b62b145d1a97a5a3322d0d32a
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: d58d6d125bf34d268d89dacf16e46132
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 2cacf360421b410aa4945b521bda909c
- **21.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:428; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 131cb290d1ba40018177be9431a1a110
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 7cd293f7ca3444dcaef9b26c8f5c4c7a
- **21.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:432; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 2287e2f683a045f1b07f49c8fc044450
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: b118fe492ebc4e68870feaf18147d8ca
- **21.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:436; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 5c7e208981cf4c33a90b86a799d8b44d
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: ee26daeb135d4628946e8dd9fde0e7d3
- **22.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:440; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 8006f660c2eb4189a46ba6b945a4636e
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: ee9c666931f745c8847b38998a607d4e
- **22.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:444; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: aac9ee391cf649f3948e38904cd8a6ca
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: d5a6a26e32464b14a94feec22dd10d37
- **22.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:448; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: e274de0465a54ae6befc33560ae9c7a7
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: 9c0a23ba17ba4e6daf45509215182734
- **22.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:452; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 39f9ee7b816641b38f5035676cd88d60
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: f99a9a0a6c4345d79605e5d17ae5f396
- **22.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 2ba88d2ca8ac4ec184e3dc09e93c44ea
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: cf227b22333d47fc97e263dcecd5fb9c
- **23.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 36995d20462447dcbd987b0bb6087a05
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowRight"; refs: 4f8cc528ddc04e98bfdaa68b78bb8713
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: 7128e7d05b0b47799f1ff8859de05311
- **23.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 2ac3a09ba3154495a5267f80202363f6
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: 28d9e3717bea4f80bb4995f53c8a752b
- **23.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 3c1013659a6c4d36b52ed8221ceb9a22
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowRight"; repeated 4 times through 24.8s; refs: d0255ed4bd934a6e9b4ab4ec8646bfe4, 21994f4da90b4c58913adee29c7499f2, ea99772259f24371b5a7686bd23f7e2f, +1 trace refs
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: b97f062106114238b28799105f4385d7
- **23.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: f2f302eaf63a4dfca5dd86bd698d967d
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: 28a60779c6dc4b02b64352b8b245b61b
- **23.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: c78bcc6b395b4206a0cdfda3171c5da0
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: 10f4e41da428484aa1a40e2db567b88f
- **24.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 9d148bc2b9de45ad89de32f598993c15
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: 845d31b886104f85bd76abeed3a8368d
- **24.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: b540a9086e6d42389355441aae90e189
- **24.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:488; refs: b37c75d1177643bf896d9658a7bbd541
- **24.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 69e63048507344998ee422bee7254e73
- **24.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:492; state="success"; refs: 409329378cac4140ade49595971368fa
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:492; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 6b730639d65f46e89c0b7d314ba202c0
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: 55047fce669c410aa46deb88a9c4411e
- **24.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:492; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: c265cd9b63c64da5924751f05a45f98e
- **24.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; repeated 2 times through 26.0s; refs: e3aef020338e43d395cd9e997f554e6d, 0f2f092f01d549debd0e5c1b77590811
- **24.80s | G2** Lifecycle success; obs=gga-1:blarglike:496; state="success"; refs: e4c721bd542049aa8e2d601bcd928dc9
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:496; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 25.6s; refs: 6c162602e8ae4fa494e797a0058bf5ca, 385bb3d80691455caccd3c305ce95706, c35b65b79a7c420782b63371fa4b1779, +2 trace refs
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: fcf7abdc69024a08a44555b1e3664edc
- **24.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:496; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 0edeb813bf80413d8e2f9e83aaee4853
- **25.00s | G2** Lifecycle success; obs=gga-1:blarglike:500; state="success"; refs: 7563083538b246469cb4b97844b44171
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: d958c97e9e694132af3d7f1fc83939cd
- **25.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:500; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: e114e0fe3af6417eb4c11709167f662e
- **25.20s | G2** Lifecycle success; obs=gga-1:blarglike:504; state="success"; refs: 24750c8c2e324302a376368d7299a931
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: 24e17a6c983840dca0ece7748c84a11d
- **25.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: cc5b6c23f46e4329941e1b01b11ec6c6
- **25.40s | G2** Lifecycle success; obs=gga-1:blarglike:508; state="success"; repeated 2 times through 25.6s; refs: f26628d656ce42f5b70bfa1a12242db3, 5ee96d3b40fa442a878f40686821bdb8
- **25.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:508; refs: b8327a7bfad042f9ad3d82becaee647e
- **25.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 8cae2d3959954d3fb9a8585d291a95f5
- **25.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:512; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 5 times through 26.4s; refs: 98008641a5d748e2a3524350a30e6c6b, fae1007cf6a34a2ca916bec49919238d, 5d60f69777234d578eee8e608cd44a60, +2 trace refs
- **25.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:512; expected_effect="produce the documented effect of ArrowRight"; refs: f0ee1e4078c440a2901d607ffb7e2125
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: 7b3ee1c062b04735a647cdfbe0f7a16c
- **25.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: 74796e9ea2484badad7f2ef6588aa71d
- **25.80s | G2** Lifecycle success; obs=gga-1:blarglike:516; state="success"; refs: 11ad8d94118545d1bf4f3f61862f87e2
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:516; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 7d6193508f1e4fcd92e1cd770c03494b
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: 19e2fc836d3f48cc8e3165b2496333a3
- **25.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: d06306224f50464d952a6b0c818d8e17
- **26.00s | G2** Lifecycle success; obs=gga-1:blarglike:520; state="success"; refs: 49d421ae52ae46d5a216608672223abc
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 26.8s; refs: 7da939a7f9124c6e81fd65d42ef33e2a, c3bdf5a474024b80a182ba1bb69640a1, ce928890d5ec4bc3b7e3f3950aee3af0, +2 trace refs
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: fac6faf80d6a4f349972ea3ff7712661
- **26.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=64 (+58 provisional); obs=gga-1:blarglike:520; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: f9ac5a463d2a48cc9c377056db445f8b
- **26.20s | G2** Lifecycle success; obs=gga-1:blarglike:524; state="success"; repeated 4 times through 26.8s; refs: ea6047127fd444098f2105532fb8069a, ad31d7c061a345ccb6d797441404bacf, 9de2381ea4e14f2291b7bf7765b90c3e, +1 trace refs
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: f27b261d223446b8978e18843b50c865
- **26.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=58 (+10 provisional); obs=gga-1:blarglike:524; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: f984769d0a804c92afed3fa8d0c25110
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: 58c2ba73ad26408d905b1263634d0862
- **26.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4312, identity=0.00, position=unknown, entities=11 (+10 provisional); obs=gga-1:blarglike:528; player_track_id="cpu-provisional:gga-1:blarglike:4312"; player_identity_confidence=0.0; entities=[]; refs: b32d5cca672244ff83c85dfba08189f3
- **26.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:532; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 27.2s; refs: 3250fc46497f498caed5c07f30d373a1, 0ee87d2e94ad4a0b9e974a4d4cf49dce, f42b9cebfa6146f58f59a33552392a34, +1 trace refs
- **26.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:532; expected_effect="produce the documented effect of ArrowLeft"; refs: ac3df638a26548188513df416609029f
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: 1e400400d1254a04b6682057a222405e
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=10 (+10 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=10; refs: 2a40c39e376c4cbd8d28e762f258a5d7
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: 0cf507dfd4ae4312948fedf729e1cff9
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=10 (+10 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=10; refs: d435e4095f1642ba831c56dbf31fa45c
- **27.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:540; state="uncertain"; refs: 5480c61db3ff4f958388bcba00c1c14a
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 27.2s; refs: 2b2b51487ae244c19a0983a23145e316, ee05d5e997e344e8b9845ce8805e15db
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: c327dcd5a17d4a7aae1e0c7b266909a7
- **27.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 02936c5b6fe44847b747508fbdc7515d
- **27.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:544; state="uncertain"; refs: ed2c1c8413b541d494a51643adbb3dac
- **27.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:544; refs: 47df787dc6494294985c8939efd39da7
- **27.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:548; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 27.6s; refs: e524675444f3469589ce0fd2fceb4efd, 6987ea7a19e642f8a44641cdf1ff35cb
- **27.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:548; expected_effect="produce the documented effect of ArrowRight"; refs: 6dec2ada5ceb4bbfb9fc2994bc824c10
- **27.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:548; state="uncertain"; repeated 16 times through 30.4s; refs: 1ab9962b11264cd59190071f80b95d22, 2e7a4aed49d945cbaf17b1680e7c86a6, 29f4f45a147a463299198396322fb3ed, +13 trace refs
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:548; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 32.2s; refs: c64c206be47544a1a7cec0c9c658a617, 949a56a1855c4cdea20420bf106bb5f8, 1ba7b1c86cd4489dace91fd24694fa0e, +22 trace refs
- **27.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:548; refs: 7970be9d4f1f4e89a0ad0368fb304974
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=10 (+3 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=10; refs: 9ea7341221c1419b8cff3cd494d065d4
- **27.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 891af9f4c9b74b25a580f3fb345bd93f
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: 6a8a083ee6904122a5daf4b50d396d43
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7340, identity=0.00, position=unknown, entities=3 (+26 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:7340"; player_identity_confidence=0.0; entities=[]; refs: be5f7ecbf1fe4a67adf21f4875701399
- **27.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:556; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 28.0s; refs: 8b5fd5d5a68d467ca17689a4695cc8d6, 0c5bec2c42ea427e88006598f48144f6
- **27.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:556; expected_effect="produce the documented effect of ArrowLeft"; repeated 10 times through 31.4s; refs: e07dc5272bb549e1b838f77a6b265ed6, bf4c1931085d482dba90ce9b6f0c8b6c, bd0b622e43d045ff924cb2996fb411fe, +7 trace refs
- **27.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:556; refs: 1de3d3b203c94529bf94405ac6903676
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7340, identity=0.00, position=unknown, entities=27 (+64 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:7340"; player_identity_confidence=0.0; entities=[]; refs: 20a8c4efbdfe4477a75137121d9742a2
- **28.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:560; refs: fdea5ab9d9ad4cccb292327834672b79
- **28.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9ce3b3a6e73048ecba6cd6c77cf955b9
- **28.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:564; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 16 times through 31.2s; refs: eb34fe14f0b74b3ba7ee069982f4426a, 61d94fff540e47019a1a654ff0b2104b, d3417d40428c4223a3d50589608cb66c, +13 trace refs
- **28.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:564; refs: 423c202049f544678a89283169f88b90
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a86f69ffec4d46f3b14a7732e2f46dd4
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: 21eedcb4becb425697d4d199b5b23923
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5887dd2e8f0e4936b6eff75ea9f0566a
- **28.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:572; refs: 641c9923c881409fb9bff6f8134243e6
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7340, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:7340"; player_identity_confidence=0.0; entities=[]; refs: cc5b140c09fc46969691e4b61bf134aa
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: 44f421713557492aa3ee0b930317a25f
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7485, identity=0.20, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:7485"; player_identity_confidence=0.2; entities=[]; refs: 9684f69eb8824b33bd0b1aeccbd73373
- **29.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:580; refs: 9cfbbeae8ee6405db5de5e105acffc4b
- **29.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 523b8d6b309c4559b4d5e8463761195a
- **29.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:584; refs: f9d76042e41044b8abd13f3a26cbf125
- **29.20s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 64d9832e7af24cbc9ee834db2ff7d374
- **29.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:588; refs: a1f58e1cf06b461990b2c09e3a1b66b8
- **29.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:588; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 42b7dc0dd8344d8f9714ecd70323214c
- **29.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:592; refs: 2d0a926047314905bd50a509a48f3620
- **29.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:596; refs: e4be92540e43402f9127766b9bcf4730
- **29.80s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:596; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 96fd7562fed94458893992b5f352d695
- **30.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:600; refs: 9f226265898146c0aabb140e51afff94
- **30.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5c2135d85f2e4224a0c0bc26c86edfaa
- **30.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:604; refs: 49b5451fa06a41feb386eca5f7ac3430
- **30.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7abf419e62cb45ed96d705fc8e4a8621
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: 45b33472d47f4370b912f5177e93088e
- **30.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 92eef5db947943df80ad7b2d1e48efba
- **30.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:612; state="active"; refs: 56ad00b0785a453b8747b3760b878af7
- **30.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:612; refs: 58ebec7824414063ba88b9d57a1ba882
- **30.60s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 5f0199b8fad24b2ea316abd88f69d223
- **30.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:616; refs: adeba9c44d8e44a6aed758c6c7f5a477
- **30.80s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: fda385628ecb453b81c983596661e9dc
- **31.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:620; refs: 1f729c461b68420cb9439ce9ddd955c6
- **31.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 95c53c3285c84005b128c24a2eff170d
- **31.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:624; refs: d8eef4a3ee4746d5819796f4e3a3e9c3
- **31.20s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: b9f3bfbf250646898ec2bb2b303eab97
- **31.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:628; behavior="navigate left"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 7c6eee7d2314437a97d496c4d54b18b0
- **31.40s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:628; refs: 50008b093c8f4c9dae04f81c40ae53a4
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 397a7fb80a464f358982c271b4ab731a
- **31.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:632; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 32.2s; refs: 1ad4ac1030a0489993e56d000239057d, 032632c253df42bfb4022d2ed01ba48e, 4d6b2172a93943b7bd8b68b25c60ec04, +1 trace refs
- **31.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:632; expected_effect="produce the documented effect of ArrowLeft"; refs: 1c98c364831941bdbc33620012e68234
- **31.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:632; refs: ae7f45c55b8447cc96f5f4998458d489
- **31.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:632; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 05375065f7e247518e928dc581000f38
- **31.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:636; refs: 019710ac8bdd4a4e8305a4ce51779e37
- **32.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:640; expected_effect="produce the documented effect of ArrowLeft"; repeated 2 times through 32.4s; refs: b509ceca4ac04f3abbf7b62c430d6d35, c10535d1f97b4714a4556d443bc3341c
- **32.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:640; refs: e521234b508941c683fe3df2b584e6dc
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 787a423b13ef447d9a98b7b8a8aa1478
- **32.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:644; refs: 31f093ba8cac49b091ab471c79a3c38f
- **32.20s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 5781ed7d18574c9e95178da48d5312b8
- **32.40s | G3** CPU selected press_keys; obs=gga-1:blarglike:648; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; expected_effect="advance the active objective"; visual=inappropriate; refs: 2ddd6d7e1ad04cab9d1e6bc082d81292
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=inappropriate; refs: eddfc064c72b442bbdcb2397370dcd80
- **32.40s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:648; refs: e272aff9051340b589d8e8c8a04e0949
- **32.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 9cdf92fe92064d8f8ffc8942076a1e1d
- **32.60s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; refs: 7852cbc3f03145d7adbe5e0c765fef05
- **32.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ceb48ff7699f4245b3958b9262aa57d3
- **32.60s | G3** CPU selected press_keys; obs=gga-1:blarglike:652; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; expected_effect="advance the active objective"; visual=unclear; refs: 7322d2622ea74e0ebc4b4a7d4fc8b3ac
- **32.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:652; refs: b4869e1659974b0dbbd306b28ed322e6
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d62dc98f2904f3c9eb802e80c626512
- **32.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:652; refs: 62d4b069afb243e69d35f15a039ddf54
- **32.60s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:652; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 31d5e4b6d9ef4399a10d8d0ff80f3ab3
- **32.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6876df9812a4fd5b6b94a9691e783aa
- **32.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:656; behavior="follow target:battery pickup:primary:entity:303be8a7cc:battery pickup:1"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; target_id="entity:303be8a7cc:battery_pickup:1"; visual=inappropriate; refs: e48d30d1f4664d52bddc2cd38485bdd8
- **32.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:656; expected_effect="follow path:region:primary:general"; refs: ca022012099a47c0a616d697ef56990c
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=inappropriate; refs: 1ff4629b00e749dc9e6475ecdff607ac
- **32.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:656; refs: 685399adbcad40b69437ea5581c45f8d
- **32.80s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:656; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 8072859e430e4ca595faf33e3dc25f47
- **33.00s | G4** Physical input dispatched: ArrowDown; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; refs: 3c52819eeb52499e9b37a371ffd76b1f
- **33.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f1cf823c82c04a2cb215ea283986290d
- **33.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:660; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: f3404a75b2c943e9a0c9735316e1ea4d
- **33.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:660; expected_effect="follow target:battery pickup:primary:entity:303be8a7cc:battery pickup:1"; refs: b21ab90c8be24afcbf8c8edcaa9dfaa5
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:660; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: cd38b6f17ce54cec9d38f73d8d30ca38
- **33.00s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:660; refs: 9dc4daaeff964cc38ad3401e8a9f25ff
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c07f6865fcaa47b2907de398fd7f0026
- **33.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:664; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 33.8s; refs: 9b0ded9e0c574988a3f828ec2975738e, b0ed5a870f9242c7a601ed6a9d809428, c5f341086cde44698ca6ce64df137e6a, +1 trace refs
- **33.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:664; expected_effect="produce the documented effect of ArrowDown"; refs: e5e10b229e9445c5bdb3e06ba6c0b2f5
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:664; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 34.2s; refs: d44c92e4127340c59a2291b77085faaa, b1fd742831bb4fefb639ade6f92a199f, 12a8aa7fc6d144568119ae3109d67ff3, +3 trace refs
- **33.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:664; refs: 619fdc9832384f43ae08eb358725c4d5
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 80ad855d32684f6da8fd3319c15840bc
- **33.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 415e925473cf45b4b0ece7534bb217c4
- **33.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:668; refs: a8e7a84cbb9e4e48bf7ef78df2277d0a
- **33.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:668; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: c612109fca584bf987f78d0e955bd2d7
- **33.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:672; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 34.4s; refs: 8e9c805b94664387a1f47eff03a2f2c4, 8036e51cc259447b9e04def5d5b992ac, 40d2423ea54b44f7afb59ecfd65282d1
- **33.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:672; refs: 1779ca9231684000b13ab94584fbd7e7
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 4be4c0ababc4450b80cb827fdf88df4b
- **33.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:676; refs: c05ae2f67a674d48adf32a333c83f7ef
- **33.80s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:676; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 4d411d7311f944b7be0f6635d5ead286
- **34.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:680; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 4d69467378ca4890a0f91b3f86f655b7
- **34.00s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:680; refs: 078a492fdd624bfcaedcc5f880e3409f
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 3edee5affafe497bb6eca02ca3947172
- **34.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:684; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: fb59d7c9c48647d7bdcaaf25517ba50d
- **34.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:684; refs: e919b8ba38784544b51b6e8ed20c023c
- **34.20s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:684; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 2ab1e26a4ef34ad3ad67378d7c662b35
- **34.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:688; behavior="follow target:pink flower:primary:entity:8d629630fe:pink flower:1"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; target_id="entity:8d629630fe:pink_flower:1"; visual=inappropriate; refs: d6e42281c59e458eaf4d37c1a806c1bf
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:688; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=inappropriate; refs: 3679fef30fbd4760b66d419879b30274
- **34.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:688; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 7f14e1d298d84d438cb3e398cd842116
- **34.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:692; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 47580311389b4668adda5758a33c1723
- **34.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:692; expected_effect="follow target:pink flower:primary:entity:8d629630fe:pink flower:1"; refs: 293976dd717b42acbb209dd067d80419
- **34.60s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:688; refs: 10ab03efddfb46e980abf339354decb7
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:692; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 2f4067d3188048a0ae4855a3e3585f0f
- **34.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:692; refs: f16a77070ab2423ba319074a937a9954
- **34.60s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.92, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:692; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.92; entities=[]; refs: 43b96b255abc4055a6d1648d27ce5626
- **34.80s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: 241736fda5984010a5d6ceb27d87ba60
- **34.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:696; behavior="follow target:battery pickup:primary:entity:303be8a7cc:battery pickup:2"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; target_id="entity:303be8a7cc:battery_pickup:2"; visual=inappropriate; refs: 6cc20c64790e4956bed72ab1fcccb0e0
- **34.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:696; expected_effect="produce the documented effect of ArrowUp"; refs: d37cc3f93c9344c6968d6486fb3d9a09
- **34.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:696; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=inappropriate; refs: 497ff260605c4946afcf8bb8c38ea1f5
- **34.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:696; refs: 658944f424ce4d6ead3745c84f3b6d8b
- **34.80s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.92, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:696; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.92; entities=[]; refs: b6030e5b57da4d00b49a97b51dfc6412
- **35.00s | G4** Physical input dispatched: ArrowLeft; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; refs: f51d9892945b4ad0ab1c4a4f4df8e3c3
- **35.00s | G3** CPU selected press_keys; obs=gga-1:blarglike:700; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; expected_effect="advance the active objective"; visual=unclear; refs: 0f187192f9b1414db27f73f9408b7607
- **35.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:700; expected_effect="follow target:battery pickup:primary:entity:303be8a7cc:battery pickup:2"; refs: da1d5a5a751545f5b64f7b7cf431b5bd
- **35.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowDown"]}, {"buttons": [], "duration; visual=unclear; refs: ece3794edfea461b950127566a63aa7d
- **35.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:700; refs: f98f7fda3f4a450ba6603efb82097e85
- **35.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:700; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 60597a88557f47c38a7dd9af335ea47d
- **35.20s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; refs: caffcbd243014fa19f7419f91bcd6950
- **35.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a2d4fa58cea4ef383ebc2d05e5b43fc
- **35.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:704; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 35.4s; refs: 7deeded0227148f180c5ab2dae1b8d3e, 47f4e1311f2c4a1e8ed42529b4df419e
- **35.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:704; expected_effect="follow path:region:primary:general"; refs: 850a1a65876a4f598944ad92b7e1d980
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:704; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 0288a814a73140de812f04cd2a92ec0b
- **35.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:704; refs: b709395e1b7849afaf68ab8c65a9c05e
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2579074c7a0e446bb27ab8d673f18446
- **35.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: e37fcb84c9c746b98ef499c5200d8daa
- **35.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d0d5b4a94db243f8a5e30f6dc7208982
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:708; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c2cdd7b4fdf9445fb944231eebf562e2
- **35.40s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:708; refs: b4fefb40fcf643eeb2a5c8ad414ed293
- **35.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.90, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:708; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 7bb4728771034dc0bf6b6ecf4244df22
- **35.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af39fdffbcd24406be280848b6a53997
- **35.60s | G3** CPU selected press_keys; obs=gga-1:blarglike:712; behavior="intercept target:pink flower:primary:entity:8d629630fe:pink flower:1"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; target_id="entity:8d629630fe:pink_flower:1"; visual=unclear; repeated 2 times through 35.8s; refs: a3e2c5d2eaff43d6a5313db10415f05c, 49901f4a142e4d39a5c85c7603054571
- **35.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:712; expected_effect="produce the documented effect of ArrowRight"; refs: 0b1104cea56144529b09e6bbe9993938
- **35.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:712; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: 7044ac01e98642299e6c2dfc7271dac5
- **35.60s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.91, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:712; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: a9ea1ab740624cc1b007d10359ef2392
- **35.80s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; refs: fe43f2068fb24ecfaa20e3f4ea8f3c48
- **35.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76b953016eee44a6a612559220bf5b61
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:716; action={"params": {}, "tool": "skip"}; visual=inappropriate; refs: 21c762300b744ba4b715b93df7a53a9c
- **35.80s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:712; refs: fe58ea95c1b049e6b484bc0460905d2f
- **35.80s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.91, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:716; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: e7d0c36142af4288bf323c6eb9e6da94
- **36.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a12f06e9fb64ed6aadcac9a47c11748
- **36.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:720; behavior="follow target:pink flower:primary:entity:8d629630fe:pink flower:2"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; target_id="entity:8d629630fe:pink_flower:2"; visual=unclear; refs: 4160e05727be40b58f32cda34aa1a1b8
- **36.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:720; expected_effect="intercept target:pink flower:primary:entity:8d629630fe:pink flower:1"; refs: 40a769eee75a4d24b40977302b750d8a
- **36.00s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:716; refs: 0b5046fa173d486281cd6f7b266b78d5
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:720; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 5c8947fb994d495eb9c976f615de7839
- **36.00s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:720; refs: 80d7fd0cdee5477b88a6480b8ac0d7aa
- **36.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.94, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:720; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.94; entities=[]; refs: 6487a61fb721478282cb15b38fcfb85e
- **36.20s | G4** Physical input dispatched: ArrowUp; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; refs: b4f712a8a8f8410d89e88a69342bdaaa
- **36.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2f724bce3e874077a9533282c98c41d3
- **36.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:724; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: aeb80534e80c440db3580ed72efe7ea3
- **36.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:724; expected_effect="follow target:pink flower:primary:entity:8d629630fe:pink flower:2"; refs: ae0e3821f6cd4c4ca89f9ecaacec0c11
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:724; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 37.6s; refs: 98dabb2421b142cdba792646904c87fa, 7cf06233cee94d07a547ce008ea57842, 28912f0a0e8e4b928495d44f2b42d9fa, +5 trace refs
- **36.20s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:724; refs: 104a1ff2e2e042ee8661b214fa393fa8
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: ffae515ad0d9417ba2f993cc4c0ea725
- **36.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:728; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 6a71885e9b864967aee03b5e56701c9f
- **36.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:728; refs: de89ec70db13412c83a229249f89fd75
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f1628ee49ecf4ed09409aa203f9e8e31
- **36.41s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:556; repeated 31 times through 79.48938327189535s; refs: 040cc68944d649419dbc19076aed9888, 2b55935826454b64934d4d14412424a9, 8f9304499ab04fe7868125114a1439e9, +28 trace refs
- **36.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:732; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 37.2s; refs: d3ef4c2d995b40509ae1b9218e650f21, b9a20f6209884e9a8be6a74d6d41ee3a, 610e25f7978b45ff8e35342e54d16d18, +1 trace refs
- **36.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:732; expected_effect="produce the documented effect of ArrowUp"; repeated 4 times through 37.8s; refs: 7fa453e4cd954ac087d833e0ea2924bd, 8c0529f7b6c84dba8799f4c2e9da9bca, 4d94e2df9ee04e0ea87458dbe955d081, +1 trace refs
- **36.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:732; refs: 252e55657c204e9797293b33a086abd1
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5516f450cf0b4c618e4b39d39ee307bf
- **36.80s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:736; refs: 2b375b687f46421b9639b94ca3a87bf6
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 17b2fd0c01be479a86ca01d0d4c186c2
- **37.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:740; refs: d39bee71e6544fb9af1a4e5a46d750d7
- **37.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:740; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: d8e35063781741cfad7ac5093f7f7dd1
- **37.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:744; refs: 91312b3111414fcdb59aa6b47d14fb14
- **37.20s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.97, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:744; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 39fed1469fec479d87fbbae72328158a
- **37.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:748; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 29e7c7f8d5fc4a969a588041d1d14c74
- **37.40s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:748; refs: be582782ea26478085c767361e78e550
- **37.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:748; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 67fc47fa4b8f43bbaf8868d2fbc133b2
- **37.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:752; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 15ad5d6ebd764e7a8c6a9bbb08b0451a
- **37.60s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:752; refs: e7aa1347ae4d4f2e92c75699fa96b562
- **37.60s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:752; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 9fa8e4af07294082954b41dcd224f74a
- **37.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:756; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; expected_effect="advance the active objective"; visual=unclear; refs: aa99668a7c2c4a518a3220c805a64736
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowDown"]}, {"buttons": [], "duration; visual=unclear; refs: 699a152445d64651bdc35b7f3fe62b9e
- **37.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:756; refs: df143f137aff421ea2e6cb120ec5943e
- **37.80s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:756; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: ece5b95e92194f2c88b9b05b547b2314
- **37.80s | G2** Entity state changed: player appeared; state="appeared"; refs: c4b2de5d0f78474bb22217a92ac1607a
- **38.00s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; refs: bc3a6c1744f648f2bec6374be1d90ddf
- **38.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cab195b26cb540228f9a25917c0e5e2a
- **38.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:760; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: cd67be0ff34448a299f6b92913231f80
- **38.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:760; expected_effect="follow path:region:primary:general"; refs: 1f0653a1b9a444bf9a01f5f40ff75c8a
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:760; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 38.2s; refs: 15cf75de9c3e4873931ac0f4e4a3d795, 35c84bae05fa4b068b9dc50ad55f77bb
- **38.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:760; refs: e65672f55dc642de93d1f670314d70f4
- **38.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:760; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 5a8d0f9b356f47e6a9d59993a49a8053
- **38.20s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 6b095666d99243da9671c652a0509f7c
- **38.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c6e4cea9466f4bd397c60dbd6232288e
- **38.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:764; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 013f6475b81f47eab13ce9db3da7dc80
- **38.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:764; expected_effect="produce the documented effect of ArrowLeft"; refs: 75de56e6ae89496392907da79c51d09f
- **38.20s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:764; refs: 807dfaf8892b4019b32d1be32759118c
- **38.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:768; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: ba9dca18e5094c7abd05a024deb1eeb7
- **38.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:768; expected_effect="follow path:region:primary:general"; refs: ecb669e428d34021bc4cf22c97da08b2
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 38.6s; refs: cbc2f1e3004948769947acb144bd301f, 2b100d36b90040de9ce40fe77fb3bc08
- **38.40s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:768; refs: b6826a319a624ff291276ec19994a3f5
- **38.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: f7aed5dc3a6049b8ba8a64ade2a8216a
- **38.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:772; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 249fb7ef4ded41b7bc84594807da35b2
- **38.60s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:772; refs: 833442f35066490b9c4fefeaa2d917d3
- **38.60s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:772; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 77c4f788a4984363902d5512fdc5b36b
- **38.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:776; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; expected_effect="advance the active objective"; visual=inappropriate; refs: 7b64f60cf45c474db14e1c8567c68287
- **38.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:776; expected_effect="produce the documented effect of ArrowUp"; refs: e3b7f6427d624b8eb8aa0de43fee65bb
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:776; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowDown"]}, {"buttons": [], "duration; visual=inappropriate; refs: 8a4fe93f5505477795630fd8d09aa1ae
- **38.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:776; refs: d908cbbee7ae41eab2df900d1d611508
- **38.80s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:776; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: dd276c4dd4324202900447eab8bf5ec5
- **38.90s | G2** Entity state changed: player missing; state="missing"; refs: 55ee05516bf34b8b9221290a8b79d371
- **39.00s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; refs: c92e0ffa59724ca68644d2161c47408a
- **39.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1a467d66b374bba8ea4189cc0649d39
- **39.00s | G3** CPU selected press_keys; obs=gga-1:blarglike:780; behavior="intercept target:pink flower:primary:entity:8d629630fe:pink flower:2"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; target_id="entity:8d629630fe:pink_flower:2"; visual=unclear; refs: 5560d25dff8a45cbb3b1d8287a29d60c
- **39.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:780; expected_effect="follow path:region:primary:general"; refs: 2ab865b81e9f4a1ba4c832fd2204f287
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; refs: b820439b76d24b7a93cb4ef5928fefb0
- **39.00s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:780; refs: 8ba54bf8d89d433d82a3713e8493ae99
- **39.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:780; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: e804d7a34a7642a680916c36a30e8d9d
- **39.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:784; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 3380676cf29f40349a43a49b051406ee
- **39.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:784; expected_effect="intercept target:pink flower:primary:entity:8d629630fe:pink flower:2"; refs: 032a8ea981d34497b7c73011f8015110
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:784; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 39.4s; refs: b8617ec164ef4d7eb817d33a945628ae, a121a3ca0900420d85abb125921d4024
- **39.20s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:784; refs: 85461ef816bf47ca848c97c250ddc83b
- **39.20s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:784; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 3038a8cc842848dc96e55f2e18e8e67f
- **39.40s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: 4c4ec3b5a7b948768e7345d3cb6b6c2d
- **39.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 95a60ad04c934985b57e0828579ca525
- **39.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:788; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 40.0s; refs: b3a53ba4827242d8979c7ab37888620b, fd3332bbc359405dbfaae6b963596b95, 0dde353dd4174dec869536a7b82d61f0, +1 trace refs
- **39.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:788; expected_effect="produce the documented effect of ArrowUp"; refs: 1b2e15f5150643c791ed9852f0b3e3aa
- **39.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:788; refs: 91838c0fe97643399ae07be50f526dd3
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: ee34ecb166964a42bca2fddbe02a4897
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eedf45e0c5904001bee4d594f67a3535
- **39.60s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:792; refs: 52e24780e99c418cb64dee6030f13ba9
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: d5689e786e934358bd9ef2520cd53698
- **39.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 666468d3f98f4b73b8b2d636d69be5b1
- **39.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:796; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 40.2s; refs: 9f1fae438d69410388a73f4268bc897e, 6a3fabc3ee5b4c248af39cf83f42586f
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:796; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 40.0s; refs: 037143e1d94b47e8b19be115dbe174c3, 30f9c0151a6842f7a0331d04347d95bc
- **39.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:796; refs: 05ed4625c9104871a692c856943161f5
- **39.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:796; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 9bf912ef51544206b42ad75139f21030
- **39.98s | G2** Entity state changed: player reacquired; state="reacquired"; refs: b8c5035268d14dbf96cd815644277907
- **40.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e204ab3074f44324bcb12ae74a7ee2ec
- **40.00s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:800; refs: fbc2d9262dfb472c965418d90b263682
- **40.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:800; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: a3b0d507415944b9a1e93a00b49a2630
- **40.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:804; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; expected_effect="advance the active objective"; visual=inappropriate; refs: 15275bc3f6a5430985f6038680e94ff6
- **40.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:804; state="success"; refs: dcd28680bcdf4a8aab6c2478c662eb75
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:804; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=inappropriate; refs: 2b28bd61d2104d04aa6dd7e636d121d9
- **40.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:804; refs: 5e9b8df653914d68b1c397f83b36b375
- **40.20s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:804; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: aefb78a5d5cd4c8fade4e643c237862b
- **40.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 1ba00203529b47c18ad45c4c0a76434e
- **40.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:808; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 41.0s; refs: a90c34021b42403cb9dd5d9ec9f8f79e, d18dbc046c224e7da90b646710963919, a69f43340e654999b0a744c9ed7447d1, +1 trace refs
- **40.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:808; expected_effect="follow path:region:primary:general"; refs: 0c87fcc32b49494caf37523a38674fbd
- **40.40s | G2** Lifecycle success; obs=gga-1:blarglike:808; state="success"; refs: 8c9c11356be6498e84770e09572809ff
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:808; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 41.2s; refs: 0e77fda5dfd74af4823701debba86415, c76c9ce7af964331bf7d26d4e1928fca, 7cbf1106371244e7a08df1835ad33e28, +2 trace refs
- **40.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:808; refs: d3494a12fd6842f48e3f2340f793bc42
- **40.60s | G2** Lifecycle success; obs=gga-1:blarglike:812; state="success"; refs: 6da59e7a153f4c86a3d7a1604c692ed7
- **40.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:812; refs: 598a45d949954e0baaf4b62cc73de61b
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a41830ab3618406680390460e8da7e1b
- **40.77s | G2** Entity state changed: resource appeared; state="appeared"; refs: 79ef35d6e032461b9b43ad849ce8c2b4
- **40.77s | G2** Entity state changed: resource appeared; state="appeared"; refs: d85629f3b7ea4df7b0d4708c538b32dd
- **40.80s | G2** Lifecycle success; obs=gga-1:blarglike:816; state="success"; refs: 0af949f7c08f4979bd0097c875fb0c2d
- **40.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:816; refs: 672b71284d9a4279abed047d616f322f
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ada5e12ed4b84e2f86ca8a6bde0f6504
- **41.00s | G2** Lifecycle success; obs=gga-1:blarglike:820; state="success"; repeated 2 times through 41.2s; refs: f77cbf8260f345868321e8a38e61d17f, b61d5a6091fd45c28818f1b9a06e9ad1
- **41.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:820; refs: 426181212f4a47eeaab30e6a74001024
- **41.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11341, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_track_id="cpu-provisional:gga-1:blarglike:11341"; player_identity_confidence=0.0; entities=[]; refs: 7127d7484b7340bfbbfc15ce8decc3cd
- **41.04s | G2** Entity state changed: player missing; state="missing"; refs: 3ecb113dba0d4f39bf87edb29fc0c6bd
- **41.04s | G2** Entity state changed: resource appeared; state="appeared"; refs: 62f2db09ebbf488d8ac767bccc02867e
- **41.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:824; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 41.6s; refs: e04797e8f7e14d3dae90ca1d2dc4790f, c985123ab17247dfb2f59c4941b04251, 832aae5702e245eea2ac3bc5ba053796
- **41.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:824; expected_effect="produce the documented effect of ArrowUp"; refs: e0b6a76ed1c24803a08802993b30f71c
- **41.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:824; refs: b89c3e3322924237ba79e654bc91e014
- **41.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11341, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:824; player_track_id="cpu-provisional:gga-1:blarglike:11341"; player_identity_confidence=0.0; entities=[]; refs: c323dbdb612d44f687cbe69ec6472ed6
- **41.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:828; state="uncertain"; refs: 6fccffc5f663495e9ccc61539ddbb35c
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:828; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 46.0s; refs: 4aa790b8e8de435fa11f95e40bd756d4, a0996a7eeed547d1b6b321442a73059c, 10e2b42a53f24d1fb8960e87bc97f64e, +21 trace refs
- **41.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:828; refs: ce7ff54761ce412286c3cc39978f2a9d
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ed22c190e8944adc9763e96b50aa0a20
- **41.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: dd069ccbf6e2441c94aa59a81c7cbc72
- **41.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:832; state="uncertain"; refs: 843bf6f9502040d5ab06507f1f1f07f1
- **41.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:832; refs: 57440af28bfc42cb965650cdcfa8a7a1
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+59 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 214ca38df73a4995a54745c862a82c14
- **41.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:836; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 42.4s; refs: 79ccfb1d65894f5983009bf580994944, 159354ebdd314122a531a06d3153fcce, 485ce5cfb8ae4a98baf55c4f73b51811, +1 trace refs
- **41.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:836; expected_effect="produce the documented effect of ArrowRight"; repeated 11 times through 45.8s; refs: 02ae511511914bf49bb1234375ddfdbf, 155224fe390f4e33b14d36ae2d1e0307, a2b70abab10647fca0d2143a3ad2f51a, +8 trace refs
- **41.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:836; state="uncertain"; refs: 92eca3ae58514986a9152d18fb99df25
- **41.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:836; refs: e2b3f629f4574a3a9db61f60807b2730
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=59 (+3 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=59; refs: d60298c984ab470ebb76bd58f256313c
- **41.82s | G2** Entity state changed: resource appeared; state="appeared"; refs: 804898d9b2e1413b82a6ea5031d7ddae
- **41.82s | G2** Entity state changed: resource appeared; state="appeared"; refs: 30961158d1844c4a9c282e7835c43aa4
- **42.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:840; state="uncertain"; refs: 05202dc8bb1f436dbc0f783143fb4ebd
- **42.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:840; refs: 076aa6b60bf944909d27d9d9be8745ab
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 94a9d2fbb5b34e708c2c1c5984da9905
- **42.09s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 695f91e2abd74ef2a572a35e84dd9d93
- **42.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:844; state="uncertain"; refs: 3a8987d8e7564ce6931d184fb2eda1bb
- **42.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:844; refs: bed4f59abb3749efb3fcd628bc2c0782
- **42.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:844; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: b3eec24577b64def88913c6d372c0371
- **42.36s | G2** Entity state changed: resource moved; state="moved"; refs: 29f1754b302543e0b88ae677e4ce3770
- **42.36s | G2** Entity state changed: resource missing; state="missing"; refs: ba89d10dae8d4eaaa1e40dbaff1710ba
- **42.36s | G2** Entity state changed: resource missing; state="missing"; refs: 264a16c167e541108ae9aeba98a4f4f4
- **42.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:848; state="uncertain"; refs: 5398ded372c14cfa86da1faefe76eea2
- **42.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:848; refs: 84dfe02473ba46639b71d7a037abe5ba
- **42.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:848; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e6942dde9c704c738266ad4ba7169f57
- **42.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:852; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 42.8s; refs: 9f2514ac3a564ff7bc287c1b20065b9a, 8dbcf5355b334323bb3417debf90bb89
- **42.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:852; state="uncertain"; refs: 8379361b3fbd4c0ea738601f223b14ca
- **42.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:852; refs: 375b57269cab4ee4a12b825c8f975fd6
- **42.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11685, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_track_id="cpu-provisional:gga-1:blarglike:11685"; player_identity_confidence=0.0; entities=[]; refs: dcecdf407c6343f6a23962e8efceb97d
- **42.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:856; state="uncertain"; repeated 16 times through 45.8s; refs: b7f70428a30a4280aaaee11906b5d3b6, b27d4a9fc81f4070a93420a113a3c424, 27bc42511b4344f78d72dce3ef2a8f4e, +13 trace refs
- **42.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:856; refs: 32517b14d87d41d38ff5a9a9fb222509
- **42.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11685, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:856; player_track_id="cpu-provisional:gga-1:blarglike:11685"; player_identity_confidence=0.0; entities=[]; refs: 8c34cf93f4744ee7a3e7a8f608d79b7b
- **42.88s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 8d1e2711a39c49ef8e70bd40940b9d02
- **43.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:860; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 43.6s; refs: 5dc7d664919b476288a7d7042a233540, bcc8ec7229334da387cbe3e458e0132b, 7d6fe3fe777f4425be33296f9d7a8efd, +1 trace refs
- **43.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:860; refs: 65e1f9473d5b4130b3cfe6cd7fb03e88
- **43.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11685, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:860; player_track_id="cpu-provisional:gga-1:blarglike:11685"; player_identity_confidence=0.0; entities=[]; refs: 046fe2000e1449c296772298028ec1bd
- **43.15s | G2** Entity state changed: player missing; state="missing"; refs: e17583a9d8914d04baca963ff78f4ad1
- **43.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:864; refs: 660f0f7aa01a4f13aa7f0de9465db115
- **43.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11350, identity=0.14, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:864; player_track_id="cpu-provisional:gga-1:blarglike:11350"; player_identity_confidence=0.14; entities=[]; refs: 4e134b39722a41f58a7feb3da7abc448
- **43.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:868; refs: 94e336fd6c73401db97111fa8044d394
- **43.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11350, identity=0.14, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:868; player_track_id="cpu-provisional:gga-1:blarglike:11350"; player_identity_confidence=0.14; entities=[]; refs: c849b7d9505b4db9b464ac9f53a2f4cb
- **43.43s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 821f3fd8fda14a11943248b30a0e9dd8
- **43.43s | G2** Entity state changed: resource moved; state="moved"; refs: fae61a884a4d4b90acd25a5b7144454d
- **43.43s | G2** Entity state changed: resource moved; state="moved"; refs: c06613cddd29468783f510f6a59b6d95
- **43.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:872; refs: d97b324a945e413688a4497d37f2c8ef
- **43.60s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:872; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 30d885f05cdb416dad4bfc5d969b93b3
- **43.69s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 432eadd82d6345d18e00a3f4d8b795fb
- **43.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:876; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 44.0s; refs: 52636638ee9141e5b9192055def17d72, 7c036df36d234c6c9bdcd78795e50ff8
- **43.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:876; refs: 6257435ec78443e28e80d2c75b14904a
- **43.80s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: dedb88b27d804714b475dfa7bcf69098
- **43.98s | G2** Entity state changed: resource moved; state="moved"; refs: 9e02662dd2054fd892d5f584865faba5
- **43.98s | G2** Entity state changed: resource moved; state="moved"; refs: 51298a416da641189673acb2fc78e2e3
- **43.98s | G2** Entity state changed: resource moved; state="moved"; refs: 8547c0dde2ad44e79b5c63f2fcc2b09c
- **44.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:880; refs: e29e5bb4bc97460e96045b262b39fddd
- **44.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:880; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: d0e38ce08b59496088d0ce4a23c437b4
- **44.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:884; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 44.4s; refs: 01123b4b25a14c319e83f10f7caa1045, a35e9117b4b14750bad4a2dcfff55af7
- **44.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:884; refs: 2f0240e96630420ebd20149c5707d8c9
- **44.20s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:884; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 28dd3c1fe20247f8bc7c2f0239eb4de3
- **44.26s | G2** Entity state changed: player moved; state="moved"; refs: 4dce79487737472fa6b1fa4e76839ac6
- **44.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:888; refs: 3a1b77bd264542179c4da4a6881a2985
- **44.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:888; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 3ace6bf339404fc8a0fb7477fa648964
- **44.52s | G2** Entity state changed: resource moved; state="moved"; refs: 404de3799e3d4af5b53ad58f598f5529
- **44.52s | G2** Entity state changed: resource missing; state="missing"; refs: 1d9fe50df5864a5ea7d8b3e4dce89bc8
- **44.52s | G2** Entity state changed: resource missing; state="missing"; refs: 3d430f9e07964187b630c3cc41a4f2d8
- **44.60s | G5** reward.measurement_skipped: floor_level; obs=gga-1:blarglike:892; reason="lifecycle_state_not_applicable:uncertain"; refs: 0c197594f8fa4f63b663f35a373419e4
- **44.60s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:892; reason="lifecycle_state_not_applicable:uncertain"; refs: 1c08c51f841c4c93903081aaaa656f15
- **44.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:892; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 44.8s; refs: 2eed32cf6da0478295a5fe2a68f0f049, 5383c7245c574d9c99f51d18d09ee016
- **44.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:892; refs: 8181cdc8928f4e96a25688126b6d679e
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 41a31ce981644971adb3407439910516
- **44.79s | G2** Entity state changed: player moved; state="moved"; refs: d58e0426812d479d8e78af440ab3b950
- **44.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:896; refs: 7dbc95c79c684ea184f7f49f764e9ef2
- **45.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:900; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 46.0s; refs: a07fdfa81ec24878920323bc7ea6243c, 658433e91efb4704878cb6390dacd80a, 356742d05ba948e4a9927c43b884fbff, +3 trace refs
- **45.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:900; refs: c341a11a871c4ba780d5e797e6b0d528
- **45.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:900; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 05d3509c355a47fc8ca75aedb5c54f1b
- **45.06s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f5ea810ec5e04445b81638602e784e48
- **45.06s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 59d2acc3cd5c4d579670fd8b7ee45a72
- **45.06s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 45.33460609300528s; refs: 8cc5edc18bd44268897588705fea052d, e1b7846887b54387b0d153ac81e77f9c
- **45.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:904; refs: 080b7b08da0547ca89eac925e770cceb
- **45.20s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:904; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: f5887b5f55f8436cb2f9df9758c62481
- **45.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:908; refs: 937c7e8e212f4b05a9361645191cc4fd
- **45.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:908; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: d44f31d74faf40b595310f07a62dfe2b
- **45.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:912; refs: 2230b248381a4b78991b83c547d51f44
- **45.60s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:912; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: e22a9e30a8744ea9851c94d9dbec608a
- **45.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:916; refs: 9046e9b377914984a13aa2a231e79cee
- **45.80s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:916; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 2423cf5dc2f84fe0812d69d24c439746
- **45.87s | G2** Entity state changed: player moved; state="moved"; refs: 0f41657f8e994855b5e0e9277941b891
- **45.87s | G2** Entity state changed: resource missing; state="missing"; refs: 1eac8b1d9f5247a18615bd086299d627
- **46.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:920; state="active"; refs: 1931b7917ec642de9486715a24fd01ec
- **46.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:920; repeated 2 times through 47.8s; refs: a00e57d294754a388aa1870bc7c8a6d2, 288ddd4a31b0488f8068867647ead5fb
- **46.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:920; refs: 11fde9408f6b402db237d6393d393c5d
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 88e120c20eb8498c97f7f4c8c9e477a9
- **46.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:924; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 6 times through 47.2s; refs: e2a16b979652492cafc754a5970bef58, d046738e89f0464f9ed552f320e4f452, 788677ba747247f29c9f6793f318ea87, +3 trace refs
- **46.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:924; expected_effect="produce the documented effect of ArrowRight"; refs: f7371edd404d45eb8086a891ebea6736
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:924; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 47.2s; refs: f1b36895859a4b9590f343db9fc83561, 328cd3fdeba545b4aab62476820f3333, e15a3722bf6847c0bae0a3e1470222dc, +3 trace refs
- **46.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:924; refs: 72e09b201ff74a54b8af8440a3e1591a
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7933f99c0d0c412bb10cd58ea24109f8
- **46.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 03c8a53afcc94b14af2047128dafcbc7
- **46.40s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:924; valid=true; value=20260.0; refs: f970697b88bb44e6bde1ef4d39e1cee8
- **46.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: ef6c4db1f9324606bed8ade5e6616d69
- **46.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:928; refs: 721bb280c4ac4f0d97ee03ed37ff86d0
- **46.43s | G2** Entity state changed: player moved; state="moved"; refs: 76a249f6613945fa91f013efbb78feac
- **46.43s | G2** Entity state changed: resource moved; state="moved"; refs: e9ca64567052439ea41b7a2b8989bb3d
- **46.43s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: cd688bcb11dd43c09fe3023ce5dce7f2
- **46.43s | G2** Entity state changed: resource missing; state="missing"; refs: 5cf167e724894578a24dddc9cb5a531b
- **46.60s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:928; valid=true; value=20260.0; refs: 1094b418e91642fda362245d8bf6b4d6
- **46.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: 271f32535cf045bdb4c19a63d46139a0
- **46.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:932; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 47.4s; refs: ce65246b1cba4153a7499747e21687c8, 3b4cca529b1746b08eaa0704179cedec, 4b22f9fbf2c64bc5b0b4a8a6f0374661
- **46.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:932; refs: 76fcec575a19474581507b0e21fe21f6
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 33d901003aed4762bd3a9bbb09a461a5
- **46.68s | G2** Entity state changed: player moved; state="moved"; refs: 092ae34e99734d5689af54b0f7bf2504
- **46.68s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 46.965695897932164s; refs: 3e3666b7af15448899cd73bbef93847d, f8b57a1a2e86427483281c8b3064de75
- **46.68s | G2** Entity state changed: resource moved; state="moved"; refs: ab7b0ff9a08c410282d48986126e2583
- **46.68s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 69096c59e5b04918b9ccf024851db65e
- **46.80s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:932; valid=true; value=20260.0; refs: 74cd411c46b54d67b2f42271db1242ef
- **46.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: 7af9d3ed80914be7b04d034cfdce1c18
- **46.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:936; refs: 4b0bf7df2ae14a608baa72a06a0be1c1
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b00e891b535c4cd084da8ad5b5affaec
- **46.97s | G2** Entity state changed: resource moved; state="moved"; refs: 66e71469a0d44e0c89069b74a2d799d7
- **46.97s | G2** Entity state changed: resource missing; state="missing"; refs: 3616667d0160494082b2ded62310e6a5
- **47.00s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:936; valid=true; value=20260.0; refs: 3c93307b84ca47ac98901f519bdf223d
- **47.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: 0cd0530396b04f699d343c7ed21cbacd
- **47.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:940; refs: 57695d13fc1b466184310dd4b9c7c9d7
- **47.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:940; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 22f6b6f3b3b443f6b7cc8b170e5c8195
- **47.20s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:940; valid=true; value=20260.0; refs: d5c16b95d4294060ac58a9fc1ace52c1
- **47.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: 9c4f920de83a45ac84c438e9de9a5f76
- **47.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:944; refs: c11056eb208149b5a5876c3eb648172e
- **47.20s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:944; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 82618b3e9d2d48c28e7267493ce2b6f3
- **47.21s | G2** Entity state changed: player moved; state="moved"; refs: d65310a46ecb42559c50cf658e28ef59
- **47.40s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:944; valid=true; value=20260.0; refs: 676756f4f99f41ec961e0068331215a1
- **47.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: 1533d6369c784c038a2d5fcd946899bd
- **47.40s | G3** CPU selected press_keys; obs=gga-1:blarglike:948; behavior="intercept target:pink flower:primary:entity:8d629630fe:pink flower:4"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; target_id="entity:8d629630fe:pink_flower:4"; visual=unclear; refs: 1c39aa9068e04670ad8e901fb1b1288f
- **47.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0f88341be8754a4d99deca4a1d2c1878
- **47.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:948; refs: 50b4069e24c142749c77c1651ca4e788
- **47.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:948; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: bce99e4b6259433790d69ca19bb2fa86
- **47.48s | G2** Entity state changed: player missing; state="missing"; refs: f0e0b657cb5f4ad3838fbb2462fa17c1
- **47.60s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; refs: ad2842adfe18439b85851f4a67c85254
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d8aefefb2457415c9449b786cb72b477
- **47.60s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:948; valid=true; value=20260.0; refs: 870781b727954cf1a3b1cf2f24fcb669
- **47.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: 62342d0fddb248358c5e096c87ece564
- **47.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:952; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: cd5c2f069f05436ab1ba00b968bdbe8b
- **47.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:952; expected_effect="intercept target:pink flower:primary:entity:8d629630fe:pink flower:4"; refs: 098348e9b2ee4b248b98b35e031fd7d0
- **47.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:952; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 45f7236a09194977ad8d4d4c6938f1a0
- **47.60s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:952; refs: c39ebb350cce4c3fa44ccae4f3475047
- **47.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:952; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e38a971a7a9a41babde9decf8b5d8d2b
- **47.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 931f84ea6bae4a09874f14c5873983aa
- **47.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bcf4d799371143a99d3a9d4f17a85cd0
- **47.80s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:952; valid=true; value=20260.0; refs: 876dd1a5d5fe4dffba73014eaaeb4359
- **47.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: 3991f13879154126b02e7dd9d16e7fea
- **47.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:956; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 984685824162453a9c4176db52863311
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 302ab8dd16be4048841f48193fa7f960
- **47.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:956; refs: 371ca4f3737a43a983d6f9d9d60afc5c
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: bf50eaa6b3064f4aa5483d58281ee1f5
- **48.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c9e3904d03a465181907bd12fc7ed3c
- **48.00s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:956; valid=true; value=20260.0; refs: 7a7ddb1fcd2941bb9bc671bbb67f2bcc
- **48.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:956; valid=true; value=1.0; refs: 501edb72a4ca4899a2492690d38a7162
- **48.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:960; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 48.6s; refs: a017188a739648389f9c80b473f91071, 7f99e6cc275847d1a925649ffcb2cbe8, 137c510f85174d94a6391a4674952e99, +1 trace refs
- **48.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:960; expected_effect="produce the documented effect of ArrowDown"; repeated 3 times through 48.8s; refs: 0f4fe89e72f0406c943b51943822f886, fbfde1c633394fe78199d425fabf8307, 1b8dfe6a68de4a5fb7fbade63954fd17
- **48.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:960; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 48.6s; refs: dafa9187020f478d8c35f70ae1dafa2d, aa9f0818de694cc79813241d6b95aca7, 3cabe70536db4901b81b3931cfc80d0f, +1 trace refs
- **48.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:960; refs: 806601cd33e74631af664f6917816aa7
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9a22e394913c47d0b893609a76201adc
- **48.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d33bebe502914fbd8812ffbb67428699
- **48.20s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:960; valid=true; value=20260.0; refs: a6a68f0dcb3e4edaa03c045905a1d736
- **48.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:960; valid=true; value=1.0; refs: 35db3f49db4347629c99d2f2907756f1
- **48.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:964; refs: 71a35d41ac5d407f9bc23f5f1f469ffd
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: c45a7a6c73ca48a0b79c6b2f9374b635
- **48.28s | G2** Entity state changed: resource moved; state="moved"; refs: 59df346d71904424862033d5bea5d52f
- **48.28s | G2** Entity state changed: resource moved; state="moved"; refs: 750d4cd402584a5ca5a918942b6b38a7
- **48.28s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c433e2e32c494e3a82c0ff4582b2327b
- **48.40s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:964; valid=true; value=20260.0; refs: 79626b95107c47e0be325d6e482de9ba
- **48.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:964; valid=true; value=1.0; refs: d87008363e0f47e486d2f156702146c7
- **48.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:968; refs: 93d23558a899487884e6d9b099fa4888
- **48.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:968; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 8ba3062eea61485d948c4971e4e0ce14
- **48.54s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 47c57c6a7c014384926f1695bad76d40
- **48.60s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:968; valid=true; value=20260.0; refs: f7b9402129314eeb86f1eae6e5fc850b
- **48.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:968; valid=true; value=1.0; refs: 55163f07c69a4a87917b1fed715e138e
- **48.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:972; refs: 42bda5390a044b528ab0fbf7e5d59694
- **48.60s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:972; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 1df5b7dbdcee4a249a89b1ce50d8e707
- **48.80s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:972; valid=true; value=20260.0; refs: d6b06e2e7a944e63ae1a0416b4dff879
- **48.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:972; valid=true; value=1.0; refs: 2336f5315d284902947a25827aa2784c
- **48.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:976; behavior="follow target:pink flower:primary:entity:8d629630fe:pink flower:4"; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; target_id="entity:8d629630fe:pink_flower:4"; visual=inappropriate; refs: 4afd315683cd474ab7b9cc5bf2da17c1
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:976; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=inappropriate; repeated 2 times through 49.0s; refs: 10c9c3be94c945879d9ac0bac4bd3af1, 524be3cfcbc1442187b05a497836dc70
- **48.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:976; refs: fac67f47e0c947fc961b270b19894676
- **48.80s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:976; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 977fb6dc831b4891b287dae1cfc367a7
- **48.81s | G2** Entity state changed: resource moved; state="moved"; refs: 2082907251f740dfac1eec5e12642daf
- **48.81s | G2** Entity state changed: resource moved; state="moved"; refs: 581bbeb57e8c4affa27d0790f60153aa
- **48.81s | G2** Entity state changed: player moved; state="moved"; refs: feae7775b8b043719ec636e84374b008
- **49.00s | G4** Physical input dispatched: ArrowUp; action={"_behavior_expected_effect": "complete Descend through the turn-based dungeon by gathering nutrients from flowers and b; refs: 39e46804b135418a80934b7ad2d3bc57
- **49.00s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:976; valid=true; value=20260.0; refs: 81647a6daf214bc3a60ccc0cb8e1a0e4
- **49.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:976; valid=true; value=1.0; refs: 50919ba8443649178ac19aa69952da14
- **49.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:980; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 7f5e76c98b704ca69216662ac718cb68
- **49.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:980; expected_effect="follow target:pink flower:primary:entity:8d629630fe:pink flower:4"; refs: d7b0226754df46b59c840a219a1be607
- **49.00s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:980; refs: e898a392241945f593b93979d7212107
- **49.07s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 49.60822678892873s; refs: 048ccaf24d7340f38d78b196caa9e52c, d20ccaee5ba846e7b6581a17b7f9a2a4
- **49.20s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:980; valid=true; value=20260.0; refs: cc9b04857a134dc395c636713bd58c5d
- **49.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: 262e3a3488fb4a5bb9e8c43fd00f5523
- **49.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:984; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: b71ae25702ef46c4bfe0000add2245ef
- **49.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:984; expected_effect="produce the documented effect of ArrowUp"; refs: 23f6a39d34ba40bfa016f67f97651ea5
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:984; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 22 times through 53.4s; refs: ede64bc10c8349e48fc28c4c62d879fa, e6df9dcd781d4b038a0d67f151d2bc5c, c410874a77aa4e5ca883a697ebf3926e, +19 trace refs
- **49.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:984; refs: a7207b2d370147898364d7e5f381fa7c
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: d818271ccd594d6bbe2f62e58beab073
- **49.35s | G2** Entity state changed: resource moved; state="moved"; refs: 8bb065de61104b29907fe7c76dfce5d0
- **49.35s | G2** Entity state changed: resource missing; state="missing"; refs: 408c5defcf9848328d0e833e9de1fc5d
- **49.40s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:984; valid=true; value=20260.0; refs: 91ae76e6a4434b2cb57a00fdc1409457
- **49.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: fdcde087a0ae4e37920fd2483ac28a88
- **49.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:988; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: eb40e963c25a471cade9aba04e225430
- **49.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:988; refs: a72a94b52cce4d55bd0699589fafdf5b
- **49.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:988; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: b3c1d78efc0f4849b5b22f31202a4cc7
- **49.60s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:988; valid=true; value=20260.0; refs: 67508f3954ec407fa1bb25370c89b0fd
- **49.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: bd3081db69be4cfda49e5b8a7aad77db
- **49.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:992; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 15 times through 52.4s; refs: 12340a84dbc54a309d52b7fcdefd0be7, 61d0443b14b14d41a275f31dd05a4dd3, 57126b0ff4924e3faa429ddcccb9206f, +12 trace refs
- **49.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:992; expected_effect="produce the documented effect of ArrowUp"; repeated 8 times through 52.4s; refs: 6388dc9f3ef1478f92d856655e3ac8fc, a270064ff85b4f508370ad0b0fc38802, 487341320ffc4e0ab8cb780c5f397ff4, +5 trace refs
- **49.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:992; refs: 6514ea0128394b0abf3b8aa0b9f4659a
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: c16efbeb73164646b17de55c0eb42d29
- **49.80s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:992; valid=true; value=20260.0; refs: a3078823f4b94c7ab2ffd493af9c19d7
- **49.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:992; valid=true; value=1.0; refs: a0082254b06d4a3d9d61f80540a48c5d
- **49.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:996; refs: f485bb4584ad4c1090970231aa36efc3
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 058cfee3dc5c4b7bade5466abd38cd38
- **49.88s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 50.412954998901114s; refs: 56f5a8320fb94e8e84fc924ceeba361d, cbb7ccee63b14d2b881ccda6d8719ad3
- **50.00s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:996; valid=true; value=20260.0; refs: cb7f8aabfafc478da770ec6b22a231d3
- **50.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: 37ba36ed0ebc4145971bf6d1b73b134f
- **50.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1000; refs: 1e8a2154ed054c6f97dd2ae1b5172697
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 74bdd243a2754d898b8dce83c0a5debc
- **50.13s | G2** Entity state changed: resource missing; state="missing"; refs: a5ec85624bb24416b8984543be48b187
- **50.20s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1000; valid=true; value=20260.0; refs: 4bdac6a0f0d944dcbc4dde215d30d976
- **50.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: ed5e58ef918a44e28706ae39530b1c9f
- **50.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1004; refs: 9d772694ddc0491c9bdf497628803541
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6afe30b1b9414e77a9eb7438968f5d47
- **50.40s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1004; valid=true; value=20260.0; refs: 36ce68b195174d2a87239cb54462b8a4
- **50.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1004; valid=true; value=1.0; refs: 35031b6eaea04e45af843526581f4824
- **50.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1008; refs: 65e3390f38a145149ef5ae6ed4960808
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5bf5991561bd47eaa9f907d5f26f0041
- **50.60s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1008; valid=true; value=20260.0; refs: a6f175fbfb584fad952262f67bad6f9c
- **50.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: 39551e277dfa4c22a12f2983867a4d6f
- **50.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1012; refs: bf160d7a31b04032951ef297d730f4e7
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4517dbf26c8e42b5b725a9a113dea703
- **50.70s | G2** Entity state changed: player moved; state="moved"; refs: b883f0998af949d4ae413add65c39049
- **50.80s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1012; valid=true; value=20260.0; refs: 453dbadabec34293bd97ef3bfce557e1
- **50.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: 2ef7730b8dbe4e24af478b2bcc09948e
- **50.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1016; refs: 948834c25ab342529ebff637bb1434ed
- **50.98s | G2** Entity state changed: player moved; state="moved"; refs: 2c4dc1540a844b479ed2783a36322737
- **51.00s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1016; valid=true; value=20260.0; refs: 9c0b049cc4f345c49d8c68a53cc23641
- **51.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1016; valid=true; value=1.0; refs: daa06384cfc347c68fc6746eb74be764
- **51.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1020; refs: 19594377cf794f7ea9556a755877695e
- **51.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1020; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: a1f1935eb8b14beabbfc8addc305b792
- **51.20s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1020; valid=true; value=20260.0; refs: 048b473ed01340e5a0b18b4d006e2b5c
- **51.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: 49223db40e8648f89241243f07547b2b
- **51.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1024; refs: 0834761006dd4aa8b3ea9ca8da5dda9b
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 3217f2a94ecb4e02adbd5da42141833b
- **51.25s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 2b53dd68d9ce4496a33bad1f2a269291
- **51.25s | G2** Entity state changed: resource moved; state="moved"; refs: b5c1ea747f344a52821e54facb6dbc1a
- **51.40s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1024; valid=true; value=20260.0; refs: 27be8f3964b849f4a259282ba050eef4
- **51.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: 0b1d28dc4fc04c9a951ff0bd2f2b7522
- **51.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1028; refs: 236bc2ef2a144d259724db2ddf010765
- **51.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1028; player_track_id="entity:5629c7cbad:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 21cca13380a94dfe9b154071725e6b1e
- **51.52s | G2** Entity state changed: player moved; state="moved"; refs: d8b601eb66494429957941589a616bc8
- **51.60s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1028; valid=true; value=20260.0; refs: 208b5246b8254cbfa7115ee111d7b8c4
- **51.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1028; valid=true; value=1.0; refs: 6fa4a6fd56cf403c81827cf3fae8469c
- **51.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1032; refs: 4debd0c07a73496cb05239aa42219793
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 1d4e203ffd4645f5aea177e6022fcf3f
- **51.80s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1032; valid=true; value=20260.0; refs: 72cb0c1200294d5b8f7211398f1f3369
- **51.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1032; valid=true; value=1.0; refs: f906ec27fcf144c380a303d6fe9252ed
- **51.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1036; refs: 22e4cf2dfa4842c889c4b1152ddfbc83
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 81955801136f4e67b7c88df1d28917c6
- **52.00s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1036; valid=true; value=20260.0; refs: 0fe637c4dede4f8c9f894b258aa8a544
- **52.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1036; valid=true; value=1.0; refs: 48f98cc00b5b4b3c8bfd0c3e1f12a1b7
- **52.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1040; refs: 0df1140b3d4b426fb3ddadb5dae94d84
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: c2b8960ef47847e5833594aa925792af
- **52.09s | G2** Entity state changed: player missing; state="missing"; refs: 43452062f2f2403cb9d65b2e35543d35
- **52.20s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1040; valid=true; value=20260.0; refs: 24cc70a433b045abb0aafe94962812cd
- **52.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1040; valid=true; value=1.0; refs: ce18f0df23424e47a83affd75c96679f
- **52.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1044; refs: a31ef285cc3b48e99e027fee838b9b89
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 2b9324a1e4a741bc9c0b9b504cc523c2
- **52.36s | G2** Entity state changed: resource moved; state="moved"; refs: 4c9ce5375e09455cbf67bcb4af67c390
- **52.36s | G2** Entity state changed: resource moved; state="moved"; refs: 12b88d548b9644fe8c4704863e5386f0
- **52.40s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1044; valid=true; value=20260.0; refs: 5869af2f4441483ca3b608f3505d8310
- **52.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1044; valid=true; value=1.0; refs: 71e7f4581b224a2a967c57135c1910ee
- **52.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1048; refs: c1be75327eb044cba539ca9262236a20
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 5ac798394f2e4500b41dc85c158978df
- **52.60s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1048; valid=true; value=20260.0; refs: b9461ad89c6f4fe495cbe735cb0dca71
- **52.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1048; valid=true; value=1.0; refs: 15df5239a20f4806b4f5bb27fbbafc66
- **52.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1052; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 5 times through 53.4s; refs: bd47d1ccdcff4f5fbc96903acd8141c8, e3043eac585449ab918d0215e4880d7b, 9d09f7a87fe547f59b7fe2722b81f9a1, +2 trace refs
- **52.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1052; expected_effect="produce the documented effect of ArrowUp"; refs: c04f46f68d0e472da9fc65b74e508772
- **52.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1052; refs: 51694bf5c3b846888c63a88b022c5910
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: cd395caccd0e4526a1970b963fc3cbf4
- **52.62s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 0310b1852b624048a450c16ea6e1cf73
- **52.80s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1052; valid=true; value=20260.0; refs: e63dc85299754ae5af74f75dc59b08b0
- **52.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1052; valid=true; value=1.0; refs: 7bb7f342abc840f9af364f84deb60fc7
- **52.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1056; refs: 9a7ae111a1bb4638929fa94b50c174da
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: b663ab5f12b446f2a6d93dd278e3fe43
- **53.00s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1056; valid=true; value=20260.0; refs: 8faaa2f5319447e88688a014cb70c7ce
- **53.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1056; valid=true; value=1.0; refs: c81f5799467e4b9c8f25152cdbbbb253
- **53.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1060; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 53.4s; refs: 16ca2599f30441edb0b869a4fac03111, 6e72710badb240c4b00fd0d2c69c3a3f
- **53.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1060; refs: e1669210847043c9ad27b03654fb478c
- **53.20s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1060; valid=true; value=20260.0; refs: 3fa9f886fa294f52841a0f763e3ca360
- **53.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1060; valid=true; value=1.0; refs: 10e738409ba34da69e4a628e9a39665f
- **53.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1064; refs: 45618da2c150452f8e2a1811f57eb31f
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 3865061513914322b052c74252bc3472
- **53.40s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1064; valid=true; value=20260.0; refs: f7decca6c79c477a82c102e57664b0f5
- **53.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1064; valid=true; value=1.0; refs: b54c167c8609421d850322345a0542e8
- **53.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1068; refs: 11127aad22e847d58c46f0dd74715aed
- **53.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1068; refs: 1a5b15a7308849e08557a0f8c2ebeed4
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a950e1abc8284300954fb27b6cf3ebd4
- **53.60s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1068; valid=true; value=20260.0; refs: e914b8a320264cb78d0e23fb3c556903
- **53.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1068; valid=true; value=1.0; refs: 653d8cdc23244d8cb9662e66ef663302
- **53.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1072; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 54.6s; refs: eb2962aa2b534b2bb3ee45a3f11894c3, 3511224923ce49f39779c34cef70f1a9, f2daa4245d8a4dc084b13fa4abe2e05d, +3 trace refs
- **53.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1072; expected_effect="produce the documented effect of ArrowUp"; refs: cb2359d524ac4dceb05541581c272c54
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1072; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 83ecf78688494aa9a1356fb483b646ae
- **53.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1072; refs: 10700203324244daba894b81017f2b3d
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 47d5af7fb07348749f853b8b40d1d5b8
- **53.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: c9b60a9784cd4685b0ced23e81c78b39
- **53.80s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1072; valid=true; value=20260.0; refs: 9c70b8a8b22c46cf931b6558199198b7
- **53.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1072; valid=true; value=1.0; refs: f306993e3eca4531b0d563c9fe7f3f0f
- **53.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:1076; state="success"; refs: 50a3731544994cb4a807848b3117a169
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1076; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 442de3f0ef1d4d35b17d6be28ed10ef8
- **53.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1076; refs: 490396c3497849eb92db2d858b563a4a
- **54.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: cd51da2de5804f8c89dbbfa5c45bca46
- **54.00s | G5** reward.measurement_skipped: floor_level; obs=gga-1:blarglike:1080; reason="lifecycle_epoch_or_applicability_changed"; refs: fd8a5669addf46a6bcc59f1968018061
- **54.00s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1080; reason="lifecycle_epoch_or_applicability_changed"; refs: 60ab738277cd44ee83086fa17fd07112
- **54.00s | G5** reward.measurement_skipped: floor_level; obs=gga-1:blarglike:1080; reason="lifecycle_state_not_applicable:success"; refs: 5a29f8e0e953435f9d64d5ef79490a07
- **54.00s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1080; reason="lifecycle_state_not_applicable:success"; refs: 6d52613502a04bc68d0d2e70866dcd62
- **54.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1080; expected_effect="produce the documented effect of ArrowDown"; refs: 03871224f6164911afce8094ab16492f
- **54.00s | G2** Lifecycle success; obs=gga-1:blarglike:1080; state="success"; refs: 21f0e9d661164e8381520a5ea036ea92
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1080; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 54.8s; refs: 94bf5c7c68c34a40b0d2028131769bf4, 82a5574931a24883b9226df9777efeb3, 03254836fc9a41eb94cd8836dc18b85e, +2 trace refs
- **54.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1080; refs: 9049f8b2cefb4b4da21e23a84ef26724
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1ad1976963b4450bb3451b89296c4d70
- **54.20s | G2** Lifecycle success; obs=gga-1:blarglike:1084; state="success"; refs: 41c1ab7ea6ea45189fec55ed3dd9af9b
- **54.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1084; refs: a9410eee05e4459c968fb78f6023a0e1
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 16becab2d5594f779c011656966ca8cf
- **54.40s | G2** Lifecycle success; obs=gga-1:blarglike:1088; state="success"; refs: ce2f136791164cac99a310a6958ec8c8
- **54.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1088; refs: c3dac40af5cc4af88d77794b0d78ff7f
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8211cfd27e4f40e1a6083560b7854e66
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; repeated 2 times through 54.8s; refs: c7b09c4f5eb24558b88058b328f17d1d, a1ccef74fa4f49f4bf4e204a4a8c0af1
- **54.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1092; refs: 80d6ad129c3b454db0ac524474f9f2b4
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 507d33661f2340d2aacdc6a8bdd4c592
- **54.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1096; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 19 times through 58.4s; refs: 720b658c4b1b49c2a3696a42cb4da52e, a3ef3ac002ba45e4995aecfc77f4422d, 76615f0c9b2f46dd82fda066b4e4378b, +16 trace refs
- **54.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1096; expected_effect="produce the documented effect of ArrowDown"; refs: e2704dcd793f439d95d12072cb625567
- **54.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1096; refs: 0baf2f391e8f405e9fcd10d19c37ad88
- **54.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11608, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1096; player_track_id="cpu-provisional:gga-1:blarglike:11608"; player_identity_confidence=0.0; entities=[]; refs: 1bbf31589df84fe8b7d8e47d5f99c1ab
- **55.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1100; state="uncertain"; refs: af8cfabe7f094462a38c0f1bd67767b3
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1100; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 58.4s; refs: c9dbeff0a3044b7b837dfc8c29bd4f5c, 6f18308b4ad1429e81f79f0986521922, 6d3788369fe74ede9a7650e8cf3d9604, +15 trace refs
- **55.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1100; refs: 6b3a80ec739541099cb0e754491c931f
- **55.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11608, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1100; player_track_id="cpu-provisional:gga-1:blarglike:11608"; player_identity_confidence=0.0; entities=[]; refs: c342e3f145db48e48f01476fb96c61dc
- **55.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b27b33548a6d4ef48b2ae6fa23e8b2d5
- **55.20s | G5** reward.measurement_skipped: floor_level; obs=gga-1:blarglike:1104; reason="lifecycle_state_not_applicable:uncertain"; refs: 802e2d16eeda4a519922c9b13b12f9d6
- **55.20s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1104; reason="lifecycle_state_not_applicable:uncertain"; refs: a6ce61564ac14a6f822178aa20fa717a
- **55.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1104; state="uncertain"; refs: 8268155b4ff744099b4c33aca461bdce
- **55.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1104; refs: ceea36a57a924677afc3b0fe9bfbfb27
- **55.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1104; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b78bf8c7d34b460cb38bad50d162b691
- **55.21s | G2** Entity state changed: player missing; state="missing"; refs: fb77de3e2f04419eb139a7406c781469
- **55.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1108; expected_effect="produce the documented effect of ArrowLeft"; repeated 8 times through 58.2s; refs: a2974d277b5c49df96a48f8644f5f7c7, 01dfc9ddcacb40bdafd304375fb15dce, c4263ff50ed44b8a86ce51d10519bafd, +5 trace refs
- **55.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1108; state="uncertain"; refs: 447a2aef2a904c1c948e94c1eb0625c5
- **55.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1108; refs: abce4e23c9cd4f3e92048c9ea8213d97
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a414a6c66d844588bb3bf0837159d0ff
- **55.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1112; state="uncertain"; refs: 9ee241df02994235abba39ed1e02bf17
- **55.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1112; refs: e04b257c31234e3d83cf5d763eec645c
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 3d265a3d0fe9433da62b6a3a0bf370b3
- **55.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1116; state="uncertain"; refs: bab534a89a5a4907a43d4e875dc3fcb7
- **55.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1116; refs: 9b8f3c9b1bac4cff913d1fa829089fe5
- **55.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1116; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: d482594920454e479bd90a83ea57bd31
- **56.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1120; state="uncertain"; refs: 822b14e7421b461aa487c07660c7e116
- **56.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1120; refs: 191230e9cdc142869d1b204fe399a477
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2abfa7902a3848b795b427d58fe87469
- **56.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1124; state="uncertain"; repeated 11 times through 58.2s; refs: 43a0af20b88a4d18b63a9e02bdce349e, 10a49e003c7b4af7997c545cff3d5e6e, a6359e3ff2ff40b3a838ffe442448e78, +8 trace refs
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: 87c48c6152ab4cacad5bc4bc37ee5c18
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6fb8ba92c49542879018d89a32f482a0
- **56.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1128; refs: 8873495010eb494f9351407fe8de420b
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 174b323939a14b278813e20e8f270a39
- **56.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1132; refs: 9286192dff1f4295b45ae007ee31ee26
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 85f1ce7014334a23bc373db019dda936
- **56.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1136; refs: 1bcfc93b4936482094b0bc12f4598cfc
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c6de3a31a4ad484397511a34574e219e
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: da21dc89c6fa4803aa6506e9babf53e4
- **57.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 71661cf9c78c436aa9f4b3eb6fcd742f
- **57.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1144; refs: 21c2a92c6ec74bb2b98e1d4b52d33ce9
- **57.20s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1144; player_track_id="entity:5629c7cbad:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 5060e5bbaf074bb58bd694f25531f557
- **57.21s | G2** Entity state changed: player reacquired; state="reacquired"; refs: a7a62c3388f24160bfd415a9c72abdd4
- **57.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1148; refs: 5e905cd85df746e0a527dc8b7fb3ded1
- **57.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:2, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1148; player_track_id="entity:5629c7cbad:yellow_robot:2"; player_identity_confidence=0.88; entities=[]; refs: c77268bcb8314ecb9aa64f8bf9f8f9da
- **57.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1152; refs: 5cca2fb23ec94742afa32f96e1bd4e1d
- **57.60s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:2, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1152; player_track_id="entity:5629c7cbad:yellow_robot:2"; player_identity_confidence=0.9; entities=[]; refs: 465f8674345c4ab6bac0536a4243ae42
- **57.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1156; refs: 8b1157c0eef945e3aeb0e492321749c5
- **57.80s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:2, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1156; player_track_id="entity:5629c7cbad:yellow_robot:2"; player_identity_confidence=0.9; entities=[]; refs: 5e2e797ebe354eda9831c2417cdaa35c
- **58.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1160; refs: dbf64c3353524f7a89cc40e189b73573
- **58.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:2, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1160; player_track_id="entity:5629c7cbad:yellow_robot:2"; player_identity_confidence=0.9; entities=[]; refs: f3d4fcf20b6441b3a96a9a6033d095f3
- **58.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1164; refs: 7a0acb2ebfa04528987082b21d03121e
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: afddbbb37d714441b6180b8c9406a4e3
- **58.31s | G2** Entity state changed: player missing; state="missing"; refs: 9a9b8f23871647b281342b8c3ffcc166
- **58.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1168; state="active"; refs: 8ee7f15ab7ee4e10bb56b6f3bc7cbc4c
- **58.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1168; refs: 9e10f693c2e14139bea886e59781fde0
- **58.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1168; refs: 44a1ca52b37f4feb810dd6e8e9c01db9
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a4f9851e2b9447a2b8fe9c967973b0b5
- **58.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1172; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 7 times through 59.8s; refs: 30c935a3a53840789ea6ffb774f71dc4, 6746631aaec042ac800552ea91f4dbd2, 2a8a080f84c141bea1a1e3c56394ad42, +4 trace refs
- **58.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1172; expected_effect="produce the documented effect of ArrowLeft"; refs: bbbf8002e2f44116b7226345f92695ee
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1172; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 59.8s; refs: d9007956861a4f349994fd805edee4b7, 928c5fccd3884f358829a9bae9519809, 6fbac4646046474c87cfc3255e0b923f, +4 trace refs
- **58.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1172; refs: d0cfa8f30e304b96b3825a0d1caf8f87
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8d1a501e485a4a95b0f6c0d1f256178f
- **58.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 78a2517d0bf04487ad694a5d74e27199
- **58.80s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1172; valid=true; value=20260.0; refs: e10c93c4d2a04028ad30f8e3f642f541
- **58.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: 094e2a4dd05f44e383b41b7800daca28
- **58.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1176; refs: 0da7e5b90d1a402ab351c6b4d84d5f4c
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e38e5050860b4ec28ae7e8740dba51c7
- **59.00s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1176; valid=true; value=20260.0; refs: 816d63ea56b94ff48cf3298c9257105a
- **59.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 60daa28023454801999337e05158a748
- **59.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1180; expected_effect="produce the documented effect of ArrowDown"; repeated 3 times through 59.8s; refs: 51a32618f3e0445eb8da2824f33118be, 6be9ca9ee0a54ac29ff0729d647adfa3, b7dbb787e6204de8bf525cbd6387c282
- **59.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1180; refs: e88acae554804fd4b029807da8f77624
- **59.00s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:2, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1180; player_track_id="entity:5629c7cbad:yellow_robot:2"; player_identity_confidence=0.9; entities=[]; refs: d0fa21005f604629910515c384761599
- **59.12s | G2** Entity state changed: player reacquired; state="reacquired"; refs: f0915acc15f545a6861afc31f884aace
- **59.20s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1180; valid=true; value=20260.0; refs: c0189902bd7842cb9f421cebf2185916
- **59.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: ae149015b79e418d81f5394562340c20
- **59.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1184; refs: e60d47059c174961a9d128d32801db49
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0a1968ccefd54e2480582c15af1bead7
- **59.40s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1184; valid=true; value=20260.0; refs: 07acd803d2064b9d85a6b233de06c11b
- **59.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 6a3583d0989240a8913f95611b8a4327
- **59.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1188; refs: 025f8820cc894d0ba4986ac3f0a26080
- **59.40s | G2** Spatial snapshot changed: player=entity:5629c7cbad:yellow_robot:2, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1188; player_track_id="entity:5629c7cbad:yellow_robot:2"; player_identity_confidence=0.9; entities=[]; refs: 52e4c799c0db478a9b041f0756accad3
- **59.60s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1188; valid=true; value=20260.0; refs: 1dbf0039ed2d4edf99a7a7f2e2363c1e
- **59.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: aa87b3b559dd47af982486d7bbaa524e
- **59.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1192; refs: 0fe2b5ceebfb45b483806824ea29c144
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: ac3f55474ebd4728b4454c8b192617bd
- **59.80s | G5** reward.indicator_measurement: floor_level; obs=gga-1:blarglike:1192; valid=true; value=20260.0; refs: 5f22dc08936d43a59f1a8a24737a950d
- **59.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 4acaaeb87fec446682037bafcce1aedf
- **59.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1196; refs: d3a03f6cb18445fab502ac3bfc09880b
- **60.22s | G2** Entity state changed: player missing; state="missing"; refs: df37538bf7c34a3f95b9c1fc3aa5ce11
- **61.28s | G2** Entity state changed: resource appeared; state="appeared"; refs: a43ef178368a43c0b3b3deac31d3c904
- **61.28s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: b409f9679e374595a33d06ba026d4e51
- **61.28s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 62.11110956093762s; refs: 6f4cc4d66fa14a408c607fdb870581bc, 2802b830d6ef46a9ac2b2c7cce73367d
- **61.28s | G2** Entity state changed: resource missing; state="missing"; refs: cee40cbba80f4b96ba2c9b5dd9b0cbe0
- **61.84s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 6b1d1347fa8e4de7b1cae06ac9c9a50e
- **62.11s | G2** Entity state changed: resource moved; state="moved"; refs: 7d7558fe2a5e4f70bf69c042d87d83b2
- **62.11s | G2** Entity state changed: resource missing; state="missing"; refs: 2c1de16f89284b01a10b3241dbba83e5
- **62.11s | G2** Entity state changed: player moved; state="moved"; refs: 7779f3f13e9b48c39db86970a9cb0448
- **62.38s | G2** Entity state changed: player missing; state="missing"; refs: 18d0360f7a69483fb68879223b711543
- **62.38s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 62360f80e53e486ab48054981a377c8b
- **62.38s | G2** Entity state changed: resource moved; state="moved"; refs: 6fa32895142f479ab0e2c1faedd08e4f
- **62.38s | G2** Entity state changed: resource moved; state="moved"; refs: 455f8e0bce074ee491e1ba6af947f6dc
- **62.95s | G2** Entity state changed: resource moved; state="moved"; refs: 3dd35903883a4dd68c63ce16a3383358
- **62.95s | G2** Entity state changed: resource moved; state="moved"; refs: 60c7745cc68a4f469f75b5e306769500
- **62.95s | G2** Entity state changed: resource moved; state="moved"; refs: 328f67dfa4f24f1f8b265322e4302374
- **63.49s | G2** Entity state changed: resource moved; state="moved"; repeated 3 times through 64.33789387298748s; refs: b624321bd02d4a18b4802585ebef86e4, 71e428996ffa455c9f2f724b57b81d95, 70c2b30b446044a180afa171244ce210
- **63.49s | G2** Entity state changed: resource missing; state="missing"; refs: ea1d67895b9f45fcb9409fbf7d032f64
- **63.49s | G2** Entity state changed: resource missing; state="missing"; refs: 8c196d1c93c94f81aa0401fc10dc2a16
- **63.77s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 59bc9471b7bc4c06a4fd8e70be17ee41
- **64.07s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a717b8380c6f467d970c3016c9827644
- **64.07s | G2** Entity state changed: resource appeared; state="appeared"; refs: 805e7282a05e41cca9e4ce350a8da149
- **64.07s | G2** Entity state changed: player moved; state="moved"; refs: 314432e2e859487d85bd7876737c0e34
- **64.34s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 49657bef4b4c4088b42a012614395b27
- **64.34s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 03ff9f7d7060440b8e6a589934d8ce3e
- **64.34s | G2** Entity state changed: resource missing; state="missing"; refs: 164500165edf444cbfda907ec06ebaa7
- **64.34s | G2** Entity state changed: resource missing; state="missing"; refs: fb88c1f37b2a44beb52abfcf3d3eb4fd
- **64.61s | G2** Entity state changed: player moved; state="moved"; refs: 3fdb667bbf524b9fabc1d540480ff6fb
- **64.88s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 062f4e2d375243bf8332c9d277d1cc59
- **64.88s | G2** Entity state changed: resource moved; state="moved"; refs: b6881bb53ef34e468722f26157ed6a54
- **64.88s | G2** Entity state changed: resource missing; state="missing"; refs: 400573c0f7ce489eb2bc3294167fea44
- **64.88s | G2** Entity state changed: resource missing; state="missing"; refs: f008f42fec3d474aba6863916b7334ba
- **65.42s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a77d08734a524493937f038cd8210e95
- **65.42s | G2** Entity state changed: resource missing; state="missing"; refs: 9cd61fded1af4013b5bc3fff7c27c452
- **65.42s | G2** Entity state changed: resource missing; state="missing"; refs: 2b009d1b3d5a4a859c06ad7420ade0b7
- **66.00s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 66.87968558690045s; refs: baec16d7db69400abe0ef4b79ec4a496, bd5bf2da15074e7bb1faef6f28452a25
- **66.00s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 155f2c5e1e004dd5a2939e4b6f07b089
- **66.00s | G2** Entity state changed: resource moved; state="moved"; refs: 7531ca1ee6a84b61a194baefbb1ca51e
- **66.88s | G2** Entity state changed: resource missing; state="missing"; refs: 939cf610fcb043c2865127845d97d934
- **67.66s | G2** Entity state changed: resource moved; state="moved"; refs: b0fdce7473bf4673a559a23df2068454
- **67.66s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2897e375574146d8aabceff353dd9e18
- **67.66s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 126a9d1b454f4292adc22ceaf97ae43f
- **68.23s | G2** Entity state changed: resource missing; state="missing"; refs: e4e0f6cf41014b0880887a591942a4ed
- **68.23s | G2** Entity state changed: resource missing; state="missing"; refs: 19dce3dbc2ed4bdc9aa1ebdfe2ebab5f
- **68.23s | G2** Entity state changed: resource missing; state="missing"; refs: b67b36774ade47718660cd975ef84269
- **68.80s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0534e108ac20411792c8be00ebdb3138
- **68.80s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 2ab9a849b7ad41ddb16064f1b377d7d9
- **69.08s | G2** Entity state changed: resource moved; state="moved"; refs: 099af13aa03c4b4fab87580cebb6c709
- **69.08s | G2** Entity state changed: resource moved; state="moved"; refs: 8bc379208666470aa6b0e50011221ab3
- **70.43s | G2** Entity state changed: player missing; state="missing"; refs: 5799827a6790497a889571be231146fd
- **70.44s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: cebdb2f33c96465c87ccbac6a8c77d0b
- **71.27s | G2** Entity state changed: resource missing; state="missing"; refs: b52c5eb771d3438b99ea31ae1b255146
- **75.61s | G2** Entity state changed: player appeared; state="appeared"; refs: 831d0a8033a34effa26e8d4b0d172955
- **76.71s | G2** Entity state changed: player missing; state="missing"; refs: 00fed12971844e78a1338f2d4fdea8cd
- **78.08s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 54c089153bc44596975a26af8669ac80
- **78.65s | G2** Entity state changed: player moved; state="moved"; refs: b0ff4d4b8dcf467292d2eacc4be59569
- **78.65s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 11afa59033a74d6c97deecf6b98562ed
- **78.65s | G2** Entity state changed: resource missing; state="missing"; refs: 42849f9c69f34006a4c333d8f7885adf
- **78.65s | G2** Entity state changed: resource missing; state="missing"; refs: c2aab8ce7a974018ada65cb15aeae79e
- **79.20s | G2** Entity state changed: player missing; state="missing"; refs: f26dab0a82db4970be5eca1198b4308f
- **79.20s | G2** Entity state changed: resource appeared; state="appeared"; refs: ea684b9efddb47daa31a5478b30c56f4
- **79.20s | G2** Entity state changed: resource moved; state="moved"; refs: d7209c216a9e488082899e966fdb151b
- **79.20s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 5495ee64565b45d9a0c83c26232925c2
- **79.50s | G2** Entity state changed: resource moved; state="moved"; refs: f1bdef741a1f45288eb31860c551dfa3
- **80.47s | G4** Inputs released during interruption; refs: dd400bdfc04a42e1b3b9be0da835346f

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 8 | 0 | 8 | 0 | 0 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | inappropriate | ineffective | 0.88 | associated | `2ddd6d7e1ad04cab9d1e6bc082d81292` / `gga-1:blarglike:648` | Pre-action view places the robot left of a gap in the wall with open space to its right; selected keys are ArrowLeft+ArrowUp, which point away from visible nearby resources and toward the wall. Post-action frame shows no robot displacement. | behavior.lifecycle candidate_available event de2658b8539e4c889617b4183baa0cce, CPU selection event 2ddd6d7e1ad04cab9d1e6bc082d81292, behavior.lifecycle selected event 4c89116a7a9d409d9e6a7f379015b44a, observation gga-1:blarglike:648, observation gga-1:blarglike:652, execution 5226c2f7e52b4f838f9fc60524b08c7c, episodes/gga-1:blarglike:648/screenshots/frame-000000648.jpg, episodes/gga-1:blarglike:648/screenshots/frame-000000652.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000648.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000652.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.9 | associated | `e48d30d1f4664d52bddc2cd38485bdd8` / `gga-1:blarglike:656` | The selected action is ArrowDown, though the visible battery lies up and to the right of the robot. The post-action frame shows no movement. | behavior.lifecycle candidate_available event ccc002fc37634fc387ef48a021417a84, CPU selection event e48d30d1f4664d52bddc2cd38485bdd8, behavior.lifecycle selected event not separately identified in supplied window, observation gga-1:blarglike:656, observation gga-1:blarglike:660, execution 4d8f15aad50c426babb479fb6a1c54e3, episodes/gga-1:blarglike:656/screenshots/frame-000000656.jpg, episodes/gga-1:blarglike:656/screenshots/frame-000000660.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000656.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000660.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.9 | associated | `d6e42281c59e458eaf4d37c1a806c1bf` / `gga-1:blarglike:688` | ArrowRight is directionally toward the visible flower, but the robot does not move in the post-action frame; the sample therefore shows ineffective execution despite an appropriate direction. | behavior.lifecycle candidate_available event 2c919851d2754153b5c8ad990a54c9ab, CPU selection event d6e42281c59e458eaf4d37c1a806c1bf, behavior.lifecycle selected event not separately identified in supplied window, observation gga-1:blarglike:688, observation gga-1:blarglike:692, execution 30ecaeab723247de9e82def69562faa1, episodes/gga-1:blarglike:688/screenshots/frame-000000688.jpg, episodes/gga-1:blarglike:688/screenshots/frame-000000692.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000688.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000692.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.88 | associated | `6cc20c64790e4956bed72ab1fcccb0e0` / `gga-1:blarglike:696` | ArrowLeft matches the battery's horizontal direction but omits its lower position; the robot remains stationary in the paired post-action frame. | behavior.lifecycle candidate_available event ba4b5e495d9d4bd9921c50901ca1e789, CPU selection event 6cc20c64790e4956bed72ab1fcccb0e0, behavior.lifecycle selected event 906a0a1351bd450481b5e0155d21af5d, observation gga-1:blarglike:696, observation gga-1:blarglike:700, execution dbe81c3b59ce47248673a23bb5b7a8c2, episodes/gga-1:blarglike:696/screenshots/frame-000000696.jpg, episodes/gga-1:blarglike:696/screenshots/frame-000000700.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000696.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000700.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.72 | associated | `49901f4a142e4d39a5c85c7603054571` / `gga-1:blarglike:716` | The selected combined right/up movement does not visibly move the player toward the nearby flowers in the paired frames. | 49901f4a142e4d39a5c85c7603054571, 57abf0444c0844ef9248a63cac4bd9ad, execution 89ad94404ab648af83ab0d3a3e22a7d6, observation gga-1:blarglike:712, observation gga-1:blarglike:716, episodes/gga-1:blarglike:648/screenshots/frame-000000712.jpg, episodes/gga-1:blarglike:648/screenshots/frame-000000716.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000712.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000716.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.89 | associated | `7b64f60cf45c474db14e1c8567c68287` / `gga-1:blarglike:776` | The selected ArrowLeft+ArrowDown points into the adjacent lower-left wall from the robot's visible position. The robot does not move in the post-action image. | CPU selection event 7b64f60cf45c474db14e1c8567c68287, behavior.lifecycle selected event 3296ed8d5cec440989070d713fa34552, learning.action_trial event 2ffe75e274144f649adb0646091fe5a3, observation gga-1:blarglike:776, observation gga-1:blarglike:780, execution b809226737df49198dd7624256ffde2d, episodes/gga-1:blarglike:776/screenshots/frame-000000776.jpg, episodes/gga-1:blarglike:776/screenshots/frame-000000780.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000776.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000780.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.92 | associated | `15275bc3f6a5430985f6038680e94ff6` / `gga-1:blarglike:804` | The selected ArrowLeft+ArrowDown points into the wall bordering the player's lower-left side. The paired post-action image shows no movement. | CPU selection event 15275bc3f6a5430985f6038680e94ff6, behavior.lifecycle selected event 45856ca05f1344f6b3c8f8f245bbe34a, observation gga-1:blarglike:804, observation gga-1:blarglike:808, execution 10b46cb135514d1d9d47e65e556c9178, episodes/gga-1:blarglike:804/screenshots/frame-000000804.jpg, episodes/gga-1:blarglike:804/screenshots/frame-000000808.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000804.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000808.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.9 | associated | `4afd315683cd474ab7b9cc5bf2da17c1` / `gga-1:blarglike:976` | The selected action is ArrowUp, while the visible target is far left and the robot remains stationary in the post-action frame. | behavior.lifecycle candidate_available event f724d38d28d0419389b9e15574b867b5, CPU selection event 4afd315683cd474ab7b9cc5bf2da17c1, behavior.lifecycle selected event 173437897f184eb0aeb6d052319cec59, observation gga-1:blarglike:976, observation gga-1:blarglike:980, execution 277a7437aca14dc2bcf68948f38e9887, episodes/gga-1:blarglike:976/screenshots/frame-000000976.jpg, episodes/gga-1:blarglike:976/screenshots/frame-000000980.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000976.jpg, episodes/20261209_0716_r01_01_blarglike_blarglike/screenshots/frame-000000980.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 0, "failed": 0, "incomplete": 1, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 1, "timed_out": 0}

Classification freshness: `current`; classification duration: `192.958s`; investigation duration this resume: `362.66s`; cumulative investigation duration: `362.66s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1159.575s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V102-47-01 | complete | complete | 146.607 | 200.0 |  |
| V102-47-03 | incomplete | incomplete | 104.554 | 200.0 |  |
| V102-47-02 | complete | complete | 111.499 | 200.0 |  |

Codex reported 3 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


