# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.36", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 90.02675011288375, "source_observations_complete": true, "updates": 295}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fe07cbcfcd3546eca71b8cc1165ed75d` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a1f150f6095b49ffa4189f706481217d` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5225e1ab2b7642d58306b7706c4b83a0` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6d7edb3e894c4bf6b8186530eb35b40e` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4aad31d9793b4d62890649a5e505c7b8` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1123c82dc84342c89fb9178b6ce2f0dd` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ba2a59b9dde6412ea655831c820d557a` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `83145c995ff84528a453507a7c8b87f2` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `596f6a913aa04a7d8a35db2b6a8fcc8c` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bb19de2f34844f019ad487abbeb117dc` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1309f0e4449b40af8862813f3e5b284d` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `deef09e9059042d6bed0ce6886953b7f` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 10, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 22, "motion_identity_observations": 5, "physical_input_events": 268, "semantic_identity_observations": 17, "spatial_updates": 295}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ea3973c9125649c5bdfe54a578b0d8c2` at `16.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6b00eba41bbe45d2bf5bc7ac4d53dc49` at `29.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f4faad82b4034071861fa49fc89b416f` at `30.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f6b007fc3a734c69a39db2de69f69647` at `30.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9df59f4cef7743bca3764d4cf0b2447f` at `30.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a7378ef51aee4db2ae662c45f5ee5a1a` at `56.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1d4c80e692924823bf4d8ba917c52dbf` at `56.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `acb73cb313294329ba5c804d8ecc3e2c` at `56.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3e26364c48114b399a18bf34055bc93f` at `57.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f28edf4f42c34fb7ace184dbe738aae7` at `57.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `848abcf458c84ba08d8e0750865db554` at `57.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8250283b4add4797853f7e9a39a649c2` at `57.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_2112_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.35"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6049, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [6.4580815229564905, 13.268306305981241, 33.6616606520256, 16.43045557406731]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 5, "rejection_reasons": {"expired": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3294, "prompt_tokens": 91210, "total_tokens": 94504}}, "bytes_written": 21685982, "dropped": 0, "dropped_essential": 0, "events": 5987, "finalized": true, "flush_complete": true, "flush_duration_s": 9.540899191051722e-05, "instrumentation_overhead_s": 1.2679922298993915, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.22044443304184824, "total_instrumentation_overhead_s": 1.2679922298993915, "trace_bytes": 21685982, "trace_writer": {"bytes_written": 21685982, "dropped": 0, "dropped_essential": 0, "events": 5987, "flush_complete": true, "flush_duration_s": 9.540899191051722e-05, "instrumentation_overhead_s": 1.2679922298993915, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.22044443304184824, "total_instrumentation_overhead_s": 1.2679922298993915, "trace_bytes": 21685982, "write_errors": 0, "writer_busy_s": 1.222855218918994, "writer_terminated": true, "written": 5987}, "write_errors": 0, "writer_busy_s": 1.222855218918994, "writer_terminated": true, "written": 5987}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.077085, "p95_s": 0.0901, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 295, "mean_s": 0.01523618070858578, "p95_s": 0.018363880924880505, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.113025, "p95_s": 0.1272, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 1, "trace_errors": 1}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ec714f16899d4c5aa88191b0199a6786` at `18.2s`.

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure or response parsing failure occurred during gameplay.
Value: `{"completed_requests": 4, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 5}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b9e9fe6759b64905a026f2cc5691e915` at `81.02653150702827s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.5979552759090438 s; successful requests 296/296; stage samples 1175.
Value: `{"recommendation_age_s": {"count": 287, "mean": 0.4055108775353085, "p95": 0.5979552759090438}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 287, "mean": 0.4055108775353085, "p95": 0.5979552759090438}, "inference_s": {"count": 296, "mean": 0.1310080651424328, "p95": 0.23082305293064564}, "preprocessing_s": {"count": 296, "mean": 0.04144521722077656, "p95": 0.08357005403377116}, "queue_s": {"count": 296, "mean": 0.07510327917446596, "p95": 0.14699978393036872}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 287, "selected": 2, "visual_view_counts": {}}`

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
Value: `{"blarglike": {"decision_count": 295, "lifecycle_samples": 295, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 268, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 295, "cpu_suppressed_by_lifecycle": 31, "dispatched_actions": 268, "effective_actions": 269, "physical_inputs": 268, "selected_action_decisions": 269, "selected_decisions": 295}}`

### R-13 — Action persistence and cancellation: INSUFFICIENT_EVIDENCE
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: No terminal action execution evidence was available.
Value: `{"cancelled_fraction": null, "execution_states": {}, "terminal_executions": 0}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 14.849381000000001, "p95_s": 33.661661}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 6.825174402096309}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.28282828282828276, "lifecycle_s": 59.4, "observed_s": 16.799999999999997}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 16, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 6.825174402096309}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_2112_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 6.5661617810837924, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.014805153012275696, "provisional_before_first_decision": true, "request_id": "d308317c409c44f0b9bd766996edfa07", "stage_timings_s": {"commit_s": 0.09151043393649161, "eligible_wait_s": 0.0008163510356098413, "inference_s": 6.458082, "request_preparation_s": 0.00021828897297382355, "route_to_request_created_s": 0.0006511720130220056, "scheduling_s": 0.013451292063109577, "validation_s": 0.00044057704508304596}, "validated_objective_delay_s": 6.564633233007044}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 87, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_2112_r01_01_blarglike_blarglike", "guidance_event_id": "d084638ad08c42138c832ad79baa4236", "guidance_request_id": "d308317c409c44f0b9bd766996edfa07", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2112_r01_01_blarglike_blarglike", "guidance_event_id": "f2ba7736fb274016b7a41f1063c47182", "guidance_request_id": "d308317c409c44f0b9bd766996edfa07", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2112_r01_01_blarglike_blarglike", "guidance_event_id": "7a3a7acbd4e1477590b1de5716caeda8", "guidance_request_id": "d308317c409c44f0b9bd766996edfa07", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2112_r01_01_blarglike_blarglike", "guidance_event_id": "045137d0df2c44d3bcad7a36dcbc030b", "guidance_request_id": "d308317c409c44f0b9bd766996edfa07", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2112_r01_01_blarglike_blarglike", "guidance_event_id": "81e875b528714dcbb1a2621ac72202a4", "guidance_request_id": "d308317c409c44f0b9bd766996edfa07", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d084638ad08c42138c832ad79baa4236` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f2ba7736fb274016b7a41f1063c47182` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7a3a7acbd4e1477590b1de5716caeda8` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `045137d0df2c44d3bcad7a36dcbc030b` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `81e875b528714dcbb1a2621ac72202a4` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b19cb4885da842068f596f875edf52c5` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `97195e6d46f64255997d4acf4d4c330d` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8a5dc9e0a5bb4f71a75d5abc9aac01e4` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `87c06bbfcbcb499c91b0d4a9596d007a` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `605e3023df2b45beb37f37f98dc040ed` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5f007c73642947a8baba335036ee7707` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bf1d4e47982f466fab23639040d8039a` at `7.6s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 1}`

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
Value: `{"context_reuses": 0, "events": 355, "malformed": 0, "scene_transitions": 0, "trial_events": 355}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 296 | 219.187 | 0.009254913764527521 / 0.011779455002397299 | 296 / 0 | 264 / 31 | 0 | 0 | 264 / 0 | 268 | 0.23812731148270236 / 0.25944150798022747 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 296 (100.0%) |
| Tactical LLM | 296 | 219.187 | 0.17319777148037935 / 0.30806264700368047 | 296 / 0 | 2 / 285 | 12 | 0 | 0 / 0 | 2 | 0.24084733851486817 / 0.25673516700044274 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 287 (100.0%) |
| Strategic LLM | 5 | 3.702 | 17.45462625 / 33.661661 | 4 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 5 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 268}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 296 | 0.009254913764527521 / 0.011779455002397299 | 296 / 0 | 264 / 31 | 264 / 0 | 268 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 296 (100.0%) |
| Tactical LLM | 296 | 0.17319777148037935 / 0.30806264700368047 | 296 / 0 | 2 / 285 | 0 / 0 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 287 (100.0%) |
| Strategic LLM | 5 | 17.45462625 / 33.661661 | 4 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 5 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/296 | 0.0% | no attributable action-effect or objective-progress evidence (296) |
| Tactical LLM | 0/287 | 0.0% | no attributable action-effect or objective-progress evidence (275); recommendation rejected without an execution outcome (12) |
| Strategic LLM | 0/5 | 0.0% | no accepted, applicable guidance influence record (4); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 146 | 147 / 2 | 129 | 129 | 1.0 | 0 |
| 30.0–60.0 | 149 | 149 / 1 | 139 | 139 | 0.0 | 0 |
| 60.0–81.02676925307605 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `6264088e4296405abe38439577fa7af5` |
| 1.2 | 0 | 0 | 0.0 | 0 | `120d2eea1d534445824c976bca0df6a8` |
| 2.2 | 1 | 1 | 0.0 | 1 | `cb5c428ca03547e8b7d0a11a993060f9` |
| 3.2 | 1 | 1 | 0.0 | 0 | `013c45141dd94465867b8ab9b006a09d` |
| 4.2 | 1 | 1 | 0.0 | 0 | `7d779585dbdd41f59b68d130c96da3f8` |
| 5.2 | 1 | 1 | 0.0 | 0 | `3495335fa1814e2e8e3181717d9776a5` |
| 6.2 | 1 | 1 | 0.0 | 0 | `f51590741406461e90d89c20ce4b059b` |
| 7.2 | 1 | 1 | 0.0 | 0 | `a3a4df4014524d52bdfeb72e332882cc` |
| 8.2 | 1 | 1 | 0.0 | 0 | `3c008ec34b804c929912baabe1eea94a` |
| 9.2 | 1 | 1 | 0.0 | 0 | `eb9e34e9a68a4a1e9208b21e606ad312` |
| 10.2 | 1 | 1 | 0.0 | 0 | `0e10e0fcc0c44d80a5ad85f6e9baa18d` |
| 11.2 | 1 | 1 | 0.0 | 0 | `db1b2d366ae1467dad1353b1bb9bf0aa` |
| 12.2 | 1 | 1 | 0.0 | 0 | `f332ec846eb346c6bd3b40a0d01a4a30` |
| 13.2 | 1 | 1 | 0.0 | 0 | `4b667610694640a59949cc440517674d` |
| 14.2 | 0 | 1 | 0.0 | -1 | `d58f1e59a5d4443eaa9d407fc9d83274` |
| 15.2 | 0 | 1 | 0.0 | 0 | `721c5aa7cc224f1da0b36fd677f687f6` |
| 16.2 | 1 | 1 | 0.0 | 1 | `58585388605a4f2fbc1eed6aeef6be41` |
| 17.2 | 1 | 1 | 0.0 | 0 | `8df83db576eb441c80d4bba4acb6c6b2` |
| 18.2 | 1 | 1 | 0.0 | 0 | `83ff2da65aaa466a92910176fb64a90e` |
| 19.4 | 1 | 1 | 0.0 | 0 | `08aea695a25e43f3b55c3d4ee1115b59` |
| 20.4 | 1 | 1 | 0.0 | 0 | `10e8b77067724b6f9d359d96745124f0` |
| 21.4 | 1 | 1 | 0.0 | 0 | `828bf29bbf34432ea5f2014effffb045` |
| 22.4 | 1 | 1 | 0.0 | 0 | `48c538dee4a8422d8fe0b89d55b639c0` |
| 23.4 | 1 | 1 | 0.0 | 0 | `8145b6f3bee34335ba52cd84842eca64` |
| 24.4 | 1 | 1 | 0.0 | 0 | `84516313658b499eae8e1f47aadceb57` |
| 25.4 | 1 | 1 | 0.0 | 0 | `e6dfcf69f8c74ad4aa4c2a22cdc2484f` |
| 26.4 | 1 | 1 | 0.0 | 0 | `28e96b83f8294c0ea0565c00938c530c` |
| 27.4 | 1 | 1 | 0.0 | 0 | `625508e95d7c44e4ba66735adffc557e` |
| 28.4 | 0 | 1 | 0.0 | -1 | `b5356bd66dfb4feead5cfd6c7930f90e` |
| 29.4 | 1 | 1 | 0.0 | 1 | `41a6ba31493848a1a1566d15f938145c` |
| 30.4 | 1 | 1 | 0.0 | 0 | `6ff40994d7784d3e845b7d5b6d23c187` |
| 31.4 | 1 | 1 | 0.0 | 0 | `c772dc7c953a4f45878d34c31c835d33` |
| 32.4 | 1 | 1 | 0.0 | 0 | `d494d96ce0114f1fbd95302ab0a812d2` |
| 33.4 | 1 | 1 | 0.0 | 0 | `8190a2a8f0c94482bddeeb6c7489cb04` |
| 34.4 | 1 | 1 | 0.0 | 0 | `242e340d53344a92929711e7587675d9` |
| 35.4 | 1 | 1 | 0.0 | 0 | `f76b6bb4989f44909295c5d71ef34964` |
| 36.4 | 1 | 1 | 0.0 | 0 | `b4c3fe0f9e314976b8710bcbadf571bf` |
| 37.4 | 1 | 1 | 0.0 | 0 | `48a1340b286b451b9c7f6e2076e0e996` |
| 38.4 | 1 | 1 | 0.0 | 0 | `a5747fd328cd4266a2599c74b7cc04a6` |
| 39.4 | 1 | 1 | 0.0 | 0 | `9d66d5ab2d314ae9a7d371d18af51c71` |
| 40.4 | 0 | 1 | 0.0 | -1 | `507b789eaaee442d9ca45cbfaee6b3ad` |
| 41.4 | 1 | 1 | 0.0 | 1 | `ea50c16582a74c358ecb4b36d28286ef` |
| 42.4 | 1 | 1 | 0.0 | 0 | `20466a230a314882b0349d98d0705ec3` |
| 43.4 | 1 | 1 | 0.0 | 0 | `ae90f85726c54a79ae684404242808e0` |
| 44.4 | 1 | 1 | 0.0 | 0 | `c2a7a8df87a54be0ad5e2a8275607352` |
| 45.4 | 1 | 1 | 0.0 | 0 | `4a22fcf187444cd0b0355bb0ab1ac104` |
| 46.4 | 1 | 1 | 0.0 | 0 | `62171784f5e8454389fab1f8ad453b88` |
| 47.4 | 1 | 1 | 0.0 | 0 | `147b0c7aca8c4bd9b86a25fddeef67b2` |
| 48.4 | 1 | 1 | 0.0 | 0 | `2122d2a615124d098e84ba2e967ec99d` |
| 49.4 | 1 | 1 | 0.0 | 0 | `71bf938eb6f5403c80586df5d82f4d11` |
| 50.4 | 1 | 1 | 0.0 | 0 | `706ad33bbaba4e099ae3f21283f4e068` |
| 51.4 | 1 | 1 | 0.0 | 0 | `38e83ed908854de0923beaf22a18ad62` |
| 52.4 | 0 | 1 | 0.0 | -1 | `10e630b062194d22b64a619b68de083f` |
| 53.4 | 0 | 1 | 0.0 | 0 | `e2b298a833f44c6bb509f8f4ad42820b` |
| 54.4 | 1 | 1 | 0.0 | 1 | `fd07161dd1a64851bb489c6c6a231bec` |
| 55.4 | 1 | 1 | 0.0 | 0 | `9bb8a61b2cca446f9c49ea6f2f0fe7ca` |
| 56.6 | 1 | 1 | 0.0 | 0 | `c4ea4c36a821493491a4d4e13c4f89e5` |
| 57.6 | 1 | 1 | 0.0 | 0 | `4ec66192c34e41e5ada71770902d594b` |
| 58.6 | 1 | 1 | 0.0 | 0 | `55bd103fd4cf4b53b7796ae021e6f6f6` |
| 59.6 | 1 | 1 | 0.0 | 0 | `6f626855489444249d165f3c3c94e281` |
| 60.0 | 1 | 1 | 0.0 | 0 | `44c1e183eb9b42098e4838eb5fd2812e` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 06a983a25fd24a309af6ae206c53b3ef, e545c78dc8884c639b804754cf5b3482, 300ba267b76e46058691bf43bf51e017, a234af3fb6ac46aa8eaabc859eea5e01, 40f055c714554c21bc8769e3348f3089 / action:88dec47c43791522 | f86d7d831d4a4bbbb68e68086609480d, 6576928e23d2466da16c677f701c8dfc, 899339abf8f24e22be047043ea79e875, d34249fed0ac4af6b53b64bb07fee6b4, a44718fcfee2440cbd31c22156219b25, e57a2e9790034076ba779a7f4eb3c50e, 9973f52ed6e24ae5aeda5f2c349b4d71, 800093c6772d41c4b445e96eaff4d28a, b32f048989d24d5ba89c87156e7cbdf6 |
| repeated_stagnation | ineffective | 0.9 | 06a983a25fd24a309af6ae206c53b3ef, e545c78dc8884c639b804754cf5b3482, 300ba267b76e46058691bf43bf51e017, a234af3fb6ac46aa8eaabc859eea5e01, 40f055c714554c21bc8769e3348f3089 / action:88dec47c43791522 | 6e4b08ab5ec94588b20bae3320f9c94e, 6576928e23d2466da16c677f701c8dfc, 899339abf8f24e22be047043ea79e875, d34249fed0ac4af6b53b64bb07fee6b4, a44718fcfee2440cbd31c22156219b25, e57a2e9790034076ba779a7f4eb3c50e, 9973f52ed6e24ae5aeda5f2c349b4d71, 800093c6772d41c4b445e96eaff4d28a, b32f048989d24d5ba89c87156e7cbdf6 |
| repeated_stagnation | ineffective | 0.9 | a234af3fb6ac46aa8eaabc859eea5e01, 40f055c714554c21bc8769e3348f3089, c0df840084fb440f8bb88006be45639b, b1aa0aaf0bc34607ad90188f2b95baa6, a467b09735d64f088323010fd85a58a1 / action:88dec47c43791522, action:0d44223ff9a2d01f | a7ef83c492df4de2ba0350124e1cfc2f, 800093c6772d41c4b445e96eaff4d28a, b32f048989d24d5ba89c87156e7cbdf6, 79aa9d773a1b4674acaa25aa63967531, 5d4390121dc64da082e2209d69fd0453, fffc1808b3904a138cae7e403a852f84, 5d8a23026a7d4c1b8be7777bcf67b772, ccf39b3c53cb44a1999302a245bd82d9, 85dcf2dec3134c8485855c0f6e97b71d |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b529f2dc5fcd486d9267d75c3e940cb4` / `gga-1:blarglike:76` | aab244d6c84b4d01a3dc04cfb45a7dd7, 0b9ebefab9b740d1a04d68be1a518baa |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c7f3b50d6f78478cab4d0a94e1c7800c` / `gga-1:blarglike:404` | 016e0095c42f4a1f999e493a0cdb9e02, 4c60eec7092b47db82834fa2664e340f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `03cb7122bf1a49c09ab2e16fe6bffe88` / `gga-1:blarglike:416` | 93395d95879d4c589705be375bde0e17, 6b119a930b954f488e6c25fca63ff9d6 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `08871e2c687f40e985bc1fef0498ddbf` / `gga-1:blarglike:1020` | 07ad5ad0a9304d30915b97b8ace63756, 0ad92995a83e4bc58d25ada7f8dd7d5b |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `cffa78195a954074859ffaf850d01cf0` / `gga-1:blarglike:1024` | 195c65d2c4934a29a337701e1d8cca2b, ceadc8de0caf46aea1989007f57ad56f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `986660b852034f45bab028a5f38bac59` / `gga-1:blarglike:1028` | 908b821147c84f428573220534ab9432, 3d4e0f7a121347458c88eabc6bf8f348 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `eaea28b319314474b21e14fd3e00f019` / `gga-1:blarglike:1032` | a3dc1507387949f4a25483de4d26efe2, 9ed892e54dc24b229e13f5ef3e7bf3ba |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `9131c3033fcd435b94c15588df934e70` / `gga-1:blarglike:1036` | 9ebdb5701b624fd4b22364f6ebd18568, 0ce9168cf9bd41b4bfd452a1352d8e0d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `1320dcae3dc44f07b101fae70752c4e8` / `gga-1:blarglike:1044` | 2ffd2d17de284fe5ac79329d7d11d815, df672f7af2f44af1a52fd4961da705b6 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5b8fc618cd094095bac005b7c2b50f8b` / `gga-1:blarglike:1112` | c76b68bf0cea4c378feb6d4f38b5f9d4, 380c6d4e2e3b4c24a3f1b0038e0386be |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `a92a1008235647889ed1029af907ac61` / `gga-1:blarglike:1168` | 023c1b3d46364ec584c8308c2fc736e5, eed2305977774e41b981715dcebc5b3c |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `702edfae01344613bf77f1d032ff7496` / `gga-1:blarglike:1172` | 0a8893ce039d43dcb19ae7de60c35207, 0fb4eb95f0174ed3a085c17a3fb0bdd7 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | b9e9fe6759b64905a026f2cc5691e915 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=296
- **Tactical LLM:** insufficient_outcome_evidence=287
- **Strategic LLM:** insufficient_outcome_evidence=5

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 5 | 5 | 5 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=2 | 0 / 0 | 0 | 0 / 0 | 0 | 19 | 0 / 0 | 0 | measurement_applicability_or_extraction | alternative_visual_anchor_missing=286, lifecycle_state_not_applicable:success=28, lifecycle_state_not_applicable:uncertain=115 | 5e9a86b4a42144d19720cf70c40ee112, d50268f1fd7b49bca8cd7fea7f212700, 776d2c0fafe24f188a9801783229af91, fd5d4dcc13d841e784b6feb30e83a2a2, 5d353069cad7432bb4a7ed7c7be7bc30, f280969fa6f0488d820e83a5917fc31f, 6f275d4588184b0e8eab1552a521c0aa, aa8452d5108f4223b7a27695613b4174 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 183 | 6 | 81 | available (118) | no_positive_active_gameplay_evidence=113, two_frame_activity_or_title_transition_confirmation_not_reached=113, no_confirmed_post_dispatch_gameplay_input_interval=109, feature_frame_not_fresh_valid_or_same_episode_scene=86, current_terminal_loading_or_overlay_evidence_blocks_active=20 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_2112_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 95b16d71200d421b921dd1f20e151634
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: d363248aa9a644b9ae56f5158079d769, bc76301fb1a94f31af642e7962a95482, 25983adf8b4249169b6fb907346a5df0, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 63668dee733b4825a17a6ffbfdf87c6e
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 55.6s; refs: 5e9a86b4a42144d19720cf70c40ee112, 776d2c0fafe24f188a9801783229af91, fd5d4dcc13d841e784b6feb30e83a2a2, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: b6b9b51aad8849e2aab21381471b6200
- **0.40s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 67f0d9e09d9c42ce8f41757ad0086be6
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: fe07cbcfcd3546eca71b8cc1165ed75d
- **0.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e2d6b892ab85429d9503a1aa629a1f85
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: aef837374ab445abbde4b83204f98532
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: efa5ee6d865e497f8653d1084b839e8c, ff40db6122eb4a17b02f694de86dd154, 1f49e02f831047d49b5f0b7f0b57daa6, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 62d4e974e1ea481fb84702faf937a947, deac13d6771644699faeb6dfe66ab499, 6aff4e50296b4c2db5a53900a35877a8, +2 trace refs
- **0.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:12; refs: ac0f7ca744fa4263ac843f6c9ef47763
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a1f150f6095b49ffa4189f706481217d
- **0.80s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:16; refs: 4281e92d4d7342f4911629d550ed085c
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5225e1ab2b7642d58306b7706c4b83a0
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: b290be9814004de6819e2f308bb4daa2
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6d7edb3e894c4bf6b8186530eb35b40e
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 193db5b1957b4884a30b77100d31a290
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: a8bf25a43fcb4ff3b4c4bc9568a7fed0
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4aad31d9793b4d62890649a5e505c7b8
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 43e741eeb20f422cb9860d58e9930b8d
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 9f5d1a14f6fc486883d6e3725e0ae392
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1123c82dc84342c89fb9178b6ce2f0dd
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: ef8a85c3a2d842e8880df9813e4b95bd
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 04f86edd6a3d47089c995c77fa139492, 4a5ed4164c014600917690fcbe63a6c6
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 9da2f60d04174bb9866d5c2243d3a413
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ba2a59b9dde6412ea655831c820d557a
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: bbd5bd84a6dc4e0c863ec8217aa56c7c
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 6d87631c4d194f0c8ad251e81543c374
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 7c4691bc6b564df5af56c982df00e04c
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.40, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.4; entities=[]; refs: 83145c995ff84528a453507a7c8b87f2
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 0ef48c4a8d13401887e50b3899a3f0ae, 4674a38b52be453896b0b0fb3e5d53a3
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: b6a55e6fdc6742daa7f072dbe200d283
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: b02a9ce7623f4d84ad20af79701e8a37, 929d68cf11674a3a8b5ca2a4c0bf0384, 1153cd49069d41d0a43234f7e18ec99a, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: a6633e0b54874634b20c2c119f95de35, 905a93832ca44fada2a19ccf2388b456
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 0f76922c451b43498d39751acfc19bc5
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.59, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.59; entities=[]; refs: 596f6a913aa04a7d8a35db2b6a8fcc8c
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: f6621dd2ab284c2db26de5b3a73eb0d2
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: ac974967f8fe495595d67d43881e3e39
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.59, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.59; entities=[]; refs: bb19de2f34844f019ad487abbeb117dc
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: d4454d2c4a7b475e803551759eb4184a, 774a87358a56453284f9f105824fadf3
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 3d0956e66f714276890289af224787fb
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 259aaee290a64882aa916e9eb4c8b582, c133689247084e7ea3741f8d28330436
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 78c9b19732ed49e69ce5311b2476d29c
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.51, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.51; entities=[]; refs: 1309f0e4449b40af8862813f3e5b284d
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: f1a2bc4f80c04b768a3776fb5513e011
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 5e3020f9b5a4495e9137695bd53c9f8a
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.51; entities=[]; refs: deef09e9059042d6bed0ce6886953b7f
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 15b20b4c586e43abb5eec4b66d538dbd, 6e9ab40d059545cd917994500e56ad81
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: d0eee1daf56c434c971babb9215a7e4f
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 5baa17ced15644b8895e4a3450dda108
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 8.2s; refs: 769f012778534c6c8abe9d2dde8f07a2, 573012471ce04887b1e17b1ad41de50f, 4d2f9df8246f4641b492f2e1e562b4e0, +25 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 609ade71c38048d9970d224cd2cb609b
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.51; entities=[]; refs: c6f7421df0e84d63a8811e3e28921dba
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: c88cb7ab5f8b4ef188b6c0f5b015c964
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: 3e9ca82e921b402e9212d6ce3fb45598, 35e63a8116e9416d8db4f6f567575bf9, cb5389b83a1f45419eeab208055dc89b, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: ae1432922a1545029513557157cfcdc8
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.58, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.58; entities=[]; refs: 31d3e070a8244d4e95757f413613ccd8
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 26 times through 8.2s; refs: 8b69ab629f614a39ad0b849de0771105, 8655e39010dd4e1f904177abe097f3f6, 98ca143b708a4ccda1e9410935fd73b1, +23 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 5.2s; refs: 91a8dfc8e3e94cda908d774c1566fb96, 5804e8f2fb11405d8cee124db233b79c, 3843e5d107134fb98e3f9b76cae94488, +3 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 2bcbe3a058664e7394690f6a260fa7b1
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.58, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.58; entities=[]; refs: d3e0daa6dcbb42dbafce1d397443f848
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: b6464e1a613b43c9a77162ebebd144dd
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.45; entities=[]; refs: 5941be24fab248039ac8f1e190022220
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 44a4b6c3bd0e429dbdc2960a90fd2543
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 6ebf4bd918424990bced9179f19aef92
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:804, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:804"; player_identity_confidence=0.54; entities=[]; refs: 0f5afb24c13940d4802836ed67996bea
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: d8a0a4930eff469ab28cf3c1039bc6a3
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:804, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:804"; player_identity_confidence=0.54; entities=[]; refs: 8c618ab8df8b4ed085f1b853cfc13989
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 0f0483c32e8e4f4fac126d86044e040c
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 506f2367b3ac4d6a854f91b28850eb7a
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:804, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:804"; player_identity_confidence=0.54; entities=[]; refs: 1f59f9ffbd6648b382a7dfd04cea1bb3
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 2c2167d0d930484d8a158e1500d0da77
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 80a170b5cec746bea367c6fd407bbaf0
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:804, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:804"; player_identity_confidence=0.54; entities=[]; refs: 9014c80c17114b828ee83ca8196b90c7
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 76f8496ff9ed456ba15ae9b6fdcaeb7d
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:804, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:804"; player_identity_confidence=0.54; entities=[]; refs: 126a2983c50a44948bf2f6105bc9ba0d
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: cd728f3305264c35b54bfc3137a0dbeb
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:804, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:804"; player_identity_confidence=0.54; entities=[]; refs: 6d397efa3f474c0a82b0fb4f83569652
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 741065670e644728adf16ee1c50f72ef
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:804, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:804"; player_identity_confidence=0.54; entities=[]; refs: 11bd9ae2332f423291327bd94ef4d406
- **5.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:108; expected_effect="produce the documented effect of ArrowUp"; refs: ef31ee4901e141f385404e2eb9a03a49
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: dd8506ff1d2e42e3b5dac1b79dc55036
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 41f9900fe26149759265ff2a1b74a1fe
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:804, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:804"; player_identity_confidence=0.54; entities=[]; refs: 442d839a8bec484386a2588dd5ae7437
- **5.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:116; expected_effect="produce the documented effect of ArrowUp"; repeated 7 times through 8.2s; refs: f70df61de5ec43238bca786c9c3caf46, 6750b12eca86432ea9f7d03652e41e72, bed494301e8941f38788df4742ed9d44, +4 trace refs
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 5c3692baec8f4aa1ac8720ba2036cd75
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 4642d20bd8514013b611342062dff433
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:804, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:804"; player_identity_confidence=0.54; entities=[]; refs: 804fe1c2ef3b4e6b9e0d0df6981bcf26
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: c2681a82a658487fa245eb6cb00ea3fd
- **6.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:124; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 262617c27dec44aa90717255da1efad6
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 8731f385d8e941dd93f41e6989c1936e
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 819df9f7aff849dd8b7008d60784613e
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 0586e6c5c6e34b108df74369a7b45e47
- **6.83s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, collecting nutrients from flowers and batteries for power, then reach the stairs down before the battery runs out; score is f; obs=gga-1:blarglike:8; reason="The run has not begun yet, so starting it is the immediate objective before pursuing the documented dungeon objective."; refs: 894a244e2e724a2d891274bfcf746d1b
- **6.83s | G1** Objective validated: Traverse the turn-based dungeon, collecting nutrients from flowers and batteries for power, then reach the stairs down before the battery runs out; score is floor number multiplied; obs=gga-1:blarglike:8; refs: caa584370adc4dd88745b217e130f739
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: c4d64e376ce74056aa68a636c75b3e87
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f5b68d2a557f4b4094343ea883a3141e
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 223537b7db7647af8e0e7b8ef4500aea
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b6040781bd1645508d20de482b1d1fb0
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: d0da148c101c4574808b690628c497a2
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dc9cee541c2f46cb8f1695842046e45b
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: ba8089b8f4904be1bd9124e146b1cfbe
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: a30ef9cfd6724e838dbdbc148b9aa50e
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1907ecc22f5b483189f89347b5cbc35c
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 499102907b4e48af906c367fb5ea829d
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ff2f375ee0b141a18d6fdfd04ab4fda5
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.0s; refs: 700b2cfd43424da48eba133a6a75996d, 1ca145ced3f84bcc95af90e73eb8d5ff
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 8b4ed4feb4824461b6364e4ee167b2f7
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bc8e4abb938b43c2b281d06a38d6b816
- **8.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 27 times through 13.6s; refs: d212ebf1e4964fae9e95912946a7dc84, a77d4173197042d5863e5de177ffd107, 1d7f1c83f27344d88b84bea2bee331b4, +24 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: 55f7763f81da4dc389f319b05b323793
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 13.6s; refs: 64e54918b1444412b138e91c8107d2ad, 70212c6cbce641cdb7adf9f6c1d0d40a, 15237929dff640518de4181d913bff4e, +24 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 53e09c4503ad45b3a15847e6c9af4ce8
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 67160113a5d34a38a723cc2984b75c4c
- **8.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: eeab43b0f9454f70a348373db5852094
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: e5448898d7a54a01ae6bb6dd01d810df
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 51a7358f47e94203a24518928ad61785
- **8.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:176; expected_effect="produce the documented effect of ArrowDown"; repeated 13 times through 13.6s; refs: d659abadd5a04f2b8f6b71b8b047f5c2, 0e021db4045b483a81819b7cd8b473f7, aaea3dfad0634011b03cb206cab91723, +10 trace refs
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 57bbc3bb244e40cf8269a604a1e03f35
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 914959ca987e4235b81487246ae82f4f
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: dee19f8b7ea4420aa2e7e1fe5d75e94b
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 477daa929e00427aa798eb610677a796
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: d929882011b34802a3728d953e239236
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 52804f67c0e748798f546b7c8983ef4a
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: d4e96df6f2e64258881ae8ccbfbcfc7f
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: a560ddcd15fe4ddab8dfc14ec3b644a4
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: e6e71d7669a8489ea8bb35cc8ba60e7d
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 4cac0bcc97d8408dadf625077fe5c65b
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 6992597236fe4719a3038990935d0700
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 00fb1c804e39405488bdafdce446aa93
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: e06c113c58e14d9ca466b3b8f8d1d2e8
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: ba8689b99e1d492a9b94dc7b852704a0
- **10.86s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 256 times through 80.10793909209315s; refs: 3f50830c93fd47639067e1f92492d236, 0d5f476b9dae4613b14d76d73348afae, cd85bfae8e694a2ba3459302e2d5b574, +253 trace refs
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 502633a5253e412ba7b264f5e583062e
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: fcaae40fc6c64841bade400893971684
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 013c51e4fa024c949305f59c19f8197f
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 80148fd1200c4944ac24afb5e3bac37d
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ae8b4d5d78be47d7bfb04a83dd8abef0
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 03663551ee6b466c8a142903919bde66
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 02a34788fa8845768e4e4d7d01941ebc
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: d2399653d020485ea1326bfd5d41494b
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: b372220b69ed4b758d2e42a17a1db83f
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: b9bc14200c44489c9318079224233715
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 87e5e71806e24a3aace590a9aacebb55
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 7f495715aa49429c9f205e78b0b0f9de
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 17ac4126c2d24e5299377261b382bdfe
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 1010aac2fb99468eb2d8b2dfe738f1c0
- **12.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7e12c54eea2147089f01b5dafbd65c36
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: c7145b8a67d94556a7b7fb26feda2ef4
- **13.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 731695ffb6164c9b93cced3b46f9eb49
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 98230bd1d4af458883ce87be29ffa60e
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 8f9c5a35ed0f41779df2e3b26ec70156
- **13.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3d82594f09d5464aa83569cd3b4a9fc6
- **13.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:272; refs: c216e243bbcc4fc8a95113fe96ad2eb5
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: ec8e3311606a480ba4da48b20aad169e
- **13.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 81d7d479a0b449328717408b045840ea
- **13.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:276; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 25 times through 18.8s; refs: 293fa2d0e8c04a498c3e7fa10f50c5f0, c7def5fecad548819522a6655778b6fe, f085cbf77d2e4728b0b831c26dc53f2f, +22 trace refs
- **13.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:276; expected_effect="produce the documented effect of ArrowDown"; refs: 83efc6da946e4fdcb5e2af74d1228a4a
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 26814c8a665a42c084dca3dbc5d600eb
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: a818cc71b11749f8848909c1d497ea8c
- **14.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b3be4ca396c146d69a00214e3732238a
- **14.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:280; state="success"; refs: fae89955aaaa43349b1fe59799caa9b2
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 38d6fa044ffa4b45a216331dbc819d23
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 5065a67bd0c540049be52c641b8de673
- **14.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: c165f17b1f5e4828811fc3b4535e8495
- **14.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:284; expected_effect="produce the documented effect of ArrowLeft"; refs: 774134e0fb2b447f832efc37b7c536e0
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: 30f6277625084a0fba2f6e969d5151bd
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 6 times through 15.2s; refs: 6fcc90282d6f427ebb893dae19d200cd, 408f3c46baf04a94990f85288e4bc692, 118cff880c084f978e81ec1682b5b618, +3 trace refs
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 6e278c60afab4202be69c9e45faf0338
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e5eaf79ffd7643ec93216e6ba3ddc44d
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: a19efa431b81402c9e28148b96ac166a
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: b36f6a9726a84970b0a6a78f2d89288d
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 14e6a5bac9b644efaf9947f273e61146
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 14cd0984380d4aff80ff875ad84249b1
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 4338a43570344fafa9d759ff6c4ce5e7
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 71e46520736c4111b93986d583dd4b9b
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: 5e2d7abed9064e73861accc9529bee19
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 7944af93d183434bae7bd29f3559f932
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 07452e8115e0409e99cd305af5892aa2
- **15.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:300; expected_effect="produce the documented effect of ArrowLeft"; refs: 5f04095f4c444132ae191c59ec622266
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; refs: 108bd0e81e6346c08426cc775359c37e
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 2e9d4ab4aab34803a62df19d4b36491a
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4918f38017fa4e48b01f71deee4fdb9e
- **15.20s | G2** Lifecycle success; obs=gga-1:blarglike:304; state="success"; refs: 63fb13da3e884ee094230936640254b1
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: cb36baad95d24468b726f1d449e95c5a
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 98b623a28c3a4e36b71e12b0702c56fd
- **15.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 6f4cee79c53248808ab44c52d58b506d
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 18.8s; refs: 06688ee015f74a6f8eabd585ac7532d8, 7705aa5ffdb848bf86bf1360260a09dd, c78158afd5464a3c8da2a9b20b54976e, +13 trace refs
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: bb3cba537e9e4f24b13532552dc99193
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e62497c189fb4c8e9a28b7422b1137c2
- **15.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e0b6fb792a904ab5b6c9f0031af9ae82
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 39f6c020ba18475c8c50ba0c27bbecc7
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 5b60e708361c4dd7be3163a5da3db0e9
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a76ec341e63543ad8e025b7da29ce63c
- **15.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:316; expected_effect="produce the documented effect of ArrowLeft"; repeated 8 times through 19.0s; refs: f980d50ce8284fcb81917e31b73948ca, 899339abf8f24e22be047043ea79e875, a4720652dbb64e91a6474ebcd0bb21da, +5 trace refs
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: a4ae3721d500478b8631ceb498acb941
- **15.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:316; refs: 0068a6fcfcb64d33b6800c40bdeed3c1
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: e2db5a259e36436884f4f53e8d4e2eba
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: c8a23ceb0e114e36ba8a07468e0de5d6
- **16.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:320; refs: df24a2246fa94877ad610e51c7e9c39a
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 9ddf425f16ec4b47ac36cc9cb3d5647a
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 57337189bc0f4d6a9847b83ce1ed08b2
- **16.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:324; refs: 2a7fe55841784bd199bdecf104f29bee
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d1d3f1a422ec4b34944ae38ba77466f4
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; repeated 16 times through 19.6s; refs: 0fa62b681b614223ac44dc95618c3bb9, 8757493054d74f0d8a04f44a087afec8, 70f86c414b7a4b84bd0c33b61afe8da5, +13 trace refs
- **16.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:328; refs: 69d67381532f435b8345e60de489108c
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4339, identity=0.63, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4339"; player_identity_confidence=0.63; entities=[]; refs: ea3973c9125649c5bdfe54a578b0d8c2
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 2c1bd404c7384c8687244e3333517bd4
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4441, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4441"; player_identity_confidence=0.46; entities=[]; refs: 6c649e0041fd4deb8b34e4435e34ede6
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 159a2f5c247d4f448e8160ee45e45863
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4441, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4441"; player_identity_confidence=0.4; entities=[]; refs: 1b7a9adc88094b0fada6e4c660a76a81
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 621388ef623a48a09fc92d67415890fa
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4441, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4441"; player_identity_confidence=0.4; entities=[]; refs: e59386a54535483ba87f5764d5cd7c17
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 6d78344a6ec04654b1b6630fd6e8ab23
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4441, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4441"; player_identity_confidence=0.4; entities=[]; refs: 7475b3abce6e4f678bd253473843c182
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: a6039b52c37e489b8b0042359bb535dd
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4441, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4441"; player_identity_confidence=0.4; entities=[]; refs: 7c968cab3bc948b2ac00c48002079c7a
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: bfde11eb41994c98a6a58df53aedf2b6
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4441, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4441"; player_identity_confidence=0.4; entities=[]; refs: 14e9bb6dce59405abfa8a14c99384dce
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: f731c1d6af3e4fc78df0d567d3dc2bfa
- **17.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4441, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_track_id="cpu-provisional:gga-1:blarglike:4441"; player_identity_confidence=0.4; entities=[]; refs: 7e834b9129174d00b2bc788be0859b73
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 2a72b320ed294a0e92bbb8308ad3760a
- **18.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4441, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_track_id="cpu-provisional:gga-1:blarglike:4441"; player_identity_confidence=0.4; entities=[]; refs: be4e29662cdd4d0d85f08e6b6e2b019a
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: b6495161998c4aab8b42f068f623260c
- **18.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4441, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:364; player_track_id="cpu-provisional:gga-1:blarglike:4441"; player_identity_confidence=0.4; entities=[]; refs: eeda8265ad0b410690771fb79076a378
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 7c4f134f3d0c40798ec04f9817f719ae
- **18.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: a3b3a22386d04f16818e28847aaa8d1c
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 83092aabacd14984ab31f1b2ae91b5bf
- **18.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 038e7c2c083c42c49c57524b295b0a7e
- **19.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:380; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 20.0s; refs: e36132bc114947b3b73eb210b6aed496, e04a3913bd8c413abe7ece6a66594aea, ae7e49a324084cb1bfd9a206f2084a44, +3 trace refs
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:380; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 33 times through 25.4s; refs: 8940fc7d2d3349bb94184e819bc57191, 3275b706d0fb4f9a92ab339bf038b8d5, b100c610f9fb4c0fba9cb916076d20a2, +30 trace refs
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 9d451783b0864bbcad7e750a03022862
- **19.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 365b060e073b4d0bbe903f132b2fde5a
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: db413ea043404cb6a221bd485dc2cd37
- **19.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:388; expected_effect="produce the documented effect of ArrowRight"; repeated 9 times through 22.6s; refs: a40e574cb3ad4f139035ce2142a98050, bdfbee1a6d3941b7af5c760a3bc75fcf, 99b9999c52244d5ab37f40d06aeb3fe9, +6 trace refs
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 9692916317084b8ebc69953ff1cef1f2
- **19.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: fde862c88dcc4e3b9724331d09c626af
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 879fe8215f5c4896b81c6ab9159c1fca
- **19.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:392; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 6a8353dabb054589882fba4c9feea8f4
- **19.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:396; state="active"; refs: 0b5a927f6b4c49e2946a4ee5089b8afa
- **19.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:396; refs: d10e05db09794b7ea2e920906a49f855
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: a131bc4d969b4db9a1b683ae3cc9043f
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 2db4c9e750d742eb8683f72bfeef3cd7
- **20.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:404; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 20.4s; refs: fcafb5901ff349b5a08c1ae4fd143df5, 4c9fe5dea0af4a26bbe8066c1e92057f
- **20.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:404; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 061d7cb72f694740a0ab0fe4cb829c17
- **20.40s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:404; refs: 693b53bd202c4cb8a75cc5c3ca1fc050
- **20.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:408; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: ae31ce1c0fb0405abc0a94a10a684a6e
- **20.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:412; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 25 times through 25.4s; refs: 8032713673cf46269ce41d89caa23d1b, 767f0b9c5bcc405a9bd8ebfe23acbfb2, e0a9b31f7e924a3bb0c4b05cbfd52948, +22 trace refs
- **20.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:408; refs: 2a2f74b84e124fb69e12bca85ac497c0
- **20.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:412; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 1ec912365e4c43d3b772ecee359f1709
- **20.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:412; refs: b57771ad026a4352b067ee418265395b
- **21.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:416; refs: 20f14d65b6294913a6f1a237f75547eb
- **21.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:420; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 51d0baa3ee7d418685027e2f78f8a756
- **21.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:420; refs: 0e70d902adc644d7bcb8dbd103c6de42
- **21.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:424; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: f5a3dcc388a145b4ab09a4cd2bbac8d5
- **21.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:424; refs: 12580136a79249199f58e89a8452b8ff
- **21.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:428; refs: a0e23b77355244b890df9d934a641e2b
- **21.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:432; refs: ff13357cd61d4015ae08c8cae44d9e5e
- **21.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:436; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 0aa6bcb0b20d4aac8446bdff145abbf7
- **22.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:436; refs: 68ae5a77ffbd4a41881a6c745738d1ec
- **22.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:440; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 8b74c54af4024525af878831e38fc232
- **22.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:440; refs: a2a98ee55532452a944f5c1aef944977
- **22.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:444; refs: f6214ac6b47d40459c854c64086a5009
- **22.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:448; refs: 777e912600814df0b84e004631334cb2
- **22.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:452; refs: f51555a3d0414e659ce7fdbb19b0db8e
- **22.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:456; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 53483880366047138de4938047c2cc6c
- **23.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:460; expected_effect="produce the documented effect of ArrowRight"; refs: e9375c8fd3074793a267a95af62fa5dd
- **23.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:456; refs: e047fc7abb804f22b2da487d6aef6727
- **23.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:460; refs: 8522587b2bf94d5f8a86aa367f20fb9b
- **23.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:464; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 8f8c5645e55b45099cd52c4ea610868e
- **23.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:468; expected_effect="produce the documented effect of ArrowRight"; refs: e95c62100aa54006a3fe468fb59ee208
- **23.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:464; refs: e9d1dae8a620490199818e57e696b472
- **23.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:472; repeated 3 times through 27.2s; refs: 177e472b26d34418997ec9a8580cf841, c7f8d62901194e5ba756b30390d6c15a, 2b5ad66dcdf34f0ebc5b8daed179b0ff
- **23.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:468; refs: 16a1a7809bec40e6a868a90f56f1d91f
- **23.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:472; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 902ec7d77a9e46cb81186f2bbfefc581
- **23.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:476; expected_effect="produce the documented effect of ArrowRight"; repeated 10 times through 25.6s; refs: a4e4750ee1414c0f8ffd5264d52a2915, 4ac695ed41ca453eb4da210fbeff996a, a2d9860dc29a4cffb0a4352c25ad9824, +7 trace refs
- **23.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:472; refs: 0eaa02d28a8f4df48c1a7f547eadc97f
- **23.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:476; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 503557f5ecbb4821b77d73a8b8121737
- **24.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:476; refs: a414da171fa241e68b2d8ae251417bc2
- **24.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:480; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: b98ecf8fc4f5464389ebe5fb9dc5752b
- **24.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:480; refs: 3ec914c528a04c05b185ed9e11e8829e
- **24.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:484; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: dd05472cbd264357982e542432811326
- **24.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:484; refs: 63b4c1f9535a4845aacb4219664ffd05
- **24.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:488; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 88c9dc2a4b1d4275b58b7074e0a8818e
- **24.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:488; refs: 9a8c524737774f29a2d704b471e65ba2
- **24.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:492; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 85fb729897b545e5b8a75a96665c69b7
- **24.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:492; refs: a96d099966534b72b3e1a75dd1706485
- **24.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:496; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 078f850f78524d8193c3355ff75a2b2c
- **25.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:496; refs: 87bb77d1c2864f08851ec6713329a5c6
- **25.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:500; refs: 40fe8411babe49ed84782de3bb379003
- **25.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:504; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 0025a7eae2d24ce1aadd1ce03c2b5cae
- **25.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:504; refs: 04a733e867ea4dae9e8c97a7c2696f93
- **25.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:512; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 8ef250889c1545b282713ffe2e574cb9
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:512; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 25.8s; refs: 31aed969ac0c439db87af6cb3b212a53, ac4cef9bab4a4bac8d36a2a97a66438d
- **25.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:508; refs: 11bcf430ec2a4ada8c84e456c7fb32b5
- **25.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:512; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: bdfddcf3e65144e4a7c09b7e748b2c51
- **25.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: af29616b521e4af48a787a2ac1141910
- **25.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:516; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 8f86da366623474a86d63e314926e6cb
- **25.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:516; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 26.0s; refs: d8293f43345c4b1d8a2483d3d017b64a, 782abe9bf91b45e8bf005ad46e932292
- **25.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:512; refs: 46a8130cf0b7457896e5e7242446b110
- **26.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:520; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; intended_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 5d838719451241c0b5ba51f8c889ba62
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 27.4s; refs: 37dbcf32d1e149d8a92f170374c562c8, 64a2249b6e9b42e89896ab4b34c202f0, 47275949f5374229980842e5fb96c468, +5 trace refs
- **26.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:516; refs: 1e5e64759bb742c7b6ca3ebf59b4e61a
- **26.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:520; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 7d43a124424f442e8201f8ab9db56b99
- **26.15s | G2** Entity state changed: threat appeared; state="appeared"; refs: 6af08f0ed26641f38d9050cd43c144de
- **26.16s | G2** Entity state changed: threat appeared; state="appeared"; refs: 455dcb813c924e0888190f596e3fdf3a
- **26.16s | G2** Entity state changed: threat appeared; state="appeared"; refs: 2b52375516b0449f94dc6ac2d750757b
- **26.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: bd55f5a4a8664c6fac8b6798151e6a24
- **26.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:524; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 32 times through 32.4s; refs: 4c02fa781c7a47589d179c3292d85f57, 1d5d0fbd785a4776aebdf8d92f7840d2, 34001c270eac47f2aee2bc5452f43d89, +29 trace refs
- **26.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:524; expected_effect="produce the documented effect of ArrowLeft"; repeated 33 times through 32.6s; refs: 69390af42e324f099f6f7bcedf0b7e3e, c2778d26fea24504a1bb12c9f73a9136, 7577c177b0724812a0a58404f4abb03a, +30 trace refs
- **26.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:520; refs: 9dfec23721954b5abce8b094bc265b7a
- **26.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:524; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: a926bfc459964c44bdd76d982f180f64
- **26.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:524; refs: 46a01064a1814b9fad35b6f98db4cdb1
- **26.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:528; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 13d562f8a49a4ac6966f55d59022c544
- **26.41s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:404; repeated 10 times through 78.70694032101892s; refs: 1b2c8b29e0cf4e5cb1f99e9b32873794, 419c3ed1a82f40c6b0360a9c3e32977e, 4f1cedacf2ce49dc95ae0522cf61fcd9, +7 trace refs
- **26.41s | G2** Entity state changed: resource appeared; state="appeared"; refs: ff0f388978bf4361a3d3fd0d77065eee
- **26.42s | G2** Entity state changed: resource appeared; state="appeared"; refs: 477a0fa0d8b845248918cf7912e9c0fb
- **26.42s | G2** Entity state changed: threat moved; state="moved"; refs: 14ddac077fb14dbcbc9fbb9b336b32c8
- **26.42s | G2** Entity state changed: threat moved; state="moved"; refs: d0e7f9dafed94aeab0083024d1c476da
- **26.42s | G2** Entity state changed: threat moved; state="moved"; refs: fd51b1ba1fe843f9a3e11db389b4055c
- **26.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:528; refs: b0ba9198efa0408abf30d01e597640db
- **26.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:532; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 768c1530eb3c44098fa72657bb7c5e3f
- **26.70s | G2** Entity state changed: threat moved; state="moved"; refs: b79f825c420c4bd4ad56edfa484e6a2c
- **26.70s | G2** Entity state changed: threat moved; state="moved"; refs: a160bfda360a4b83b60fdc45846627f7
- **26.70s | G2** Entity state changed: threat moved; state="moved"; refs: 1e07f73670364474b33a5c5968f83a47
- **26.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:532; refs: 2df1e41660224cefa973fa89adbc2298
- **27.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:536; refs: a26545311ee84400b31e407c64c90f2d
- **27.00s | G2** Entity state changed: threat moved; state="moved"; refs: 4bcfd17b963f4e07bafc5b3659f5fa17
- **27.00s | G2** Entity state changed: threat moved; state="moved"; refs: 926a9fb2db5a4892a9a10d384ebf4595
- **27.00s | G2** Entity state changed: threat moved; state="moved"; refs: 1fbeb04dc8a842809782f72b9897c88d
- **27.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:540; refs: 6b6edaf457bc4dcc804b07ed69fc26ae
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 4cd74f6d45e34475ab66304c762120d7
- **27.26s | G2** Entity state changed: threat moved; state="moved"; refs: 9957c0fe68494c059e29ac380abf5922
- **27.26s | G2** Entity state changed: threat moved; state="moved"; refs: 3bcda6fedbba465b8d2eccf8d29c037c
- **27.26s | G2** Entity state changed: threat moved; state="moved"; refs: 1864468b522142dfaf385a4f6bf4c5e8
- **27.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:544; refs: 791f107461b84d37880644943793f3a7
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 150d4a9c60d143d49eb47345dbd8a549
- **27.52s | G2** Entity state changed: threat moved; state="moved"; refs: 4be1acc7064743febd783c6a5857470c
- **27.53s | G2** Entity state changed: threat moved; state="moved"; refs: e0a1a73c668a43e3b10f5f1e30dcc631
- **27.53s | G2** Entity state changed: threat moved; state="moved"; refs: c9d7383d34ba4c8b8c0ede482694b92f
- **27.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:552; state="success"; refs: 8ff93571e20144a087260f49cfc929c6
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:552; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: fc342c0c6cc84e8fbcfebb3ffdf8027b
- **27.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:548; refs: 3dd799f35e1f4e96b396080fbb6908ee
- **27.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 23a53f8689494dfe9a46879fa18b5b8f
- **27.80s | G2** Lifecycle success; obs=gga-1:blarglike:556; state="success"; refs: 94729ed23d0d481b819d12e34ca88fdf
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:556; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 28.6s; refs: c30328a79ed0417e815b316d79718c6e, 5a092213e8ae4d42b38eb0e9ca44e45b, 3533bbe8cf4a498a934d39311fedaa96, +2 trace refs
- **27.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:552; refs: 6050e3d5edf848d5a308cb743907c66a
- **27.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:556; refs: c0b0ad1990e54c87b7c46cfff66f3a95
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: c3cccd8a87c148a7958ed0bac859640e
- **27.82s | G2** Entity state changed: threat moved; state="moved"; refs: 77a08df03f3b4c5084c7993e66ae519a
- **27.82s | G2** Entity state changed: threat moved; state="moved"; refs: 22040372a06a43bcbae03f351e6e9b50
- **27.82s | G2** Entity state changed: threat moved; state="moved"; refs: 014326bb506d4c0ab4742b6a609a6f9e
- **28.00s | G2** Lifecycle success; obs=gga-1:blarglike:560; state="success"; refs: 6a69b8aa9d9c4554ab35269289dcd420
- **28.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:560; refs: d1df91ef46cd482b8e07826d9ca8a865
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 7f7f86bcd5bf484ba359270d57886f65
- **28.11s | G2** Entity state changed: threat moved; state="moved"; refs: 42ae937c0e2144d0a7fd8e64b743a2ee
- **28.11s | G2** Entity state changed: threat moved; state="moved"; refs: e6065270e6004b90ac3bead89744943c
- **28.11s | G2** Entity state changed: threat moved; state="moved"; refs: 3d6aeae9950947789f8be039e5479634
- **28.20s | G2** Lifecycle success; obs=gga-1:blarglike:564; state="success"; refs: c4aa350a98db445899c14e58cb323523
- **28.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:564; refs: 84ef1048d9174a63a87742673cd19cf4
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: daf1c9fb04bf49cea32f1c5ae5c8ff0a
- **28.39s | G2** Entity state changed: threat moved; state="moved"; refs: b01f105ad34c4ce2b6b7563babc13d9d
- **28.39s | G2** Entity state changed: threat moved; state="moved"; refs: ab728e4b761c46b3bd1cfb07c603ccb4
- **28.39s | G2** Entity state changed: threat missing; state="missing"; refs: 71fca7193e1d46df9760c1caa30d5d22
- **28.40s | G2** Lifecycle success; obs=gga-1:blarglike:568; state="success"; repeated 2 times through 28.6s; refs: 1baab4585ad44df49ab6cfc5809ce196, af4c4474033f46678f55f94e65c714a1
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: b117011271014743bf4d78e5b3c28349
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 091bc688e2cd4c5fb98f99f230575dce
- **28.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:572; refs: 1fa6ff6b5d0f47358255daa6dc546c50
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 233b9bf4dd004da89d2b415455aab499
- **28.68s | G2** Entity state changed: threat moved; state="moved"; refs: 67cb3f00c4a04db59438d76153376e53
- **28.68s | G2** Entity state changed: threat moved; state="moved"; refs: e318a4e300e2424dae1149c35332bcbc
- **28.68s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 0d4991af92f349d29b7fbf2f434987fd
- **28.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:576; state="uncertain"; refs: 54fdfe2dce9d4f7bbfb479e630e80ad0
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:576; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 32.4s; refs: 80d207291b6440d8aed4fff1dc4daa53, 3e76d39a90854909851f3cf7379733eb, db89a145446347d9a336022d53a16eb1, +16 trace refs
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: 773b58fe66f94e2a903fc977439f0015
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 7fe2ff8f193e481bb6de55614a79db00
- **28.94s | G2** Entity state changed: threat moved; state="moved"; refs: f43ab48d914b4d92974376a4261935d4
- **28.94s | G2** Entity state changed: threat moved; state="moved"; refs: 3e04e7b997be4e2b9d8de5abd9e02733
- **28.94s | G2** Entity state changed: threat moved; state="moved"; refs: bedd5340f1ac485f9e470987ea0e0659
- **29.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 113c30b97886450db82e6796d724dec6
- **29.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:580; state="uncertain"; refs: 2bed59373b3b4d29b59471d9cb763617
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: 01ee4b508fb74f8badb29bca5d4721ba
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.55; entities=[]; refs: 3904eaa4280e48e287aa6cac8718c1a9
- **29.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:584; state="uncertain"; refs: a38b1ee39c4b467bb1c4f9d04a5dc685
- **29.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:584; refs: 1b46a13784e14748b9fa5726b5f17764
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.49, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.49; entities=[]; refs: 17cda104b207446bba43d5699be2cc53
- **29.21s | G2** Entity state changed: threat moved; state="moved"; refs: 47d3eaffad5f43bb945af9470047fb21
- **29.21s | G2** Entity state changed: threat moved; state="moved"; refs: 75e3106bcae847a48b1c5d0c3b143f5a
- **29.21s | G2** Entity state changed: threat moved; state="moved"; refs: c3264f53f60841799aaba6261a3fc777
- **29.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:588; state="uncertain"; refs: ef60fa4b3d96473a9b891a1bb961297b
- **29.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:588; refs: 8729d4960d8a4b768698adb5c1cad786
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.49, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.49; entities=[]; refs: d61f5f8e08694639b258a0fb30fa3503
- **29.49s | G2** Entity state changed: threat moved; state="moved"; refs: 168a99ae06a14113bb708bec2ab2b35e
- **29.49s | G2** Entity state changed: threat moved; state="moved"; refs: 79ee7887aaa9405c90825ea35a1d15a0
- **29.49s | G2** Entity state changed: threat moved; state="moved"; refs: 957a46be22564734b12060c96ef5424b
- **29.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:592; state="uncertain"; refs: 66a55c52856549f1844e93eabbe29adf
- **29.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:592; refs: b366710941994fe68d99e4bb63b2406e
- **29.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8145, identity=0.65, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="cpu-provisional:gga-1:blarglike:8145"; player_identity_confidence=0.65; entities=[]; refs: 6b00eba41bbe45d2bf5bc7ac4d53dc49
- **29.75s | G2** Entity state changed: threat moved; state="moved"; refs: 8c9fb9e403fc40dea83eaf52a925e342
- **29.75s | G2** Entity state changed: threat moved; state="moved"; refs: dd4756cff24245ffb34849e695ebb92a
- **29.75s | G2** Entity state changed: threat moved; state="moved"; refs: 236fc3c901ab41569b8d22a46ce12c1a
- **29.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:596; state="uncertain"; repeated 11 times through 31.8s; refs: 199573b0d4dc485c8094b62d39005555, 4e409e03976e48999100e1afc727032f, 7e7c16377d424eccaaaa0231b676b4a4, +8 trace refs
- **29.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:596; refs: cb667a8c9c414a2083451df042bcd220
- **29.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8145, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_track_id="cpu-provisional:gga-1:blarglike:8145"; player_identity_confidence=0.52; entities=[]; refs: f8760f6950b24d0eafbd6a11f3db5bc6
- **30.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:600; refs: ed11fef4d3144d45b7d68c9d81205232
- **30.02s | G2** Entity state changed: threat moved; state="moved"; refs: 67b145b65df44871b8fd8492a59a2b6b
- **30.02s | G2** Entity state changed: threat moved; state="moved"; refs: 8ab895f1db0644ff906f02a3b6408499
- **30.02s | G2** Entity state changed: threat moved; state="moved"; refs: ea66b80d262e4fee988d779ee8b7dcc7
- **30.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:604; refs: 639bb0cab4804fc782e435d855fbd472
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.65, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.65; entities=[]; refs: f4faad82b4034071861fa49fc89b416f
- **30.29s | G2** Entity state changed: threat moved; state="moved"; refs: b1b44aa6bc754dfb9552b2f39fdc2167
- **30.29s | G2** Entity state changed: threat moved; state="moved"; refs: 77e3d57526c14a68b0c1c385e6aa544c
- **30.29s | G2** Entity state changed: threat moved; state="moved"; refs: 4f7e2cc73706413da3466404692438e6
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: ae7a77f80b254b6e828c79dd23d5e9c6
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.65, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.65; entities=[]; refs: f6b007fc3a734c69a39db2de69f69647
- **30.55s | G2** Entity state changed: threat moved; state="moved"; refs: f004a02b5ec14124940ac33f13600ddd
- **30.55s | G2** Entity state changed: threat moved; state="moved"; refs: ae1600d363da4a62a984d3c78436e437
- **30.55s | G2** Entity state changed: threat moved; state="moved"; refs: bc0db749429b498b9a7d3b427044b0e1
- **30.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:612; refs: a7ce5738089e4ffd8fbc325cac7af93f
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.65, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.65; entities=[]; refs: 9df59f4cef7743bca3764d4cf0b2447f
- **30.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:616; refs: af86de894efa4fabb7f9bb1d46712e64
- **30.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.59, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.59; entities=[]; refs: 732655994c674bf6a2c762bdb8695371
- **30.82s | G2** Entity state changed: threat moved; state="moved"; refs: 6f17dfb590034568be0d99950778750d
- **30.82s | G2** Entity state changed: threat moved; state="moved"; refs: eb1f08b2d1e040d09646ee33001db734
- **30.82s | G2** Entity state changed: threat moved; state="moved"; refs: 9127d5f5d5394b67b71c13bbd549f398
- **31.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:620; refs: 310ca0788d4249d0afab537c6963f825
- **31.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.59, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.59; entities=[]; refs: c16f136d2a5b45e08cdacf6ccec8f908
- **31.09s | G2** Entity state changed: threat moved; state="moved"; refs: ab8cd28fa8dc45c69ea002a206ec2fe4
- **31.09s | G2** Entity state changed: threat moved; state="moved"; refs: 1f70f8fc2ccd4abc90c1dc38229556f4
- **31.09s | G2** Entity state changed: threat missing; state="missing"; refs: 97df61c2071e44229fe260a82f71a896
- **31.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:624; refs: 8eea07d579fd462da456d7e4ed0ec730
- **31.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.59, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.59; entities=[]; refs: 7aed9010c08d4f7ab0303add0892c082
- **31.36s | G2** Entity state changed: threat moved; state="moved"; refs: b931adc7c9fd442999684b5003a2fd05
- **31.36s | G2** Entity state changed: threat moved; state="moved"; refs: 0060ff3e793d4a619d909b2496906d30
- **31.36s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 8323f9dd4c004ddd891260366d084079
- **31.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:628; refs: 97ad753835344332a22fa230b8a90fb8
- **31.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.59, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.59; entities=[]; refs: ac7bf7a612574dab9f9f662907918419
- **31.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:632; refs: 6b434240703c45b38a4e5f40a716c6d5
- **31.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.59, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:632; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.59; entities=[]; refs: 9f1182a280e441c4bf59a3fe4a90f5db
- **31.64s | G2** Entity state changed: threat moved; state="moved"; refs: 214878625be34b1990907fac7222241a
- **31.64s | G2** Entity state changed: threat moved; state="moved"; refs: 592a8ac4b9704bd184854040516146dc
- **31.64s | G2** Entity state changed: threat moved; state="moved"; refs: f69c34c8eb0e4a2288d57f0af1223cd1
- **31.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:636; refs: e7560bedc9ec4aa9af33f0c7990f1786
- **31.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3953, identity=0.59, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:636; player_track_id="cpu-provisional:gga-1:blarglike:3953"; player_identity_confidence=0.59; entities=[]; refs: 76a07ffe742d4592abad14fe45d5bb98
- **31.93s | G2** Entity state changed: threat moved; state="moved"; refs: 79e686815f404dac9ab5e61861e39b51
- **31.93s | G2** Entity state changed: threat moved; state="moved"; refs: 06e02edb925e40faa96eed56b457e025
- **31.93s | G2** Entity state changed: threat moved; state="moved"; refs: 1ce515bb07cf4f6ab475b36731548514
- **32.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:640; state="active"; refs: 30e30a582cff45fb928d41c29b3bb900
- **32.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:640; refs: 3be156e0972e41ca9deaa393fe859009
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 73f390c3cba341c1b1e9fa07b713c84d
- **32.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:644; refs: 7e7680eed7ee483486e4853dc0d89f92
- **32.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:644; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 15064dcf56594edd87ab9e07c48e4014
- **32.21s | G2** Entity state changed: threat moved; state="moved"; refs: 12830bc1d6fe467da81ad008b845c555
- **32.21s | G2** Entity state changed: threat moved; state="moved"; refs: d47cf7f3624f4d94b38fd1af65e7c4f6
- **32.21s | G2** Entity state changed: threat moved; state="moved"; refs: 54a0cb7651db458491860008c5018ef1
- **32.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:648; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: ff7d07e2191f420ca0bc59158b0754cd
- **32.49s | G2** Entity state changed: threat moved; state="moved"; refs: 080370bebd674c94a77c6dee3ec57926
- **32.49s | G2** Entity state changed: threat moved; state="moved"; refs: b1c38aed5a8d4adaba259b561a74c67a
- **32.49s | G2** Entity state changed: threat moved; state="moved"; refs: 83cf2a14cdc7402c8b18ce269b4ba123
- **32.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:652; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 25 times through 37.4s; refs: 6a7c92ca404a42b29f8213a25cea58dd, 28371783d042439f9bf619d6d8877b69, 36e4401475a04e9e8909b87515bbaebf, +22 trace refs
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:652; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 37.4s; refs: 3cb5584e25c644299275afebefa787d1, 1905f82ff3da430b98100a5eb4bc3264, 1f53611aff534a99ace497afb536fe18, +22 trace refs
- **32.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:648; refs: 7631b27328514c69a85ab17f92381cf5
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2aa4e119c4524b88ad4f95b594c89701
- **32.78s | G2** Entity state changed: threat moved; state="moved"; refs: fa2ccbadbcd1474f99cf2cb3bf1e0aad
- **32.78s | G2** Entity state changed: threat moved; state="moved"; refs: 538ddb886b32464d9b7d83143bce524e
- **32.78s | G2** Entity state changed: threat moved; state="moved"; refs: b46d1e068b704cd7bcd59db13d906619
- **32.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 50a9075935ca46dd8e5cca22499898bb
- **32.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:652; refs: 885971c6e52a4e688197241c0f546d23
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: ad33e6d1b61741838448c17bd629f566
- **33.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:660; expected_effect="produce the documented effect of ArrowUp"; repeated 12 times through 37.4s; refs: d74027eb228043c09068819c8c978007, 56f350e691b04518b54d4ed457aefeaa, 590836b427dd468882e0d46432e7b451, +9 trace refs
- **33.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:656; refs: 62f4b25bfd744474b65b34b2ee2544d0
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: cfd16988f5854c19aab1ba1e065fc095
- **33.07s | G2** Entity state changed: threat moved; state="moved"; refs: 0567c859305f4e51835897ffd9318ecd
- **33.07s | G2** Entity state changed: threat moved; state="moved"; refs: ebc5b9435a454f40a6bc3932b84655f9
- **33.07s | G2** Entity state changed: threat moved; state="moved"; refs: ed0f570219c84614aeb6fc0ff8e43a95
- **33.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:660; refs: 9fee6e28655844c6a38332a1891a0715
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 276b3af9bd9a4ea29828b6e9bae6327f
- **33.34s | G2** Entity state changed: threat moved; state="moved"; refs: 3f541d418fcd40e9b0dbd5849c60fa58
- **33.34s | G2** Entity state changed: threat moved; state="moved"; refs: 1b578b42cda54d4687ae53ec24cca2a6
- **33.34s | G2** Entity state changed: threat moved; state="moved"; refs: 07df45f6896b4a0d9218532ba31f93af
- **33.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:664; refs: ed6111b6006a4d1cb1840f71d753af13
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 7e177691bebe4ea7934b856ba53ed625
- **33.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:668; refs: a4a5071e67e74485a055807639f5dc7c
- **33.63s | G2** Entity state changed: threat moved; state="moved"; refs: 7f198d65e2ca456e9104af93dcdd8581
- **33.63s | G2** Entity state changed: threat moved; state="moved"; refs: 839a4f221b91452faf79465d7290d24a
- **33.63s | G2** Entity state changed: threat moved; state="moved"; refs: 7515c023d9c0495e8b31a4a8d3191644
- **33.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:676; refs: 1cd1adb396c6441080a739aa8faed41c
- **33.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:672; refs: 24462f51308d47d3ba41bc86f3b96afe
- **33.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:676; refs: d77f7e3d3eee439ea1b5bcb297fbd52d
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 4c8463038cff41b88e54f70397c6c323
- **33.93s | G3** Tactical recommendation selected; obs=gga-1:blarglike:512; changed_cpu_decision=false; visual=unclear; refs: 5e3c0018077547e49b322a3939bcbab7
- **33.93s | G2** Entity state changed: threat moved; state="moved"; refs: 2e0177f536cb4ac9a6cac27b4091b5b3
- **33.93s | G2** Entity state changed: threat moved; state="moved"; refs: ece292c845b8479d92b5421855cdd0f7
- **33.93s | G2** Entity state changed: threat moved; state="moved"; refs: d5bbaa8521f741a5a70ef1f8663fa026
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: edcb3c2497814aafbdac39ee53bf0d8c
- **34.19s | G2** Entity state changed: threat moved; state="moved"; refs: e6f73f418b8641a59199fc976bdaa1e6
- **34.19s | G2** Entity state changed: threat moved; state="moved"; refs: fa40e516c56640e1b6b51ddadf87b149
- **34.19s | G2** Entity state changed: threat moved; state="moved"; refs: f0aaf0e8bd7545ae986d0aea8dbb7772
- **34.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:680; refs: fb1d1b96883b48bd9d52f35725adfe7d
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: c6bb57fdde174b5ba2ba02bfe2cf1d9e
- **34.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:684; refs: 8f49e178932b4282a76c3b9c37191db0
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 4aa03246ff1b44e996dda07c35dfe990
- **34.47s | G3** Tactical recommendation selected; obs=gga-1:blarglike:520; changed_cpu_decision=false; visual=unclear; refs: ab52cdea3a9c406781fa4da67a864da5
- **34.47s | G2** Entity state changed: threat moved; state="moved"; refs: d7f7845042dd47deb381d0f267668a5b
- **34.47s | G2** Entity state changed: threat moved; state="moved"; refs: 5149fda5fc2543239fb76872112ab0f2
- **34.47s | G2** Entity state changed: threat moved; state="moved"; refs: 8eabdd79ced7498bb56c76106c6f4be4
- **34.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:688; refs: 0467c110cac7457582ad467d1bf60eec
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 9825a1331a734a8ca2abc34ca59a21a4
- **34.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:692; refs: b73b28559db14092802afca7dec5bc68
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: addca13f4b7047c892a6e0f963c7f05e
- **35.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:696; refs: 0ea1334e215744c1bbd1e0d571eb2ec9
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: b0b9a09f12474d929ad6ddd000866fa9
- **35.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:700; refs: 6f292ba3c7bf4d2db034ec3eef809261
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 4a4ca2c693c447eab1c05fe54ba41484
- **35.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:704; refs: f186c8a48aba495bb91375438eef513d
- **35.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:708; refs: 1ee72f1177e04b79a2c3b340bbb1b255
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: aa0ea932974d49e5bf1f42f42aef9e72
- **35.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:712; refs: deeddc99ff6e44b1b610bf79d420eb6b
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: c28b555ebc9d4f23a3f4ca270087f059
- **36.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:716; refs: 113c5e5fc7304fb897f9614aa2e7cd61
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 723b32ba033543f48bcc55965c6f8e21
- **36.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:720; refs: 12c3f33e47fa4c74a624c6276c96965b
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 8b427ef774484faab262e5c04457ab97
- **36.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:724; refs: 236551c40e1c43c08dea29885efa181f
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 125f327c1b96403385846a46b50a29bf
- **36.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:728; refs: de8fe5d6f5074e49a851075160c3a454
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 07ef69753729496cb8cd8f264f8fcad8
- **36.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:732; refs: 72da598063604816b6374711044679e2
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 347bc866afbb4dea9a47ce8c23539dd3
- **37.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:736; refs: b566c9a980e5478e947dae2baedba6a4
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: a14ca3c1f4f34e6ca6c0afad04d4394d
- **37.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:740; refs: 9826c42515a24b6fb8ec640457165c9a
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 1b0c5c9cea7047a486f623a47f6b27eb
- **37.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:748; repeated 2 times through 39.2s; refs: 621dd8a89d3341df9818143890a77988, bb968377df424c5ea282bb179a8c85cc
- **37.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:744; refs: 833717ac7def4987a24abbaa3b0c2bff
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 09246ede68c341ae9bcd85ca0d268a4c
- **37.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:752; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 18 times through 41.0s; refs: c1d89ddcf1044204afdf6098209d0af7, 1edcf08fb1a840b5a28878ee1a31a09b, 5d38d50959a84d81b62c90f333d1f727, +15 trace refs
- **37.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:752; expected_effect="produce the documented effect of ArrowUp"; refs: 2597f005aa7a4ed0a62ee9af4e4e8dec
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:752; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 39.4s; refs: 195e84fce9474b8990709df4f4eb7ee5, 67aea1d9d36f4ec0bfb430c7620b5178, 92b2cf733af045dab40f6f74665ac212, +7 trace refs
- **37.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:748; refs: d5d6f165cb15455cb44920ee2240e458
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 83091fd72677400f97b0544b7704a594
- **37.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5bb4ca24d02245b1af8180b293d47f1d
- **37.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:752; refs: 9d963f3c729f4619bae655376227ae6a
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: c8028535b59347bca4fa6bd49a1de9b6
- **38.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:760; expected_effect="produce the documented effect of ArrowDown"; repeated 5 times through 39.6s; refs: 3e2d1843ffe248c19beef2ca38432416, cb13535cd83c46e5abe999d60ea747dd, a2e11bb7a6d540aca7c7e52a86df720f, +2 trace refs
- **38.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:756; refs: 7178f20e8e1b4fc287f058c9794a453b
- **38.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:760; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 7129a1e5ddf148a8b8d27fb8cedf01b1
- **38.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:760; refs: db8b37270c024f35b3a7fa6af8e97e82
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: d906c2cac96040edab95d926a90e900a
- **38.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:764; refs: 7627e8f2f5bc401c9ef78adc2082f562
- **38.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:768; refs: cde42c3a137744879d086c8cbb2aa618
- **38.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:772; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 29046137f5f74517941b88c6fea3934f
- **38.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:772; refs: 1906a731d5b548c2ab40889828614393
- **38.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:776; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2a8461c96b244023be018c4320e0d8db
- **39.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:776; refs: 24ebc5c1271e4134bacc940d50a9e1f7
- **39.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:780; refs: 142fe925079d4699946d96dcba37c660
- **39.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:784; refs: a838712f01e64f7b9084bdc92719f2b3
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 1f21b485aec045c796dbd107155df1d4
- **39.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:792; state="success"; refs: 3c7d46c2906446e3ac5c22aa3cbcb103
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:792; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 0bcbd0b2fdfc4bb9bbca4f12851646cd
- **39.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:788; refs: 7962166b04a14bf7a0017e7a7b2f707a
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 88da7d8eb46e414e890f8412a6db7d26
- **39.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 9553cb0b71d14ff292a696752d1aa366
- **39.80s | G2** Lifecycle success; obs=gga-1:blarglike:796; state="success"; refs: a7aefcea6d624b31815e9cc452e0d35f
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:796; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 40.6s; refs: af71e3187b284d53b6c932078a0b8280, beb029b165804020ab78e35bbc896736, cda3c69e2555440bba2ee2a58846aef2, +2 trace refs
- **39.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:792; refs: 59ee0ea804944cb3b2c1978681f904b2
- **39.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:796; refs: 98a6c65e9cdb486597f4b338c16cc1a8
- **39.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:796; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b3268cd3b9d24c67ab9e3a9bb0ca97b3
- **40.00s | G2** Lifecycle success; obs=gga-1:blarglike:800; state="success"; refs: 39e3376c89e748b9bfc5b63594d0f85f
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: a0512356a1f542369bb048076ba38d0d
- **40.20s | G2** Lifecycle success; obs=gga-1:blarglike:804; state="success"; refs: 02e512040d3843128de8b63f642eca43
- **40.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:804; refs: 3fddcba242b14e2b9d4a752949cfd78f
- **40.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:804; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9fdd4957e60549a4a3134e08d824a451
- **40.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:808; expected_effect="produce the documented effect of ArrowDown"; refs: ce40f9916d7740eca486027d45e90878
- **40.40s | G2** Lifecycle success; obs=gga-1:blarglike:808; state="success"; refs: 4a43c26a60194f2499c972b5e97e28f2
- **40.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:808; refs: 178c854b845f41e386cab4c989f733c6
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 029df497d5284da8ae78ac818027fb62
- **40.60s | G2** Lifecycle success; obs=gga-1:blarglike:812; state="success"; refs: c17fa6e77cd447e38ef81ad3217079ee
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: 704b961c009b4c13adf7026e512a72eb
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2335c73dda35489ab1612a26fbe13942
- **40.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:816; state="uncertain"; refs: f6e4872fb40748b98f88a64380c11f75
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:816; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 36 times through 47.8s; refs: daa0946e98db4ae3a45d4f75c79374b7, 288e663938c5447c9820bcbefb0c41ab, 21be097b08134df1938ad42d4446d842, +33 trace refs
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: d8d6b8819cd340fba2b3a1f78a0b8049
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c1c5e6bccb734ab6a84476db9ecc3186
- **41.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 2181becd7d30447788ce82d04679b985
- **41.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:820; state="uncertain"; refs: 3e9d63789dbc40d996b07300a35eb04d
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: 2e82f2e90fcc4434b31642ba2173a6f1
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 99f96d9c70d944e8a4216dd5030af05c
- **41.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:824; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 41.8s; refs: ef9eb941542c4e58a31ce9fa552b8340, 8acbe33fdc234af3833058f3bef5ae23, 0ba0465331084e3796ecb5c4276561fe, +1 trace refs
- **41.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:824; expected_effect="produce the documented effect of ArrowDown"; repeated 8 times through 44.0s; refs: 5d8a23026a7d4c1b8be7777bcf67b772, 85dcf2dec3134c8485855c0f6e97b71d, 62d5ffd90b0c4232a3ae19925632939f, +5 trace refs
- **41.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:824; state="uncertain"; refs: 09e0af376cce4f1cba40db5023d8298d
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: e8c3ddbddda14a478e807d4d19e877cf
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 054a064b8f1945a58b57b272da6b63e4
- **41.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:828; state="uncertain"; refs: 8dc0456da3dd47a996368eb9c8e1a8c1
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: e1d6912ebc3c4eed8aad22e36c2eb7f1
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: fbd7beb8fd194d098189b7368ce140ae
- **41.47s | G6** Learning update: action_sequence; obs=gga-1:blarglike:628; outcome="repeated_stagnation"; repeated 3 times through 61.56617862707935s; refs: f86d7d831d4a4bbbb68e68086609480d, 6e4b08ab5ec94588b20bae3320f9c94e, a7ef83c492df4de2ba0350124e1cfc2f
- **41.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:832; state="uncertain"; refs: 262eaaf3a9cb483a8fb9f371350f6b71
- **41.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:832; refs: 727b337d08c4409cb4f16359d090902e
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: f2780228ea2b4fa699d84950de7da4c0
- **41.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:836; state="uncertain"; refs: 6ae2994d448e4e5281fdbaf299f7d55b
- **41.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:836; refs: 8d55000f03a6413882cbea757e2f8936
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 30420cba42b945399a2461c9cf2a1eda
- **42.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:840; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 30 times through 47.8s; refs: bec9421603d64919bc37f431f59d6e1a, 73a3ce43efff43f696c121d9e0175db7, eb727c353efc4cf4932b7ac1ce7985de, +27 trace refs
- **42.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:840; state="uncertain"; repeated 2 times through 42.2s; refs: b98c103499a64e91b491fb893ccb64f6, 1bf8a0476e644ce5a5385a45499471f8
- **42.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:840; refs: eeaf984d13d34ba2b8fc01b7c6291899
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f23220dc23df435fa12ebae6230ab35a
- **42.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:844; refs: 835badefe5e44426bdb0a40c6a34d3fe
- **42.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:844; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 973e357088f64a09a8d0bb6bed18cbc6
- **42.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:848; state="active"; refs: 8b4a0827c34d4881843b413a4086d620
- **42.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:848; refs: 3cf97febc1e042e9b06a36de098dd154
- **42.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:848; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9700ee6339c14d0c99c4f8e5d98a0e51
- **42.55s | G2** Entity state changed: threat appeared; state="appeared"; refs: ee7c325be8624cd2b5d8e5f75c12d94b
- **42.55s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 42.82595662109088s; refs: e133f443622748ecaaf26622409fe54e, dc4248c79025484ab52016d72d561363
- **42.55s | G2** Entity state changed: threat appeared; state="appeared"; refs: 06f6583caa204a9dbabe7b853bdaad0c
- **42.55s | G2** Entity state changed: threat missing; state="missing"; refs: da20feb0ec4d41b583eba3c1c5f161dc
- **42.55s | G2** Entity state changed: threat missing; state="missing"; refs: 4d756646093046e1acde72853c0f8223
- **42.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:852; refs: c0047768861b4adbaed4ac6936fca588
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1a600c58c1644383a6930615958d1679
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 0481b17e0ea04cb9b5f53dbafec7ceeb
- **42.83s | G2** Entity state changed: threat moved; state="moved"; refs: 2714cd8731704a619ad25727fc2268ea
- **42.83s | G2** Entity state changed: threat moved; state="moved"; refs: c0c44df517744535b4942800f78879e5
- **43.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:856; refs: db7c877343f649239e3aa46fae5b4d2b
- **43.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:860; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 477cc323f7df4b9b844780d2969b8708
- **43.11s | G2** Entity state changed: threat moved; state="moved"; refs: a4bcff92490f4b45857de4aa7d964181
- **43.11s | G2** Entity state changed: threat moved; state="moved"; refs: 635669a0a14340119b4643620adcff53
- **43.11s | G2** Entity state changed: threat moved; state="moved"; refs: ce82d83a7fa94ed9a21469c79f660cd7
- **43.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:860; refs: 50a275b6b59845a9bdec22482c5cfcdd
- **43.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:864; refs: c7276424983e41f3868f1d2b0a66fa82
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c8adaa654b7043d3818a3b1f4a9d7f88
- **43.40s | G2** Entity state changed: threat moved; state="moved"; refs: e86cd9c3586d48e0962253bcb3bc516a
- **43.40s | G2** Entity state changed: threat moved; state="moved"; refs: 9452689043414107be9aab496b333bb2
- **43.40s | G2** Entity state changed: threat moved; state="moved"; refs: 34a89b63f5254c318d4f4922e549cfb8
- **43.40s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:868; reason="alternative_visual_anchor_missing"; refs: 6f275d4588184b0e8eab1552a521c0aa
- **43.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:868; reason="alternative_visual_anchor_missing"; refs: aa8452d5108f4223b7a27695613b4174
- **43.40s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:868; reason="alternative_visual_anchor_missing"; refs: 58a17cad024545cdb3e883f7c8d7c181
- **43.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:868; reason="alternative_visual_anchor_missing"; refs: cbdc363b061444e4b5f112995647d4ad
- **43.40s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:868; reason="alternative_visual_anchor_missing"; refs: 34ae52b592454bfd8ebe8d07b9abbe4e
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: b4e15712632f45cf80868880af8a7263
- **43.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:868; refs: 2ca64b899738458aa4d36f442bf96982
- **43.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:872; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 9b98c0fbc08e486489743c53beabf2a8
- **43.67s | G2** Entity state changed: threat moved; state="moved"; refs: 023e50f0432940ed9311a13fc5dca540
- **43.67s | G2** Entity state changed: threat moved; state="moved"; refs: 440b980c1f4c4e089241259c7d962d63
- **43.67s | G2** Entity state changed: threat moved; state="moved"; refs: f933af4400794404987d608ec13dc949
- **43.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:872; refs: 32ea97b24936477e97f199947a0a9994
- **43.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:876; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: b7fbc9598dc544a787f1e71ea3317670
- **44.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:876; refs: c6bd6cc5ae9e4c04adb262b392fa0699
- **44.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:880; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 744527d7c9c74566b192ba939a94ad32
- **44.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:884; repeated 4 times through 49.6s; refs: f5721ae1438a477ba5abe170376ea8ae, 4af45372b57b43d2b57949e15b37421b, d4ddd9fdae5942b78f35423fff2717ed, +1 trace refs
- **44.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:880; refs: 1c2e34d1d8a84624a619e6c7129a57a6
- **44.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:884; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 0f9851d1837247c196883bc7bffb18d0
- **44.23s | G2** Entity state changed: threat moved; state="moved"; refs: b7d2cdeb113f4fdba4010643a24be53a
- **44.23s | G2** Entity state changed: threat moved; state="moved"; refs: ddf0b1463ac94ab1a21fbd677cb8c046
- **44.23s | G2** Entity state changed: threat moved; state="moved"; refs: 2c2efc5c2fed48ff8b08a983ff116a81
- **44.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:888; expected_effect="produce the documented effect of ArrowDown"; repeated 19 times through 48.0s; refs: cf968b0563104d298f4cfea75641f21c, ecd5dc540d314734a4e5c19685e95d1d, ef808c6467e2421fbff8f3806559ad50, +16 trace refs
- **44.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:884; refs: b66c8f72c91c4ad6be46ae2a21638689
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: c3293a333ead474782e07865f25b5faf
- **44.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:888; refs: bad0b100932a46f1ae103f0ba4b4fbf9
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: cdf090ea096d4f3ba5e220567bca497b
- **44.80s | G2** Entity state changed: threat appeared; state="appeared"; refs: 819c009838084279bbf852dcfc86ab8c
- **44.80s | G2** Entity state changed: threat missing; state="missing"; refs: b2f45eb036bc419bbda75e06e42f5bb9
- **44.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:892; refs: 0416e3fd2fdc48af86d9bdbe4cd1b868
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 1195c1be1a2b499fa6350f00180057a4
- **45.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:896; refs: a60469ceb6124f47a1c883e67d4b6ef4
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 064d7bea8f3a48f58a7e8a94e632d664
- **45.09s | G2** Entity state changed: threat moved; state="moved"; refs: 10e640c59c344aa5b7866355660975fc
- **45.09s | G2** Entity state changed: threat moved; state="moved"; refs: af16615444ed4fd29d576c0dcfc1e979
- **45.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:900; refs: a659c82fdff14b82b14fc1ace87fd01b
- **45.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:904; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: aa143bc8cf374e5b94ecd0ee13956eb4
- **45.35s | G2** Entity state changed: threat moved; state="moved"; refs: e03a35d37d1c40a2954474a4f8ea976d
- **45.35s | G2** Entity state changed: threat moved; state="moved"; refs: a2c90592f9b544e782b93fda2ab0e080
- **45.35s | G2** Entity state changed: threat moved; state="moved"; refs: 314ed9e1c41e433985a5148c33887211
- **45.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:904; refs: fe66d89b43494205a4b3274d5fcbe571
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: b07c76c81e5c40e898efad5a23496b2e
- **45.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:908; refs: aa46364ad54d476180b40ae30b166ae3
- **45.63s | G2** Entity state changed: threat moved; state="moved"; refs: 237016efc5a74fc88858be7383ddf4d3
- **45.63s | G2** Entity state changed: threat moved; state="moved"; refs: 34da327747554cdcb8c5ab8232287859
- **45.63s | G2** Entity state changed: threat moved; state="moved"; refs: 7e534e86732241e2ad0d1253089164f7
- **45.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:912; refs: a9bde5fdb22841e0987240f3a9807196
- **45.92s | G2** Entity state changed: threat moved; state="moved"; refs: 64f93e8673324f2eac6d3a841c49b436
- **45.92s | G2** Entity state changed: threat moved; state="moved"; refs: 89ed832fd43d4e56ae1a21ab6256bfef
- **45.92s | G2** Entity state changed: threat missing; state="missing"; refs: e598ba653e9744fc9aba27fbabe33b43
- **46.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:916; refs: 05d2e0190c1841a08be1b049b6d95e68
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: daec41ae2cb148f3995fdd30ac66429e
- **46.19s | G2** Entity state changed: threat moved; state="moved"; refs: 6aa962ff92e64bca9676d96fbbebff05
- **46.19s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 7441b750bf484707b32714c9581ffeb1
- **46.19s | G2** Entity state changed: threat moved; state="moved"; refs: 8a53f2e17c544847860034851fb95c16
- **46.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:920; refs: b48211dca23c4cb79a2c0f69a79226b9
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: e10f68addff6447799299c7985f6ec9e
- **46.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:924; refs: aace9840b9c943b3bdfbc7c90a8e335d
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: db09e4fa5a33411c83a03bb655f1e34a
- **46.47s | G2** Entity state changed: threat moved; state="moved"; refs: 524b1c80d4504c6c86a3b70b6e8e7378
- **46.47s | G2** Entity state changed: threat moved; state="moved"; refs: 921810f1dcb24ad48691aa3700eabb2f
- **46.47s | G2** Entity state changed: threat moved; state="moved"; refs: 376e6653bc774b0698b8bd9979df4635
- **46.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:928; refs: 0918ab281d7c4137a82b3c6d5419534b
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 0bc9bd5b2350482a94c9d83045197590
- **46.74s | G2** Entity state changed: threat moved; state="moved"; refs: 30b911263a4040f7b7455ece7e69c1e9
- **46.74s | G2** Entity state changed: threat moved; state="moved"; refs: 918ee7f663f9438babbd6e96307946be
- **46.74s | G2** Entity state changed: threat moved; state="moved"; refs: e09c9027aee74c3199f05b8b9ab32cce
- **46.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:932; refs: 1d272c16a0584a049223a026f3866ba7
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: a65a25a9508a450ca30f707589a9cbaa
- **47.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:936; refs: e3a2d2c5d433492f91c840a6bf4ece0e
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: aa2fb3b150b04f16bf13ddadcc605bf1
- **47.03s | G2** Entity state changed: threat moved; state="moved"; refs: 6a42715659714b4c9e997adfb4e69746
- **47.03s | G2** Entity state changed: threat moved; state="moved"; refs: 7c8461f3a3244ebb98d08bcf17061139
- **47.03s | G2** Entity state changed: threat missing; state="missing"; refs: f447d26fdb8f429e9174ca64c2bd11ce
- **47.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:940; refs: 1355abd0f35d421f97b8872d15b7cdf2
- **47.33s | G2** Entity state changed: threat moved; state="moved"; refs: d7844de504db4444a768c01b8c4a4ecd
- **47.33s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 33984db5a4b843489fd1821bef9c64fc
- **47.33s | G2** Entity state changed: threat moved; state="moved"; refs: 08bfed50666b45f2bf7392f6ba0ce43c
- **47.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:944; refs: 8bef9ae85a9d4e27a9a826fbd9d984c2
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 16655bec60ab469aa5af2c48c3d55b3b
- **47.57s | G2** Entity state changed: threat moved; state="moved"; refs: 5a215c2508044a3384fe626de05e7497
- **47.57s | G2** Entity state changed: threat moved; state="moved"; refs: b20433d0a1f14760bf3f647076ffaf12
- **47.57s | G2** Entity state changed: threat moved; state="moved"; refs: 29bc6a69998b4739a3ff329371f7368f
- **47.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:948; refs: a16eaf8aa3ab40f9ae70986c7f384e5d
- **47.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:952; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: b38467641a864dc7ad67385ca32cede8
- **47.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:952; refs: 813832d9152c463382e1a438ee985d2b
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 62e39d4c76f542628e6155c03bee8760
- **47.87s | G2** Entity state changed: threat moved; state="moved"; refs: fedafd44c6e04d388f9d744c2cf6ea04
- **47.87s | G2** Entity state changed: threat moved; state="moved"; refs: f02e379058a24cb6b375c0279295facb
- **47.87s | G2** Entity state changed: threat moved; state="moved"; refs: 37c042e84fc74e98923f6ed272931736
- **48.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:960; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 8 times through 49.4s; refs: 30fda7a2d7814f84ae43122cb4c04b63, 51e99d87f3594b9abc9ee0383dd63c7b, f76b41e2da184e8b9de145a065df76f5, +5 trace refs
- **48.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:960; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 49.4s; refs: 39b5f7a784304869bf28fa4d5d473aaf, 0e85854612384dfc9715ef7dff7301c9, 0eebca4c278b4dd3a42ec9281f376b73, +5 trace refs
- **48.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:956; refs: ebaf454561664a27b0f5249024aa6395
- **48.14s | G2** Entity state changed: threat moved; state="moved"; refs: 460dbb70ffc64d0ea62290cfc4d4ef69
- **48.14s | G2** Entity state changed: threat moved; state="moved"; refs: b227702cff3b49919cbb3a88bb1b3fb7
- **48.14s | G2** Entity state changed: threat moved; state="moved"; refs: cb0db19abe4a4baca431b2fea0dc7d8d
- **48.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: eb12c25f57394c868b74267e48c9e5ba
- **48.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:964; expected_effect="produce the documented effect of ArrowLeft"; repeated 8 times through 49.6s; refs: c499680ee3cc47daa5c8ecf33a2674f3, bf5458778313499cb6cb247d5d1fb84c, cdbc1baa25fb4725a3a76024c03f1227, +5 trace refs
- **48.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:960; refs: 147bf3ae06a0449d92848c3c3f41c1b4
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2f8cc300516c448ebd3c778e6e4df679
- **48.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:964; refs: c498a5ef6d67486bb4a70ecb44b5781c
- **48.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:968; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 1dd06458cf23452ebc0c9e1124a12871
- **48.43s | G2** Entity state changed: threat moved; state="moved"; refs: f2d9d6be9de847c08b6a2726b40d9dc0
- **48.43s | G2** Entity state changed: threat moved; state="moved"; refs: 97cbc2c5bad443ccae8c78813c89e6d0
- **48.43s | G2** Entity state changed: threat moved; state="moved"; refs: ff024157bb84411a82a90a99014de99e
- **48.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:968; refs: 13dbe79e48e0464d83288ca3a9e41b70
- **48.71s | G2** Entity state changed: threat moved; state="moved"; refs: fd69048019754d30a2e6d2122cebdd7f
- **48.71s | G2** Entity state changed: threat moved; state="moved"; refs: e4cf32cfe138415bad9d81fe503821b1
- **48.71s | G2** Entity state changed: threat moved; state="moved"; refs: 9cab25304169464a9d826701f7fe5464
- **48.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:972; refs: 6fd9c477334a4f49b5be01a78cdb51df
- **48.99s | G2** Entity state changed: threat moved; state="moved"; refs: 9fef9ba051c34a5e850f0e240b1fc8d3
- **48.99s | G2** Entity state changed: threat moved; state="moved"; refs: 10cd6e049b7e425e954a5976074ce494
- **48.99s | G2** Entity state changed: threat missing; state="missing"; refs: ecc189a390ab4aee8279baffb1c3ce9f
- **49.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:976; refs: b40d5f121ae84b59ba963832741fd621
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 9d352bc599ca4990bdef8c8cd98d1c44
- **49.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:980; refs: 6edeb6a37ec446efa6f81d465d55657c
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2dcbb83797e24d8684d8388d88a8fe59
- **49.27s | G2** Entity state changed: threat moved; state="moved"; repeated 3 times through 49.82138912100345s; refs: bd4f0d1f0dc24a509e3755e0d47d4ff0, 6ff04d544172488795495c48dbbe9b90, 0183f0f3139f4690a0f3e1553d7f2921
- **49.27s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 821cf95fae6e46ae9e4f2c35a036dca3
- **49.27s | G2** Entity state changed: threat missing; state="missing"; refs: ffc7151d9f5249869536ca837f900052
- **49.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:984; refs: 96496ef8c09144adb8159b8fffdad53d
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: dd75f623e6454eb3b6aba7051086b75f
- **49.55s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: c351f3efb2e5465781c93c4a4a745a18
- **49.55s | G2** Entity state changed: threat moved; state="moved"; refs: 9e6bdcd8d6c44b5c8b9b9995ad84203d
- **49.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:992; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 51.0s; refs: dba6d10c456841b5907d47e0b1f21122, 6ac2a4c803454ad0b88ba19ac6d4df49, 1aaa4d2d95014d168e47e102790b51c8, +5 trace refs
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:992; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 51.8s; refs: 7835cf31f9e549648eb9624ededb3d16, cbb66cbe0f27431a8eaa7deaea966a80, 614055940e364b0b887b162597f89e58, +9 trace refs
- **49.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:988; refs: a4254fe030c840e698d04eb63618fc5e
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: c7ffc2a6395842409c4cfd0897ceb6a9
- **49.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: aec38e72036048788542169ee7bf6352
- **49.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:992; refs: 6d5909ac0adb4e7f9d6fa32a09871e0d
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: b07cb3fad9f34e7b97c5e0e790130744
- **49.82s | G2** Entity state changed: threat moved; state="moved"; refs: 1d119a0284304bf69a9d113177cc72e0
- **49.82s | G2** Entity state changed: threat missing; state="missing"; refs: 293f45bfa80e44feb7b401fcfcb3172c
- **50.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1000; expected_effect="produce the documented effect of ArrowRight"; repeated 6 times through 52.0s; refs: dfa7a6dc9ba24a089d65fad9c376287f, 6026bd2e813c43689d5181ab42a55321, 723d132f2a2d4fb696d66ca0dfbbe64a, +3 trace refs
- **50.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:996; refs: 72ec9e3ab35e426ba4018f2a818de9b4
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 197c2207ca0a427a9f422d718f63ac58
- **50.09s | G2** Entity state changed: threat moved; state="moved"; refs: 2c473f31de884af387f1217fd8676031
- **50.09s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: f7a58ba562e14177b442c78e6467bda4
- **50.09s | G2** Entity state changed: threat moved; state="moved"; refs: ec82078aedc34df1b8f702382047d328
- **50.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1000; refs: 520a3b24c9434e03816d537bfe6360d3
- **50.38s | G2** Entity state changed: threat moved; state="moved"; refs: 4d1f3b20a23044e9b716a22a2a909f83
- **50.38s | G2** Entity state changed: threat moved; state="moved"; refs: 56597061eb0540a0974d85d804773eae
- **50.38s | G2** Entity state changed: threat moved; state="moved"; refs: 72e16b7adb2e4516a4594b59ddb1496c
- **50.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1004; refs: 883e620f9a8148f29b56945fb2d21a6d
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 0ef88921654b422aac013f93d0679e24
- **50.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1008; refs: dc32b0da0f1e44608d7f973f016eecd1
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: d67ed772a9bb4e7ab3fa64277178d6b3
- **50.66s | G2** Entity state changed: threat moved; state="moved"; refs: af49654cc48849eaaa2ff8d1d66e628b
- **50.66s | G2** Entity state changed: threat moved; state="moved"; refs: 609d20b532fa4d34bf7bb2b778ab3f7f
- **50.66s | G2** Entity state changed: threat moved; state="moved"; refs: e2393f771ba043b48e482f7f2a5328e0
- **50.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1012; refs: cb7a559a32b54a418f1e4c7b27e99cfb
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 41d1455cd87f4c42923ecdb7da60e58e
- **50.94s | G2** Entity state changed: threat moved; state="moved"; refs: 8be2dcc0d4d244f29c587b9c5f4cae99
- **50.94s | G2** Entity state changed: threat moved; state="moved"; refs: 1ca2804ccb5f44fbb112e473fd201751
- **50.94s | G2** Entity state changed: threat moved; state="moved"; refs: 9f6cef48eed943f4ad5320c1526019c7
- **51.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1016; refs: 7c61e2249a6c461b984c10c792e9d4e4
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 57d7a62fda644a43bad7a2964b1f38c6
- **51.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1024; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 51.8s; refs: f0da86fb9ac048c6a948ad9c338dd8de, e479d05bc5d34084964cae5171250026, 82d426f95cb447b4bbe5ddbdde2447af, +1 trace refs
- **51.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1020; refs: f1bb3e218ed94a4296986b206ba2556b
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 12fd141cee4449e0926424a5c403c314
- **51.23s | G2** Entity state changed: threat moved; state="moved"; refs: 4d3dd353ee99495c8625fff148516c25
- **51.23s | G2** Entity state changed: threat moved; state="moved"; refs: 0c9bd2179d5545fea0a94c0feceec780
- **51.23s | G2** Entity state changed: threat moved; state="moved"; refs: a4cfb305a28e4061abbca6b8a9608fa3
- **51.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1024; refs: f76fee4dbf33438db5892a0b2589566e
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 6a5924fde34848e58e34b1cf550e1a55
- **51.51s | G2** Entity state changed: threat moved; state="moved"; refs: f7b96dbe50dd495f993386d684f595fe
- **51.51s | G2** Entity state changed: threat moved; state="moved"; refs: 5fec7464d85d47ab9f1831bd501e08d8
- **51.51s | G2** Entity state changed: threat moved; state="moved"; refs: 7ecdf145cb374ee1bff70cad5bf3ed30
- **51.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1028; refs: 4c23fd7456cf4c4db6b7e9d7b3577c2b
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: f1abd3b3f016460395a07a3ee1a6bbfe
- **51.80s | G2** Entity state changed: threat moved; state="moved"; refs: 60e625ccd4d04d8a85290814b9c352bc
- **51.80s | G2** Entity state changed: threat moved; state="moved"; refs: 25b13d12384748018136c8e2a25e603d
- **51.80s | G2** Entity state changed: threat moved; state="moved"; refs: bead9b34b6314fa9b0383856564bb10c
- **51.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1032; refs: f996b81c1d8846fd8847d0f6dcde100a
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 85cf541c85ff41f3b93e774561686010
- **52.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1040; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 53.4s; refs: 54ef05d876ff444e8c80e71f06f5913b, 0096299110e84097aba42a798fa4ee09, b8ce342b0b0b4b9a976d388fc6f08811, +5 trace refs
- **52.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:1040; state="success"; refs: a87781260fc94abaa339808546f4c35b
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1040; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: a8ed25f11e014a38950eeaec451b3a50
- **52.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1036; refs: 2a98a07f79cf4b2fb350e590ff4ea6ee
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: d9d0b5cd9cd149f5b7b366a3534ca79e
- **52.07s | G2** Entity state changed: threat moved; state="moved"; refs: 3746de15a1394b498dd961d93a962ddc
- **52.07s | G2** Entity state changed: threat moved; state="moved"; refs: 2ec57ea0decc481ab13870b921c95bc4
- **52.07s | G2** Entity state changed: threat moved; state="moved"; refs: b4eb8246da684c21bac6a435852da159
- **52.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 727c496a78df419998b18979d6c8bc60
- **52.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1044; reason="lifecycle_state_not_applicable:success"; refs: 139d30d147334279a80a7f81c854a3ad
- **52.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1044; reason="lifecycle_state_not_applicable:success"; refs: be68c1d47b7f4f88a37ec255ebc9bda7
- **52.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1044; reason="lifecycle_state_not_applicable:success"; refs: bd99c47d6eb641d59aa2f7a53ce17647
- **52.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1044; reason="lifecycle_state_not_applicable:success"; refs: 91ae245d7da44e6787ac76e0466499dd
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: 2841fa1e46bf4950becd4a4966c56338
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1044; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 53.0s; refs: d405c06af5d44be1ab1aac131a2f7ac3, 5375ebbc6d1147969e75166966583bfc, 741006b18e7f43c68390430eebfb563e, +2 trace refs
- **52.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1040; refs: 62e747305e564e039c360b4c0d07780a
- **52.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1044; refs: 46756d0b8d7b48ab98890aa5d518d67c
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b500f3b621c946c99eea2c6482c39543
- **52.35s | G2** Entity state changed: threat moved; state="moved"; refs: aa8006417a014ab4bbffeb09847fbf7b
- **52.35s | G2** Entity state changed: threat moved; state="moved"; refs: ff27766425684ecf89622e4de0397257
- **52.35s | G2** Entity state changed: threat moved; state="moved"; refs: f7441a2c04604666b1750f193ed43227
- **52.40s | G2** Lifecycle success; obs=gga-1:blarglike:1048; state="success"; refs: 6e4d95c37ddd4310b8b3d1c4892c9d0f
- **52.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1048; refs: fdd5c7ced505453bbe026588bd0ad2a8
- **52.60s | G2** Lifecycle success; obs=gga-1:blarglike:1052; state="success"; refs: 9dc164572413495f898c4735a8e733ae
- **52.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1052; refs: 78b6e0d31a1c4a1695efc9206d4f307b
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 121e0d8e9ada48e9930c5a1644bedfd8
- **52.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1056; expected_effect="produce the documented effect of ArrowRight"; refs: 1f844d46e1ab424288ed58871c2f79ae
- **52.80s | G2** Lifecycle success; obs=gga-1:blarglike:1056; state="success"; refs: bd1981d3b6f04c7bab197aba345a6cc6
- **52.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1056; refs: b52078bcb0cb49049d7350885a9d3e40
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 12b821a9df0045438faa4d4338d3be5f
- **53.00s | G2** Lifecycle success; obs=gga-1:blarglike:1060; state="success"; refs: 4fe366fa6e364fb9b3478eafd5f3785c
- **53.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1060; refs: 451b0db7971240ce8ed36517bd86b0d3
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d3ac54653dcd4fb998171a053bdfc600
- **53.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1064; state="uncertain"; refs: f97c0ce0a2c8403d96317082ada02bbf
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1064; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 57.8s; refs: c09467aab737432c9c10d2da0745c5d7, 45d3ff7d641b4cc6851fc0dd6a626e89, ef31dc53c1324253a34b6f312bc237a6, +20 trace refs
- **53.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1064; refs: 3d8d8caa0ea64c2491c166c0edfb9e79
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5773837e4bf6422589af9eb468a63155
- **53.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: e7c67162c9fa465baf3ff3f8fc21efd2
- **53.40s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1068; reason="lifecycle_state_not_applicable:uncertain"; refs: c18f774327fa41b799f708b10127269c
- **53.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1068; reason="lifecycle_state_not_applicable:uncertain"; refs: 3e203d59fae04521b0e7d654d4efb255
- **53.40s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1068; reason="lifecycle_state_not_applicable:uncertain"; refs: 67b55a9cb51246bba8a86bba208942c7
- **53.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1068; reason="lifecycle_state_not_applicable:uncertain"; refs: 19d8e9da52594aac82560286762da8c4
- **53.40s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1068; reason="lifecycle_state_not_applicable:uncertain"; refs: ac4f71ab7bef419ea889074bfcbb4779
- **53.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1068; state="uncertain"; refs: 0b78bf9fcd2542ec917a6bfb93a208c9
- **53.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1068; refs: b3878a9845794183abfc7ace0200e8c1
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+55 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9bfae732a38a4e7e94581bbbe7949e60
- **53.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1072; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 54.2s; refs: 8fc83e2be0b741cda49429067d0f58da, b9a53a0776414d4a846939afc401fcae, 955dbb4e75524b9c9355bec4a08ab1c3, +1 trace refs
- **53.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1072; expected_effect="produce the documented effect of ArrowRight"; repeated 11 times through 57.8s; refs: 997c696b48c341e98dd3160a2b863285, 349f1464939341c59119a504dd1dfc40, 2624fbd5f99b465aa1611fe815fd822f, +8 trace refs
- **53.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1072; state="uncertain"; refs: 4158cfe47e22496f9b8ac82326ad22ef
- **53.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1072; refs: 8b875ba8975e4ce59138b618aba3dbd2
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=55 (+3 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=55; refs: 2e5bbb8f150443788f1a398dcb314091
- **53.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1076; state="uncertain"; refs: e7deb932909242a1b67252effbea7f8a
- **53.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1076; refs: d521bb475eaa4aeba8f7a9db039bdf28
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 2a6100755885488b965a10e630f1a6c6
- **54.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1080; state="uncertain"; refs: 2eb4fff5708346fba82eca1bba75c3a0
- **54.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1080; refs: 6914c7b75a834cb7a60405b96ac3561a
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: edf323be28804d78b8d3b84cb9d66e81
- **54.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1084; state="uncertain"; refs: a34c7f0cdb9f4cef87b43077ca79a8fd
- **54.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1084; refs: 226d927f557742e5b365a00cdaa761e4
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4beb93e9a6d04cfa9a212ce180d29625
- **54.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1088; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 55.4s; refs: fe9b1ab9af454df4b4b5449e62d06e3b, 3b00180e26964f60a300b437819ca79d, e32b7eb62b2a41c0919ebe7b677d2daf, +3 trace refs
- **54.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1088; state="uncertain"; repeated 16 times through 57.6s; refs: 12d4431dbaf44b30999e5cb8177f11fe, 7838d9837bc242439504ba86b1d16424, 228c75793e3147e8ae974ec0ffae82f6, +13 trace refs
- **54.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1088; refs: 9bc921db6bd2463795c231d897f00783
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 944b67a218714610af6dc43fd0362df5
- **54.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1092; refs: 0b763872a13a43589e2e3562ecf989b0
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9a6acd9528d34a22aca4884d9f5f2265
- **54.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1096; refs: 64b97dfb61514b3fa568440a3800d457
- **54.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1096; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ddae47e7e0b54e5b9c32eb4665ec83f5
- **55.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1100; refs: 68ba609a3b56424591ded586f683a2ac
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9275ccd333384e72bf1975efed47a4ec
- **55.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1104; refs: b97d35f20fb44fd49fbbe53e7885ca39
- **55.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1104; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4cc000e1f8494727bc21c451ab008cbf
- **55.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1108; refs: 7516b50171554417a35d440548df6d16
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c06d0362aaf64acdacc6eed38c09f042
- **55.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1112; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 56.0s; refs: 3576478ae66346adbc560cbaedf400d3, 1ca864457d94432ab5323457c73d5ab6
- **55.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1112; refs: 0fe16920c5144922917e0fdfe859df8c
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d33dff4f1bf9483fa9e8bd133ae88e15
- **56.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1120; refs: 67e03bcccf23444f956eef3945c42add
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 691ba48453dc47ca9e2503989339d8cd
- **56.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1124; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 9 times through 57.8s; refs: faa5394aa97741e883c211dab01df9d0, 28e3f9b0d8e3467caa7aa558997f19bc, cf5a83905f2a437182b7de9f791c2415, +6 trace refs
- **56.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1124; refs: 9ad8b7ac5de049ac970c065452020e21
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 86ba48a653c54943a0142e0a2f77d6ca
- **56.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1128; refs: 014c8f2487cb4ac796f52f81a7baa92a
- **56.40s | G2** Spatial snapshot changed: player=entity:a80c9e7563:yellow_explorer:1, identity=0.93, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1128; player_track_id="entity:a80c9e7563:yellow_explorer:1"; player_identity_confidence=0.93; entities=[]; refs: a7378ef51aee4db2ae662c45f5ee5a1a
- **56.58s | G2** Entity state changed: threat moved; state="moved"; refs: 5dbeb16f686043b68e632d15a1c184df
- **56.58s | G2** Entity state changed: threat appeared; state="appeared"; refs: 32b11f670bc14836a61026e2a4423a07
- **56.58s | G2** Entity state changed: threat appeared; state="appeared"; refs: 2cd2cfc345004b188438e1249bb8709e
- **56.58s | G2** Entity state changed: threat missing; state="missing"; refs: 39fc37222a6f4f70896ce5d46d8085ea
- **56.58s | G2** Entity state changed: threat missing; state="missing"; refs: d73e4bb66b5e485ca639e488bb552f08
- **56.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1132; refs: 35f027c0b6d14928ab7475ab82f03864
- **56.60s | G2** Spatial snapshot changed: player=entity:a80c9e7563:yellow_explorer:1, identity=0.93, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1132; player_track_id="entity:a80c9e7563:yellow_explorer:1"; player_identity_confidence=0.93; entities=[]; refs: 1d4c80e692924823bf4d8ba917c52dbf
- **56.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1136; refs: 2c14ea1b3a094e84b59786120ed1e645
- **56.85s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 57.4324847960379s; refs: 6cba0082375d4475b91ec75a4aa03ca9, 475af6b40b2941dc914f576b3eecd69b
- **56.85s | G2** Entity state changed: threat moved; state="moved"; refs: 90b07da48af549bbb6357e0554138a8b
- **56.85s | G2** Entity state changed: threat moved; state="moved"; refs: fc2d71ba8e3c4c9b8bf87acc50db7ea1
- **57.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1140; refs: 4326d00681e8438b8cac1e2d87837092
- **57.00s | G2** Spatial snapshot changed: player=entity:a80c9e7563:yellow_explorer:1, identity=0.93, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1140; player_track_id="entity:a80c9e7563:yellow_explorer:1"; player_identity_confidence=0.93; entities=[]; refs: 3e26364c48114b399a18bf34055bc93f
- **57.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1144; refs: cb7d5c7d828a4c709587deafc4bdccc3
- **57.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1148; refs: 493b78500f8d437392439f181413e4b9
- **57.43s | G2** Entity state changed: threat moved; state="moved"; refs: cd214a9fe2b2443388bc7ff21a0c573f
- **57.43s | G2** Entity state changed: threat moved; state="moved"; refs: bfef2a1bb1c44da29cfdc5dfb84858bd
- **57.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1152; refs: c1695b79fe2d47948ec20b29dc0f2d7d
- **57.70s | G2** Entity state changed: threat moved; state="moved"; refs: b9291a64be2d4266a90013ecce0ebaa5
- **57.70s | G2** Entity state changed: threat moved; state="moved"; refs: 44cb095c8649455aa8be282d8b2238f5
- **57.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1156; state="active"; refs: 0fa79632f33f4208b34560e5386af3b3
- **57.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1156; repeated 2 times through 59.6s; refs: a8bafe43317346f3af51796cabddd9c0, dcc35442036949419ddb47433b3868fb
- **57.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1156; refs: 8ae5425ac24c42af8fc6d78279c1fc39
- **57.97s | G2** Entity state changed: threat moved; state="moved"; refs: 4c14e469d5b243f08741ed267ed09cef
- **57.97s | G2** Entity state changed: threat moved; state="moved"; refs: 7beb848a9cb441b7ba07a536bd5b63d4
- **57.97s | G2** Entity state changed: threat moved; state="moved"; refs: d2d8afbfdfea47fcbe4183f958a522b0
- **58.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1160; reason="alternative_visual_anchor_missing"; refs: 0300962babce4767a480a26fc39be7a5
- **58.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1160; reason="alternative_visual_anchor_missing"; refs: f95fcc7393e34cbcb59741c3a7dfc42b
- **58.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1160; reason="alternative_visual_anchor_missing"; refs: 557fa2589b804430ad18d018679b95bb
- **58.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1160; reason="alternative_visual_anchor_missing"; refs: faf86bc0353d4a75a91c0ce469799a23
- **58.00s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1160; reason="alternative_visual_anchor_missing"; refs: 149cdc1af0d6492c98f81a46661ecb41
- **58.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 58.2s; refs: 935fdd9a52f548879108afee03bb2aae, 2e788e2ff60740b38c8c0ed7486f2fdc
- **58.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1160; expected_effect="produce the documented effect of ArrowRight"; refs: 0b839f76241541c5bbdbf9e7b365df05
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1160; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 58.2s; refs: 2703ff720f824d4580bbdebd6c0b95f2, ac40bc5493ff43939c5119cb0b2d7242
- **58.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1160; refs: 6013044044f4491395505adb9d5db5e9
- **58.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d8873f4c38c64faa9531f7311d0d4220
- **58.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:1164; refs: 1cdf3b6c163844669d09b7505bdc2379
- **58.20s | G2** Spatial snapshot changed: player=entity:a80c9e7563:yellow_explorer:1, identity=0.93, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1164; player_track_id="entity:a80c9e7563:yellow_explorer:1"; player_identity_confidence=0.93; entities=[]; refs: b513cb353f2c4e0c81c6c7300acb654b
- **58.24s | G2** Entity state changed: threat moved; state="moved"; refs: ee9aa40acfee4a9586b25a4b5ec930a0
- **58.24s | G2** Entity state changed: threat moved; state="moved"; refs: 79d1307cf6184314860945bca605bb10
- **58.24s | G2** Entity state changed: threat moved; state="moved"; refs: bcf8cefb35dd4fc3afb658652130c7ef
- **58.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1168; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 24520facffa3436b83a9ad589064a65f
- **58.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1168; expected_effect="produce the documented effect of ArrowLeft"; refs: 9145e52af23243e891012e7b1c76ba61
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 6e9ba39a7dce4efaa004238bdcd65e7d
- **58.40s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:1168; refs: 4f2c69dd147646338be57dea43034cbb
- **58.40s | G2** Spatial snapshot changed: player=entity:a80c9e7563:yellow_explorer:1, identity=0.93, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1168; player_track_id="entity:a80c9e7563:yellow_explorer:1"; player_identity_confidence=0.93; entities=[]; refs: 7d6c803be6c24b97b6c23160ac228847
- **58.50s | G2** Entity state changed: threat moved; state="moved"; refs: 4cb6ae2877eb4e20b70d469fa6eec6b5
- **58.50s | G2** Entity state changed: threat moved; state="moved"; refs: 6209947fde7c418a92de802ea66667ff
- **58.50s | G2** Entity state changed: threat moved; state="moved"; refs: 5459d537799f4cce87e5e4f560f129cc
- **58.60s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; refs: ed18e948ff58441a9e7dac87f2e360e6
- **58.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1172; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 58.8s; refs: 891277ec8a63456f8d99fdfd599e407b, 742061f649db484ba884431ba80ea760
- **58.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1172; expected_effect="produce the documented effect of ArrowDown"; refs: 2889ce4820214e3080d69fb2a986477f
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1172; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 59.8s; refs: dee24b91de254f37a969d88098af4391, 98ce521b125e442cb1513fb8e87f9c8a, 15e8cc4ac43c4b8e80977b16f34dbd05, +4 trace refs
- **58.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1172; refs: a03addfd1aed401d9bdce49703038050
- **58.60s | G2** Spatial snapshot changed: player=entity:a80c9e7563:yellow_explorer:1, identity=0.93, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1172; player_track_id="entity:a80c9e7563:yellow_explorer:1"; player_identity_confidence=0.93; entities=[]; refs: a34fb0912d65429990d83c18bf048317
- **58.77s | G2** Entity state changed: threat moved; state="moved"; refs: 70ec5a8f3f9342ad9ca54fd3baf5e8c5
- **58.77s | G2** Entity state changed: threat moved; state="moved"; refs: ddd5aa61e04944758dfdad9963d61324
- **58.77s | G2** Entity state changed: threat moved; state="moved"; refs: 341ff0bb3e1343779467cc33b7a72381
- **58.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 80f3f9cc372742aa8c70c9b4ddce85ec
- **58.80s | G2** Spatial snapshot changed: player=entity:a80c9e7563:yellow_explorer:1, identity=0.93, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1176; player_track_id="entity:a80c9e7563:yellow_explorer:1"; player_identity_confidence=0.93; entities=[]; refs: 44a5e45437c949639635f8076c8300a5
- **59.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1180; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 5 times through 59.8s; refs: 6d3e321ce3604fbe91634cd6cf55ddab, a2139718f5d54e568d7d8046ee6f15a1, 4d23a5bab7ad44abb09dcdd225a0f4a0, +2 trace refs
- **59.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1180; expected_effect="produce the documented effect of ArrowLeft"; repeated 3 times through 59.8s; refs: 8cffc65a09cf450b8678e687d5e1bf36, 5ad55fa42f954eb8a54481f82066dfb2, 19a8cca32484424189755bf7e8c80196
- **59.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1176; refs: 2f984508665645b186346547fa91a9e2
- **59.00s | G2** Spatial snapshot changed: player=entity:a80c9e7563:yellow_explorer:1, identity=0.93, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1180; player_track_id="entity:a80c9e7563:yellow_explorer:1"; player_identity_confidence=0.93; entities=[]; refs: bd1bf9c1305846b3b99dee2cbc663bad
- **59.04s | G2** Entity state changed: threat moved; state="moved"; refs: 4873fa5c7cf14717aa3142df05df1d77
- **59.04s | G2** Entity state changed: threat moved; state="moved"; refs: d3b361ca5c4348fea7f3aa579295f009
- **59.04s | G2** Entity state changed: threat moved; state="moved"; refs: 3eb01b095069495a93f54f5d83fc4432
- **59.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1180; refs: 1ebbf821b6e54775a66f66fd223ef11d
- **59.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1184; refs: 749308b3159547f7afc4992e87a8823c
- **59.20s | G2** Spatial snapshot changed: player=entity:a80c9e7563:yellow_explorer:1, identity=0.93, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1184; player_track_id="entity:a80c9e7563:yellow_explorer:1"; player_identity_confidence=0.93; entities=[]; refs: 4b35e0230ec44d728a519bbb8f5e49cc
- **59.32s | G2** Entity state changed: threat moved; state="moved"; refs: f61de96ef90c443f953bb460ce741d59
- **59.32s | G2** Entity state changed: threat moved; state="moved"; refs: d4e72b22d8944fffaa4b973610dccd3a
- **59.32s | G2** Entity state changed: threat moved; state="moved"; refs: a4df56378cfa45f9be948de01da6f3cd
- **59.40s | G2** Spatial snapshot changed: player=entity:a80c9e7563:yellow_explorer:1, identity=0.93, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1188; player_track_id="entity:a80c9e7563:yellow_explorer:1"; player_identity_confidence=0.93; entities=[]; refs: d2f5408d0d2644bb81ba40cfedb28e47
- **59.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1188; refs: 768895dd922344bcb7f92c62fa889f96
- **59.60s | G2** Spatial snapshot changed: player=entity:a80c9e7563:yellow_explorer:1, identity=0.93, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1192; player_track_id="entity:a80c9e7563:yellow_explorer:1"; player_identity_confidence=0.93; entities=[]; refs: b28e43f7ce87430e8b14e8b9ab1d36b8
- **59.61s | G2** Entity state changed: threat moved; state="moved"; refs: cb105acc92ea49feadc14ae4259d31e5
- **59.61s | G2** Entity state changed: threat moved; state="moved"; refs: 011af29b557a47dcb57372ae34ef9128
- **59.61s | G2** Entity state changed: threat moved; state="moved"; refs: e52b0eaecd9d4f71992f34a69c8949c5
- **59.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1192; refs: 73f3467b8858474283dc43485788d132
- **59.80s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1196; refs: 1bb5bb5a0a1f4c8b9b355d52aaedf3a7
- **59.90s | G2** Entity state changed: threat moved; state="moved"; refs: 488c0d3751734816b528b2cfbe0b5960
- **59.90s | G2** Entity state changed: threat moved; state="moved"; refs: 1b9730e830d14be5bade09a1b196c17c
- **59.90s | G2** Entity state changed: threat moved; state="moved"; refs: 79431fab76b4448495fb28e4cebc049c
- **60.17s | G2** Entity state changed: threat moved; state="moved"; refs: 30d9640c7f2e4446abd5046a41db15d3
- **60.17s | G2** Entity state changed: threat moved; state="moved"; refs: 95a7748721234694bda7aaa38ed665ae
- **60.17s | G2** Entity state changed: threat moved; state="moved"; refs: 2099c91f995b4d7d965bfd41f909423a
- **60.45s | G2** Entity state changed: threat moved; state="moved"; refs: f384f85af90042989ffab3ba1c3eb605
- **60.45s | G2** Entity state changed: threat moved; state="moved"; refs: b751c4295f9a4c04a3ef1704a07b331c
- **60.45s | G2** Entity state changed: threat moved; state="moved"; refs: 34b0ddd1cf4a4d3399995a0a424513ee
- **60.77s | G2** Entity state changed: threat moved; state="moved"; refs: ed3a13b397d04dd49ee77681dcb033c5
- **60.77s | G2** Entity state changed: threat moved; state="moved"; refs: 601e8ffd8fa247a295ab7030e147cd17
- **60.77s | G2** Entity state changed: threat moved; state="moved"; refs: 7e994229ae1047e9a5dd828a313d1e5f
- **61.01s | G2** Entity state changed: threat moved; state="moved"; refs: 11b5f3df70ad4798a3cc5f8c2cf05e2a
- **61.01s | G2** Entity state changed: threat moved; state="moved"; refs: bcede8b1e6d04130a46366e0a8979fd0
- **61.01s | G2** Entity state changed: threat moved; state="moved"; refs: da7dfd3e0eb14e4d8d4c18113b7daa65
- **61.56s | G2** Entity state changed: threat moved; state="moved"; refs: 62983db34be9427590d3d0d5481b3022
- **61.56s | G2** Entity state changed: threat moved; state="moved"; refs: 9751669b2ad048f3953b38bfc52dad1d
- **61.56s | G2** Entity state changed: threat moved; state="moved"; refs: 41f56c1ec2df4622a5d0004e217a5d72
- **61.86s | G2** Entity state changed: threat moved; state="moved"; refs: 0af26ed182314c7f9de844fb16e6f591
- **61.86s | G2** Entity state changed: threat moved; state="moved"; refs: 78d63cf4fdf949d49596f4ddb18362f8
- **62.16s | G2** Entity state changed: threat moved; state="moved"; refs: 97d4d5c7571b4114b9f9cc183c4ff62e
- **62.16s | G2** Entity state changed: threat moved; state="moved"; refs: 11d349acfd8d40d28f8a0d774459d435
- **62.16s | G2** Entity state changed: threat moved; state="moved"; refs: 4a5b52c045934c49be2a7fc583151f28
- **62.44s | G2** Entity state changed: threat moved; state="moved"; refs: 579921a23ed74fda8459ec0f27e63e72
- **62.44s | G2** Entity state changed: threat moved; state="moved"; refs: d0421fef0ebf4138ac50a291dfd6e2b0
- **62.44s | G2** Entity state changed: threat moved; state="moved"; refs: 37be77b4c2af41dabf07c53c67a0d983
- **62.72s | G2** Entity state changed: threat moved; state="moved"; refs: 9aa2677d4a084f53b8ec7d0cee047e19
- **62.72s | G2** Entity state changed: threat moved; state="moved"; refs: 809728749e8844819588b6dafe469b31
- **62.72s | G2** Entity state changed: threat moved; state="moved"; refs: 9d099c2cff73477b8e78ce91880f0ce9
- **63.01s | G2** Entity state changed: threat moved; state="moved"; refs: 1d0e908809db4084ac107ecbb464e842
- **63.01s | G2** Entity state changed: threat moved; state="moved"; refs: 3fb0b20465ce413e80352459ee59f5d7
- **63.01s | G2** Entity state changed: threat moved; state="moved"; refs: 16bf8cc96e5b4b7fac7453c4fec9ebfe
- **63.29s | G2** Entity state changed: threat moved; state="moved"; refs: 1bb92700cc9648549bbe8c219811fc16
- **63.29s | G2** Entity state changed: threat moved; state="moved"; refs: 9e9035b30d004990b5e515967cae0032
- **63.29s | G2** Entity state changed: threat moved; state="moved"; refs: 20bda61c5ef54b98bfc1f45d93f7196c
- **63.58s | G2** Entity state changed: threat moved; state="moved"; refs: d38a57f684d64590a3635a71b53628b5
- **63.58s | G2** Entity state changed: threat moved; state="moved"; refs: ca82ed8612f94fc4b3663b3edcad33c5
- **63.58s | G2** Entity state changed: threat moved; state="moved"; refs: 1f9e3d6ca5b64aa7bf8423f57650d642
- **63.85s | G2** Entity state changed: threat moved; state="moved"; refs: 17b00f71c6f94c5a8434df2f31c31e57
- **63.85s | G2** Entity state changed: threat moved; state="moved"; refs: ab947d4717a44b2e91a9d03e16781e86
- **63.85s | G2** Entity state changed: threat moved; state="moved"; refs: a94daf56afe742aeb74dafb4fbefe16b
- **64.14s | G2** Entity state changed: threat moved; state="moved"; refs: 87e24656ae8f42bc86036f0001e863e0
- **64.14s | G2** Entity state changed: threat moved; state="moved"; refs: 9cc850a84f164186bb57f1b1a1311d29
- **64.14s | G2** Entity state changed: threat moved; state="moved"; refs: 1a99786374b5426f8d281bc133099719
- **64.44s | G2** Entity state changed: threat moved; state="moved"; refs: 2827b6bc900f41459ef79b11cca1fde1
- **64.44s | G2** Entity state changed: threat moved; state="moved"; refs: 5a4c9b6027bd4a1dbf21bd340244f0fb
- **64.44s | G2** Entity state changed: threat moved; state="moved"; refs: 123fdc51ac684119b96b2e9d6d33d905
- **64.70s | G2** Entity state changed: threat moved; state="moved"; refs: eb5fcb6645ea42d29fc4ed02c62ca374
- **64.70s | G2** Entity state changed: threat moved; state="moved"; refs: 7a95ccba7013434385e4298f364ef5fb
- **64.70s | G2** Entity state changed: threat moved; state="moved"; refs: bd8fd3e2ded04e98842e764cc23be5d4
- **64.97s | G2** Entity state changed: threat moved; state="moved"; refs: 37b6a19a8b054de7af5785d043c414f2
- **64.97s | G2** Entity state changed: threat moved; state="moved"; refs: 340f3336213e4dc7ad9c2ec116dbd072
- **64.97s | G2** Entity state changed: threat moved; state="moved"; refs: c370cfb026ca47c1b7bf46e559f5fa12
- **65.26s | G2** Entity state changed: threat moved; state="moved"; refs: 25debfe748884207ac7fc752b2034fcb
- **65.26s | G2** Entity state changed: threat moved; state="moved"; refs: c416b6c36d514180ad08b01e26b119fb
- **65.26s | G2** Entity state changed: threat moved; state="moved"; refs: 66efb83b9f0f417c89acc609322cab00
- **65.54s | G2** Entity state changed: threat moved; state="moved"; refs: 78cf147e05234308b92a46cca1d368b0
- **65.54s | G2** Entity state changed: threat moved; state="moved"; refs: ae97bfe588dc49cebcea55b829e541ac
- **65.54s | G2** Entity state changed: threat moved; state="moved"; refs: 58d1ce0eb6c2445c98bf8ab933f78f22
- **65.82s | G2** Entity state changed: threat moved; state="moved"; refs: 92f61638d1bf4a2da541fc9d8b4b9390
- **65.82s | G2** Entity state changed: threat moved; state="moved"; refs: ab50f51859994535bbb9edeb6ca257b2
- **65.82s | G2** Entity state changed: threat moved; state="moved"; refs: 51ddb232f1224164a09140934012a8e8
- **66.12s | G2** Entity state changed: threat moved; state="moved"; refs: 256c5bce33af42abb4052f9d16b12cea
- **66.12s | G2** Entity state changed: threat moved; state="moved"; refs: 176d8702e11a4958ab80e6205f231087
- **66.12s | G2** Entity state changed: threat moved; state="moved"; refs: 1e2030ba86054cc5b2e5752398f3ddca
- **66.39s | G2** Entity state changed: threat moved; state="moved"; refs: 7b5f883dec9e4732a5398f8419e009be
- **66.39s | G2** Entity state changed: threat moved; state="moved"; refs: f4801fed10a34ffaa61d7989c2c9fb49
- **66.39s | G2** Entity state changed: threat moved; state="moved"; refs: fae43592c6744938bff8f980c4237a3d
- **66.67s | G2** Entity state changed: threat moved; state="moved"; refs: 1781a63665b04a5e92d0f2b35aad6a77
- **66.67s | G2** Entity state changed: threat moved; state="moved"; refs: ec2b433a299241dcb62084ae771cacd2
- **66.67s | G2** Entity state changed: threat moved; state="moved"; refs: 22218c83596f47e7889efb42f1e2eb3e
- **66.94s | G2** Entity state changed: threat moved; state="moved"; refs: 1abbadef8ffe4157b84dde0864512e69
- **66.94s | G2** Entity state changed: threat moved; state="moved"; refs: d301e493c0af4cd883e2ed6d7cae24e6
- **66.94s | G2** Entity state changed: threat moved; state="moved"; refs: 5c8b9ec286a1464987513f79bbf7d67e
- **67.22s | G2** Entity state changed: threat moved; state="moved"; refs: 3125905575504a2c89f7380429cab92f
- **67.22s | G2** Entity state changed: threat moved; state="moved"; refs: 2d19c45406914690a4e51ca3838eb649
- **67.22s | G2** Entity state changed: threat moved; state="moved"; refs: f4931032d49a4e76b84dabb1bd3a7a52
- **67.51s | G2** Entity state changed: threat moved; state="moved"; refs: 1ba0f98eacba46779c6fed229750a981
- **67.51s | G2** Entity state changed: threat moved; state="moved"; refs: 8951ad3f97134858aca5dafdc752f84b
- **67.51s | G2** Entity state changed: threat moved; state="moved"; refs: 4da9f231074c483689eed6de0e2afd0b
- **67.83s | G2** Entity state changed: threat moved; state="moved"; refs: 8a40372f1dae4b2b8f38b22f9885106e
- **67.83s | G2** Entity state changed: threat moved; state="moved"; refs: 5cada33bbff64162951880ddcdb2fac0
- **67.83s | G2** Entity state changed: threat moved; state="moved"; refs: 91fe508927644741b87634709be6f694
- **68.11s | G2** Entity state changed: threat moved; state="moved"; refs: 38f2329384ce418fa11646f4b91f4285
- **68.11s | G2** Entity state changed: threat moved; state="moved"; refs: 2bd5b1bd65544f4f8e0d98ee74f8da4d
- **68.11s | G2** Entity state changed: threat moved; state="moved"; refs: 69636866285f45f4b7cc4ef320b81437
- **68.39s | G2** Entity state changed: threat moved; state="moved"; refs: da970363a8be42919aef35d23e9cd713
- **68.39s | G2** Entity state changed: threat moved; state="moved"; refs: 02406338a405429aa4f88193d749660c
- **68.39s | G2** Entity state changed: threat missing; state="missing"; refs: 712baaeb66c64920ad4f97616a351b03
- **68.68s | G2** Entity state changed: threat moved; state="moved"; refs: 8677e6b8758949a6accaf4474b86bdd4
- **68.68s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 68.94968130101915s; refs: 362adade0fcc4fbbbd719efeb1f2c300, cad90900028d453da41b9784c738d08d
- **68.68s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 1b8c86b6a76e4584b6efcde2a8f760f6
- **68.95s | G2** Entity state changed: threat moved; state="moved"; refs: aee91106deed4e619527c1f38f9b8321
- **74.85s | G2** Entity state changed: player appeared; state="appeared"; refs: 3e9fc3f637bd4c489d269e0b8c4a1110
- **78.16s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 78.45596657402348s; refs: 9303348ecc0a4a53b30589fef4ecf68f, f86c70556741422c89eb95dbe00c7170
- **78.16s | G2** Entity state changed: threat appeared; state="appeared"; refs: 4991d6b217af4c5db64b597916bc5e5e
- **78.16s | G2** Entity state changed: threat appeared; state="appeared"; refs: d1007c091752405f9f6f000239364cfd
- **78.16s | G2** Entity state changed: threat missing; state="missing"; refs: df34c478a2f842be9ec0f137bfbd0312
- **78.16s | G2** Entity state changed: threat missing; state="missing"; refs: 8de4a79141f04bbc89dea79037991f69
- **78.46s | G2** Entity state changed: threat moved; state="moved"; refs: bc2b46537c7f4045818beee86f048e33
- **78.46s | G2** Entity state changed: threat moved; state="moved"; refs: 71402ba0eda24cfe9bc92d015d8817d1
- **79.00s | G2** Entity state changed: player moved; state="moved"; refs: 1eaa16ac92b541158d63887d98414a4d
- **79.29s | G2** Entity state changed: threat moved; state="moved"; refs: d8a54ca1bd414886a4137bcc31f81805
- **79.29s | G2** Entity state changed: threat moved; state="moved"; refs: f05bd191a57d4059b3407d62f58507d3
- **79.29s | G2** Entity state changed: threat moved; state="moved"; refs: fd7f622cbe844b408a328227897a153d
- **80.13s | G2** Entity state changed: threat moved; state="moved"; refs: f5d3ee7ca78e40e0839e2c9c48681a91
- **81.03s | G4** Inputs released during interruption; refs: 8448e7570bf54efe8633fed7ad28b45e

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `unavailable`; classification duration: `96.203s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `1403.796s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|

Codex reported 0 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


