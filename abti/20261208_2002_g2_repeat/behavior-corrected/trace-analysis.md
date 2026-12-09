# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.31", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 99.34794204309583, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f1aa2fb794b647a6a450d286a6bf6180` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c26eb09faeba4b04a66065e2bf775265` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `88950ad5de954eefae689cb0b3edbd3f` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f855d2922a104b93bcd5363a34f5ebaf` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9bba793dc57d494bb9b6fe3ca765e2a2` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3916267e8e8c4623802e7a25d96c9d3c` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a004ebd7d7d648ae93e76473ab774490` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3db051595ba0443aadc96cde683a822a` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6f1abb4f895d4e6181b2be0073486d6e` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ff5303f2c846486caee5ac9ca1ed0c8f` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9a8611fbb46c40498a97216349dff2e5` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `78f3d2d71ef848b08fb30bb62af5e109` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 93, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 162, "motion_identity_observations": 160, "physical_input_events": 251, "semantic_identity_observations": 149, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a20818966aa4437a8e4897719fad97ab` at `16.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c0b5a48a378641ada3edfa653e1981a7` at `16.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cc5ca2bb319243559bf04ebac862a8bc` at `16.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `89081deeb39949debecd01568e8ee89e` at `16.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `58d79ac6b01841eb9850873a70b8abf7` at `17.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0c557e26b5b044c8b8adb920469e3fcd` at `17.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `56099a1625a2421480b9f9cb469e5c72` at `17.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b6f2d64eb5e8444897f42c844a93f8d1` at `17.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ede32a54522542c393ef8ecc9d9a1a42` at `17.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `da1a4cfd9ada44f7856e46869a473d74` at `18.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `52a6c34d14d648c7b026850f3e46994d` at `18.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9a23797057134e7fa210fcc48ef86d24` at `18.4s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_2002_g2_repeat_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: INSUFFICIENT_EVIDENCE
Expected: Comparisons identify protocol-compatible references.
Observed: No historical reference was selected.
Value: `{"count": 0, "samples": []}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6529, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [6.742673721979372, 14.467557113035582, 35.19843447394669, 8.886717175017111]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 5, "rejection_reasons": {"expired": 1, "response_parse_error:invalid situation": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2875, "prompt_tokens": 128668, "total_tokens": 131543}}, "bytes_written": 23318816, "dropped": 0, "dropped_essential": 0, "events": 6467, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00014697597362101078, "instrumentation_overhead_s": 1.2575340503826737, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 25, "saturation": 0, "serialization_s": 0.2270612547872588, "total_instrumentation_overhead_s": 1.2575340503826737, "trace_bytes": 23318816, "trace_writer": {"bytes_written": 23318816, "dropped": 0, "dropped_essential": 0, "events": 6467, "flush_complete": true, "flush_duration_s": 0.00014697597362101078, "instrumentation_overhead_s": 1.2575340503826737, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 25, "saturation": 0, "serialization_s": 0.2270612547872588, "total_instrumentation_overhead_s": 1.2575340503826737, "trace_bytes": 23318816, "write_errors": 0, "writer_busy_s": 1.22947596560698, "writer_terminated": true, "written": 6467}, "write_errors": 0, "writer_busy_s": 1.22947596560698, "writer_terminated": true, "written": 6467}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.075431, "p95_s": 0.0855, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.015403747852757298, "p95_s": 0.018518674070946872, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.111382, "p95_s": 0.1288, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c9e911c60b06447187d5260d1616e4de` at `81.01147948100697s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.569191760965623 s; successful requests 296/296; stage samples 1164.
Value: `{"recommendation_age_s": {"count": 276, "mean": 0.3341221432323885, "p95": 0.569191760965623}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 276, "mean": 0.3341221432323885, "p95": 0.569191760965623}, "inference_s": {"count": 296, "mean": 0.10951032064110984, "p95": 0.19983450206927955}, "preprocessing_s": {"count": 296, "mean": 0.04317714303780687, "p95": 0.09043205203488469}, "queue_s": {"count": 296, "mean": 0.05182207068483458, "p95": 0.11258386098779738}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 276, "selected": 0, "visual_view_counts": {}}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 251, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 297, "cpu_suppressed_by_lifecycle": 49, "dispatched_actions": 251, "effective_actions": 254, "physical_inputs": 251, "selected_action_decisions": 254, "selected_decisions": 298}}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 11.677137, "p95_s": 35.198434}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 7.03218045795802}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.23569023569023578, "lifecycle_s": 59.39999999999999, "observed_s": 14.000000000000004}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 14, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 7.03218045795802}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_2002_g2_repeat_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 6.773892041994259, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.011952825007028878, "provisional_before_first_decision": true, "request_id": "be7ce864be1344d593e643e5b4afc0f3", "stage_timings_s": {"commit_s": 0.017345993081107736, "eligible_wait_s": 0.0007561689708381891, "inference_s": 6.742674, "request_preparation_s": 0.00023058289662003517, "route_to_request_created_s": 0.000638637924566865, "scheduling_s": 0.010685467976145446, "validation_s": 0.00047286797780543566}, "validated_objective_delay_s": 6.7724409099901095}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 88, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_2002_g2_repeat_r01_01_blarglike_blarglike", "guidance_event_id": "76aec40910bf4d5b9359b91cefaa85eb", "guidance_request_id": "be7ce864be1344d593e643e5b4afc0f3", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2002_g2_repeat_r01_01_blarglike_blarglike", "guidance_event_id": "cea3230cee4948b88fec619bb52b69fa", "guidance_request_id": "be7ce864be1344d593e643e5b4afc0f3", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2002_g2_repeat_r01_01_blarglike_blarglike", "guidance_event_id": "c83601813d15407e9cdc650363ef1dd2", "guidance_request_id": "be7ce864be1344d593e643e5b4afc0f3", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2002_g2_repeat_r01_01_blarglike_blarglike", "guidance_event_id": "383e19369ec24d7fb07eb26755331544", "guidance_request_id": "be7ce864be1344d593e643e5b4afc0f3", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2002_g2_repeat_r01_01_blarglike_blarglike", "guidance_event_id": "c767e4f3780e41648bad02fbf968c939", "guidance_request_id": "be7ce864be1344d593e643e5b4afc0f3", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `76aec40910bf4d5b9359b91cefaa85eb` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cea3230cee4948b88fec619bb52b69fa` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c83601813d15407e9cdc650363ef1dd2` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `383e19369ec24d7fb07eb26755331544` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c767e4f3780e41648bad02fbf968c939` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3bdc97f90be54128b733f2b76992ef23` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fe3401a8a1a14731b5064e925d57ba44` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7b04481fc4a943b98630fe29c3a9837d` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f1b2aab0c18646aaa0ed587cfc58dab8` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `73daa73b1e274102a2ecb6f7079425e8` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `26d325a273fb43b5b7313919e2134244` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5ccb0b12101d40aa876710ed313eb5b5` at `7.8s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 164}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 103}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 103, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 268}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 103, "pairs": 0, "reward_events": 32, "score_samples": 61, "uncertain_measurements": 71}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 321, "malformed": 0, "scene_transitions": 0, "trial_events": 321}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 220.709 | 0.009685466796137868 / 0.012294607004150748 | 298 / 0 | 249 / 49 | 0 | 0 | 249 / 0 | 251 | 0.2353682558314756 / 0.26175481698010117 | 0 | 1 (0.34%) / 0 (0.0%) / 0 (0.0%) / 297 (99.66%) |
| Tactical LLM | 296 | 219.228 | 0.15370199108312246 / 0.2838130210293457 | 296 / 0 | 0 / 276 | 50 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 276 (100.0%) |
| Strategic LLM | 5 | 3.703 | 16.3238455 / 35.198434 | 4 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 5 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 251}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.009685466796137868 / 0.012294607004150748 | 298 / 0 | 249 / 49 | 249 / 0 | 251 | 1 (0.34%) | 0 (0.0%) | 0 (0.0%) | 297 (99.66%) |
| Tactical LLM | 296 | 0.15370199108312246 / 0.2838130210293457 | 296 / 0 | 0 / 276 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 276 (100.0%) |
| Strategic LLM | 5 | 16.3238455 / 35.198434 | 4 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 5 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 1/298 | 0.3% | no attributable action-effect or objective-progress evidence (297) |
| Tactical LLM | 0/276 | 0.0% | no attributable action-effect or objective-progress evidence (226); recommendation rejected without an execution outcome (50) |
| Strategic LLM | 0/5 | 0.0% | no accepted, applicable guidance influence record (4); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 2 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 0 | 119 | 119 | 1.0 | 0 |
| 60.0–81.01170211890712 | 0 | 0 / 2 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `cea99bf23e97489db6252719a7d4a305` |
| 1.2 | 0 | 0 | 0.0 | 0 | `2329fd665b4640caa85af7419943e8c0` |
| 2.2 | 1 | 1 | 0.0 | 1 | `80cf799154bf4e8b83d505adc1e5f4c2` |
| 3.2 | 1 | 1 | 0.0 | 0 | `172e4ba65364410d9137ba180720245d` |
| 4.2 | 1 | 1 | 0.0 | 0 | `aa4061599d784814872a76f7a469be1a` |
| 5.2 | 1 | 1 | 0.0 | 0 | `7b8d63e72a3447718f41dd661b046c86` |
| 6.2 | 1 | 1 | 0.0 | 0 | `58556ea86fe8477a9ebf5714198a1d80` |
| 7.2 | 1 | 1 | 0.0 | 0 | `1aa5d8f927e041e1801f0eb94629c061` |
| 8.2 | 1 | 1 | 0.0 | 0 | `dd71f18d68634a1f85976ffd6ad0da57` |
| 9.2 | 1 | 1 | 0.0 | 0 | `57503e383192465eaa7b3de90db16dc4` |
| 10.2 | 1 | 1 | 0.0 | 0 | `ed37fc004a2242d39e80a66c30eb8e37` |
| 11.2 | 1 | 1 | 0.0 | 0 | `c6364366f53d44fe8a10ac0b9c509d88` |
| 12.2 | 1 | 1 | 0.0 | 0 | `8a6f4308b01141c49b840773b83c7cad` |
| 13.2 | 1 | 1 | 0.0 | 0 | `3004687b7cca4e15a2961fa5b52d792a` |
| 14.2 | 0 | 1 | 0.0 | -1 | `30ffede57f714181b7fb85e1089c812d` |
| 15.2 | 1 | 1 | 0.0 | 1 | `a47cbcdc2aeb4556bc4f4bf38132e554` |
| 16.2 | 1 | 1 | 0.0 | 0 | `d8a626cff0cb4fd087f2ef6e22910296` |
| 17.2 | 1 | 1 | 0.0 | 0 | `44ad5c2e13124f548ebd922a4188fc3e` |
| 18.2 | 1 | 1 | 0.0 | 0 | `d77933cad9b6473a9646b41654863812` |
| 19.2 | 1 | 1 | 0.0 | 0 | `13846e397153454da4112a400e17ce3f` |
| 20.2 | 1 | 1 | 0.0 | 0 | `5e81e35c40e143b0a83f749a292fbb36` |
| 21.2 | 1 | 1 | 0.0 | 0 | `7b66bd16d6214631bcf3a88166127db5` |
| 22.2 | 1 | 1 | 0.0 | 0 | `c7768dc4c7cd4d9ca4b100233441ca00` |
| 23.2 | 1 | 1 | 0.0 | 0 | `a73fc58efa604d6b9fed2697c3f1363b` |
| 24.2 | 1 | 1 | 0.0 | 0 | `edf6b03fc4804f308b3e7b42630bd4ae` |
| 25.2 | 1 | 1 | 0.0 | 0 | `594c9786ebd74bdd9c7be702c941031e` |
| 26.2 | 1 | 1 | 0.0 | 0 | `8e006b549bb449499b999fe5b16db2d5` |
| 27.2 | 0 | 1 | 0.0 | -1 | `795f83d73ecf4e6fa4af5530a8d3e225` |
| 28.2 | 1 | 1 | 0.0 | 1 | `4085df0d55784ec5b419ff57990199ba` |
| 29.2 | 1 | 1 | 0.0 | 0 | `5c37cbf95c2c4b1da63098a8f6b4b4e5` |
| 30.2 | 1 | 1 | 0.0 | 0 | `11fb590e3b95472f83b26a8d1c4f8aa6` |
| 31.2 | 1 | 1 | 0.0 | 0 | `088b1d49ebcf422a823e903d71439df3` |
| 32.2 | 1 | 1 | 0.0 | 0 | `7560cc5b294546c8aaacfdaba5523d70` |
| 33.2 | 1 | 1 | 0.0 | 0 | `4366613261324836928df1276188fa5c` |
| 34.2 | 1 | 1 | 0.0 | 0 | `6eda2c50193a49f9b8bc4c0f50590fbe` |
| 35.2 | 1 | 1 | 0.0 | 0 | `276a83f073fa41f2b1a6ac1b8755db39` |
| 36.2 | 1 | 1 | 0.0 | 0 | `b05bc6dbdd9a4de9998cb3c2c10e8fa6` |
| 37.2 | 1 | 1 | 0.0 | 0 | `205d682e60fa45a8a863f5a716a4c597` |
| 38.2 | 1 | 1 | 0.0 | 0 | `b64495d286b04c4488789b610fa7c8f2` |
| 39.2 | 0 | 1 | 0.0 | -1 | `b2884947f9904ac2ba5e7fd86871bc20` |
| 40.2 | 1 | 1 | 0.0 | 1 | `d5508a6a6b254d0a95c5e87d44869e80` |
| 41.2 | 1 | 1 | 0.0 | 0 | `bffc5cee3e1f43729b18785053db15d0` |
| 42.2 | 1 | 1 | 0.0 | 0 | `fb13a59288114ba69565c4d410248ee6` |
| 43.2 | 1 | 1 | 0.0 | 0 | `01cdf60f3ad744fe856f6141096abdb8` |
| 44.2 | 1 | 1 | 0.0 | 0 | `47a11185b835475fa9231f99ec6ea26e` |
| 45.2 | 1 | 1 | 0.0 | 0 | `be0c76924f8240d3b2591ecc9acd378f` |
| 46.2 | 1 | 1 | 0.0 | 0 | `f04568e9d3004f738a8727814fd6979b` |
| 47.2 | 1 | 1 | 0.0 | 0 | `42e7af55ef1e43b1b4d5eb0dcde92cd0` |
| 48.2 | 2 | 2 | 0.0011098779134295228 | 1 | `9b0989f17b32484e88c11abd99555254` |
| 49.2 | 2 | 2 | 0.0011098779134295228 | 0 | `726c68bae3244415bc5d15888693a061` |
| 50.2 | 2 | 2 | 0.0011098779134295228 | 0 | `4f7a5a1ac3dc47b99db10ceef9e2591e` |
| 51.2 | 2 | 2 | 0.0011098779134295228 | 0 | `28ed4048c3744e65b83d74124c0bee84` |
| 52.2 | 2 | 2 | 0.0011098779134295228 | 0 | `252f832a76af480eaafc45ad1e2be8af` |
| 53.2 | 2 | 2 | 0.0011098779134295228 | 0 | `51de4d6bcfdf4f749dce185c5e8dc48b` |
| 54.2 | 2 | 2 | 0.0011098779134295228 | 0 | `4b3d085d0190465890f26d63327cab3d` |
| 55.2 | 2 | 2 | 0.0011098779134295228 | 0 | `bbb9d690eef7434ab676778d57d3e547` |
| 56.2 | 2 | 2 | 0.0011098779134295228 | 0 | `4638dd84c6e147e9af6b1da6cd361512` |
| 57.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a807b28f6b4c4c51b3cef82e63965f17` |
| 58.2 | 2 | 2 | 0.0011098779134295228 | 0 | `74239c706dda49b591c2b0d968c2c63a` |
| 59.2 | 2 | 2 | 0.0011098779134295228 | 0 | `234e2a8f7d004a1fa13d94739ea1e810` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 0 | `b58957a6f203439483a3ed6e8be39073` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | c579e5a18aaf4be98acbdbd42844c7af, b175ac0b1d41410099d8e4486e7d7f22, bf44161a7b9244a689b6cc02837238a8, 34bd1a7ee7c94bc6aa61ff24a1a76d97, d8e20c717b604a59b8a7cd58a1592ade / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | b3a8e36c6f3c468ba0d9724c86c900b8, d07a559154f74d7b839d8a0b3aca8393, 109f11577ca94f6180673adc912e4559, 5b2f29a27f634e10a5ab34e04bef6fb2, 69d0da5950c340d3ae25fd22199f1fc5, d2c953b7186a45ac8b0574bbc7b7ceac, 0c569921289b4c13b281a235484ce7e6, 788af981d8d4410ea801896405e198f0, 2aa949ec07034a229cb4cf0dd52a912d |
| repeated_stagnation | ineffective | 0.9 | 78f2caa0828f406da998eae1be055d9e, 205d508347454a9793c52a9ca2d24acf, 02490c3ec2cd48a5858d9ed37a2babca, 900b6f008edb4d4daae8552c2017f443, 13e3d69168d248678c615cf20b478567 / action:88dec47c43791522 | 0c90946025a3466ab600feb1bcdd467a, dda5fe4e5dec4ba588d6f05385bdb29a, edc14be2809e4998adeb2f685591e1fa, cab5087baf3844f28d7d2adceffb2c15, 5c4ec65bcd1042b180a3cfbbe8e23414, 022c131cdbe84ccea2677b29d685a831, 0ae2c79b1b88451693e59ed9fa036d33, 74db734247e543549fa8cf112bdb69f3, 6a918400bce54d17b97663ffd703c6dd |
| repeated_stagnation | ineffective | 0.9 | 78f2caa0828f406da998eae1be055d9e, 205d508347454a9793c52a9ca2d24acf, 02490c3ec2cd48a5858d9ed37a2babca, 900b6f008edb4d4daae8552c2017f443, 13e3d69168d248678c615cf20b478567 / action:88dec47c43791522 | c1017c731d304e17a03cc5b8a15424ab, dda5fe4e5dec4ba588d6f05385bdb29a, edc14be2809e4998adeb2f685591e1fa, cab5087baf3844f28d7d2adceffb2c15, 5c4ec65bcd1042b180a3cfbbe8e23414, 022c131cdbe84ccea2677b29d685a831, 0ae2c79b1b88451693e59ed9fa036d33, 74db734247e543549fa8cf112bdb69f3, 6a918400bce54d17b97663ffd703c6dd |
| repeated_stagnation | ineffective | 0.9 | 900b6f008edb4d4daae8552c2017f443, 13e3d69168d248678c615cf20b478567, b6d8e437a9f440e0991b2708e544c9ef, 29addee051a44b3eb674cceda4b1fa90, 83540acc6b6b43c98e9facc410eb2203 / action:88dec47c43791522, action:79f5e0b637a7b713 | 55cbcaa1c5f449558196c084e9912e6b, 74db734247e543549fa8cf112bdb69f3, 6a918400bce54d17b97663ffd703c6dd, b6393e9e43a643d7a3973cceab6504ee, 54856073bead41a59568b34a1a39c64d, e6536962a4a94301b72cbb88d1355f65, 037fdd12cfee45dfa53489f6f95dfca1, 58dba30e751a4a7f8cfc0bb4f1a3b563, 039755d696584fdda60159ac3fb903a4 |
| repeated_stagnation | ineffective | 0.9 | 900b6f008edb4d4daae8552c2017f443, 13e3d69168d248678c615cf20b478567, b6d8e437a9f440e0991b2708e544c9ef, 29addee051a44b3eb674cceda4b1fa90, 83540acc6b6b43c98e9facc410eb2203 / action:88dec47c43791522, action:79f5e0b637a7b713 | dc7229171c2d4021b3e82f8aa7f273c3, 74db734247e543549fa8cf112bdb69f3, 6a918400bce54d17b97663ffd703c6dd, b6393e9e43a643d7a3973cceab6504ee, 54856073bead41a59568b34a1a39c64d, e6536962a4a94301b72cbb88d1355f65, 037fdd12cfee45dfa53489f6f95dfca1, 58dba30e751a4a7f8cfc0bb4f1a3b563, 039755d696584fdda60159ac3fb903a4 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `eef74f77cb2d463ea09e3e55d53e2665` / `gga-1:blarglike:432` | 7a6b7661511748afbfc2fa98eee0775b, 60ab41187d8c4e2ab2c1c6b6b65db07b |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `63c5e9a571614457a279abafcfd23eb4` / `gga-1:blarglike:444` | 808802bfb5834ba68450a3b8ccb620bb, 29c9e9e44d274599ae20f76ae2436b49 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `adf9863169ed41569fe5a18ac49f1edb` / `gga-1:blarglike:452` | 28df3c7972f941d891329ec9086f3b06, acc1f38d4f5e4574a901756b251e711e |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `34cf9356555f40cf8df5e3a366da1265` / `gga-1:blarglike:456` | 215e74f38b6d4769b04ccf93b12ebc33, a79a997854054fbaaa4326fe12b64730 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `89dba4e205c241f1a39b8f01e1383b10` / `gga-1:blarglike:460` | 19f4483fe4914b0d8c28054f8ba7fee9, 8964a825318d40f5bd10dbf31ef0fcb7 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ab3cefd9ef4b43ca81460b826fd0b4b8` / `gga-1:blarglike:468` | bac553cc91584999b4884743a0bf6a25, 8dc838384f514b5ea9a7dd358148e994 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `582ee8d043224e8185e00fd7a8b626c2` / `gga-1:blarglike:472` | ab4c4791107041fba87236755569563d, 46de83ceefb648e295038d16f78bafc2 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `7001efabb5914f54931a5b72e91dad48` / `gga-1:blarglike:476` | 740cc1af3c5642e19a4ee994bff3a7f3, e89441951e80445294bd5c1c92cda950 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `24ffad45c0d14e2d974855e3d207db84` / `gga-1:blarglike:480` | 724b3752aaac459e9cd4cee7e25cfe0d, 6b825a619a444a7dbe0862c1ec5f167c |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `906d61ce4fc241d5931c4c160b09c0c2` / `gga-1:blarglike:484` | 2a922bd233fc41ab8d25af651cb494a7, e9fd52a437774127b47c0014daeccff5 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `7bde1074efd74c339718248948925a3f` / `gga-1:blarglike:488` | addddd52474c4b28ae1687f5b78d05cd, 3299c59980934d5d8a78889de7442245 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `be7677ea3f364dd09d3c695e9679005c` / `gga-1:blarglike:496` | 0c498ef8dae24304b9e87eecf309dfc1, 01eca87694034232b23b188c2059eaa5 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| learning_failures | 103 | trace_explicit_signal | b24e19094b374819831165cfcf4f2a8a, 92ce8d6a8b324d46bbad42f139ad9c6b, 1dbc88a8d7fe4509a24f694f4e9b3ccf, ac51858eb7d349e0a61ddcd127ed8bf0, 332ae60a718c4775b24ec0816661645e, 066b19d8a9434deb96d064c7ebf66842, 6834c47b611549f08577253e38eb91cf, 9648358930894449b2c031ea18989493 |
| stale_guidance | 1 | trace_explicit_signal | c9e911c60b06447187d5260d1616e4de |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=297
- **Tactical LLM:** insufficient_outcome_evidence=276
- **Strategic LLM:** insufficient_outcome_evidence=5

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 2 | 5 | 5 | 5 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1 | 93 / 164 | 58 | 32 / 0 | 3 | 10 | 0 / 103 | 0 | action_trial_or_execution_attribution | lifecycle_state_not_applicable:active=44, no_compatible_confirmed_baseline=3, extraction unavailable or outside expected range=142, change_met_confidence_or_repeat_threshold=32, unchanged_within_tolerance=58, lifecycle_epoch_or_applicability_changed=8, lifecycle_state_not_applicable:success=112, alternative_visual_anchor_missing=28, lifecycle_epoch_changed=3, reward_has_no_action_execution_or_trial_link=1 | 5bdefc5e564f45328ee54f1522e5fdde, 87d59879e8184861ad89104028cbc161, aa8b4350eed34a26ad39a570a2890411, 0b5d25c7f5564fe7bbd45a4dc07e3630, 5e1f6b82485b48af8de4f8200046cf9c, 01c6f88328734d13a5526e9b52ce3837, aa01bb8e1b9b48cfb699bf7ab08bdad0, ae35612c417b4dc1b55a216094948c31 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 176 | 6 | 70 | available (126) | no_positive_active_gameplay_evidence=122, two_frame_activity_or_title_transition_confirmation_not_reached=122, no_confirmed_post_dispatch_gameplay_input_interval=118, feature_frame_not_fresh_valid_or_same_episode_scene=101, current_terminal_loading_or_overlay_evidence_blocks_active=40 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 7 / 107 | 21 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=12; assessment_returned_unclear=2; confirmed_execution_not_linked_to_decision=6; not_sampled_within_assessment_budget=86.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_2002_g2_repeat_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 9cef6755a465403f90aa690fbdae1660
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=inappropriate; repeated 8 times through 1.8s; refs: 5e5a835b15a043ef980efaf2c24c1e52, 6cb02ddd167a4158b6db6743ccb2e586, 7dc84a19256443938668ed2bb8a6669d, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 78dc67c1910e459d8f9d67542a7cc7a8
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 53.2s; refs: 5bdefc5e564f45328ee54f1522e5fdde, aa8b4350eed34a26ad39a570a2890411, 0b5d25c7f5564fe7bbd45a4dc07e3630, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=inappropriate; refs: 210fa26bc3b641cea037422f19662c15
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: f1aa2fb794b647a6a450d286a6bf6180
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6857c8e9292f4bc5b2f783570d26ae55
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 013b9cb7681640448d9a0a06abe63a4f
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: e7f5942332ac4ee4b6f3538c64e17653, d938d4e0cdba4d60a5db08a100eafe75, 003f0f7fdebd48acb426f0c3b3779009, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 9e1f05c961fd4e41879a47e521506da3, 733080504bab47c387e44321b11647ac, c4b364acbc784c0c87b78e13804f8c66, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c26eb09faeba4b04a66065e2bf775265
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 88950ad5de954eefae689cb0b3edbd3f
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 3709f5c93ffb49ec91b579114650873e
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 839524dbc3814303aa0ce2e7046d6126
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f855d2922a104b93bcd5363a34f5ebaf
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 2bf464e49f914302a7ed931e04586d22
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: dbe5b2cc62254c1e8bfa27a37cd23ff4
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9bba793dc57d494bb9b6fe3ca765e2a2
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 76a7dc781e7248b098f4ba15e6388930
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: cb6fbaf0295e49c79db52f14a9f9e8b2
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3916267e8e8c4623802e7a25d96c9d3c
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 5890a82b19234938b00041008db3d268
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 051eed5e381b4ddb9ff025b49a9de49f, 0ca930e9bc024565ac56566fa88689d7
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: afbb3ea4f2db48869fe5f64870c7fc36
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a004ebd7d7d648ae93e76473ab774490
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: c9aebb0b3bab4a14b163340c7301b729
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 9ea17b1bdc0f4ba98a9c829e161bfbdf
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 02ad04340bc44c65a8dba080a682fbab
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3db051595ba0443aadc96cde683a822a
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: ff323b7f739f4ed08fc8233a0d661a46, f213213c86f44f879e682efbdeea78a1
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 109f11577ca94f6180673adc912e4559
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 1f3d10e9aa6f498da3bf1333ca1ffaed, 72f267bb5e70455e956c932785aa05fa, a1a59ad2e49243c0ad7c3f451b929a81, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: bf4cf77edc624af58f0eb0ae4d120704, f984267c62104f0da0904a5e7c3dfe78
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: a1b895bc6a4142299fab7e7bfe0ab708
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: 6f1abb4f895d4e6181b2be0073486d6e
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 4dc73a17ac484fea9f8bfc38812f4611
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: cc839ebe54db4bf496080397fe2e87a1
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: ff5303f2c846486caee5ac9ca1ed0c8f
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 8aa202bd9ead45df8c47465fe71b6710, 4e1ad45524b34e4ea510cd02b73a5ac1
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: a9a4454a3aa844768e5adee191990d98
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 80679bd4de004549b3f96ed20f6be842, 36e1e3ef30bb4f1486e176a393cdf665
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 260b06244f1347479f8a8de91a210222
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: 9a8611fbb46c40498a97216349dff2e5
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: cd506e15fe024bdb8da932234dddd5fa
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: fcd8df5e71524e7997ff34aee5d38857
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: 78f3d2d71ef848b08fb30bb62af5e109
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 463bbd7efc7d4b41922a9a8864f35f5d, 6f98de0299ff4edab7a03885486adf43
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 69d0da5950c340d3ae25fd22199f1fc5
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: b7fae7394ca1487ba4a5086c11391ab5
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 7.8s; refs: e4f7fb545f004184bed188b2587dd233, e6698fc8cdb748c1afdc708e41895786, 8526a04f73254e0bb40b2478b09fb3a8, +23 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 314ad712e59045f4ad55b750eca2f7bd
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 9b0dc608f08040ddb6b39573a09c1e05
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 15 times through 5.8s; refs: efa9b08b469b4d5388d817819af97dd4, 5843358faeb141de9829c6224bcbeac6, 59aee00ba6014202bb9896474795c250, +12 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: c3310ee883264856a385c972175dc6b1
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 24 times through 7.8s; refs: 39025c4116284bafa8506f492d8b129a, d2e2acfc801e4d7b9e733acf015e435e, 206664f4ed3c40cda1bc55bf9a422b8b, +21 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 5.2s; refs: fb8752f46f5b4abdb2de3e58aaef84dc, 02c38f87b22448c2a69c77cba1831663, c11b8837117840a08958c621c1959914, +3 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 6f72d350e3bd4e8aad5d998ad857cf75
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.42, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.42; entities=[]; refs: 1cc4bcb1f7854fcbbc7d79f3349bc347
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: a2c66218297345ad9b5d06874ad35e0b
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.4; entities=[]; refs: 3841a3018c694ad6b3eacff0923b6a4c
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: b9e364e734f541b68cde0ad5a4c160fe
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: 9caadb959f1a4284be72fc8ee459f68a
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 4c5e13153a9d46f2a52885b968553b9e
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: 75383a220fc2442a8b46ccab0a2c3fa7
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: e19c92ba47be4428acb7a2f9a4db34c0
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: e640e3594818446a9abc60b587c876ed
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 263d2ea35be84b6fb0b8b1ff159cd7c4
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: c2f4b71686be475c93cc5c81448f5a99
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: fcc37b73e7c44a02a6fa1de9be800cc5
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: ea964c653c1c412287c678ba3b02c476
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 7f4929c7ddf2446ab0cffa138f9be800
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: c9c01d7ac799486da57a8693744ebb29
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 148b3855cf3046f98b497926cefaab33
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: 3ee86d05914043a8a3c479be07b41966
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 1c36accb411c4beea744b5443319326c
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 0358ceeadb4746b2afe77032a5103e96
- **5.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:112; expected_effect="produce the documented effect of ArrowUp"; refs: 89e536a401ea416c9da9163c5d74649b
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: f8ef6978b7194c22afe60c2c48117d4a
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: bbefca1a961046889c6eb5b520ab3ca0
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 1059c440a8134f10b109cbb59c91e46a
- **6.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:120; expected_effect="produce the documented effect of ArrowUp"; repeated 5 times through 7.6s; refs: a9a46b30edd64af4a7336948514fbe02, 4de0d925a0014c1db188d6ebd0b66ac4, acf55c3ee5b54057a8b7eb3baa3004bc, +2 trace refs
- **6.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:120; state="active"; refs: 6757c5185fab4f0aa72beab270652b7d
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 8764dfc8abff46b7b90ee66bce0bcb98
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c624c5d5f28b4a329d604770050061ba
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 5bcceca8357c45ffa2230d177c6f9153
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 01ac66d36ef54ea58e75a797eb4fafc0
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: b01c3754a91b4d6f8ffb5dd3b33e0ec4
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: db601eae402444d687a78604b8c44dce
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 786ddca3917545f6ab353cb905aaf566
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2d792375ea9842fe9fe9ec324d5265e0
- **7.03s | G1/G3** Objective refined: {'primary': {'text': 'Descend through the turn-based dungeon by gathering nutrients from flowers and batteries, then reaching the stairs before battery depletion; score is floor nu; obs=gga-1:blarglike:8; reason="The documented run objective remains primary; the screenshot establishes that beginning the run is the immediate prereq; refs: 62d5a47ac8e340ceb3f90e6cbe445a02
- **7.03s | G1** Objective validated: Descend through the turn-based dungeon by gathering nutrients from flowers and batteries, then reaching the stairs before battery depletion; score is floor number × nutrients gathe; obs=gga-1:blarglike:8; refs: 9f3e6e242fcc444aa7d58932b717b472
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 7b23744c42474b84b912e6f12266d642
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0050520a1a694e15a0e2e548cae495bd
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: d97e987fbf2c4b47802cb2d7b077fada
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9cc2573af4634782985c81e0efba56e3
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 524dbf3e87e24feab3bfddd085dcbec8
- **7.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:156; repeated 2 times through 9.6s; refs: 4b36db9b657344848c551072b4618edd, 9730f8914e10494c9a9cb0cf0bdf7033
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: f43c6cfd9e284095aaa82f2dbc70099c
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 50e1dcce42ba4177b697d41710c4108f
- **8.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=inappropriate; repeated 27 times through 13.2s; refs: eb1ebcbf904f4532b6b109bdef23441c, ea0db81c49a2479fa3f213571b8c7b7b, 7c53873eaaf24d83a3c46209b754d090, +24 trace refs
- **8.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:160; expected_effect="produce the documented effect of ArrowUp"; refs: 853c823a3fac4d97bf4864a2546bde4f
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:160; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=inappropriate; repeated 27 times through 13.2s; refs: e41de36bf9c0401ba83fa6ceb43c1215, 5a9d499fe6a64b3e897a0edb0640e91c, 67a749dcdba04c7a8525cd7b149aada1, +24 trace refs
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 3aa0336e131449bfbd386ee18f0f75fa
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 43d80334b33d4ddcabeef92f67146562
- **8.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 4af306fbc99a4b8192660ec3f9228138
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 932b8f0094ec444b8548784a5d186e95
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 401ac29d480c4bde8bedeffa3fcc1998
- **8.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowLeft"; repeated 13 times through 13.2s; refs: 0a84da12a10842a2a3c16c931f39c4ed, b4a7bc7f307a4742ba41705c72566e5c, a04829490190402998efe28612c575fd, +10 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: d04305354d504d858cbcb5247428c9e3
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6061dc0a93e9451ab6ffcec48ff13b6e
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: c1f5fce728e64322b14391b1d321d98b
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7b2b06b8fca446f08ccf4610e0fa807c
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: eccd2203e87a415a8e4692876feac0f2
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2d49e1f6dc9b496b8cab6f0920fbc23e
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 5f7f157a18fe4b6abdbee25b40b7fe31
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 688f91f7803944128b64cf694a1c79fc
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 05545f79b4c4491eaa2dafd519127d7b
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9c3f9403a4be4abaa8e0616947a92ec2
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 343331ab82c84864a64c022d2ae55f95
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 15925b41410e4e1f87125a8e1c7a8dfc
- **9.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:192; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c74121bea5ac47a8afc28f9c447e30ee
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 8d7e218cf6384ca48771d2405f4e73fd
- **9.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4efdf21e337f49f8ab40fc5c08853f2c
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 9eee72f074984456ab8046a1cecaf448
- **10.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:200; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: de19e3f0f03842ceb407618adcc38b7e
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 9c1cf0d3b375401481d93486260779e7
- **10.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:204; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6fd51901f2504c909fc81b0eec0f46c1
- **10.24s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:160; repeated 260 times through 79.95295237796381s; refs: d095e51cee874f6daf9f4b94141cd3fe, a30fdb7921e04b46bd6c98de3f478af2, 335be04b8c874b1eb65ce3af4281f1e8, +257 trace refs
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 2e525252e9484710932775a8d6879c3e
- **10.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:208; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b1933252196c4a3a935ed662d10aa270
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 9080b25150aa4562b22e42c1fe0715b6
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2fb99c619a7a40088fa92792ee9343db
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 86c0097c1c884b77821c3f361ac24bdf
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c93b3fdb8ca648d7bf9c69aaa19777b6
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 2f607d41f73340da87c91400015d6dcd
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: d3fb98ae05754e148afd5c0c04e5bd7d
- **11.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ef3ebbe9e5c941359c48529c86ab7888
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 628fca8b35a14c78a5c0014693c9ebb4
- **11.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:228; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 615846629cac4ba6b22a8bca90e06814
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: c23fd2da3c5f42ecb8d9f1887f0e3b5f
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 9fb79e0ecd994c8e8b2844a5089404db
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f2a16eec65bf4c668992013f56b80743
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: 9abcef13117e48429756a576aedcbb2c
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 69ef0118dcfe4926b29d6db62d7f1196
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 78bbcb165772421eae44f7058fc941e6
- **12.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:244; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: af0ecb86f88e4ccb9b99a53bbbc8b551
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 01224bb4beac43df83b631cc600fd906
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5100d4162f644dceb5564e2e4216bf19
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: d3bf36c04e1c459ea6ca880a083a8f5e
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 2dc0d6418a1b4ab6a14a9f5812d3e3e4
- **12.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 499b1ece23ba4df19d023b2d022ee5ce
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: b205420446e2442984caacadd303a8b2
- **13.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0eb2638220c74fadbe2b17c14a3ac38d
- **13.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:264; refs: 45f35b0df2514ebfbf8f57278c4228e0
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 7e5f0404e5d74f46a6083e6179ec102c
- **13.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:268; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 34 times through 20.0s; refs: 31409103f0c84f2fb540cfebe51f5e39, f10f4d1d3a6643f3876c244162bb91aa, c61d1f492d994000929884495aebc548, +31 trace refs
- **13.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:268; expected_effect="produce the documented effect of ArrowLeft"; refs: 3eabdccd36e042c083941dd59b05e4c6
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 36b674acf0f24bb19f0273a17569e927
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 3506824fd23f4cdba7a30974a62d393c
- **13.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5647794cec264a9c991f160eadba1520
- **13.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e0829f9e25ae43edac52013806ecedad
- **13.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:272; state="success"; refs: f93bf1c9f44a4d20bd17835aab4d4d89
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 970b9c2764e64847a1342acaa4977645
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 9046b04d94014a768b2e3d856a6e5d2f
- **13.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b930cee06d824a6f85b7a9b2482a7d06
- **13.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: b83f1c616b6d48a2a7a3d4c29309880e
- **13.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:276; expected_effect="produce the documented effect of ArrowDown"; refs: 8608a6daaa024854b6c39b4baee5572b
- **13.80s | G2** Lifecycle success; obs=gga-1:blarglike:276; state="success"; refs: 095a4fb2f8f14eaf9bd51f37fd91b109
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 14.6s; refs: 70420f44226e4243bb13636ce16efc77, 542ad28307044471ae4735b47fd057a4, 186be43b78c246ec8c676633ad803080, +2 trace refs
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 1c8b4089381f44c6b2938b9906aea411
- **14.00s | G2** Lifecycle success; obs=gga-1:blarglike:280; state="success"; refs: 5f22bbb27bcd4847813f3138c47186eb
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 0de45345844e4238ada01e52f01aec1b
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: c1dcfb1dd7554f189847fd1b3ae96977
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 0e17d74bd4054794a2b1c69a4c430a27
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d27eda8af91b48c9bbd3d30c2bd7e993
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 9dee08500c8445c48091e354bf4c310d
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: 82726bb7783445bcac72a8a615b0b3db
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 304bb136b7734185adc5f7f384d30b83
- **14.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:292; expected_effect="produce the documented effect of ArrowDown"; refs: bc6a177b26df41ff9e4deb728ba86485
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 57fa8e9040c74a8f8f51e3243c4f3e72
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 05da4ed3bd7c434a98cd7cc6e4c7a948
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9bbbbb5449a945389d8fb45e68280688
- **14.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: 325d2a71d989434b83967412a8750184
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 20.0s; refs: e531ed15f3484e70a467eea4f1931f89, 8016334fe26c4fd3b0162b24cad7ed4c, 9851c701d5e942d994c134c1bcd25d32, +24 trace refs
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 1d1822f49b1c4d97a996011ec28637e2
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 52ab9d7c06dd4c7cad4c0bf686252329
- **15.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f9ef79905a124822bde3ca4d49655c70
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: 492a9ac067d045f9b1ca7dbfe60cff80
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: a517a35d22e84eccbd20773bd44d452a
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1cf6865e24b549f1873cff18624b42db
- **15.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:304; expected_effect="produce the documented effect of ArrowDown"; repeated 13 times through 20.0s; refs: 0c569921289b4c13b281a235484ce7e6, 2aa949ec07034a229cb4cf0dd52a912d, f397cf0ab8e946e4ab53c5ffb95c0d34, +10 trace refs
- **15.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: b25a834413ed4fb3abcbe14aaf2baa15
- **15.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:304; refs: 5f04c600fe10465baae6755b8011cd16
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 83ff548dc2b24464bf1c2c2537e6f611
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 699ed54c087345fca19fb36f00f588e4
- **15.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:308; refs: aa437ea3b5e34596aae9ef381d3451f6
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 2110e48712734de5b5f5e6500655bbbf
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 8c924441272048abb12193a9763e34bf
- **15.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:312; refs: e2810b1504a34333b8785c46c4737e1a
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 2840f4611166471da033905434bdeeee
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: ccc6d04f2ce64b248fef7d685cbd96fc
- **15.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:316; refs: a6e4ec950c1f47739fd9d5e5d98ee7a4
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f0ff62633d4745cca67e64a888ac0443
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; repeated 10 times through 17.8s; refs: 4bc07d7b57164758b78aad9feda2d79f, d5715c1668da4925a685e90999c95c0a, b6f30e93df614e049e32554a8913d82d, +7 trace refs
- **16.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:320; refs: 70728ab008e54347aa56f85633166c4e
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4301, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:4301"; player_identity_confidence=0.53; entities=[]; refs: 55fcf5cfaca04d22bc0c47bd4e15882f
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 04d45ca51a8a4805a4e2173ad3dd0808
- **16.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4342, identity=0.65, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_track_id="cpu-provisional:gga-1:blarglike:4342"; player_identity_confidence=0.65; entities=[]; refs: a20818966aa4437a8e4897719fad97ab
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 7a8b8b30b96348cf80688b3b85fc51f6
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4342, identity=0.70, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4342"; player_identity_confidence=0.7; entities=[]; refs: c0b5a48a378641ada3edfa653e1981a7
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 48b5687815334acabbd3f2062f1a1da3
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4342, identity=0.70, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4342"; player_identity_confidence=0.7; entities=[]; refs: cc5ca2bb319243559bf04ebac862a8bc
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 872815a81f9a4311b38efc68390725c7
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4342, identity=0.70, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4342"; player_identity_confidence=0.7; entities=[]; refs: 89081deeb39949debecd01568e8ee89e
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 60722edbdd88456d81b7c1e17dc9ad0e
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4342, identity=0.70, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4342"; player_identity_confidence=0.7; entities=[]; refs: 58d79ac6b01841eb9850873a70b8abf7
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: b599a84ac9874048bca9bcc270570418
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4342, identity=0.70, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4342"; player_identity_confidence=0.7; entities=[]; refs: 0c557e26b5b044c8b8adb920469e3fcd
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 91b12f7286724585a4dfae923cf218e8
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4342, identity=0.70, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4342"; player_identity_confidence=0.7; entities=[]; refs: 56099a1625a2421480b9f9cb469e5c72
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: d4794310cb5948f1affc056770670b1c
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: fcee756d613d451ba79737baacfa4731
- **18.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:360; state="active"; refs: c0e16e60ed094a30be8b3cce4de35b89
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 2bd75567bba742a687055f42589c29ab
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 1850d63b13834fe0a4f2f3f8eadf227e
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 4b981632411b426c82503b83a0907db2
- **18.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4342, identity=0.70, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:368; player_track_id="cpu-provisional:gga-1:blarglike:4342"; player_identity_confidence=0.7; entities=[]; refs: 9a23797057134e7fa210fcc48ef86d24
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 4289211d641b4460a4b5553f294ce1e5
- **18.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4342, identity=0.70, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_track_id="cpu-provisional:gga-1:blarglike:4342"; player_identity_confidence=0.7; entities=[]; refs: 54b960f4709847dea719a59182dec37e
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 44379bb285314040ab34a44a36021899
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 030f64093742455f8af99c1a6c069b54
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 3be3a68aa5b04169a83d52dbc7783975
- **19.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 54847f08926640b1bd1f771f52d5deda
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 3482a7139a734bc3a90ae16ae8225c2f
- **19.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:384; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eba4f75e01b443c297d8f579f09339d5
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: ec4a9adb4438420ebac67726baba9005
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 9b60cf365b8e4efcb0a36c3823648b76
- **19.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:392; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 10cb6fca80844d7ea8b9469517605ae7
- **19.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:396; refs: 355b9b7be1f14216b5271b9bf18c8e3e
- **19.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:396; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: df482aa513524b8db9d3d60e2313700f
- **20.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:400; repeated 2 times through 21.8s; refs: a2e0ef3c55344534b3f3ea8fe37ea222, bde9f156116f44b8b6206c497aa001cb
- **20.00s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:400; refs: 5247e91561ba47fd91ca2416a90d1ccb
- **20.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:400; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: c74438126e4747a99acbc4fb82532ad5
- **20.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:404; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=inappropriate; repeated 2 times through 20.4s; refs: 8879ae2c8a5e4bab8c28a1d7c362d59c, 3f45065ccd474b77ae63723b963ee18b
- **20.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:404; expected_effect="produce the documented effect of ArrowDown"; refs: 7c354de292c14a0fa84c7d0d117dd5f0
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:404; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=inappropriate; repeated 2 times through 20.4s; refs: c5cedab624444d0297ee59acbe214e41, a75d8298548345e892ac28ccca13f987
- **20.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:404; refs: 1d922618fdd44defa8a972744c78358f
- **20.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:404; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: cf98b29b8b10417497d1371f23a09b53
- **20.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 9bd0f00c3f4145e69548b9d540114c79
- **20.40s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:408; refs: fbb1f0bf62874e6c850c6cc2fcccb7ea
- **20.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.83, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:408; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.83; entities=[]; refs: a9fe20f636f2467081e4bf439f5fb714
- **20.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:412; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 9af7cd28c46b4dcc8b73fa0d13bb7de1
- **20.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:412; expected_effect="produce the documented effect of ArrowRight"; refs: 6f766190a0c040c188df769ceea5fb0d
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:412; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 8a614eabd9a44018b50fe77fbdfb3f6a
- **20.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.85, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:412; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: 78f609d3e20841e2a42e72c8a1f17fe1
- **20.80s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: a3d1fd8069a7416e9cf79f61c30f8397
- **20.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:416; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: c8191856f6b7463b9801711770ca936e
- **20.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:416; expected_effect="produce the documented effect of ArrowUp"; refs: 7e2e56ac614f4c308d4cbd4d4ad50ee5
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:416; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 24.6s; refs: bdecff8fbc304cf4b19f9b313fac8807, a90994a476404ca5a99606894aa7e6a6, 0bdc1c71c1f940e78e8df4e83341b31e, +17 trace refs
- **20.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:412; refs: 22e169dac83f4f35887c9c6a437481f5
- **20.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.85, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:416; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: cb35c4d247e04048ab04f0619d89bd67
- **21.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 30253788e9934e3f91f9f689d485b38e
- **21.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:420; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 31f3bb10071f43c1aa46b93c24317688
- **21.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:416; refs: 4e17c56566a946ff992766bce70e6ef7
- **21.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:420; refs: 45e09745f7074e6296712e0e56ccf11c
- **21.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:424; behavior="navigate right"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: bcb26d66b2d8423ebb050002250f2925
- **21.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:424; expected_effect="produce the documented effect of ArrowRight"; refs: d34d67be3abd418a901a66e0918d077f
- **21.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.85, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:424; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: 6e752df3f728411ab5d7c09824facd59
- **21.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:428; behavior="navigate right"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 1e4870bd18ff4bd38ed6d474788c884b
- **21.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:424; refs: 0df003d62a51466bb50582d07822b010
- **21.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:428; refs: 4f992958d7904001957eac83b3c9ccfc
- **21.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.89, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:428; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: 448494aca48a4fbab77d68ac8f0c0a50
- **21.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:432; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 21.8s; refs: 7fe34a9c183d47d6a8d89bf35ca2d80b, f06c72fd600b41bd8ac9a1eee6e818ca
- **21.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:432; expected_effect="produce the documented effect of ArrowRight"; refs: 29dc56e50bc34815a05ca6892b35b720
- **21.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:432; refs: b1fb05cc87304e2496eb3e6757e4f43f
- **21.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.90, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:432; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 30cc0e07933b42319c13b686a171da32
- **21.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.90, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:436; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: aba505884eaf44a1a72e981e775accde
- **22.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:440; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 80943e1bccf14cc38c98d70d5c670f3d
- **22.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:440; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 22.8s; refs: 95e3c648dc7f478e887c17f685fc6d39, 34d22982f0784a5ebbe7931eab4bfd47, ba755b8b0da54ff8a09771d3caee04a3
- **22.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:436; refs: 8cd7ad9fe6244366b5166dcf927b1038
- **22.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.92, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:440; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.92; entities=[]; refs: 2c3bd086abba4abaa7cbed7caee74852
- **22.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:444; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: bddcc3864b0f48acabce11d4ddf43809
- **22.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:440; refs: 75fa5e3c657a4d70909b717d1ffa1195
- **22.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:444; refs: 9fb186cc44c24e5badda9bc51e291fe8
- **22.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:448; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: f9384aaf6a9a413aa8b98f1f4b65b5ad
- **22.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:448; refs: cf8f7b1a0a4a4fe1a57125e35856cab8
- **22.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:452; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 07087feb345f4769bf4508f3925da8fe
- **22.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:452; refs: 3972b7d5cc7445668efdb6cf0dec44ee
- **22.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.92, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:452; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.92; entities=[]; refs: 230a0c1bfc244f1b8dee75e6111da232
- **22.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:456; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 23.0s; refs: c711886f5c6d4e1ea41c4234339bed64, 79585dca51574fffa9a37e59334022ed
- **22.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:456; refs: b0d212ad33fd4abd9856a5d98ae7d2db
- **23.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.93, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:460; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.93; entities=[]; refs: e60c27643a4f4e63ba8e8cbe2af78425
- **23.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:464; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 0b51a97db1c740729acac4ca20201e48
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowRight"; refs: adc6946d076e41fe96632c822a579b65
- **23.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:460; refs: cdda46d71f4f43fcbeab845dd5d9b550
- **23.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.94, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:464; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.94; entities=[]; refs: fd8e88a780e5420fb88642971f9331ee
- **23.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:468; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 23748556479749b99cefee9811a1cf38
- **23.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:464; refs: a6ebb250c0754fb7abd8d3abebd87731
- **23.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:468; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 8f2a35d9ec4b4b12839c1fac99f851b6
- **23.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:472; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 24.6s; refs: 15e25cbc3ece4f04a797839af9a70d5b, 11d21d1fbe8941a8a2b2f3bb5e4fdf89, e8ac83c781d948beb79beb337a2f5532, +3 trace refs
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowRight"; repeated 4 times through 24.8s; refs: 2afe47d8215b4b548a4f1dfb5e349457, a5414937ac9b459182fcc565cdc082cf, 539ff050b0d647739c6393c1ea2b2a8c, +1 trace refs
- **23.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:468; refs: 00559c8aa5f1440481dbfa3f59669743
- **23.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:472; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 46397e50bc134a12b69065a99e97c801
- **23.80s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:476; repeated 4 times through 54.0s; refs: 85d80c1195bb4ca898bb3bd141fd7839, d861ac2a90ec4e4e985cdc077e1f303e, a1cd370014ce4816b977a3315116fa8e, +1 trace refs
- **23.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:472; refs: 063a2de9f80c462ba61bd6fb3e9c3f34
- **24.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:476; refs: 79842d5d0ddf4d3d9b3d34967e6597c5
- **24.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:480; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: dbbea78d00a6444a8e1c754d4803a357
- **24.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:480; refs: 6eb500f7429c41bbacf2c91905788c24
- **24.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:484; refs: e7debdb84b3345c184185224d1248ba9
- **24.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:488; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 77872811b6d542189c3f44cd5ac1e6dd
- **24.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:488; refs: 029681d7618842bdb356d40163740483
- **24.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:496; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: e37ab33aef6b41649dfc61ffc24e92e8
- **24.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:492; refs: 2c09125a7e5744ea99c07dbf3a80e3b8
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:496; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 083104504f8246979d0ba9670e65ff6f
- **25.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:500; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowUp"; visual=inappropriate; refs: 208f1353afd547248cf5f062fe995236
- **25.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:500; expected_effect="produce the documented effect of ArrowRight"; refs: 5d9b3e0ca1b94a5f9ec9fb3b443782a7
- **25.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:496; refs: 058ba2e3eed345e5a4c8091c70d70844
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:500; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=inappropriate; refs: a0a4588f8d9a423e8b0c9fcd3e3344bc
- **25.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:500; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 4ec726b87c72475f9579bf0018717d18
- **25.20s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 866d75a230ff48e49c5ba54590dd4136
- **25.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:504; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 5 times through 26.0s; refs: 5c9d91deb294499d985917a0820748a4, d80cbe22afdb4d01b0e013686c0c5d67, 136ddfd2c3b940e7a694e8c31c7547e6, +2 trace refs
- **25.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:504; expected_effect="produce the documented effect of ArrowUp"; refs: 7e7e03b8f4ff40c39fe50d990046be1f
- **25.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:500; refs: cd9dc8558878461fb64ac5b3181742cc
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:504; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 26.0s; refs: 69db7eaac3f24204a92caf3e0a300308, d50442a873df4b649c3e87c53581cbe6, 5f32d02326254243962e2ae4ce70be77, +2 trace refs
- **25.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:504; refs: 0e9566c42f354add9724d1e7c7b1977b
- **25.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.96, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:504; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 72f7de31996548ddae8dd3de90e46b6e
- **25.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 9fd772a731394cf49445a9e745f82f29
- **25.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:508; refs: 549519be29684bf3a750bbe6ba747492
- **25.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:508; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 396f42f488c0443c88aadd699008cbc8
- **25.54s | G2** Entity state changed: resource appeared; state="appeared"; refs: 919dc62342664a38b22fdda94e4b39e7
- **25.54s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1201e0200430434fba8d955d8f63485b
- **25.54s | G2** Entity state changed: resource appeared; state="appeared"; refs: c373779cd35d4e008487dd5af8e7c5aa
- **25.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:512; expected_effect="produce the documented effect of ArrowRight"; refs: fe0140d25035498bbc90e371fc47786f
- **25.79s | G2** Entity state changed: player appeared; state="appeared"; refs: d96937bb174c469a86d9ae20371b4531
- **25.80s | G2** Entity state changed: resource moved; state="moved"; refs: 78cb297fe9a14c2dbf681297942d2f27
- **25.80s | G2** Entity state changed: resource moved; state="moved"; refs: 140f0cb195a84057ab89e532e733b95c
- **25.80s | G2** Entity state changed: resource moved; state="moved"; refs: fb99bdeff85a4d76a2a424c1a4e4a7c8
- **25.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:516; refs: 25e3f49aa7834a728f5b4c4abd77df3e
- **25.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:512; refs: 96f954b277864c69ac1d75e9fb62744c
- **25.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:516; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 1afa6882bf554455ac699bb00d78a804
- **26.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:520; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 26.2s; refs: 99901b3315bc4afabbd21563125f7721, 68f9f8f63f2a463fb3c71784114add08
- **26.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:516; refs: a3747313350040a09d9bd7e36c2e6f02
- **26.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:520; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 593424e39e2d44dcb4e9055a4ecf68e4
- **26.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:524; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 9fbabe67fde8414188f63d4183825622
- **26.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:524; state="success"; refs: 997ebedae5de4f98a432109288191ec3
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: c16794d3b72a4a84b246182e8284f78c
- **26.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:520; refs: 45e185d17e47405389957082891927ae
- **26.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:524; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: f1369a66577d4b96a09d97eca0b001e0
- **26.35s | G2** Entity state changed: resource moved; state="moved"; refs: a6eee90912f44681b8996232db6a21df
- **26.35s | G2** Entity state changed: resource moved; state="moved"; refs: bb96d54429e14fa18f8a0fcd51fcac1e
- **26.35s | G2** Entity state changed: resource moved; state="moved"; refs: 72bab45ea055464f9f4baad63ee8166a
- **26.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: c177765ad2df4ed0bfb06e037b386a51
- **26.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:528; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 43db18b4c0014a73beb8254f93b9ef5f
- **26.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:528; expected_effect="produce the documented effect of ArrowUp"; refs: af8ef8f9f0be4e89b15241decb035068
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: 24dda814575348e09927c8abec53b3e6
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:528; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.2s; refs: 047b9b9c1da74474abbbba018e4833b9, d693c211cb4243d1931e1dea07808f2c, 5519d41b503545ee9f0a00a92b7efbd8, +2 trace refs
- **26.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:524; refs: 7975c8797b3e4870b06f5e795ba9255e
- **26.40s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:528; refs: cdbfbeefb9024d62ba9c6f57e83a1252
- **26.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 01c5df5ba3604726835c811a7ef22ca9
- **26.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:532; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 490cb7a389054d9d98751f70e061644d
- **26.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:532; expected_effect="produce the documented effect of ArrowLeft"; repeated 24 times through 31.2s; refs: 50350dec656e48e29a16883e50aee6d1, 46ba116a066147aca3a99766b1818710, 1e002984dc45410fbdd25e308d7c5322, +21 trace refs
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; refs: 8ac02fbda47846fc8985ec89e176f7ef
- **26.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:532; refs: 8786e7b9085141589546fd5eaf4822bb
- **26.64s | G2** Entity state changed: resource moved; state="moved"; refs: 439a184d31b84679a4434a8aba7e8463
- **26.64s | G2** Entity state changed: resource moved; state="moved"; refs: 4d04f74ed7c44d89a4697c79cd933cae
- **26.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:536; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 6fa13de34a854b0ca7b3ff54aba11d1f
- **26.80s | G2** Lifecycle success; obs=gga-1:blarglike:536; state="success"; repeated 3 times through 27.2s; refs: 6695689274164ddd8d786292b6d72013, 6c78a523261c4b66a6d3e4b2b01e2831, 4a00c859a20d4a118f95dcf0ff670683
- **26.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:536; refs: bde7c32689914f8aaf221983ae7e7be8
- **26.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 638f1d0b515346b7a04d4a86afed62cb
- **26.94s | G2** Entity state changed: player moved; state="moved"; refs: a90110f0b5c14d0ab88c89696ee0831e
- **26.94s | G2** Entity state changed: resource moved; state="moved"; refs: 14b97f07a95848ff8ee2469fe828fa8c
- **26.94s | G2** Entity state changed: resource moved; state="moved"; refs: 207ea0ce460847eb8b55cd7fbd3186cd
- **26.94s | G2** Entity state changed: resource moved; state="moved"; refs: d5a8ab53864b4fc5b09c317023ebca04
- **27.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:540; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: e236b606b7624a4994196c80937759bd
- **27.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:540; refs: 51b402b987d340d9bf790f2a7815e785
- **27.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: d2af70849a3244cab838f3d9f03b5a22
- **27.18s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:416; repeated 84 times through 73.79749642696697s; refs: b8b4c53ca83a4678a9ffab9b553cf022, 489da1b8b7f24c9386a11ee3778af651, f8d3931478ca4dbfaeb68f74d3cca80e, +81 trace refs
- **27.18s | G2** Entity state changed: player moved; state="moved"; refs: 5be638a1cfbd48ca895ab984cf62f9fd
- **27.18s | G2** Entity state changed: resource moved; state="moved"; refs: 2b9c250585514077bdbfe651080a4d18
- **27.18s | G2** Entity state changed: resource moved; state="moved"; refs: 41b567b026754ee0b748211df658a64d
- **27.18s | G2** Entity state changed: resource moved; state="moved"; refs: 6f61abd80f254feb9b30e8c821cd808d
- **27.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:544; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 20 times through 31.0s; refs: 7b67cf23d9484812bcaf2edcf150b36e, 25243921004c455e9fa6af0c721556c0, 4c9d710911094046abfe74b02a17da56, +17 trace refs
- **27.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:544; refs: 0f3c4c1094ea4880920ed268202d8622
- **27.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:544; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: f7a1b1f4b3db4b5eb900f23023ae8b6f
- **27.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: 9d07e5c6367e48fb82dc19e19e3ac580
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:548; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 31.0s; refs: 1381551b5aaf4339ae469bc35f0c443d, 2bb22e8651364c6e93f7eef4cc2637be, dd2c30a886054d119d85cdeeec90fcad, +16 trace refs
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: e9d8a4551a274b1e98b10e8a1486daaf
- **27.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 84daf36869574c36b52b33217022bddb
- **27.46s | G2** Entity state changed: player moved; state="moved"; refs: 8a825177533a4e39ae159219e04fe055
- **27.47s | G2** Entity state changed: resource moved; state="moved"; refs: 53474ae04119404fb210eb3ad408e220
- **27.47s | G2** Entity state changed: resource moved; state="moved"; refs: 9127f8396a77461a9807e73fbef25f06
- **27.47s | G2** Entity state changed: resource moved; state="moved"; refs: aaf7055f53f54c19bab3c17a9caca8b6
- **27.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 003a793fd61d485490f12efb95711f7e
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: 0a3cc5febdd842f7bb8bd96d83b8cc4f
- **27.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:552; refs: 94ea56786bc7433092e7d5befc3a62c4
- **27.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=64 (+54 provisional); obs=gga-1:blarglike:552; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: bc3c8ccf9a7d4c38b83f178bd616e0be
- **27.74s | G2** Entity state changed: player moved; state="moved"; refs: a388879e4f3444978b3917ff22083d59
- **27.74s | G2** Entity state changed: resource moved; state="moved"; refs: 2bf89238a5204842bce8b1c78dffd06b
- **27.74s | G2** Entity state changed: resource moved; state="moved"; refs: 03d1c27f15404b5ea90a596f2471d287
- **27.74s | G2** Entity state changed: resource moved; state="moved"; refs: 51d0ea5d97504c3b8ce416c7e20bcdc3
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: b1b643560f0b435db46b34bd1af64cf9
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: d92c8aa8218b446baddae38933c13649
- **27.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=54 (+3 provisional); obs=gga-1:blarglike:556; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: a13ca7ded1a74a82ab441ff12c8333c7
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: 05f5aab833b549e8adac5f5972e39df5
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: 05d50e61115c4424bee726c66a0117fc
- **28.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:560; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 694ddf82a62547aeb8160ae43512d788
- **28.00s | G2** Entity state changed: resource moved; state="moved"; refs: 3846411b696f4e42989413befb4f9a7f
- **28.00s | G2** Entity state changed: resource moved; state="moved"; refs: 02186ba0cb5f4b85b572f435ba66e11e
- **28.00s | G2** Entity state changed: resource moved; state="moved"; refs: d2712fe072484e4588021b8e8de4916d
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: 014afb1375414e8db844e814b6926fed
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: 2a1bee62c30842c58f16d301d0909c1d
- **28.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:564; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: ee987f2e83f544d0b73b5306f8620694
- **28.27s | G2** Entity state changed: resource moved; state="moved"; refs: 36b33a5c97804a64917b576d163ac329
- **28.27s | G2** Entity state changed: resource moved; state="moved"; refs: b05f861cf6484e5c9af30cf6d16e4cac
- **28.27s | G2** Entity state changed: resource moved; state="moved"; refs: 5b4d1765a7534f9c9944718ca30f32c6
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; refs: a77831127bfe481ba39d45258dbf590d
- **28.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:568; refs: acdbe4e29e5043bc9bfc0b9b80d9ca7b
- **28.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 74d4a4edc0c4412e9001d072ffc61125
- **28.55s | G2** Entity state changed: resource moved; state="moved"; refs: 40a371ca59cf4031887944ebd76123c2
- **28.55s | G2** Entity state changed: resource moved; state="moved"; refs: cdecdc14deee40d9ba4ab2bef9509356
- **28.55s | G2** Entity state changed: resource moved; state="moved"; refs: fc06cd01572e433da13913e7257517c6
- **28.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:572; state="uncertain"; refs: c26108a14ac544588160eb485e2f43a2
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: 61d4bb98cd1349479adbb87ae6818695
- **28.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 63d159b25df34692b008df0db3a4c103
- **28.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:576; state="uncertain"; repeated 9 times through 30.4s; refs: 9e40c2b32fa44ab58cafd6532777b181, aa25abcfb5f94a62bb7dfe15806b360a, 58451a75bfb442298704fbc055f60a8e, +6 trace refs
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: 5e402ec3bc31403a945aba96c86f44c8
- **28.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 997262c62c01408385015ae194fca512
- **28.82s | G2** Entity state changed: resource moved; state="moved"; refs: d45c893c635d46889761587ae92f098b
- **28.82s | G2** Entity state changed: resource moved; state="moved"; refs: 56193381fe014651bd111e26b1b735b3
- **28.82s | G2** Entity state changed: resource moved; state="moved"; refs: 93e44c974fe9435aa64a39f0b2d23667
- **29.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:580; refs: 62881531be364e31a7478daaeb0daecf
- **29.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e61444882a934d4abc4669bc05109b02
- **29.09s | G2** Entity state changed: resource moved; state="moved"; refs: c4e8697d5eec49b993eb29fcabc4ecaf
- **29.09s | G2** Entity state changed: resource moved; state="moved"; refs: 7b505424a9624ddaa7508fa30afa85c0
- **29.09s | G2** Entity state changed: resource moved; state="moved"; refs: 2a2bc73d998e462282753a1f4967bafa
- **29.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:584; refs: 01e9744e68d947b4a0517d68fa2b4e22
- **29.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 772e70b0dd1d4a618cdf6ef2061e5159
- **29.39s | G2** Entity state changed: resource moved; state="moved"; refs: d861c02eece14900a97a96a3bd5c3acd
- **29.39s | G2** Entity state changed: resource moved; state="moved"; refs: 4dcb7fc41bda43cabd7343794815f7e1
- **29.39s | G2** Entity state changed: resource moved; state="moved"; refs: 24d56a6993af47ba86a3732111103b54
- **29.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:588; refs: 2584357d15774f81aef5d4ab783e034d
- **29.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 600e092fc01c4c09a29feac85a5d446d
- **29.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:592; refs: ffefff8d1ad54393b9c31149b276f12e
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f4b79505e9f645a484994eb9f984fc9f
- **29.66s | G2** Entity state changed: resource moved; state="moved"; refs: bbe2f1ec0da54d8aa23a74ec6da7aa29
- **29.66s | G2** Entity state changed: resource moved; state="moved"; refs: 4322244a3ac74ccca25020acbcbeb33c
- **29.66s | G2** Entity state changed: resource moved; state="moved"; refs: 5be6b6d2fcac4035aaa973f067c660b7
- **29.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:596; refs: 58ed779f5a574885b90a2858059b9d9e
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c53a1dbad90b436ebe78aa237ba993c0
- **29.94s | G2** Entity state changed: resource moved; state="moved"; refs: 28da620a119241069c06d1526d6a867d
- **29.94s | G2** Entity state changed: resource moved; state="moved"; refs: 7d1ca26d9bab41af9b6e350c8607bd26
- **29.94s | G2** Entity state changed: resource moved; state="moved"; refs: 8762daccd2f643e6ae361b83feb6074f
- **30.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:600; refs: 572503e4da604fa69d7d1541d2a0ba57
- **30.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 218846e3bead47c880a2d9ee0b99a0d5
- **30.19s | G6** Learning update: action_sequence; obs=gga-1:blarglike:460; outcome="repeated_stagnation"; repeated 5 times through 70.44242600689176s; refs: b3a8e36c6f3c468ba0d9724c86c900b8, 0c90946025a3466ab600feb1bcdd467a, c1017c731d304e17a03cc5b8a15424ab, +2 trace refs
- **30.20s | G2** Entity state changed: resource moved; state="moved"; refs: f37e9b6621574b48b538065aaa0fb9ce
- **30.20s | G2** Entity state changed: resource moved; state="moved"; refs: e1301bdda11e49e8bdfdca800fa591ab
- **30.20s | G2** Entity state changed: resource moved; state="moved"; refs: a377fb4a79c0440188f652b0eb65c165
- **30.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:604; refs: 75881ccdf462495a947a5337d5cff33c
- **30.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7105c09d5bb34b3cbebcfe9eb7816e2c
- **30.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:608; refs: 2a2fcb575d6c40f1816c6cf67e55f955
- **30.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 59348a57cbc4401e962718c179cf9f60
- **30.47s | G2** Entity state changed: resource moved; state="moved"; refs: f53ee803db8749399ac39f71df5cb34d
- **30.47s | G2** Entity state changed: resource moved; state="moved"; refs: 216e24d64fc24b838d7fa7da644048b6
- **30.47s | G2** Entity state changed: resource moved; state="moved"; refs: a4163862a3194e209a6287fa0025c371
- **30.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:612; state="active"; refs: 4a1eec7cfd7444059e262eb7f4d08ac0
- **30.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:612; refs: 849f858ee4ca42bda2de1923e2d449ce
- **30.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8adf3a9b0bb84d62908be77a68b01eb4
- **30.73s | G2** Entity state changed: resource moved; state="moved"; refs: 6c01ca381ac44be698f1da884ef4af41
- **30.73s | G2** Entity state changed: resource moved; state="moved"; refs: a49c4db2938c4b2a937f240c192218c3
- **30.73s | G2** Entity state changed: resource moved; state="moved"; refs: eb1c53dfc605432e85f9ee53f05f57c5
- **30.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:616; refs: f6bc840b468c42b1a5d5e596f60615b4
- **30.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:616; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 62fad02656474750bda6f571e0f15fc1
- **30.99s | G2** Entity state changed: resource moved; state="moved"; refs: e221c0a4ddcf4edf9f9ff12a864b331b
- **30.99s | G2** Entity state changed: resource moved; state="moved"; refs: cad08c7837614be3968dd8002aff4a91
- **30.99s | G2** Entity state changed: resource moved; state="moved"; refs: 0715d47d16544296823d1286d7ceadae
- **31.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:620; refs: 746694019cb64535ad1e76a0e39c0388
- **31.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:624; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowDown"; visual=inappropriate; refs: be8fc13c069841c286071ad09568d734
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:624; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=inappropriate; refs: 3238364716804260ae20fee819236c38
- **31.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 1f35e06946044a50b42b1aa8890b5154
- **31.25s | G2** Entity state changed: resource moved; state="moved"; refs: fb27948ef48849e8b17b8a3eb584bb7f
- **31.25s | G2** Entity state changed: resource moved; state="moved"; refs: 8b65efaccf974ca1b5002c563d630693
- **31.25s | G2** Entity state changed: resource moved; state="moved"; refs: 57e7b5e5aa1f424e8096aca85d95bf4d
- **31.40s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: d13c605c462a4fef88c94569e71cc9bf
- **31.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:628; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:3", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:3"; visual=unclear; refs: f3200ddef90c4834ad6182ede86c2723
- **31.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:628; expected_effect="produce the documented effect of ArrowDown"; refs: 354ea4c060024c26b41a1de8f0e07f80
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:628; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 31.8s; refs: 99cac6f9ad524c54b968cb4e0cd32caf, 5c0bc0bb939e4aefb0a6e313c7235b64, 10d5c5b0ea904e6cab3f0fbf55c54a3c
- **31.40s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:624; refs: e58ed2a0f63841238a15f3d2fb79f37e
- **31.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:628; refs: 69fac57f6a8f49cb8f3aeff800dbc1e4
- **31.52s | G2** Entity state changed: resource moved; state="moved"; refs: 505630619a6f4b34bfd0e696e51ebbfa
- **31.52s | G2** Entity state changed: resource moved; state="moved"; refs: 287ceff773a444c59ec96afe0ae222fb
- **31.52s | G2** Entity state changed: resource moved; state="moved"; refs: 9adac13e00574dfeb42addb03f600332
- **31.60s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:3", "_entity_type": "pink_flowe; refs: df818aa16a7348e09d28900b949342bf
- **31.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:632; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: f28be59faa294a81903ac146d2d1db45
- **31.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:632; expected_effect="reduce distance to the tracked target"; refs: ddaac6ac00164fd0931113d7a2d64b72
- **31.79s | G2** Entity state changed: resource moved; state="moved"; refs: bdd74b2695ff406cb6fb0f5f12f9b5a4
- **31.79s | G2** Entity state changed: resource moved; state="moved"; refs: a1ef377a862049e498361fc360a61615
- **31.79s | G2** Entity state changed: resource moved; state="moved"; refs: 47ea99b37a944be182132ca7a32cb177
- **31.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:636; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:1", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:1"; visual=unclear; refs: 25bf1ba96da84ed1a3f8c89647dfd38c
- **31.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:636; expected_effect="produce the documented effect of ArrowUp"; refs: d6846a5cc4b245d58c07e64df1785642
- **31.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:632; refs: 4094528293e94b20b4ccf8e46edd0e8a
- **31.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.94, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:636; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.94; entities=[]; refs: e845819f19e24272b26cd7e1c00660ef
- **32.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:640; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 3a2ee5c751bf4b03b0f13647eaa46b8c
- **32.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:640; expected_effect="reduce distance to the tracked target"; refs: bef5bd1cb5414728be1340d27d390b06
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:640; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: fd8cb30aa30c42948bd2cc3d72ae54cd
- **32.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:636; refs: 655a4a88d3db41f9a07d7bc226046006
- **32.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:640; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: a390df7fb8254e01b73d2d32df715d45
- **32.07s | G2** Entity state changed: resource moved; state="moved"; refs: 36d82012c5f2492299e713b6616a6502
- **32.07s | G2** Entity state changed: resource moved; state="moved"; refs: b5197969273b4b4ba9fe5a261506930b
- **32.07s | G2** Entity state changed: resource moved; state="moved"; refs: 8b1c365219c042e3910e40936a0049db
- **32.20s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; refs: af219762e2b543fdbe3459b4da43b550
- **32.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:644; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 6654218e52e54c91af87cd98dd83123c
- **32.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:644; expected_effect="produce the documented effect of ArrowDown"; refs: f9d87cc85d39463cabe39879bff4bdff
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:644; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 32.4s; refs: ef5d62c0116447b28e625930537db8f1, edfc036d50e440d5be7a8e48c36cc326
- **32.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:640; refs: 81a5b551f09e47d39bbe07eb08f785f5
- **32.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: bd34e37c70174cec85365482dccc0e1d
- **32.34s | G2** Entity state changed: resource moved; state="moved"; refs: a4c72e8aa4584497a8f12e3c833c2f5a
- **32.34s | G2** Entity state changed: resource moved; state="moved"; refs: d5b1ad660ac0419a8a4500e07d2dd985
- **32.34s | G2** Entity state changed: resource moved; state="moved"; refs: 718e1de799954b26802e65448d4eda72
- **32.40s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 0be6706db96f46828ad3145fe97c9b03
- **32.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:648; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 7a6101b3762f42cab2acac51fe1933ba
- **32.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:644; refs: f6d6391a93074df3ad0e2e177080e3c6
- **32.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 1b917e2c4d634f1194f9dc66c9022746
- **32.60s | G3** CPU selected wait; obs=gga-1:blarglike:652; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="advance the active objective"; visual=unclear; refs: 5791d5b32142405f816a5cde8fc4053a
- **32.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:652; expected_effect="produce the documented effect of ArrowUp"; refs: e64dcfea31824dd98fef77e3f32f777b
- **32.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:652; refs: 0fb7db1ab44246bfa5ba2a4d1c2827e8
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:652; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 81af2dbf3ea74d1db5ed3100716ca7ad
- **32.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:648; refs: b972aa6378244ca1abd5648d124b74ac
- **32.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.94, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:652; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.94; entities=[]; refs: c0ee4e50d85d4995926ee1cc6b1a848b
- **32.60s | G2** Entity state changed: resource moved; state="moved"; refs: 79dfaafdc0694be98076a01570ea32eb
- **32.60s | G2** Entity state changed: resource moved; state="moved"; refs: 6786ce7d44c2479da8bcd5f9e2dc5897
- **32.60s | G2** Entity state changed: resource moved; state="moved"; refs: 19561a6b56604813ac2dde9faa4134fb
- **32.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:656; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 8eb0e48ddf0c43ad914fe5e2e9bd47b3
- **32.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:656; expected_effect="advance the active objective"; refs: 732cc5942e0f4d3e85dd52b3d4226e2a
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 187e7b4284bd4bb187d7b03bd84c911f
- **32.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:652; refs: 00cedfa9ec134a1eae27cfedb1d7d86b
- **32.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:656; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: bf427089f1af44faa3bfd36843cbffdb
- **32.87s | G2** Entity state changed: resource moved; state="moved"; refs: 70a405b22f2741d9b83c91f41c8fa25d
- **32.87s | G2** Entity state changed: resource moved; state="moved"; refs: ec9ae07d3ff84d038a9cea80679a36ed
- **32.87s | G2** Entity state changed: resource missing; state="missing"; refs: a4ca1f910f224b5b83d88c07d658cb9e
- **33.00s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; refs: e6105b22bab54923aded8c7e93cc2a39
- **33.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:660; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 97021a1db1f844e286349d75174efd77
- **33.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:660; expected_effect="produce the documented effect of ArrowDown"; refs: 9368acc908ad4502a5a015f7057f2811
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:660; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 33.8s; refs: db009c42d1a5440998afee65ecb5b65b, 2aa995d5d52f4c4b9a21b66e8af925f6, 0bf14493ccfc4943be6ca9a8ad32db2b, +2 trace refs
- **33.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:656; refs: a87f465fcda74c30acc9548cfb0499a5
- **33.14s | G2** Entity state changed: resource moved; state="moved"; refs: ef050080ea174effaf1d1938326df366
- **33.14s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 33.39438120194245s; refs: 7a231662f7eb4e3a801ed6e6fe5b3632, ce2303852216492fbbf83d51200ad732
- **33.14s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 082caa52d7894024b68799eff3c836cb
- **33.20s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 218fbc448756434e99201d34ceeb787a
- **33.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:664; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 5e480d3108fe426d9f6e381e95330a19
- **33.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:660; refs: 9820917d5a71416299f3d3c4fc327517
- **33.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.97, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:664; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 3463bab1474d44138ca853bbccb029ca
- **33.39s | G2** Entity state changed: resource moved; state="moved"; refs: 04884b7d3e104872aa8ca8996979e213
- **33.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:668; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: cc1ecdd3484b43188037381f4919c0d2
- **33.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:668; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 33.8s; refs: 3ddaec3cec014bcb805583dd13f27923, b1d84ca8c25144bdae1df55ec24ecc1d
- **33.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:664; refs: f0eabfdb3bf44bc3bf5ef6b3334a3b1b
- **33.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:668; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: dda3eb43a7694569971b70079b4d9049
- **33.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:672; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 548396e91a5149c084bdf4e5f7ab750a
- **33.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:668; refs: 48ea92a42ec247f686bd710dae715e4d
- **33.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.97, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:672; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 574fc85ea29e494b902dd055d25e3018
- **33.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:676; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 22ee7b94686d4283b7bf2385e8c511e1
- **33.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:672; refs: 717117d91cf447a5ae7c8d9324313abc
- **33.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.98, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:676; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: b39f09ff1f7e48399f0cc1862777c936
- **34.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:680; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: fc445fe7217249e2a83d359124ed56d8
- **34.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:680; expected_effect="produce the documented effect of ArrowUp"; refs: 69ebb0fdaa8849b8ad95953ccd051e74
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:680; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 35.8s; refs: 37a928f594624392a9d9309154d5128f, 2c3ccaf8d5624f5884d8b2f8d3590c74, 2791d7e886454503b7ded501a75622d5, +7 trace refs
- **34.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:676; refs: 50b847f95d4c4d17990fc6e8880e4bd5
- **34.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:684; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 1a92b7ed26e94094aa9c331e8fa2b97c
- **34.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:680; refs: f17368fec4214eae838e5c80a75d2db8
- **34.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:688; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: d48fb77d6a644cf98cc141d896de05a3
- **34.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:688; expected_effect="produce the documented effect of ArrowUp"; repeated 5 times through 36.0s; refs: b245cf5b21914d7d97d744f589a90a4b, 37bc20fdb25d41509982c853d5bd046d, e02ee006c49444a5b76ed039656e6851, +2 trace refs
- **34.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:684; refs: 9fccc1b058b94aaea14ba5a837da617d
- **34.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:688; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 033788245cde407da883939bf93a2060
- **34.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:692; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: c6b05e594c0648eaba9487c08b65e3b4
- **34.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:688; refs: f09faf6599334f53b5586378abf8eb30
- **34.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:692; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: b503dfd411f04516b2de4883df2a75b8
- **34.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:696; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 35.0s; refs: 93901eac0b0347e3b303aa7b1c0983d6, 5ec481759dd94f439222fbe02e3c8f66
- **34.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:692; refs: 2ccd3e2096ed4faf82865297eed0f599
- **34.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:696; refs: 2fe2f15ae6f84a2ead7cff8ed095bc5c
- **35.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:700; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 103567386ea44fad99a14271da3d5137
- **35.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:704; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: d1f86a6a0e404a77b08e57368d8c7db1
- **35.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:700; refs: ee6742e2ac3249c190d29c0e68a9c4e8
- **35.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:704; refs: 9ff50de55f0b46829687966b3a03161e
- **35.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:708; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: a92a430a7b8b4409917df3940e3c70a5
- **35.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:708; refs: 354e1504dcdb4a948beab8856e3149f9
- **35.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:708; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: d9f3b88e485a499e99b5d5b880d68346
- **35.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:712; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 9746d2b98632462c92a5b6590537012d
- **35.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:712; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: cbd426427d474b9fab05c593cff57a73
- **35.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:716; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 8d79a7856196498796341e6c5c655d3a
- **35.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:712; refs: 26762964558147b4bafcfe59ded471b3
- **35.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:716; refs: eef5f4ad125a41fa9c5031cf6bcd8c70
- **35.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:716; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 4aa0c02043624e3e93457ad81b4987b3
- **36.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:720; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:5", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:5"; visual=unclear; refs: 891ccccf8e214d75b9e8871e0d059f51
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:720; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: d6f19c07045f4ac8b9ae0560434dd964
- **36.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:720; refs: fc67c72212034b26b8e8715b965bae4a
- **36.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:720; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: d3e08623c95a40efae95f902a1df7338
- **36.20s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:5", "_entity_type": "pink_flowe; refs: de9e770372a44fca8645450a8395a6b7
- **36.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:724; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 1b85b8d8fe604a8abfe39cced888e79e
- **36.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:724; expected_effect="reduce distance to the tracked target"; refs: fd70ce803d3447589863152f552c48c7
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:724; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 38.4s; refs: af99acf5a4bc47358270d77ed5b4dead, 417acc28e7034686a10cb7c41503b3c9, 9a7991b9f6e74cf0b74069df0f4b6cd1, +9 trace refs
- **36.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:724; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: dca5178798e24607821b3f196aa4f762
- **36.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: cd8ebcca9eef49c09682e18538bd37c6
- **36.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:728; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 187f1be6308d4e72a4fa5a723e694dc7
- **36.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:724; refs: 3298c59b7af84a7b92c60050f64cdcf6
- **36.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:732; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: e9a5966d6d614c079f807e29d2774351
- **36.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:732; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 38.6s; refs: f8c744c1dda7466ba8117111daa60866, 04eb14d2445d457fb8296b9f2af0869b, cc72548fe6d7425ea3ae8a202708a700, +3 trace refs
- **36.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:728; refs: 804bb364eb624dd391f5660631d577d1
- **36.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:732; refs: c7048bc6f87a41469a23dae16c831514
- **36.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:732; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 1e4513e12b514965a6187caadc0af486
- **36.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:736; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 11ceb09612ae4b4dbfd9837b181456aa
- **36.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:736; refs: a088cd1416e143f2850be9b2f28a27bf
- **36.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:736; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 670ec4a6ae284367aa6e32592e58e508
- **37.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:740; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 37.2s; refs: 33a0d4cedbfe4621bae6cbdc25271b16, 03dcdeb05e484fbda18f3084b3a2c8d1
- **37.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:740; refs: 930dae8d3f1948f3ad113e4d6ea255e4
- **37.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:744; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: fcfdf839a69e4b5eb9a6d59335e16d07
- **37.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:748; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 37.6s; refs: 47522c55d9094fa98f223139f3afaea9, 5566f5dc2fa947a9b948073b36aff8a4
- **37.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:744; refs: 6ede366ff788482c92861cd83c3c9fb1
- **37.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:748; refs: 6dca6b357fbd413d83932ed13c531bea
- **37.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:748; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 5ee150ddb79c48b9bfc96e2d19013866
- **37.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:752; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 4247577a58424ac9aeb0e3f2d75e2267
- **37.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:756; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: aa65d46a04f949c39fcd4c7244ad77e1
- **37.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:752; refs: b51ef016271d484cbd062cb2db1cdf28
- **38.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:760; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 62d0c1078a8f4f3582a4f93660a11003
- **38.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:756; refs: d6d2bc10112b4a6f8b7067509e7e3ded
- **38.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:764; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 38.6s; refs: 4c5ffa4fe025448caf29a3475c593541, 854a581401c34c72ad33a28b8a01e404, 7ac4a59df86d453fae4bcad8f9ff507f
- **38.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:760; refs: 066ca974d1b5434cab53b0036a2e4090
- **38.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:764; refs: ee4f20ca89e64708abb38ce2d38b843f
- **38.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:772; state="success"; refs: 8a7d972d71414b65a2e4379f8711d621
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:772; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 77465b01a29748fd8c98d51562b600d9
- **38.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:768; refs: 53152ec0058f4dc38ebacfc75f6c1969
- **38.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:772; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: a7543cf1837e4ebc93863ee77cb829b0
- **38.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: e18a110bd68c47349c3d11b6fed4bc81
- **38.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:776; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 39.2s; refs: 6e74081121024385bca913da766251e3, 4c06a0586ba14375ac5aa7b844d9e2ad, e42a161808f14b938f6403c75d7b7ea9
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: 55f55c9fce174507a2c3ef40a59c8f4e
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:776; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 39.6s; refs: ff94535b99474759a4c3af4f0ae2414c, 0826411253da4e32b103101629c4a149, acaf66fb7bef4315b50ada2a46d046ce, +2 trace refs
- **38.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:772; refs: 1018bbc803b74e088543bac6f39f912d
- **38.80s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:776; refs: c576548216db4a20ae7e2c5f47984c9b
- **38.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:776; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: a94ef640931049d1ae5978ca3b6b91cd
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; refs: f8a77759be20448cb390fcf18d359c36
- **39.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:780; refs: 8cfa9b72fd2a4a0f985c23963c287199
- **39.20s | G2** Lifecycle success; obs=gga-1:blarglike:784; state="success"; refs: 8c7bfc3731d4409abe4738cd061bb67a
- **39.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:784; refs: 969ea045c7d341e6ad39fe6050c69a3a
- **39.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:784; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 53dcfee28e1347fe80b305a05effb831
- **39.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:788; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 40.0s; refs: 603a4710b536486d867e05c5992eab66, b2cc5b63382344e298f7fd8880e9df72, ff193f8961304ec3b0fe4f5a02381c6b, +1 trace refs
- **39.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:788; expected_effect="produce the documented effect of ArrowUp"; refs: b7ac2965881e4aa5bb2ff75110e16a9d
- **39.40s | G2** Lifecycle success; obs=gga-1:blarglike:788; state="success"; repeated 2 times through 39.6s; refs: 50de8e9533d8422582cafcf63f1d09c1, a62c85643c434fe1a51c30fab152e453
- **39.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:788; refs: 4c18c94b566a422fbce17f2733b1aad4
- **39.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:788; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 8e86bc23003540628dc1721d332b5b72
- **39.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:792; refs: 5e510a24b879484e9e473c7aa421049a
- **39.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:792; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 4767df7659f9496397b7e9d9559e2680
- **39.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:796; state="uncertain"; refs: c3c17ecccc0f4ba5ae52c06dfac2f3a9
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:796; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 22 times through 44.0s; refs: 18befb991d374ca3bbb8a22d092796b8, ddf2daa8e1e24c2a807ccc5d99797e25, e647005dbcbb4dd29fd33adda8179898, +19 trace refs
- **39.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:796; refs: 62745dde562544e1880bc88138bdaa82
- **39.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:796; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 03810f3291bc453cb22b7094e7c92af2
- **40.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e528f1dac9554cd9852874ad11978379
- **40.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:800; state="uncertain"; refs: cb85eb7839db4b6da7f574d187bccb8d
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: 2c69195f8a50418385e0c7a37e0a6f59
- **40.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:800; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 936fd973308e4abbb9be7bda0eae387a
- **40.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:804; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 40.4s; refs: 00f4d4a78f5a4678bbbdcf2bdc1d9dfd, 12a066f746cc4885bcaaed7934c10a3b
- **40.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:804; expected_effect="produce the documented effect of ArrowUp"; repeated 11 times through 44.2s; refs: 037fdd12cfee45dfa53489f6f95dfca1, 039755d696584fdda60159ac3fb903a4, 74e959ab891d42b8bb151bc2d934af1e, +8 trace refs
- **40.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:804; state="uncertain"; refs: b0408a320f264578a7522a31af2f6f80
- **40.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:804; refs: 5ad7569ecb5c4a37aa99af086cee7371
- **40.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:804; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: e6d2de213e31406389a83eb6f02c6cab
- **40.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:808; state="uncertain"; refs: dead059ef70a4246bd7fcad53d8051da
- **40.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:808; refs: 29c1918df37544d385e218bbb2e36a3d
- **40.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:808; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: b57a8d2f782a477f90dcc4a7582eb9fa
- **40.60s | G2** Entity state changed: player moved; state="moved"; refs: e9b3fe256fd04f568a5640ea955c625f
- **40.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:812; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 40.8s; refs: c9141184ef0e4d13852f42bd40daa5e4, 82ba46752883443e8e1121356727c12a
- **40.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:812; state="uncertain"; refs: 1ea4a8979d6245f3abf05e5df73dde56
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: b3b560b6dd4949f4b04dd8e083f17188
- **40.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:812; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 50754aa1402d42d0b843dbbb2a8a6a2b
- **40.60s | G2** Entity state changed: resource moved; state="moved"; refs: 2e34c6c0f844493d8e79383f51910083
- **40.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 931f6e63e1604a1891d1f6ba0e0caac1
- **40.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 32cd46fb8b964a3aac2749bc9cbf0dbc
- **40.60s | G2** Entity state changed: resource missing; state="missing"; refs: 2e1887c81f744bddbdd7a66d25bcefd3
- **40.60s | G2** Entity state changed: resource missing; state="missing"; refs: 3846e02d52144ba9b7b063db1933f356
- **40.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:816; state="uncertain"; repeated 2 times through 41.0s; refs: 0629832e30c7428782170403d8b0fc2b, 906bfec3108f44248c2bc60ea0c864a3
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: 86252469c3b4419eba4cc63da389cf3f
- **40.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 545b2d0496b6419e8459429ff3315c8c
- **40.87s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a04043e2f8824c7193ca65220224bca7
- **40.87s | G2** Entity state changed: resource moved; state="moved"; refs: 68798560392a4347a82446593b404619
- **40.87s | G2** Entity state changed: resource moved; state="moved"; refs: d14df8c63b7745cdb09ba3bf0ceae382
- **40.87s | G2** Entity state changed: resource missing; state="missing"; refs: 93ecb199cacd41648367ab2636801399
- **41.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:820; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 41.2s; refs: fb1a41f78d81461992cfbaf1651005c1, 6e6a6713a725479f8f7f7fb8370102a1
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: 99d65ddf79614c30911d4e5621342efc
- **41.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 326b0d0ed5c04e858336a75a8b714d71
- **41.12s | G2** Entity state changed: resource moved; state="moved"; refs: 5a65ce921390409c8e82e97dc0fd6bba
- **41.12s | G2** Entity state changed: resource moved; state="moved"; refs: 4b5e8a5608784852bf0468c418807c50
- **41.12s | G2** Entity state changed: resource moved; state="moved"; refs: bf858c1509294fe787187d4ef5f9b1e9
- **41.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:824; state="uncertain"; repeated 9 times through 42.8s; refs: 804a8ef5a9fe4da7b6787a465480e0d1, 75559de2b9f14e41a3fb495496f49e20, f3d83550817c422a984e829191fa002c, +6 trace refs
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: 2ae809943b7440f98c4d6e84c851ee1f
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a2c8b11069124167a58c533c138bb463
- **41.40s | G2** Entity state changed: player moved; state="moved"; refs: 5c3835f24e2d4a4a880fe4f634b4d316
- **41.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:828; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 12 times through 43.6s; refs: 4db5bc4d062a49b6ba6ef3db730dd9bc, 2a3ad6049df141dd9cc7e18d3bbddc94, 4cbb6bf5f42f482a857b51e4232925f5, +9 trace refs
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: 686aeb8164974a8583dee8538ca5054c
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5544e1f3df794307ab67be284ad147d0
- **41.40s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 41127d6d13c047e899c4dde41d246a3b
- **41.40s | G2** Entity state changed: resource moved; state="moved"; refs: 8a156b8317254d81938cf515a6ade4a8
- **41.40s | G2** Entity state changed: resource moved; state="moved"; refs: 362a811c70de43caa5c88f44e7c07dd9
- **41.40s | G2** Entity state changed: resource missing; state="missing"; refs: 671937b645774b0aa3e12c8fc0644cef
- **41.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:832; refs: 8288f1081a894f98b0e5eba3c9547cc8
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7d9f947d792b475b975c547cfff82a80
- **41.67s | G2** Entity state changed: player moved; state="moved"; refs: b25988cdcc5a4f59b975717b04c71933
- **41.67s | G2** Entity state changed: resource moved; state="moved"; refs: 57b9f93dd90c4debbbb5fbaaa1ccb19a
- **41.67s | G2** Entity state changed: resource moved; state="moved"; refs: 197d51c135bd4284b3f0a93eabcc5b0c
- **41.67s | G2** Entity state changed: resource moved; state="moved"; refs: 964b869973e3454a981ec0673e477eb6
- **41.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:836; refs: 13753da1a8174c19a497f7df5b2283b0
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5910d3a4c2dc408d9a6388f51f057e61
- **41.95s | G2** Entity state changed: player moved; state="moved"; refs: f3d72b3dc63b4573a5be2f1c964de051
- **41.95s | G2** Entity state changed: resource moved; state="moved"; refs: d61492a60fd848f79e6d0645b330c2eb
- **41.95s | G2** Entity state changed: resource moved; state="moved"; refs: 76d9b7940aae45c59e096e722c80e801
- **41.95s | G2** Entity state changed: resource moved; state="moved"; refs: 6066b8b9606b49c69a88243908d39c70
- **42.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:840; refs: 6093de30895a4ae19ff93db64b457737
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2cfc565a2f394687bfa122d4a67ce060
- **42.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:844; refs: 80e738aa194e4aa49cd4ff06c0846036
- **42.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:844; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 44fb86a031644dbe87241a951b22445e
- **42.22s | G2** Entity state changed: player moved; state="moved"; refs: c6abe09ebc5a4936a6e31a642436a05f
- **42.22s | G2** Entity state changed: resource moved; state="moved"; refs: d51454352b2d4ceba62860a3435728b1
- **42.22s | G2** Entity state changed: resource moved; state="moved"; refs: e451e5a18f3f461faa6fdad5f24d4b0e
- **42.22s | G2** Entity state changed: resource moved; state="moved"; refs: f3e26aee9f5e46eaa3318e08defe23e8
- **42.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:848; refs: 2441fdc1a324409cba23ca1e37d14eb8
- **42.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:848; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 67a97f552a42465896b216a43cb03991
- **42.48s | G2** Entity state changed: player moved; state="moved"; refs: b943bfbd02394a949957b469e57307bd
- **42.48s | G2** Entity state changed: resource moved; state="moved"; refs: be163c76d48845948fceab41c2e4818a
- **42.48s | G2** Entity state changed: resource moved; state="moved"; refs: d9bb74267d48466bb9f52957e88fe97b
- **42.48s | G2** Entity state changed: resource moved; state="moved"; refs: 65343c6eed254e1d8091855b92750592
- **42.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:852; refs: 72969a54a3374385a90e3133c2858a5f
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 732edcca010c44a382210381c534dcf8
- **42.74s | G2** Entity state changed: player moved; state="moved"; refs: 834773936f7f4b57aea6660b7aa0d05b
- **42.74s | G2** Entity state changed: resource moved; state="moved"; refs: 6eb77b0639204d9592afdd1c2f4a9c5d
- **42.74s | G2** Entity state changed: resource moved; state="moved"; refs: 7d2dc9a6d8a945d38c3747ae98674592
- **42.74s | G2** Entity state changed: resource moved; state="moved"; refs: 50f1be1c009f464ba1c2ad0962afe0a9
- **42.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:856; refs: cd105347dcfe4f6980af85f77d26e6d9
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d70100ec772241a9ab57d5150ce2aca8
- **43.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:860; state="active"; refs: 5d3e27d9b089459b91f34dc6b9c5c3ac
- **43.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:860; refs: bbacfd10a1524b4ab3ba31c1449f40c2
- **43.02s | G2** Entity state changed: resource moved; state="moved"; refs: c4f0d15f36be4b86aead7b6de01d041f
- **43.02s | G2** Entity state changed: resource moved; state="moved"; refs: cb3d5b59aed244a09e826f9a1ce9f69e
- **43.02s | G2** Entity state changed: resource moved; state="moved"; refs: 9d8c8dd93af54c858cb849a806223d65
- **43.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:864; refs: 1fcaaf8f38174622833d7e94ae03e062
- **43.31s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 43.5796957379207s; refs: 2e4d3e66977b4e42b65fbb45ac7e1e3d, ea50343f6cd641c4a332cc35c1cfdef0
- **43.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:868; refs: f5e82f4750da4009869a6dd8fdecaf3a
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: ec595b77b02d4fc393898ff77d81bf61
- **43.58s | G2** Entity state changed: resource moved; state="moved"; refs: d6257800f6ee41a584b98bbf6913f2fb
- **43.58s | G2** Entity state changed: resource moved; state="moved"; refs: bdbe6b8325264393af5ef26e237c42f8
- **43.58s | G2** Entity state changed: resource moved; state="moved"; refs: 38e6a964ebcd4948b41a10412893a4af
- **43.60s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:872; refs: 9a2c95a8830d4d449c574c96a3f9ba0b
- **43.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:872; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 47b54d65ef714bfd8f473af1059f10de
- **43.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:876; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 44.0s; refs: b99f7e2e7c0c4e7bbb480835314b9c35, 16bf730dda2d449e955b1785f42d4280
- **43.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 4805f1b06bdd42ae9f8b2d10fc050749
- **43.85s | G2** Entity state changed: player moved; state="moved"; refs: da28339a473948c496812f34d7957b2a
- **43.85s | G2** Entity state changed: resource moved; state="moved"; refs: ecf4f2599f99491d87aed80d50e2b2f4
- **43.85s | G2** Entity state changed: resource moved; state="moved"; refs: 37d3454aeb174c36bbb62b61da16ff7f
- **43.85s | G2** Entity state changed: resource moved; state="moved"; refs: d373aee548a443c6bdb056559838c287
- **44.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:876; refs: 664cc5b9c825483582a3d9a1181b5b85
- **44.11s | G2** Entity state changed: player moved; state="moved"; refs: f56091805a834eaa94744f1153f2106e
- **44.11s | G2** Entity state changed: resource moved; state="moved"; refs: 698a706706694be5a5c6980d4f0728bb
- **44.11s | G2** Entity state changed: resource moved; state="moved"; refs: 3e192ee7eab24a46bcf32f7f3cc338ce
- **44.11s | G2** Entity state changed: resource moved; state="moved"; refs: db4a7b494407479e80ffb9aa48e29308
- **44.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:884; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 4cbbab14501042e28e183918f5366c9c
- **44.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:880; refs: 4172e062a5334985aad8ef19596b24ca
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:884; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: bf5a93b239934480a30d1e54d639cb53
- **44.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:884; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 3ac412f7126b4b8a9c4c5ff2f3a79757
- **44.38s | G2** Entity state changed: player moved; state="moved"; refs: d39e70704ecb4bb192212575d8d41b0c
- **44.38s | G2** Entity state changed: resource moved; state="moved"; refs: fac40500b5d148d3ac057fda602e1aa4
- **44.38s | G2** Entity state changed: resource moved; state="moved"; refs: 4e7a2452563f4ec696c74de30f27e5f8
- **44.38s | G2** Entity state changed: resource moved; state="moved"; refs: d0904a49a6274db79ef4531978981ede
- **44.40s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 2838b7426c1b42e3a7ca923c31c7803d
- **44.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:888; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 44.6s; refs: c254a6f0cd29485193803a2d7ddc0309, a866c2914e1b4dbc960cb71b876f4e4a
- **44.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:888; expected_effect="produce the documented effect of ArrowLeft"; refs: 0ffe5e1e5f2d4c1ba0b06d50c18af659
- **44.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:884; refs: 014051080c7d465e8d1027314ae88dec
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:888; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 44.6s; refs: e7c7d35dea374238ae6c245fbf26e2ee, 7edf5e6b4ae349c9b911336db7802b81
- **44.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 3e0757f71ecb4034ba78c65aa8d5441d
- **44.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:888; refs: e3737baf60354c0d8dfbce6eeef79308
- **44.65s | G2** Entity state changed: player moved; state="moved"; refs: fdaaa2103e78430f8d35d6e75b870c54
- **44.65s | G2** Entity state changed: resource moved; state="moved"; refs: d1f891dc04c64b8b90d400b7b8eb43c8
- **44.65s | G2** Entity state changed: resource moved; state="moved"; refs: 13e5a5b31dfa4030af523bfd813271fb
- **44.65s | G2** Entity state changed: resource moved; state="moved"; refs: 2179989e679c4a2484d0c22eafc5cfef
- **44.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:896; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:4", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:4"; visual=unclear; refs: 69376998ecdb4fd48a5654d4b96718f5
- **44.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:896; expected_effect="produce the documented effect of ArrowUp"; refs: 87691d896a704932a8534b0243f5b976
- **44.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:892; refs: bafc22f6c4554b3cb53cb2cb8805b065
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:896; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 384739d098d441cbb4ffa0df8bbad58e
- **44.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:896; refs: 9052d950fdbe4865a178f87c374aae90
- **44.91s | G2** Entity state changed: player moved; state="moved"; refs: ae8f5c7a35dc493898247eb7777c9ebc
- **44.92s | G2** Entity state changed: resource moved; state="moved"; refs: f6483007a3e94d21ac445126b3e3c6f6
- **44.92s | G2** Entity state changed: resource moved; state="moved"; refs: 4146a97be38144479859e53414dc0139
- **44.92s | G2** Entity state changed: resource moved; state="moved"; refs: db305f802f83476eaf76f06d85ca34ae
- **45.00s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:4", "_entity_type": "pink_flowe; refs: 77657d8de9d04da6be1396d62d05d6a4
- **45.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:900; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:7", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:7"; visual=unclear; refs: 1a25ab7e3e1341a7ae0d3470deb99956
- **45.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:900; expected_effect="reduce distance to the tracked target"; refs: 4d58253b4e274c298c3eccc9276f39a5
- **45.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:900; refs: e72decf696cd437cb8cd2756c30fd24b
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:900; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 50.2s; refs: 66538e72c88b40a6a78788d516628791, 362fd51f6e9a439889a2821dc9a6d57a, 264b742875324f43a1cb72ac179d3371, +24 trace refs
- **45.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:900; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 24639b8a650247e2b43f9c08445327bd
- **45.20s | G2** Entity state changed: player moved; state="moved"; refs: 8438b5e841d946fb9e96923d47a44fd3
- **45.20s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:7", "_entity_type": "pink_flowe; refs: 1ffda65ac55e498f947815230bc34e59
- **45.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:904; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:7", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:7"; visual=unclear; refs: b99516f50f594156b6a31b9490ff15ba
- **45.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:900; refs: b6a60b3b28cb4ac4a05a5275feb093d2
- **45.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:904; refs: 7570c92dfd46447393d1a98ec657ff1f
- **45.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:904; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: fbe5b3f8f9f747a5a474a028ef3039ce
- **45.20s | G2** Entity state changed: resource moved; state="moved"; refs: 5cdae25446e84aac91b7c4c03f6f9b26
- **45.20s | G2** Entity state changed: resource moved; state="moved"; refs: d625ca68679348138bd53f0dd59a2fc2
- **45.20s | G2** Entity state changed: resource moved; state="moved"; refs: e5702068caf04763a1d1fcc533980ce5
- **45.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:908; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:7", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:7"; visual=unclear; refs: 23091430152847248ce2c0a0e2a09578
- **45.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:908; expected_effect="reduce distance to the tracked target"; refs: 062fd627898145d595ba8309b5c9463f
- **45.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:908; refs: b2c00c4286384484a5f0767b83220c93
- **45.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:908; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: c6e6d66846474f74a7fce03ab8853b32
- **45.46s | G2** Entity state changed: player moved; state="moved"; refs: 1f46188d69d146e4952525ec88c7c8cd
- **45.47s | G2** Entity state changed: resource moved; state="moved"; refs: 2a3f775e12574bcca8cb8bf074fb6954
- **45.47s | G2** Entity state changed: resource moved; state="moved"; refs: 89c4925ea71c4f1db851c710020ae4d2
- **45.47s | G2** Entity state changed: resource moved; state="moved"; refs: 4e84165d66ef4d369502ccec8e61d7dc
- **45.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:912; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:7", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:7"; visual=unclear; refs: e681acba09054f599fe54bf3a2ce5d2a
- **45.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:912; expected_effect="reduce distance to the tracked target"; refs: af50d2a9d74c491b86d90e86c9a70761
- **45.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:912; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 67860769bee0412d86d7ce7c35956937
- **45.75s | G2** Entity state changed: player moved; state="moved"; refs: a8925f85f3824154a7539f8f6fc03db4
- **45.75s | G2** Entity state changed: resource moved; state="moved"; refs: 09ac405b0874407586fb4c361ef2479a
- **45.75s | G2** Entity state changed: resource moved; state="moved"; refs: 3ffa4eca7f0a4ee48f1662c804f54e1f
- **45.75s | G2** Entity state changed: resource moved; state="moved"; refs: 9900ae93d1244043a51fc0ebe237c39e
- **45.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:916; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:7", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:7"; visual=unclear; refs: a68c18966fad4ad49dd9b0b160c47cde
- **45.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:912; refs: 2af7cf3cff9f4fbfa8b9b434deefca53
- **46.00s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:920; reason="lifecycle_state_not_applicable:active"; refs: aa01bb8e1b9b48cfb699bf7ab08bdad0
- **46.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:920; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:7", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:7"; visual=unclear; refs: ed8d975526494c83a88a03f444c2bc58
- **46.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:920; expected_effect="reduce distance to the tracked target"; repeated 3 times through 46.8s; refs: cab1114efbf14ee6a589f6e6f0baa680, 3c1fbc4028f6469089cb1294cbbc1433, 01cffb2ca22c4e27927e6ce1d3b03766
- **46.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:916; refs: b1286798d9054f3382936cc5b4fc14dd
- **46.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:920; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 2aa9d340bdf04415bb30e44287343a2c
- **46.05s | G2** Entity state changed: resource moved; state="moved"; refs: 2907cf59a21f428ba2dd7463d85d2cb1
- **46.05s | G2** Entity state changed: resource moved; state="moved"; refs: 20368bc5232a46be98dbe50005659bfa
- **46.05s | G2** Entity state changed: resource moved; state="moved"; refs: 218eab20a7164aaa91e1609d8e85530a
- **46.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:920; valid=true; value=0.42; refs: 629d64b1e1294660999694326160e7d2
- **46.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:920; valid=true; value=1.0; refs: 1f9fd65570a946caad8ee526aecc6a15
- **46.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:924; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:7", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:7"; visual=unclear; refs: cfe9cc379c5a46fa8fdb92ceb455d979
- **46.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:920; refs: c3582053b5b2488a9afab81a070ca445
- **46.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=0.99, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:924; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: c1465b34c11548688d6a225f2090cfa7
- **46.31s | G2** Entity state changed: resource moved; state="moved"; refs: 0e0c92e48a91463b982cdc49b994cd86
- **46.31s | G2** Entity state changed: resource moved; state="moved"; refs: d0800bd04ac5484fb76974383a287fa2
- **46.31s | G2** Entity state changed: resource moved; state="moved"; refs: bd349c6071554273a29224cd90de485c
- **46.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:920; reason="extraction unavailable or outside expected range"; valid=false; refs: 74213157daf44cfdbd82c785180a60d4
- **46.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:920; reason="extraction unavailable or outside expected range"; valid=false; refs: 24a3dbaa3e0c42e4b948a5c613c6f1cd
- **46.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:924; valid=true; value=0.4; refs: 8d40b2a5c32346aba6875cef975bb7f3
- **46.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: c8fe76b08d5a42bba252cdb4b8a40d98
- **46.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:920; reward=0.0; refs: b24e19094b374819831165cfcf4f2a8a
- **46.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:920; reward=0.0; refs: 92ce8d6a8b324d46bbad42f139ad9c6b
- **46.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:924; reward=-0.0014399999999999973; refs: 1dbc88a8d7fe4509a24f694f4e9b3ccf
- **46.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:928; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:7", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:7"; visual=unclear; refs: e2f88eec05c04b47a0d09aee89e9423d
- **46.40s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:924; refs: 914c22c90a4243e4824a0ba277231de2
- **46.60s | G2** Entity state changed: resource moved; state="moved"; refs: 061f52005e9c44769fa6fa134d711999
- **46.60s | G2** Entity state changed: resource moved; state="moved"; refs: 54ea6dd22f6348ddb13886242a5ff92e
- **46.60s | G2** Entity state changed: resource moved; state="moved"; refs: 2ba37b4414614da488a2396f9f55f0df
- **46.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:928; valid=true; value=0.38; refs: 8d5048f111b548e5b30047a7925c7589
- **46.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: bb229f09429b498d9d2e32b8b5486647
- **46.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:928; reason="extraction unavailable or outside expected range"; valid=false; refs: 18570ab384624bd88ff67c5ad6d07a49
- **46.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:928; reason="extraction unavailable or outside expected range"; valid=false; refs: 368794d6528d4bf895ed84ca4cc7361d
- **46.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:928; reward=-0.0014400000000000012; refs: ac51858eb7d349e0a61ddcd127ed8bf0
- **46.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:928; reward=0.0; refs: 332ae60a718c4775b24ec0816661645e
- **46.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:928; reward=0.0; refs: 066b19d8a9434deb96d064c7ebf66842
- **46.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:932; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:7", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:7"; visual=unclear; refs: 3793ed178b6e4a6ab5841ccd7916abf0
- **46.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:928; refs: a8ffaf4a6f004d73a0b3ae76b61622de
- **46.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:932; valid=true; value=0.36; refs: 78412ae7c25a4a7eb0ea284203cb56f7
- **46.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: cdc42ef837e84f2d91a55b6b294c3028
- **46.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:932; reason="extraction unavailable or outside expected range"; valid=false; refs: 768e262fa908480a89c4c988f8ea6da7
- **46.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:932; reason="extraction unavailable or outside expected range"; valid=false; refs: bf080a38000f454db4cf873a6a092d16
- **46.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:932; reward=-0.0014400000000000012; refs: 6834c47b611549f08577253e38eb91cf
- **46.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:932; reward=0.0; refs: 9648358930894449b2c031ea18989493
- **46.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:932; reward=0.0; refs: 00f80671352c41ec81b525ccc1ee15da
- **46.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:936; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:7", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:7"; visual=unclear; refs: d228a86f79b44122926543fd9afd1163
- **46.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:932; refs: 6479c4eba479406b9ffbd2b7ee5299b2
- **46.90s | G2** Entity state changed: resource moved; state="moved"; refs: 543926a674ce4c78bff405a1d355166b
- **46.90s | G2** Entity state changed: resource moved; state="moved"; refs: d0f8fa88000949f7b764d4eb2b331183
- **46.90s | G2** Entity state changed: resource missing; state="missing"; refs: 0363752612104e0caf55a01154a4634b
- **47.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:936; valid=true; value=0.34; refs: 14183eb2a6c24eb19e015dbfd2029ede
- **47.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: c99d84b56ca140d1ba759d796b32d349
- **47.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:936; reason="extraction unavailable or outside expected range"; valid=false; refs: 1b95550e4c78477ea9f749d2c889e4db
- **47.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:936; reason="extraction unavailable or outside expected range"; valid=false; refs: 0b0eae93295a40c580d2a7f1ad46ab1d
- **47.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:936; reward=-0.0014399999999999973; refs: b13582f157bd48f4b631887e0b83d6e9
- **47.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:936; reward=0.0; refs: df55a1a8645f4e97983df07fa8b4171f
- **47.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:936; reward=0.0; refs: 000713ed83954d0abc5648d6db3e3124
- **47.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:940; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:7", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:7"; visual=unclear; refs: e5b799d7e2c043319a8088e3527c71d7
- **47.00s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:936; refs: c18fa0563a064008b8d305b64c868fc1
- **47.15s | G2** Entity state changed: resource moved; state="moved"; refs: dd89d93e1f474a8287a26c1e9b9047b8
- **47.15s | G2** Entity state changed: resource moved; state="moved"; refs: 4f701ce35ca140eda44c06aee06a4392
- **47.15s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: da47a49a38bc45bd93f6017748113292
- **47.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:940; valid=true; value=0.32; refs: e9fad24a0ac3434a8199076e81fa0efe
- **47.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: 1b1bd2f0ca7c42a48f135ec240284821
- **47.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:940; reason="extraction unavailable or outside expected range"; valid=false; refs: 54be5b2d824c4abeb20b72bc910bb694
- **47.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:940; reason="extraction unavailable or outside expected range"; valid=false; refs: 36a874a3d3fb455d8d3dc5b49a7f6d76
- **47.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:940; reward=-0.0014400000000000012; refs: e06d4658443044a5a00eb34e36ded411
- **47.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:940; reward=0.0; refs: 17f3050a1c1d4a5f96eed622db49c6c3
- **47.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:940; reward=0.0; refs: 42d0a009f82a4001abe8a3ff7cf2b3dd
- **47.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:944; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 74323173030a46919c6f57e602f8b7a1
- **47.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:944; expected_effect="reduce distance to the tracked target"; refs: a9ed92b8a6494f29b83a86b4daf40bda
- **47.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:940; refs: f31587f72bc945c8aa85a640185ebfc5
- **47.20s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:944; refs: 7a7b0c8d3dc349cc98770bb9107f0f85
- **47.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:944; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 87408b4e2ce3423aa957a3fae8ce3b1b
- **47.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:944; valid=true; value=0.3; refs: fe57f11820924091873a488bf61d1916
- **47.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: 9b26037c214c40d59311a0471a7e7e02
- **47.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:944; reason="extraction unavailable or outside expected range"; valid=false; refs: d72e47ebac9b4ffe9bcfc6692031e428
- **47.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:944; reason="extraction unavailable or outside expected range"; valid=false; refs: 04afdcc52b43487d9d76374e5c4a926f
- **47.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:944; reward=-0.0014400000000000012; refs: 46764b5c73e44b00a889904cdd236b24
- **47.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:944; reward=0.0; refs: 797b0cf3c90a4a21a61d0c5b2f8bade0
- **47.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:944; reward=0.0; refs: b37bcc1c643f4a8b955a0c5a24ebae8c
- **47.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:948; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 85a1bb74bb994fc8be3a29f8c739fd99
- **47.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:948; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 3996825f76594d3b81344264aa0d0493
- **47.45s | G2** Entity state changed: resource moved; state="moved"; refs: 65ba9c899af5486ab688b85f232af8e2
- **47.45s | G2** Entity state changed: resource moved; state="moved"; refs: 1c7df7e756fc467d97bf99bca168384b
- **47.45s | G2** Entity state changed: resource moved; state="moved"; refs: 54954480dfe34bb1814aa5972848a04e
- **47.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:948; valid=true; value=0.28; refs: 8651b6fa9ea84436ab7e479d899d0844
- **47.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: 8f7ce2f74d4e48c99a0025a517c6a686
- **47.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:948; reason="extraction unavailable or outside expected range"; valid=false; refs: b4d91412b675419cb306a5553941f657
- **47.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:948; reason="extraction unavailable or outside expected range"; valid=false; refs: 2515f802c5f54e1ab59ce32a8d9bc0f7
- **47.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:948; reward=-0.0014399999999999973; refs: c03f6acfe0d24383aa0de02db5d36099
- **47.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:948; reward=0.0; refs: 9a9a18718ce249f394c2b7378b3ed75f
- **47.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:948; reward=0.0; refs: bb983b4e5dee4af6a1417bf290bbbb97
- **47.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:952; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 9c463066320a40b1b58823a24ebeea65
- **47.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:952; expected_effect="produce the documented effect of ArrowDown"; repeated 8 times through 50.4s; refs: 938cb92ff7374b0a999723e6c1a485a1, 39a235f4a7714fdd9075aa63a686c81b, 1516c1c6fa6d4a1292ac8216c1118e64, +5 trace refs
- **47.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:948; refs: 43724f0a0c7b465fbd59eca6f0c25e8b
- **47.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:952; refs: 3b6e63b68e684844aa78508ff5a9a4a2
- **47.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:952; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 715d7b32eb0a492798abcabb0a6e3268
- **47.73s | G2** Entity state changed: resource moved; state="moved"; refs: eec4806eea4e4654a4ed729c3b47e619
- **47.73s | G2** Entity state changed: resource moved; state="moved"; refs: 7d0346e07ab04f7e91fb5fbf19a29cd6
- **47.73s | G2** Entity state changed: resource moved; state="moved"; refs: 57155b3cba4b47ccba046af5c51df096
- **47.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:952; valid=true; value=0.26; refs: c7cf25fadd204dc9b7c734d1fbec1aa2
- **47.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: 176a068323ee416a9b9ce437a6932862
- **47.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: 381a70ad93514a8b914472d203fa5429
- **47.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: 05aef4baeeea4dfc9a2c3c1cd6bd1c38
- **47.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:952; reward=-0.0014400000000000012; refs: 6e1433df87b14734ac77948a2f08e7f3
- **47.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:952; reward=0.0; refs: 82bc8605d8964f03954c0e0c41488801
- **47.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:952; reward=0.0; refs: 5187d7c3f4814b40957f69c3d3bf2cfc
- **47.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:956; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: c2e9766b23ff4b369d90aa7b6c297483
- **47.80s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:956; refs: a97403c43e5c4083a0bfdf82f9d0ab09
- **47.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:956; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 7789846f4d394b98ae53982138264716
- **48.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:956; valid=true; value=0.24; refs: c5cf277b34264221982a03a5d34e7a13
- **48.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:956; valid=true; value=1.0; refs: 57c112dc493d4bf1bae76a8acd2689ab
- **48.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: f0bda25af4ae475ea753e407fa5749da
- **48.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: f87e56a61ea54d2ba579276778dc457a
- **48.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:956; reward=-0.0014400000000000012; refs: c2401ab5ba8c46bab4ad0fa8a024b95d
- **48.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:956; reward=0.0; refs: 3f6b329d17f042df80ef0d380edc282f
- **48.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:956; reward=0.0; refs: 364335147dfd4fee965d2c2a07901a25
- **48.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:960; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: bf51125cc5224c9abe010a173897e29e
- **48.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:960; refs: a24b8ae259e042a98eb0b0e19a840c52
- **48.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:960; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: d6cd8006d2324d479c0025350d5a0ed5
- **48.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:960; valid=true; value=0.22; refs: d647b3b8005249ffaf32b972cad01e45
- **48.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:960; valid=true; value=1.0; refs: eec8cd73e3af469ea3fedf4a79ad42f1
- **48.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: ac39e4f1653c4792bdd4bee6dab638fa
- **48.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: 258398d46b9843d5b78b916454488247
- **48.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:960; reward=-0.0014399999999999992; refs: 728a3d877b9e43ee959afbbb2b916442
- **48.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:960; reward=0.0; refs: ad399c8e0fee4e39b86e98de7724f8cf
- **48.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:960; reward=0.0; refs: 4ecbf4eb0f504a7cade8fe1a7abf028b
- **48.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:964; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: e2baf2dfafce428dbf4545259303e5d8
- **48.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:964; refs: a121f8b0193246079e1f6cf45ef939d7
- **48.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:964; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: a09d67effaff448a9e410d7d0051e708
- **48.27s | G2** Entity state changed: resource moved; state="moved"; refs: 91229ef3ee4248009ae692c9941a1d15
- **48.27s | G2** Entity state changed: resource moved; state="moved"; refs: b885136fd879474a9850a5af02085362
- **48.27s | G2** Entity state changed: resource moved; state="moved"; refs: 677f29f878fd4bedbe7ec08b4c027291
- **48.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:964; valid=true; value=0.42; refs: da36a00b37fe46528a174b5b49adfc4b
- **48.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:964; valid=true; value=1.0; refs: 912a196b5c064ed78ca538b7b40c5abc
- **48.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: 3fb678b89ab44be79c7aa880159c89bc
- **48.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: f82b020b38744d9394ef110a834b2f77
- **48.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:964; reward=0.014400000000000001; refs: b3ad4edd3ce44a14bcc65bcc6dd81fd1
- **48.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:964; reward=0.0; refs: 981adb716b6741b4ab3e51209f2b0abb
- **48.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:964; reward=0.0; refs: abf554e7424e42d0a1d498bf19ce49a0
- **48.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:968; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 10 times through 50.2s; refs: 6afda7d4680b4d0893089e333d9f38d9, fa22d4dca4964be0b502e47c56ba9c5f, 68dbb233ae364db6b10a7eb35a2b3074, +7 trace refs
- **48.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:968; refs: db9ec75f3809449881d2ba6a62603e6c
- **48.55s | G2** Entity state changed: resource moved; state="moved"; refs: a97f4d6d08c243898907f124877f1e92
- **48.55s | G2** Entity state changed: resource moved; state="moved"; refs: 1cc671ca0fa74ef681cfa2bb7678f7a2
- **48.55s | G2** Entity state changed: resource moved; state="moved"; refs: 20391329f48f4a2ab1ce74a02f608774
- **48.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:968; valid=true; value=0.4; refs: 80063afadc18442a980d32c2bce8fad7
- **48.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:968; valid=true; value=1.0; refs: 882a02feab7d4a75b512be88cedb4d94
- **48.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: c601d0bb8ad242a48bcca4950dc44952
- **48.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: 9a94340a83134ac7a44f6d7acfbc79f3
- **48.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:968; reward=-0.0014399999999999973; refs: ee5786d61d4b4d0c9b9902c964bd99c2
- **48.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:968; reward=0.0; refs: b06c3dcb019b4139925d20a16644f625
- **48.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:968; reward=0.0; refs: 5ce4909523a94810a167a0bf7f3cc0d2
- **48.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:972; refs: 3812cc19c153498094d58f1256a03b81
- **48.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:972; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 84ed1e802ec84ccfb83c5cb1d223e84c
- **48.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:972; valid=true; value=0.38; refs: 83924ad96c434c61a5d1d6dc165dd8f4
- **48.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:972; valid=true; value=1.0; refs: 605da581b7764845add9346832d98ee4
- **48.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: c147fbd03e6b4bf99174bd4a0fcd6a3f
- **48.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: 8f6f5d2a83dc4e948100fc5d9eab5a59
- **48.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:972; reward=-0.0014400000000000012; refs: 03abb0543c30486c86bd0867daa29edb
- **48.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:972; reward=0.0; refs: d64b524cd0ec4ef484b3d6c242f4e449
- **48.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:972; reward=0.0; refs: 48a4d596a40f437d86ec69e9d40588d1
- **48.80s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:976; refs: ed3cca11140f46ada6f7d4492e4bbe1d
- **48.82s | G2** Entity state changed: resource moved; state="moved"; refs: 5c1683d8f9cf4c2d9c9dbe519919d887
- **48.82s | G2** Entity state changed: resource moved; state="moved"; refs: 5ea065c7267842028c9574561e320ded
- **48.82s | G2** Entity state changed: resource moved; state="moved"; refs: 9cd831db1df74e2f9bf2a746ad4bb085
- **49.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:976; valid=true; value=0.36; refs: e743ae1b2c2641aabbbc2a7c77bb2bf6
- **49.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:976; valid=true; value=1.0; refs: 788fb851510d454ea7e4e87b9af12360
- **49.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: 24eded15f1004b39992cf54c8789b252
- **49.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: 204b2dad41e543f2a18eec4ab8df1af4
- **49.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:976; reward=-0.0014400000000000012; refs: c224fb956f084ce988f84d2d2ae684e0
- **49.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:976; reward=0.0; refs: ae92e84a4aca4f6eb43408c676c44d71
- **49.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:976; reward=0.0; refs: 9b9efa98076744518cd7c5cc58a15ab7
- **49.00s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:980; refs: cefd9e2b16154cfda10a7e84174b47ef
- **49.08s | G2** Entity state changed: resource moved; state="moved"; refs: 9f009b9f51a74e6ab74311e5e382c109
- **49.08s | G2** Entity state changed: resource moved; state="moved"; refs: 89c28096e0ed49fe99f11ad8d7447cfa
- **49.08s | G2** Entity state changed: resource moved; state="moved"; refs: c0d78784374d487f89c7e6c3ea8fd75c
- **49.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:980; valid=true; value=0.34; refs: a226018148104350bcf87cd97a9e688a
- **49.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: f83e55ff86c24c8bac0ff60c0ce086a3
- **49.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: d73f08c084b1496e9061f8203b44ae93
- **49.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: cfaedd44d66f49b1bfdf459b95e9d04c
- **49.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:980; reward=-0.0014399999999999973; refs: aba44e7b26af42ac8f4dbf6e26bd7563
- **49.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:980; reward=0.0; refs: 077dc5804ca5471eb2e14512a51ebef4
- **49.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:980; reward=0.0; refs: 2ee94e0b812d4298b315172cd35fa840
- **49.20s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:984; refs: d4613d97b50540fd9e66502fed3a1644
- **49.35s | G2** Entity state changed: resource moved; state="moved"; refs: c49fbb8b4860461e9ee23254608f6551
- **49.35s | G2** Entity state changed: resource moved; state="moved"; refs: d8e5fcf7d87a4d39a4352ea27bae05f3
- **49.35s | G2** Entity state changed: resource moved; state="moved"; refs: 2fe240143c004b3aac6a6e1e10fa63a4
- **49.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:984; valid=true; value=0.32; refs: bf68af3f2e7c4382b6484720185cb62a
- **49.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: 3c1d47a5720a4c71901acc209a81734f
- **49.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: c385170d74704c3d890edaf2ea551819
- **49.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: a8aeeb7b2ff74c35839305ac41f5cfcf
- **49.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:984; reward=-0.0014400000000000012; refs: 8968798a1a0d4647af3d82ba37a9eebb
- **49.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:984; reward=0.0; refs: a1ec41399987455896f73e580c08b077
- **49.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:984; reward=0.0; refs: 03bda9e4817141b9b9fa49e84c29b15e
- **49.40s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:988; refs: 243946eb923c4555816ba73931f72636
- **49.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:988; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 3711b2a9ebaa48e4afe0e49c4b6430da
- **49.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:988; valid=true; value=0.3; refs: b109cf8a049a4ee3891b0ce626df7a30
- **49.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: 4f1122fca00744b5af907f4f8e269506
- **49.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: 82175ec9770e457fbe9c65956f7de46a
- **49.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: cddb5c5d29c640258b7d778a2608cd34
- **49.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:988; reward=-0.0014400000000000012; refs: 65f5cebb663b4ae9be53979124b905e8
- **49.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:988; reward=0.0; refs: 15252b04f0624d8bac83b768f226fbd7
- **49.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:988; reward=0.0; refs: 231d3922719541ba9ddf6c35dd9e1b99
- **49.60s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:992; refs: 671eee570ed44592b85b4419029268f4
- **49.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:992; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: e703c1d9b23847cfbf3ab81716a84ec2
- **49.63s | G2** Entity state changed: resource moved; state="moved"; refs: e331898aaf7644d7845c1776c5cdc131
- **49.63s | G2** Entity state changed: resource moved; state="moved"; refs: 25938dc9a87b4e0a8b5e781c4a981b29
- **49.63s | G2** Entity state changed: resource moved; state="moved"; refs: 6820c35e3bd84e5ab1c4fde7301b1813
- **49.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:992; valid=true; value=0.28; refs: d3c32ed6a6ae4640a515ac82deab23e3
- **49.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:992; valid=true; value=1.0; refs: 2ddea14ced9e417d861b04b18b52cf57
- **49.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: 76008f4c2364481a897ec0d22da2ccb3
- **49.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: 61ec61697df44cfda39e4f27d14fdc95
- **49.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:992; reward=-0.0014399999999999973; refs: 53afa45690884122ab58d4f06ec37676
- **49.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:992; reward=0.0; refs: c1a9c4c581eb48d191b9788d95416ffd
- **49.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:992; reward=0.0; refs: 3d6a3f9ce35c4301bc32c2ca03eeec18
- **49.80s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:996; refs: 6718d4b3f0f14673a9101d95f054f8ff
- **49.90s | G2** Entity state changed: resource moved; state="moved"; refs: 187fbbf0a0f145c9a3e1d4d9197bf7e9
- **49.90s | G2** Entity state changed: resource moved; state="moved"; refs: 1338410589ff4fd596050340637d23d4
- **49.90s | G2** Entity state changed: resource moved; state="moved"; refs: 3cf17b314c0e45f2988b06be4aab8652
- **50.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:996; valid=true; value=0.26; refs: 833a20edc02f4939a3803d79220195bc
- **50.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: 440789687eab4a3daf8454ebc254e629
- **50.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: 0ffd7adf327947fb83db2196b52bd043
- **50.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: 57b5fd82abb148a58c9a45d397dda794
- **50.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:996; reward=-0.0014400000000000012; refs: 3ef5385d235a48c6b46ce438f000df42
- **50.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:996; reward=0.0; refs: 5d02e509bec44904b48aeac9f1f39a13
- **50.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:996; reward=0.0; refs: 6406256e0f554ee7a5c499235ade8d83
- **50.00s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1000; refs: d518b44829b445f0beb3fdd86c9860a0
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 0a2d31e174d245f890db6534a0a61850
- **50.17s | G2** Entity state changed: resource moved; state="moved"; refs: 8a4c896912984ceab2a5fd15e839eb33
- **50.17s | G2** Entity state changed: resource moved; state="moved"; refs: 4012bd2274df499eb65e2d1522bb3885
- **50.17s | G2** Entity state changed: resource moved; state="moved"; refs: e7ecf11b3e3d42609a1aa6fb051045c5
- **50.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1000; valid=true; value=0.24; refs: 0c4ce0a9ecf044568d4e1463c5a50521
- **50.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: ffba85500e8549e1a5a2bdeba6ea9b18
- **50.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: a9725f65462748f49dec2cc0bac61762
- **50.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: 3b50eb6b5cb540c2a2d3425f40dc2183
- **50.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1000; reward=-0.0014400000000000012; refs: 7034091b3bc845c8a8eece3ce6168ef7
- **50.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1000; reward=0.0; refs: 6ea4178ae19f4a249cdf99cd186fcf3e
- **50.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1000; reward=0.0; refs: c7399486611a4aa7bddbd34930d22bac
- **50.20s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1004; refs: 834218b2eb4b4e8f8ee88d73dbdf107f
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 83e6cbe021dc40abba4c778944ce09c2
- **50.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1004; valid=true; value=0.22; refs: 6c355f94479a4524be25452a48900aee
- **50.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1004; valid=true; value=1.0; refs: 9337220919654ccea8dcf233ff2dc289
- **50.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: 4017b8a2c1da4e52b0cde0455f90c4f7
- **50.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: a07c2cfa40114292a0b6d6e8ae4a8ae4
- **50.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1004; reward=-0.0014399999999999992; refs: 6d71a786c9764a7eb31b0bac40f56fa9
- **50.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1004; reward=0.0; refs: 03ee21d73e124d2c9d76e99b8a7f2375
- **50.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1004; reward=0.0; refs: 8f2a284772c54a44bc1bb542e4bb307f
- **50.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1008; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:6", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:6"; visual=unclear; refs: e032a9839c314ca7a7a4b325906cd5cb
- **50.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1008; refs: 3dd086cc57314372b2a42d2d760aff4b
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 50.6s; refs: 4d2471ce00f14940ba3809e777e6c139, 6159695c54d445e0886b3856387b1452
- **50.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1008; refs: 8b199596595b47fc8240738a36bc2258
- **50.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1008; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 4b2abe3f0647419caf4532bee093c54e
- **50.60s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:6", "_entity_type": "pink_flowe; refs: e6ad2ea3f3e64ae58b124bed9f8b82b3
- **50.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1008; valid=true; value=0.2; refs: 7b973649f8c24f869a9104c3453f8f3e
- **50.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: e31a8b8cb0654e5184ecce8d2995ea3e
- **50.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: 302102a639994de1ba2bf0085daa2521
- **50.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: de0ac15bb0214a71b029aa206d3875d7
- **50.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1008; reward=-0.0014399999999999992; refs: a1c6cb0ef3084c578eedbf76a9d12638
- **50.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1008; reward=0.0; refs: 1480f4199c1b461a9c42f8d0a94501ea
- **50.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1008; reward=0.0; refs: faa0c4d82b014f839ec54cbdd8bc5911
- **50.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1012; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=appropriate; refs: 7d155f72840940219e4b79212d222804
- **50.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1012; expected_effect="reduce distance to the tracked target"; refs: 950f57f24549430f93d66624ef747689
- **50.60s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:1012; refs: ea50957279a74d6e8e08fb86ba5d56f1
- **50.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: c24c7eb306704e1ea6216af0051c3271
- **50.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1012; valid=true; value=0.18; refs: c9b2bc039b2a4f9c9f2a1585d3b62d18
- **50.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: 9e346b7d6b70430cbe9a71e81e604ae2
- **50.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: 9ef4008e96e642a7a929d3d33c4051d6
- **50.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: ba022af64ba8490f95023d9266593ca2
- **50.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1012; reward=-0.0014400000000000012; refs: 4623478969324ca881b895d7fe194ddb
- **50.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1012; reward=0.0; refs: c832435d90c04dd98411f7673f6d0529
- **50.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1012; reward=0.0; refs: 15be76fe66204dc7862175929e87e279
- **50.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1016; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 16 times through 53.8s; refs: a50d9f7ede1249a5a8f298fa96395100, 1fb82bc05e60437e94046895fc2d287e, 7dbe53b04c5e49ed9e90f8d2b522cc66, +13 trace refs
- **50.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1016; expected_effect="produce the documented effect of ArrowUp"; refs: 5965d7e76d7c4227ac943665e51adf62
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1016; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 53.8s; refs: 1934ae84bf0a4a668d49d80119d34f1c, 8004d3329707469d8c0c69fe79382266, 0333d85c4c6548ed892a9408bc8e7ad3, +13 trace refs
- **50.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1016; refs: 9d9929c6d8fb4984b998ee89bf1fcefe
- **50.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: e660588be8214b50b9bcfaf34b865831
- **51.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ebe8422a39aa48cf87ba1809c5a59f37
- **51.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1016; valid=true; value=0.16; refs: 2013aad1478e45e49bd9b21eefb4d94d
- **51.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1016; valid=true; value=1.0; refs: 09cb33f209b24f2f9907f7dfe0881c16
- **51.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1016; reason="extraction unavailable or outside expected range"; valid=false; refs: 027c939fb3f7437e96a8941920a67695
- **51.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1016; reason="extraction unavailable or outside expected range"; valid=false; refs: 7dfc74f2c84c47d3bfcb1be34e7f6357
- **51.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1016; reward=-0.0014399999999999992; refs: d435741aa5ca4327adf2b28d36bf8e92
- **51.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1016; reward=0.0; refs: 9c56c95ae8eb45fca2c53d8e7fece8ad
- **51.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1016; reward=0.0; refs: c4c6b24c388146b4b07cbde2b2ba22b7
- **51.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1020; refs: 45515ca17aab45309e7201174c18780c
- **51.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1020; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: fbe934ee623348e5b6ca7b6869c53d73
- **51.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1020; valid=true; value=0.14; refs: 2c4cba1051f54c55a7f2452cfd0f2430
- **51.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: 88dcc8ea9dc649528b6c3d848ed3ea97
- **51.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: 0dedc595795c4b20b62578824cc0c776
- **51.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: 1234219b22b44620bd8bcce8971295ff
- **51.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1020; reward=-0.0014399999999999992; refs: c21daf9d5c804cec866586060a318749
- **51.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1020; reward=0.0; refs: aed1f37446cd4dc3800f9fb1666420da
- **51.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1020; reward=0.0; refs: bf41110ab64f4eaab465a3d2b4655d71
- **51.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1024; expected_effect="produce the documented effect of ArrowRight"; repeated 8 times through 54.0s; refs: 77fa65469abc4fa98b4250d314329655, 582b63e176ac46aab96ec2f027a5f46b, 890ab0fcea9c41898fb1c4cf58147b19, +5 trace refs
- **51.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1024; refs: 79d211dbe9784601bf74c1625ac19c69
- **51.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 83b736613e1f4a188f347691f77c5127
- **51.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1024; valid=true; value=0.12; refs: e18e6c6511de4271bb0618431e5abb35
- **51.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: d76b7a7b85114d86bba5ed69b6cfdb8a
- **51.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: 1af003baf74b4d948f98158679784898
- **51.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: f372dfcad21140aa9cd646f844000b80
- **51.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1024; reward=-0.0014400000000000012; refs: 512f716a03d24a9f9cfb8a5c74ba37e2
- **51.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1024; reward=0.0; refs: 95742ee765ad41b4affd0a4f73f37fd0
- **51.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1024; reward=0.0; refs: 8a383ee1309d4ed88c50d3f21899a9d1
- **51.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1028; refs: 51f5bc3c6f9b420e991a8fe7435dac84
- **51.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1028; valid=true; value=0.1; refs: d739ec167da641259b821b9b5131d6ff
- **51.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1028; valid=true; value=1.0; refs: 3b4ff2ef0f934834898b5ff6f2122cc5
- **51.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: d37e7c91532640ab92593aaffdfe61fb
- **51.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: 66b91751a3c64afc80f2e2e426bd8785
- **51.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1028; reward=-0.0014399999999999992; refs: 8044fd83bd634cb49d395363ca0ecf06
- **51.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1028; reward=0.0; refs: 6cccb6805619474e870989a31c529b86
- **51.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1028; reward=0.0; refs: ab2bfa92997e4776a36f064bd45a64fe
- **51.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1032; refs: c690099c0d8a4db2a1045675a658c30a
- **51.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1032; valid=true; value=0.08; refs: c06ca6e4d2b14a82a42aff5db689713c
- **51.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1032; valid=true; value=1.0; refs: 6c5fe038a70e4aab9c3c9bf14f5427ec
- **51.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: 52aff9e35a844018b0736a69f1b45c6e
- **51.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: 0baf8e40c5344ce6a21f9ad04c8604dc
- **51.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1032; reward=-0.0014400000000000003; refs: 9872caac363648b0a89f392d9d1295fe
- **51.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1032; reward=0.0; refs: 4f43730f0ab24ae09e5fca35e4323eb4
- **51.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1032; reward=0.0; refs: 7ae6afb4ce964b1788ba70fdd76b8044
- **51.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1036; refs: 0730320b3ade45edae5c807a3f5b0a24
- **52.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1036; valid=true; value=0.06; refs: eb1e4b8dba8d4f028a5259dff00c5637
- **52.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1036; valid=true; value=1.0; refs: 9fc95e6c6ce34c938a1c3782e2bcde44
- **52.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1036; reason="extraction unavailable or outside expected range"; valid=false; refs: 65b53b36b1624497b19cffab769cb476
- **52.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1036; reason="extraction unavailable or outside expected range"; valid=false; refs: 1579620932e5477d9d158e336cff7b9d
- **52.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1036; reward=-0.0014400000000000003; refs: 30f005fbbb48498c9439d2a4144e514e
- **52.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1036; reward=0.0; refs: 8c168107cc21474aad9473bf21407037
- **52.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1036; reward=0.0; refs: 8f96bcaa7a2e498888b3b32ddb5431c6
- **52.00s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1040; refs: 2e852027706c41619e6982dfdf9b5086
- **52.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1040; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 90f5a496c5aa4a38b1c7f95f52b19c70
- **52.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1040; valid=true; value=0.04; refs: 7cd9f68d205b4559bf96420e640e3001
- **52.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1040; valid=true; value=1.0; refs: 0804c7814f1d4bdb92aefc297603364f
- **52.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1040; reason="extraction unavailable or outside expected range"; valid=false; refs: da60bde82a194265be75ff7dfa6c6b55
- **52.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1040; reason="extraction unavailable or outside expected range"; valid=false; refs: 740c3fdfaa7744fc9651f6cc0a1a6ba3
- **52.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1040; reward=-0.0014399999999999999; refs: 5958c1f8824d49ada73c0bc6dec714e9
- **52.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1040; reward=0.0; refs: bb9d7093c2ed45c299886cfe046dd46e
- **52.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1040; reward=0.0; refs: 45c5fc66823f483b92aeb9ab5ffa0f96
- **52.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1044; refs: 5493d4bed07d4f628c28e07def4c4caa
- **52.20s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1044; refs: 45e2060b08224f85aedc8e2721364f47
- **52.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1044; valid=true; value=0.02; refs: 88505239fcde455fbae3e0a410ea4dbf
- **52.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1044; valid=true; value=1.0; refs: 5eb4752f4ec341f7bd36dbf1595c8b01
- **52.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1044; reason="extraction unavailable or outside expected range"; valid=false; refs: 0622b6071ef04956b9f2f74787e5d9ba
- **52.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1044; reason="extraction unavailable or outside expected range"; valid=false; refs: 0892ee6f331344ffabdd713b24e70c48
- **52.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1044; reward=-0.00144; refs: c64c2ace48b1480281bd71d04f51d5e7
- **52.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1044; reward=0.0; refs: 9d164055d970478299a8595708efcbfc
- **52.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1044; reward=0.0; refs: 859878ab88c641f2a0766d6285a86d17
- **52.40s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1048; refs: 54ae466203124995904ddfbe25dccc29
- **52.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1048; valid=true; value=0.0; refs: 39140ddc5a2f4ef1a1293f06447ef47d
- **52.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1048; valid=true; value=1.0; refs: 11a4f8af270b42138b30a0f1e25f5c95
- **52.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1048; valid=true; value=2.0; refs: ef945ed310d24201950c5f51000b7454
- **52.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1048; reason="extraction unavailable or outside expected range"; valid=false; refs: 5520e8684bbb4f01b8bb1034986318e7
- **52.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1048; reward=-0.00144; refs: 5a34266bc36c4062ba60d53af3376faf
- **52.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1048; reward=0.0; repeated 9 times through 54.4s; refs: 1f693e176b19413d957adf153b0eda2b, 8a0113eaf37d4051943d9980b5eaca83, 11a699df391a4723be3d8c5282d0b923, +6 trace refs
- **52.60s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1052; refs: e588e35c1b6445f7ad268dc5ce039817
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 7580c584bab944458ac751debb1ad403
- **52.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1052; valid=true; value=0.0; refs: 9fc1a79206394978a8e8dea6343b8631
- **52.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1052; valid=true; value=1.0; refs: e48c905d605c4e37b81c837bb0e5e1fc
- **52.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1052; valid=true; value=2.0; refs: 4d113cc6fca6489bb9e205879006e2d9
- **52.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1052; reason="extraction unavailable or outside expected range"; valid=false; refs: df06b9d1d05b429c81ee6dbad64d2dc3
- **52.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1056; refs: d83c63b707e34975b5010e1006ecb8aa
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 737a316a492b4419a8f209b9a3b0f1c7
- **53.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1056; valid=true; value=0.0; refs: c362e7e5880649ea86e903e31dbe382d
- **53.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1056; valid=true; value=1.0; refs: 5e89ead9048b4de09aa3726df705dc5b
- **53.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1056; valid=true; value=2.0; refs: d163fe790b5b4f0f99de627785eef3f2
- **53.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1056; reason="extraction unavailable or outside expected range"; valid=false; refs: 40deb177812a4636bfa0c6f70b32e03d
- **53.00s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1060; refs: 60041133ef654faa8e0ddac0dcc071cf
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: ffe43b2b5da447d1a49ec0589b69109b
- **53.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1060; valid=true; value=0.0; refs: 0bc1fbb4e8f742389045bbdc7493f043
- **53.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1060; valid=true; value=1.0; refs: 80cdba8c8c9c49f7bad65d6cde90fcab
- **53.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1060; valid=true; value=2.0; refs: 19dc397a951942fdbd938c1af82d733b
- **53.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1060; reason="extraction unavailable or outside expected range"; valid=false; refs: ab9fb0b77a5e42cba91ff0a5478d0d9d
- **53.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1064; refs: a2ccd9ab72a2453e9d15b180c764ad81
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: facc411cae934db682596612250cd359
- **53.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1064; valid=true; value=0.0; refs: b11e801a04fb47c38141c53c17ebe5d7
- **53.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1064; valid=true; value=1.0; refs: 24493b4e33bf47f6bc62981f71403f4f
- **53.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1068; refs: 76272e10c211405d97c1c0f6732fb02e
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 25c2b3ceb1674aa597c470dfe3782d95
- **53.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1064; valid=true; value=2.0; refs: 86e9d59d1869425caa9d1e5df7bcb62b
- **53.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1064; reason="extraction unavailable or outside expected range"; valid=false; refs: c32ed949800e4fbe955f0e26d0269449
- **53.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1068; valid=true; value=0.0; refs: 8ce5437817cb4323a5b707b3b42488c5
- **53.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1068; valid=true; value=1.0; refs: 034dc8b487d44f14a4d859ad4c9128ab
- **53.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1072; refs: f9a15ada30de4c0fae21920bedb40aff
- **53.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1072; valid=true; value=0.0; refs: dc2d0ad0b1f8451cb20204087f4476e4
- **53.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1072; valid=true; value=1.0; refs: a1cebd23a79141cfa0703a9b390f58eb
- **53.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1072; valid=true; value=2.0; refs: 32518d1b54b543eb92566a82899cc47c
- **53.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1072; reason="extraction unavailable or outside expected range"; valid=false; refs: 99f5e4b61b7f402ab5d61629a9191943
- **53.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1076; refs: 7216a88ab64e4b3689beb624de4532be
- **54.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1076; valid=true; value=0.0; refs: 1daff00c74fd440fbda786c6c6c00efb
- **54.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1076; valid=true; value=1.0; refs: e3a96771c9c44a8ca5deb366c4af4d5f
- **54.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1076; valid=true; value=2.0; refs: 9efecbfb168947feb8f1bbfc85b350ef
- **54.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1076; reason="extraction unavailable or outside expected range"; valid=false; refs: d541ede25fe642a38fc2ee84f124578f
- **54.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1080; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:8", "_entity_type": "pink_flowe; target_id="entity:76524716da:pink_flower:8"; visual=inappropriate; refs: 5e362d9ad8204d35987052cdf1bfb09c
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1080; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=inappropriate; refs: b5f4fb09658b4e3f97fb00c664616aa0
- **54.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1080; refs: 4f224e4f251349a4a40ccfac82ad9543
- **54.00s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1080; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: adf95220e7584affbd2071c1b077a321
- **54.20s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:76524716da:pink_flower:8", "_entity_type": "pink_flowe; refs: b0d98ffd1e2c4b17ab93e34ad7cb63fb
- **54.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1080; valid=true; value=0.0; refs: 4ac6c24dfc2d4847ab90580b325e4f35
- **54.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1080; valid=true; value=1.0; refs: 3dc3d0c5d094492693e4d6f986dfcfb8
- **54.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1080; valid=true; value=2.0; refs: 4807ce26adad4cf296ea5e772a9a577f
- **54.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1080; reason="extraction unavailable or outside expected range"; valid=false; refs: 51a53424179148ac9c9ac68c62eb6d26
- **54.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1084; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 6005aa16b5264027b55f00ff4b5f7cbc
- **54.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1084; expected_effect="reduce distance to the tracked target"; refs: 95fed0d95e654ed48bc98c61ee6db372
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1084; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 0460c87127eb41699fbfea6db8498601
- **54.20s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:1084; refs: d856bb62f5a748e9b9c1ae89c26d39e1
- **54.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d2aaab6caa794a989e0a25d1e74e2fd0
- **54.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1084; valid=true; value=0.0; refs: 7935f04e88064b828482375b96128800
- **54.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1084; valid=true; value=1.0; refs: 3798b3be32894b86acb5e32a0231ce85
- **54.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1084; valid=true; value=2.0; refs: 54a30e6f6ff243e6b96c84d4290207df
- **54.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1084; reason="extraction unavailable or outside expected range"; valid=false; refs: 313c6816adbe4f84a76323ba1b0abfd5
- **54.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1088; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 7edc3998a32245ba893cef3981e19cf0
- **54.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:1088; state="success"; refs: d6bfc226e7bb41b39116063a0a5e8db3
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1088; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: efb4bb70cfda4e18885f521a361f592a
- **54.40s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:1088; refs: 345fe360c4d14261830fc4d8b43d82f5
- **54.60s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1092; reason="lifecycle_epoch_or_applicability_changed"; refs: 742299789f684c07bc3b2ef47456a31b
- **54.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1092; reason="lifecycle_epoch_or_applicability_changed"; refs: b5b2b3ec9c71409ab7bf41ac0bf1ca04
- **54.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1092; reason="lifecycle_epoch_or_applicability_changed"; refs: dadf28fa1eeb4117b8e5c4b91bf3e48e
- **54.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1092; reason="lifecycle_epoch_or_applicability_changed"; refs: 95b90639259941af88f29d0265034501
- **54.60s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1092; reason="lifecycle_state_not_applicable:success"; refs: 27d1f99830ce4fedaa904f569b0b20b2
- **54.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1092; reason="lifecycle_state_not_applicable:success"; refs: db367c44a978498a97c4442a368c3818
- **54.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1092; reason="lifecycle_state_not_applicable:success"; refs: ae7de82345714fbba785d24495ed2bba
- **54.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1092; reason="lifecycle_state_not_applicable:success"; refs: 218bb1eb7f544648a46a3d7249567ecd
- **54.60s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1092; reason="alternative_visual_anchor_missing"; refs: 9370a4c9a27d4c10b62e56bdd86a3c99
- **54.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1092; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 55.2s; refs: c63fec6207774c56bc95fad8e151c9f1, 1fdefad665a145c4a745d3a755083571, 8ba3b1821b2345319984b876053adf22, +1 trace refs
- **54.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1092; expected_effect="produce the documented effect of ArrowRight"; refs: d7c2d62c837746059229d9fe91d48b0f
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; refs: 5d9e909028a840828b27ae2a49d98988
- **54.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1092; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 59.2s; refs: 459dbbb1eeac4ef1bcfc18bff1d9203e, c7dcd5f7d2904abfa6a685e730336e0c, cb7c3addbf4b4fbf8d5e88d7e193a0ab, +21 trace refs
- **54.60s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:1092; refs: eadf905c68f742c7a73b1974e6767153
- **54.60s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1092; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: b1f8fe5a19c448f689f434fe68631ed5
- **54.80s | G2** Lifecycle success; obs=gga-1:blarglike:1096; state="success"; refs: 802d3f437a0441eda5a17e3824c87169
- **54.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1096; refs: 7ba7a50efc994b35a541a31e84881097
- **54.80s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1096; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 66f5e2818093454eb62e87dd721ce7fa
- **55.00s | G2** Lifecycle success; obs=gga-1:blarglike:1100; state="success"; refs: 17b6ad5c670745aea0cf35a1a0fda566
- **55.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1100; refs: b1453e3402e242c3b02662e5215d45de
- **55.20s | G2** Lifecycle success; obs=gga-1:blarglike:1104; state="success"; refs: b4883b665fc24e33920aaac9b73f7ca9
- **55.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1104; refs: d4963cb2667742f5b773620fcf255d69
- **55.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1108; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 56.8s; refs: 87e0e94e5427453cb75df653cd5db5a0, 3e8d812ceab148409fea4b47cf824c87, bae342641fbc448c90b59dcd219266fa, +5 trace refs
- **55.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1108; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 57.0s; refs: efbcd88dae3f4d31960157d3d5e0b3f4, adc2f85735264088aa50031a9ea11d60, e1704fb46f6c4b5ebcfedc7010badfd9
- **55.40s | G2** Lifecycle success; obs=gga-1:blarglike:1108; state="success"; refs: 97c8f3f590f64270b4ba0a8e7ff31b4c
- **55.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1108; refs: cf903a31f47a4d7c8c8328e4b63d3e6f
- **55.40s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 249ffdfc45014aa0ae02779b83ddca1b
- **55.60s | G2** Lifecycle success; obs=gga-1:blarglike:1112; state="success"; refs: dbe81b5be1b24b458ad4e0480aea06db
- **55.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1112; refs: fee2172151c84cd186ded2799226fc53
- **55.80s | G2** Lifecycle success; obs=gga-1:blarglike:1116; state="success"; refs: 1ea00ee40d5d4aa187493f47580fa71e
- **55.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1116; refs: 73ba4b26867c422d87efe49a46f99e1f
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; refs: a52759c7ac004ef880fb273d95eb63ff
- **56.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1120; refs: 5e8557773784431a9d046324da582e38
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: 8400cb90f3364e45af52625f33817557
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: 319c96fd638d4eba977f64ad3367fb3e
- **56.20s | G2** Spatial snapshot changed: player=entity:26271c139b:yellow_robot:1, identity=1.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1124; player_track_id="entity:26271c139b:yellow_robot:1"; player_identity_confidence=1.0; entities=[]; refs: 575e662a138a454d81c8a5b39751b1da
- **56.40s | G2** Lifecycle success; obs=gga-1:blarglike:1128; state="success"; refs: 3d8763f526174853a92f6b5d631a855f
- **56.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1128; refs: ba5f6b2bedca4a77aa0cbd35410c251b
- **56.60s | G2** Lifecycle success; obs=gga-1:blarglike:1132; state="success"; refs: 901852e4249d409fae395923373ef407
- **56.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1132; refs: 3f7156e6453e4088b5195e1e906aff5d
- **56.80s | G2** Lifecycle success; obs=gga-1:blarglike:1136; state="success"; refs: 1e1f4a15383749e084e17e3b3a1db0d4
- **56.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1136; refs: 6f7c07ae54794d4db991124d7bdc3a35
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1cb4e504b79e4e43bb4fef0e72a72902
- **56.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5be57b812f274ed49f786c409d4d1ae5
- **56.85s | G2** Entity state changed: resource moved; state="moved"; refs: 9976d2c78fd943bd898da1474094b5b7
- **56.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: 46bd43ed64f44ed7b902568ea16a031c
- **56.85s | G2** Entity state changed: resource missing; state="missing"; refs: d1475cb83010481b84f64fae0d3796f1
- **56.85s | G2** Entity state changed: resource missing; state="missing"; refs: e97679a9b0ec4e86a8bb9e4acd434996
- **57.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1140; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 57.6s; refs: 0cfac819f54c4c3a80584fe7545a2e90, af93e8461c584eeb9cb5632d287ca27a, f3516a6e2dcb4457a0138b034e47a72b, +1 trace refs
- **57.00s | G2** Lifecycle success; obs=gga-1:blarglike:1140; state="success"; refs: e757ce1400824b01b7e032feaa329c2a
- **57.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1140; refs: 5c666a8c14f74bc79244298a55b5ca65
- **57.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7a2805908c184f0db5efe6c5e06c6308
- **57.13s | G2** Entity state changed: player moved; state="moved"; refs: a59d42bd2e0d43feaa9de6a32824af30
- **57.13s | G2** Entity state changed: resource moved; state="moved"; refs: 094d592797b04fc199eddf079724e560
- **57.13s | G2** Entity state changed: resource moved; state="moved"; refs: a7bfb5798e6b47108fa74db0e4ba9024
- **57.13s | G2** Entity state changed: resource moved; state="moved"; refs: 5f1564756d4f4fdc9c72edcfa1b6536f
- **57.20s | G2** Lifecycle success; obs=gga-1:blarglike:1144; state="success"; refs: dd9bcd9dea1c4c3aab9f80f4b6c71994
- **57.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1144; refs: 7bc7caba5f4f426c9b2639ab89ef3916
- **57.40s | G2** Lifecycle success; obs=gga-1:blarglike:1148; state="success"; refs: 5501ce246c294a88b06fdeea9e06b198
- **57.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1148; refs: 68aae10c12564499ae4a4f40bfe3a591
- **57.41s | G2** Entity state changed: resource moved; state="moved"; refs: 2f599f4aa13b4c68acf1203cf01b71b0
- **57.41s | G2** Entity state changed: resource moved; state="moved"; refs: d3e20d1ee32440da95f2f3e867e09672
- **57.41s | G2** Entity state changed: resource moved; state="moved"; refs: 8e1b8ab35680459f8a53de7b802c32ef
- **57.60s | G2** Lifecycle success; obs=gga-1:blarglike:1152; state="success"; refs: 7f526f296858452e903412108d447ab8
- **57.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1152; refs: cee373db9b4e462492ae7e1123b0a74b
- **57.70s | G2** Entity state changed: resource moved; state="moved"; refs: 38b3a81a7a4a4036b3c84640b3cb0bc1
- **57.70s | G2** Entity state changed: resource moved; state="moved"; refs: 770572ba2e834624887d575548556c71
- **57.70s | G2** Entity state changed: resource moved; state="moved"; refs: dc2fd518ec7142448723f2662c7e7d48
- **57.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1156; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 58.4s; refs: 047eed81257c4a2ab1627c9e65daeca1, ec59027889fd4c1bb02dc68a72547a66, 4ea487ccb0734948890daa2dff1860fe, +1 trace refs
- **57.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1156; expected_effect="produce the documented effect of ArrowLeft"; refs: b6410d34dc3e4524988cd399ed82de9e
- **57.80s | G2** Lifecycle success; obs=gga-1:blarglike:1156; state="success"; refs: b28f6f36606c46cbbcecafca13511a39
- **57.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1156; refs: d8c109c535e248d29ac9bbd62a9fbc22
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5e36d1dcf85f48aaabd40500eef1ae0d
- **57.96s | G2** Entity state changed: resource moved; state="moved"; refs: 00b4053dfb524aad856e961987ce40cf
- **57.96s | G2** Entity state changed: resource moved; state="moved"; refs: e2db28c877f3477dab83140878702f1d
- **57.96s | G2** Entity state changed: resource moved; state="moved"; refs: 500d9835f7ec4484b75cd0f5166891f9
- **58.00s | G2** Lifecycle success; obs=gga-1:blarglike:1160; state="success"; refs: df2a6a36df3449258a31df25236df0af
- **58.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1160; refs: db5eeffadd6e4b82a8f8533cb37d035e
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; refs: 1ec55618dec443cfb11525952732533f
- **58.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1164; refs: c568d83efa134c15bcbc85d73c9a28c6
- **58.24s | G2** Entity state changed: resource moved; state="moved"; refs: 384c0679384d4b1f89bc80d5b0e9b05a
- **58.24s | G2** Entity state changed: resource moved; state="moved"; refs: 842458ddc7a84342a31b4f382e8384e6
- **58.24s | G2** Entity state changed: resource moved; state="moved"; refs: ffa6cc995e6f437aba660b991c37ded2
- **58.40s | G2** Lifecycle success; obs=gga-1:blarglike:1168; state="success"; refs: ffcbae00ae3b406ab2fd81b24d009f37
- **58.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1168; refs: f59b55a27fdc45e8b2c430b9c7e634f0
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4e5ad477093e4f6c84b1696f2128b15f
- **58.50s | G2** Entity state changed: resource moved; state="moved"; refs: 24dc504ed7cd41f996dc3e7ebf7450d4
- **58.50s | G2** Entity state changed: resource moved; state="moved"; refs: 7b83f0ba12d247398ce2220c2af54d80
- **58.50s | G2** Entity state changed: resource moved; state="moved"; refs: 777298bfb862429ba53d5d4d9deda424
- **58.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1172; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 7 times through 59.8s; refs: 1090f1a9e8874df09774041b9fd8551f, 45cc0d67e9d143ec9f223361379a6e02, 8fefe89af6c04faab16fb396825b129c, +4 trace refs
- **58.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1172; expected_effect="produce the documented effect of ArrowRight"; refs: 5e1d0f5ffb40447295cad53283782667
- **58.60s | G2** Lifecycle success; obs=gga-1:blarglike:1172; state="success"; refs: 89a40ce8ce894636b33779f27d597b7f
- **58.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1172; refs: d8f1dc15955a49559bcdaacb0c54301b
- **58.76s | G2** Entity state changed: player moved; state="moved"; refs: afeb5d9f7cfa4391bfd72a00bdbc2f73
- **58.76s | G2** Entity state changed: resource moved; state="moved"; refs: cf2749e3fecd4b67b075d78d9375cb40
- **58.76s | G2** Entity state changed: resource moved; state="moved"; refs: 18a1fa5d3e5f4fe099683de8ff32effd
- **58.76s | G2** Entity state changed: resource moved; state="moved"; refs: 670504df41d74f98be0cb65a13fe8fcd
- **58.80s | G2** Lifecycle success; obs=gga-1:blarglike:1176; state="success"; refs: 38c9255ca96a4d64bc35517d140c5536
- **58.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1176; refs: 030045582c0247868f53d067fb0b25c4
- **59.00s | G2** Lifecycle success; obs=gga-1:blarglike:1180; state="success"; refs: 0db62babfc8f4628b77b9f358141e2ef
- **59.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1180; refs: dc689e7f8ab44dbc942a0b602a29be96
- **59.04s | G2** Entity state changed: resource moved; state="moved"; refs: 52dd5b47a65d44dc8699c5c2a7b64080
- **59.04s | G2** Entity state changed: resource moved; state="moved"; refs: b81e34c2978a48249596da3c8a803d6c
- **59.04s | G2** Entity state changed: resource moved; state="moved"; refs: fb2b9e8117e640ffb93f4253261d1fbc
- **59.20s | G2** Lifecycle success; obs=gga-1:blarglike:1184; state="success"; refs: 85d4a863a5a54052bcb2eb6484c8d162
- **59.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1184; refs: 4567e517f6184d4199a86af680e9c3ff
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8187f66d832940de9469c4b09673c9c8
- **59.31s | G2** Entity state changed: resource moved; state="moved"; refs: b6c319a14808450e8bbe2a9cb2ccb7c7
- **59.31s | G2** Entity state changed: resource moved; state="moved"; refs: d9092aab8da342ee816b259e493c8c03
- **59.31s | G2** Entity state changed: resource moved; state="moved"; refs: 123c2c5b1cdb432dacfe886b2413ccf2
- **59.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1188; expected_effect="produce the documented effect of ArrowLeft"; refs: 36e4d19fc23d4fd7b2988dabe996a430
- **59.40s | G2** Lifecycle success; obs=gga-1:blarglike:1188; state="success"; refs: 91be34ccf15543d499352bf0896dd7d9
- **59.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1188; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 59.8s; refs: 94878b7152ee4f27aa6151e210c64245, ab2610cebeac49feb71d016a283d7763, 9457116fd1c24369a5b6631be305b1ab
- **59.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1188; refs: d3c1502b87ab499fbf0d1805cc96a80c
- **59.60s | G2** Entity state changed: player moved; state="moved"; refs: 5e07acd97e994c2c9459547a0b3fcbe9
- **59.60s | G2** Entity state changed: resource moved; state="moved"; refs: 5fdf3d6b8fe74590adb91158479f1949
- **59.60s | G2** Entity state changed: resource moved; state="moved"; refs: ab2c7cbdba3a4f41b05ed06d02150ce4
- **59.60s | G2** Entity state changed: resource moved; state="moved"; refs: 9dfd5099de674eeabf884fc8eb3a1db4
- **59.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 195110108e0240ecb12ab6d12bc980ce
- **59.60s | G2** Lifecycle success; obs=gga-1:blarglike:1192; state="success"; refs: 2fa708e16e81422f90b7e4846a8f94ce
- **59.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1192; refs: 4cba4157abfe4719bbcbd6461b2b66a8
- **59.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1196; expected_effect="produce the documented effect of ArrowLeft"; refs: ee748bf953d04203b94543d9a1ff3921
- **59.80s | G2** Lifecycle success; obs=gga-1:blarglike:1196; state="success"; refs: 909b544d9b654a2e8085444e7e8f6271
- **59.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1196; refs: 59971b6b292540d3829ac6f3050622ad
- **59.88s | G2** Entity state changed: player moved; state="moved"; refs: 49e6ad7e7e6d4d34bcd1f0891046870d
- **59.88s | G2** Entity state changed: resource moved; state="moved"; refs: ed886582aa6f40b5acf9eec5746f1f6f
- **59.88s | G2** Entity state changed: resource moved; state="moved"; refs: 963870d67e84468fa5173fe175c50956
- **59.88s | G2** Entity state changed: resource moved; state="moved"; refs: f33826eb3dd74f5f8736cfd19e906dd4
- **60.19s | G2** Entity state changed: player moved; state="moved"; refs: 94f99670e658444e94d1fb89cf0d621b
- **60.19s | G2** Entity state changed: resource moved; state="moved"; refs: 44179678e7ad4c3b9cdfcc3efe86c8bc
- **60.19s | G2** Entity state changed: resource moved; state="moved"; refs: eb613e42d8244880a96f0d30ee3fb8e6
- **60.19s | G2** Entity state changed: resource moved; state="moved"; refs: 560506c5cfad4eb2b6f1ee46b7b7fb53
- **60.44s | G2** Entity state changed: player moved; state="moved"; refs: a2d37f911fe2449db48d613f58a9d920
- **60.44s | G2** Entity state changed: resource moved; state="moved"; refs: d4a947875bf249e0b58253c2a770d9a2
- **60.44s | G2** Entity state changed: resource moved; state="moved"; refs: debd06c212204fdb813fd8e892ff2442
- **60.44s | G2** Entity state changed: resource moved; state="moved"; refs: cd7497b1c5284fb1840781d7f6ee891f
- **60.72s | G2** Entity state changed: player moved; state="moved"; refs: e5d926c290824cadb90fe3074c4cdcdf
- **60.72s | G2** Entity state changed: resource moved; state="moved"; refs: fb0c5abd7e424ed8986f1bf53a17656b
- **60.72s | G2** Entity state changed: resource moved; state="moved"; refs: 66bd8b67900b4979ace89d18c54f40e2
- **60.72s | G2** Entity state changed: resource moved; state="moved"; refs: 6361fce2c31a467ab81abc0d2f688a0b
- **61.02s | G2** Entity state changed: player moved; state="moved"; refs: 3650a907723d4e3c80b72172bcb5ef72
- **61.02s | G2** Entity state changed: resource moved; state="moved"; refs: c9a02ae772b94ffebf974f272f2dda5f
- **61.02s | G2** Entity state changed: resource moved; state="moved"; refs: dbf8e6ab20f64df199036f315117d9f8
- **61.02s | G2** Entity state changed: resource moved; state="moved"; refs: 331c19e1973a48c9a33fe84d70cee5cd
- **61.30s | G2** Entity state changed: player moved; state="moved"; refs: 0998e3a8fce34991a4427d12ef5e2ced
- **61.31s | G2** Entity state changed: resource moved; state="moved"; refs: 498c0b4a979240558a78906d14694960
- **61.31s | G2** Entity state changed: resource moved; state="moved"; refs: bd9b3cb83fc24597a519a877631a0901
- **61.31s | G2** Entity state changed: resource moved; state="moved"; refs: 2388d12de083471da36815ce8f3d1e88
- **61.58s | G2** Entity state changed: player moved; state="moved"; refs: 4ab458aa1eb44eb9827a64ab59f97145
- **61.58s | G2** Entity state changed: resource moved; state="moved"; refs: 1e4ed46dc79e47a28d6310fe2ef4094e
- **61.58s | G2** Entity state changed: resource moved; state="moved"; refs: 1b6468c3621c4fbaa8dd693618e91657
- **61.58s | G2** Entity state changed: resource moved; state="moved"; refs: f594d608b13141e985ea0968f9da10c1
- **61.87s | G2** Entity state changed: resource moved; state="moved"; refs: e24c51e953f544b4b8b062905a8c3046
- **61.87s | G2** Entity state changed: resource moved; state="moved"; refs: c1a2a395e60646bb927e26f73a9c624d
- **61.87s | G2** Entity state changed: resource moved; state="moved"; refs: e67f24d6756f49d09891b343903d7d78
- **62.13s | G2** Entity state changed: player moved; state="moved"; refs: 9aaaf76e9a1c42608942dd27aaed9abb
- **62.14s | G2** Entity state changed: resource moved; state="moved"; refs: d44b2e802f43484787b823e1aab8ff19
- **62.14s | G2** Entity state changed: resource moved; state="moved"; refs: d4baecc37c144b759fb09a6cd6d7f8d0
- **62.14s | G2** Entity state changed: resource missing; state="missing"; refs: d421054d956b43a0a5fb733d1d3d74a3
- **62.42s | G2** Entity state changed: player moved; state="moved"; refs: c6ba5159d5fe4f869efa10c15fd4e99c
- **62.43s | G2** Entity state changed: resource moved; state="moved"; refs: 38a432b5a71e4fa58eac0cf50b23bd1c
- **62.43s | G2** Entity state changed: resource moved; state="moved"; refs: f75b57589b54484182202c5a85953dc9
- **62.43s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 050107faa3f645e5875c33f1be8f4cb8
- **62.72s | G2** Entity state changed: resource moved; state="moved"; refs: 60ce2f619b5a4d6f9a131be6cfadad24
- **62.72s | G2** Entity state changed: resource moved; state="moved"; refs: 11d95e2f90a74c2597afcae14a0611b9
- **62.72s | G2** Entity state changed: resource missing; state="missing"; refs: 865fc024b3f949258b96481aa27aadc4
- **63.00s | G2** Entity state changed: player moved; state="moved"; refs: ffb44e660f06449a97f9a593bbe0fb47
- **63.00s | G2** Entity state changed: resource moved; state="moved"; refs: a490e8d5b09f412c861f54ad8433b9ba
- **63.00s | G2** Entity state changed: resource moved; state="moved"; refs: decb1dc941b4487285aa39c9a4e79e63
- **63.00s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: cbbadee1545f4aabad9d9038e8a736d4
- **63.29s | G2** Entity state changed: resource moved; state="moved"; refs: 9aa2ed8755de42d98760ef2e84c25f13
- **63.29s | G2** Entity state changed: resource moved; state="moved"; refs: 005248e04cc247479167c7cb526fb9c0
- **63.29s | G2** Entity state changed: resource moved; state="moved"; refs: d514c824d1934b5eac9d21895940319e
- **63.57s | G2** Entity state changed: resource moved; state="moved"; refs: e44c3bdbc56143099b00f452f7834c39
- **63.57s | G2** Entity state changed: resource moved; state="moved"; refs: 157d3b051f464095806a7bb74b535f55
- **63.57s | G2** Entity state changed: resource moved; state="moved"; refs: c53869f83784413aa22429ae217a80c2
- **63.85s | G2** Entity state changed: player moved; state="moved"; refs: 5676dd65abf040df8f374af1c6f5d9f5
- **63.85s | G2** Entity state changed: resource moved; state="moved"; refs: c44a163305974af990afd7cbfb4b55f0
- **63.85s | G2** Entity state changed: resource moved; state="moved"; refs: 811b0b0ec80d48618d8848e0adab7d66
- **64.13s | G2** Entity state changed: resource moved; state="moved"; refs: 76b16bcd00cb413fbf982120ccfc58c5
- **64.13s | G2** Entity state changed: resource moved; state="moved"; refs: 28f89107d79c4c239b766aa0282bfcff
- **64.13s | G2** Entity state changed: resource missing; state="missing"; refs: ebdc5e6b16fe49f7856107a62630c2bb
- **64.68s | G2** Entity state changed: player moved; state="moved"; refs: 9efe79a0893e46c98bb5e7dae3680fed
- **64.68s | G2** Entity state changed: resource moved; state="moved"; refs: 6f96f28389f64e238db9bf1bca8d7261
- **64.68s | G2** Entity state changed: resource moved; state="moved"; refs: 63e76e848f45436bb153fec051b2fadb
- **64.97s | G2** Entity state changed: resource moved; state="moved"; refs: b3bda436f363442b9d585bf60f8693dd
- **64.97s | G2** Entity state changed: resource moved; state="moved"; refs: 0fde790b618946449b8a525df3e2c65e
- **65.25s | G2** Entity state changed: resource moved; state="moved"; refs: 6d4f16575aaf4d20960cdb991feb9ab3
- **65.25s | G2** Entity state changed: resource moved; state="moved"; refs: ddb349959b114aab9df9f28af2569d29
- **65.55s | G2** Entity state changed: resource moved; state="moved"; refs: 887053fe0469464292108c6f64bf5a52
- **65.55s | G2** Entity state changed: resource moved; state="moved"; refs: e02326f8e752491eb0af907ca6feef1b
- **65.84s | G2** Entity state changed: resource moved; state="moved"; refs: 3cde88e83e0f409b9d23120d598036f8
- **65.84s | G2** Entity state changed: resource moved; state="moved"; refs: 7e75cd65d9074a87bb9959a9ab2aabfc
- **66.12s | G2** Entity state changed: resource moved; state="moved"; refs: 1bbec25887464cefa99c707861ba00f4
- **66.12s | G2** Entity state changed: resource moved; state="moved"; refs: a501b8aac7754c48a473c1958e34474d
- **66.68s | G2** Entity state changed: resource moved; state="moved"; refs: 0d584dc109114178950468c17136f0ad
- **66.68s | G2** Entity state changed: resource moved; state="moved"; refs: 7130c976fb754328895883323a539793
- **67.31s | G2** Entity state changed: resource moved; state="moved"; refs: 87dc93966a5540808bda82d722e82935
- **67.31s | G2** Entity state changed: resource moved; state="moved"; refs: 13fd00b28614475894b65f0529d90f91
- **68.16s | G2** Entity state changed: player moved; state="moved"; refs: 68e6b64b15d04d29a66db7e82db3cdee
- **68.16s | G2** Entity state changed: resource moved; state="moved"; refs: 0786e110f8f24fa39018cbc5c2379f08
- **68.16s | G2** Entity state changed: resource moved; state="moved"; refs: 0a3edbb2dc344c53a3c1e4c8a82b8cfc
- **68.72s | G2** Entity state changed: player moved; state="moved"; refs: 327949fd73034b2681000586a9cbe916
- **68.72s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7abe37f2a6bf4d1198d504253e7aa571
- **68.72s | G2** Entity state changed: resource appeared; state="appeared"; refs: 877b972e32784846b8095a4c7957ebfe
- **68.72s | G2** Entity state changed: resource missing; state="missing"; refs: 5f52e71268d84fd6b59368827610bd37
- **68.72s | G2** Entity state changed: resource missing; state="missing"; refs: 0ec1212c23f8495d81777dcce86db694
- **69.02s | G2** Entity state changed: resource moved; state="moved"; refs: bc8d63eb70cf422681e5b55a4decc356
- **69.30s | G2** Entity state changed: resource moved; state="moved"; refs: 2a3858f0e65e42518538abccaeb925ad
- **69.30s | G2** Entity state changed: resource moved; state="moved"; refs: 5eb923f546914339b1e11a430c10ed83
- **69.60s | G2** Entity state changed: player moved; state="moved"; refs: 6600740c67804d829503bc8618b8aced
- **69.60s | G2** Entity state changed: resource moved; state="moved"; refs: 7b81a23914ad4250a723a4c867051770
- **69.60s | G2** Entity state changed: resource moved; state="moved"; refs: a56f3ca5a26448758b80c3d38f06b107
- **70.15s | G2** Entity state changed: resource moved; state="moved"; refs: 9bfc1287448744fca9511a20abd2e2ba
- **70.15s | G2** Entity state changed: resource moved; state="moved"; refs: 5a1b184ab236427380d627ba3c795ba3
- **70.45s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 401b12b132654bbb8cb083d4f309fe35
- **70.45s | G2** Entity state changed: resource missing; state="missing"; refs: b9d06665fe1a46f29c2b88a7991acbd6
- **81.01s | G4** Inputs released during interruption; refs: 51d73e15592748739e825a82c215bd5a

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 10 | 1 | 6 | 0 | 3 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | effective | 0.83 | associated | `7d155f72840940219e4b79212d222804` / `gga-1:blarglike:1012` | The action corresponds to a legal upward move in the open corridor and the robot visibly moves upward between frames. No score increase is evident. | 3a0d4d76d6b1469eb10f80754da52f6e, 7d155f72840940219e4b79212d222804, 950f57f24549430f93d66624ef747689, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000001012.jpg, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000001016.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.65 | associated | `5e362d9ad8204d35987052cdf1bfb09c` / `gga-1:blarglike:1080` | The pre-action screenshot visibly shows mission success and zero battery. The selected movement action cannot advance the already completed objective; the paired post-action image shows no visible change. | fef863d342af45a5b916faed5e069cb7, b0c3cd9a8b094b93bc458ac9f76d06de, 5e362d9ad8204d35987052cdf1bfb09c, observation gga-1:blarglike:1080, observation gga-1:blarglike:1084, execution 676e0cafc2eb449d920897d8856fa8d0, episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000001080.jpg, episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000001084.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.86 | associated | `be8fc13c069841c286071ad09568d734` / `gga-1:blarglike:624` | The chosen downward move appears blocked by the nearby wall; the player is nearly unchanged in the next frame and no score progress appears. | e8aa4db9ea2b4296b71596b2f0329fb5, be8fc13c069841c286071ad09568d734, 3c575723fd8248028332fcfb5f8f7dbb, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000624.jpg, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000628.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.8 | associated | `208f1353afd547248cf5f062fe995236` / `gga-1:blarglike:500` | The selected up action is directed into a wall in the pre-action frame; the post-action position and score do not show progress. Battery is exhausted. | f8c37e619d944476b0e9ef1e7bcf7c5b, 208f1353afd547248cf5f062fe995236, a0a4588f8d9a423e8b0c9fcd3e3344bc, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000500.jpg, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000504.jpg |
| blarglike | cpu | unclear | inconclusive | 0.51 | associated | `cc1ecdd3484b43188037381f4919c0d2` / `gga-1:blarglike:668` | The supplied evidence does not establish final arbitration or physical dispatch for this selected behavior, so the screenshot pair cannot support an action-quality judgment. | 6803e98168e548e78665e8086437cc3f, 22ee7b94686d4283b7bf2385e8c511e1, observation gga-1:blarglike:668, observation gga-1:blarglike:672, execution 912924d853e34d51934dc648a7f0fb2d, episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000668.jpg, episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000672.jpg |
| blarglike | cpu | unclear | inconclusive | 0.81 | unresolved | `5791d5b32142405f816a5cde8fc4053a` / `gga-1:blarglike:652` | The decision selected a wait candidate with negative predicted progress, but no linked execution or post-action screenshot is supplied; outcome and final arbitration cannot be judged. | 16cbb2c4043a4d6da9728c78fb988dc5, a14a3b101d8a413e9e052c95774f131c, 5791d5b32142405f816a5cde8fc4053a, observation gga-1:blarglike:652, episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000652.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.85 | associated | `5e5a835b15a043ef980efaf2c24c1e52` / `gga-1:blarglike:8` | The selected CPU action was not the dispatched action. The dispatched ArrowLeft appears to leave the player in place; no objective progress is visible in the frame pair. | 8f8eb6bacf2340dd8cba18716f29216f, 5e5a835b15a043ef980efaf2c24c1e52, 210fa26bc3b641cea037422f19662c15, 6857c8e9292f4bc5b2f783570d26ae55, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000012.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.82 | associated | `eb1ebcbf904f4532b6b109bdef23441c` / `gga-1:blarglike:160` | The player remains in place while battery decreases and the score stays at 1. The screenshot does not show progress from the control test. | 33c73ce0b6c8404e84f393881b5c4c80, eb1ebcbf904f4532b6b109bdef23441c, 853c823a3fac4d97bf4864a2546bde4f, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.82 | associated | `8879ae2c8a5e4bab8c28a1d7c362d59c` / `gga-1:blarglike:404` | The player appears stationary in the corridor while battery decreases and score remains 1. The image pair shows no useful effect from the probe. | c6dc7331e76746f59740203127a9a891, 8879ae2c8a5e4bab8c28a1d7c362d59c, 7c354de292c14a0fa84c7d0d117dd5f0, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000404.jpg, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/frame-000000408.jpg |
| blarglike | cpu | unclear | inconclusive | 0.96 | unresolved | `0cfac819f54c4c3a80584fe7545a2e90` / `gga-1:blarglike:1140` | Only the source screenshot is retained for this decision; the required confirmed execution and post-action frame are absent. | 3f2f69bdf93d48629853350c3affbda6, 0cfac819f54c4c3a80584fe7545a2e90, d9e04759d6b041cf8a3a001930c0c356, data/experiments/V10.2.31/20261208_2002_g2_repeat/episodes/20261208_2002_g2_repeat_r01_01_blarglike_blarglike/screenshots/000001140.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 3; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 4, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 1}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `200.441s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `279.546s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V887-01 | deferred | None | N/A | N/A |  |
| V889-04 | deferred | None | N/A | N/A |  |
| V10-01 | deferred | None | N/A | N/A |  |
| V8.8.9-NEW-02 | deferred | None | N/A | N/A |  |

Codex reported 5 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


