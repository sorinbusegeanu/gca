# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.20", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 31.305634998716414, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e19efca0be8d47d4bbf48a35344a33a1` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0d2791bfe9cd4883b9ad669666768aaa` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `af78564dafa44022a77127a77049efde` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `97aaae8be1fc4abd8cd5537bf74069a2` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `107f6639de914c4e93045193897765a8` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `97bb3454233848efa80bf25648514229` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `160ed853698748fb936f247aa64bfff0` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dfa17692681e4693b42215acc19875b8` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `988a889b69474745b47d951e2fe56c22` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8c330d1ac2f443768e934f9c219a904d` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `614ca92e5d4147e6845ae73e4cb6db45` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `10c018fdeabf47fe86d817c1ad970e84` at `2.6s`.

### S-02 — Input-grounded player identity evidence: WARNING
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 0, "physical_input_events": 272, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `70d7b9f006f24e8ba2a20bd19ad537ce` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1ba5f22bc5cd49d2a119996fc8af9457` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b26c443d1d674fb9afe0ad1f6b8a44ac` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `52fd1e38cdc74eb9908bde10744c72e0` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fe0204c270af47e5b934727aab53da9e` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1fd93b287e3747e19d9669a3d51adcc0` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dcdd3c7740aa47c29e0e40460969ec89` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0b6b9f8a74b14554b3f5aae1a7f5584c` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ba8a6b30b1a044f4802dc675bb56f235` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e23ebad2d02f4de3b398c01cf3a0a8e1` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3349fdc122e3451eb027b057e0f7d77f` at `3.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5dc0c53125e0402ab87eabcb65bcb9df` at `3.8s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1221_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.19"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5216, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [18.787180697079748, 10.330144052975811, 18.533640961977653]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 4, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2225, "prompt_tokens": 67976, "total_tokens": 70201}}, "bytes_written": 16717804, "dropped": 0, "dropped_essential": 0, "events": 5154, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00018540793098509312, "instrumentation_overhead_s": 0.7382855212781578, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.1523758569965139, "total_instrumentation_overhead_s": 0.7382855212781578, "trace_bytes": 16717804, "trace_writer": {"bytes_written": 16717804, "dropped": 0, "dropped_essential": 0, "events": 5154, "flush_complete": true, "flush_duration_s": 0.00018540793098509312, "instrumentation_overhead_s": 0.7382855212781578, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.1523758569965139, "total_instrumentation_overhead_s": 0.7382855212781578, "trace_bytes": 16717804, "write_errors": 0, "writer_busy_s": 0.5038119141245261, "writer_terminated": true, "written": 5154}, "write_errors": 0, "writer_busy_s": 0.5038119141245261, "writer_terminated": true, "written": 5154}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.076916, "p95_s": 0.0868, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.013750617242349474, "p95_s": 0.017120047006756067, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.110316, "p95_s": 0.1238, "threshold_s": 2.0}`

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
Value: `{"completed_requests": 3, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 4}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4f920b8dce134b04bb7986f79f8d95e1` at `79.51891703798901s`.

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 1.6279163729632273 s; successful requests 6/31; stage samples 69.
Value: `{"recommendation_age_s": {"count": 1, "mean": 1.6279163729632273, "p95": 1.6279163729632273}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 1, "mean": 1.6279163729632273, "p95": 1.6279163729632273}, "inference_s": {"count": 6, "mean": 1.3190378573102255, "p95": 1.3573062180075794}, "preprocessing_s": {"count": 31, "mean": 0.03447996441184754, "p95": 0.061111634015105665}, "queue_s": {"count": 31, "mean": 0.06331094801651253, "p95": 0.2417586079100147}}, "submitted": 31, "successful": 6}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 1, "selected": 0, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 4, "responses": 4, "unmatched": 0}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 272, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 298, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 272, "effective_actions": 273, "physical_inputs": 272, "selected_action_decisions": 273, "selected_decisions": 298}}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 18.533641, "p95_s": 18.787181}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 19.212396536022425}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.24579124579124578, "lifecycle_s": 59.39999999999999, "observed_s": 14.599999999999998}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 2, "cues": 16, "unattributed": 2, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 19.212396536022425}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1221_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 18.959724996006116, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "late", "objective_request_delay_s": 0.017274818033911288, "provisional_before_first_decision": true, "request_id": "692628ca08ef4a32840f9341ead669dc", "stage_timings_s": {"commit_s": 0.15299949899781495, "eligible_wait_s": 0.0015371760819107294, "inference_s": 18.787181, "request_preparation_s": 0.00027640897314995527, "route_to_request_created_s": 0.0006179698975756764, "scheduling_s": 0.01315872895065695, "validation_s": 0.0006530460668727756}, "validated_objective_delay_s": 18.95524988300167}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261208_1221_r01_01_blarglike_blarglike/trace.jsonl` event `23a28c29731941e1ac2d8bd06361c3d3` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 43, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_1221_r01_01_blarglike_blarglike", "guidance_event_id": "548022f0c15d411b922562321b1cbf80", "guidance_request_id": "692628ca08ef4a32840f9341ead669dc", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1221_r01_01_blarglike_blarglike", "guidance_event_id": "2eb6cedf6bf249ebb56e7133c7d7ccea", "guidance_request_id": "692628ca08ef4a32840f9341ead669dc", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1221_r01_01_blarglike_blarglike", "guidance_event_id": "992616ab0c854b4eb454b9cd30e20ef8", "guidance_request_id": "692628ca08ef4a32840f9341ead669dc", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1221_r01_01_blarglike_blarglike", "guidance_event_id": "b95674c4ef1f429c830bbd4aab8fb196", "guidance_request_id": "692628ca08ef4a32840f9341ead669dc", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1221_r01_01_blarglike_blarglike", "guidance_event_id": "70f90ee07fbd495082df4cda3d09a319", "guidance_request_id": "692628ca08ef4a32840f9341ead669dc", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `548022f0c15d411b922562321b1cbf80` at `14.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2eb6cedf6bf249ebb56e7133c7d7ccea` at `14.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `992616ab0c854b4eb454b9cd30e20ef8` at `15.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b95674c4ef1f429c830bbd4aab8fb196` at `15.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `70f90ee07fbd495082df4cda3d09a319` at `15.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d53d70c917f94eeeb526f615d673c68c` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a8f9483b21c646e4b488cb84ee870d4f` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9a650c645cde4157a9b845cd0eaca9da` at `16.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `778c18dc2675402581e9fb58f1c1bf67` at `16.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `30b599a862e94d83b64b26a069cb97b8` at `16.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `64e257f3c21b487bbedc23a53b019af3` at `16.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a6544b2b93f64189bf8e7dfce567205c` at `16.8s`.

### V82-01 — Indicator discovery and objective association: WARNING
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 0/0.
Value: `{"discovery_events": 0, "invalid": 0}`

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

### V82-08 — Evaluator isolation: INSUFFICIENT_EVIDENCE
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 0}`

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
Value: `{"context_reuses": 0, "events": 377, "malformed": 0, "scene_transitions": 0, "trial_events": 377}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 224.852 | 0.008833443685028477 / 0.011520372005179524 | 298 / 0 | 268 / 30 | 0 | 0 | 268 / 0 | 272 | 0.23365596141144018 / 0.25248572195414454 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 32 | 24.145 | 2.2263544794179557 / 2.564969251048751 | 6 / 25 | 0 / 1 | 1 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 1 (100.0%) |
| Strategic LLM | 4 | 3.018 | 15.883655333333332 / 18.787181 | 3 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 4 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 272}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.008833443685028477 / 0.011520372005179524 | 298 / 0 | 268 / 30 | 268 / 0 | 272 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 32 | 2.2263544794179557 / 2.564969251048751 | 6 / 25 | 0 / 1 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| Strategic LLM | 4 | 15.883655333333332 / 18.787181 | 3 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 4 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/1 | 0.0% | recommendation rejected without an execution outcome (1) |
| Strategic LLM | 0/4 | 0.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 16 / 2 | 132 | 132 | 0.0 | 0 |
| 30.0–60.0 | 150 | 16 / 1 | 140 | 140 | 1.0 | 0 |
| 60.0–79.51909604400862 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `d5ad90743c2944eab8c7870b06f00ca7` |
| 1.2 | 0 | 0 | 0.0 | 0 | `bc1f07b1f94d405c9c31b2502e75afe2` |
| 2.2 | 1 | 1 | 0.0 | 1 | `4cd093998e67410cb344a4ee6e4ddfe7` |
| 3.2 | 1 | 1 | 0.0 | 0 | `28a0469cb1884a72a1b1a4bbe7f0be4b` |
| 4.2 | 1 | 1 | 0.0 | 0 | `24937d94ef2a4cc5875efda7e0c3e886` |
| 5.2 | 1 | 1 | 0.0 | 0 | `fc621a31f46d4eeca898bae7e10bac8c` |
| 6.2 | 1 | 1 | 0.0 | 0 | `be6080c34beb4ac5b95ee910c9a36eea` |
| 7.2 | 1 | 1 | 0.0 | 0 | `d6a0c8965d1242ea932e21cda4304ae4` |
| 8.2 | 1 | 1 | 0.0 | 0 | `28c7240f252849519b931265eb32decb` |
| 9.2 | 1 | 1 | 0.0 | 0 | `4a0b379d080b4fd8ac2f0178edc68a3c` |
| 10.2 | 1 | 1 | 0.0 | 0 | `812f3194d4694a209df9ce3116207d2e` |
| 11.2 | 1 | 1 | 0.0 | 0 | `08066ca3c57b499d98febe4eb0f07118` |
| 12.2 | 1 | 1 | 0.0 | 0 | `c0e47ee0f55b463b8f28540cccbd22be` |
| 13.2 | 1 | 1 | 0.0 | 0 | `9d8bcb1e710b4e2bb0fb3ffe5c4a3626` |
| 14.2 | 0 | 1 | 0.0 | -1 | `e2b8e561f1c54c51b57a2261d424817c` |
| 15.2 | 0 | 1 | 0.0 | 0 | `f270d4d0b9194b709ed71e369ff32c45` |
| 16.2 | 1 | 1 | 0.0 | 1 | `21658dcfef7c4c81922e1c6d6765a53e` |
| 17.2 | 1 | 1 | 0.0 | 0 | `86c8735d86204227b36ec0d50feaa647` |
| 18.2 | 1 | 1 | 0.0 | 0 | `6deec1b42cc744e19f4486e3c4d21221` |
| 19.2 | 1 | 1 | 0.0 | 0 | `8a8e3aa9af104e1db7f3e36015d08637` |
| 20.2 | 1 | 1 | 0.0 | 0 | `254bba7868e740daa42b7ae869c37ef9` |
| 21.2 | 1 | 1 | 0.0 | 0 | `eeffbc85868a47018461e8b5fbbdb4f0` |
| 22.2 | 1 | 1 | 0.0 | 0 | `5a26b67673b54d9babe7b056931fc5d3` |
| 23.2 | 1 | 1 | 0.0 | 0 | `9fb8f6e289954fc688f840147e96e341` |
| 24.2 | 1 | 1 | 0.0 | 0 | `bd7ce76c2f0a4df78ef68dd8427282de` |
| 25.2 | 1 | 1 | 0.0 | 0 | `2c59aa1135e14e51ae1d2a5f9b0ddc28` |
| 26.2 | 1 | 1 | 0.0 | 0 | `16005abd306b45fa870e823aed9e8e40` |
| 27.2 | 1 | 1 | 0.0 | 0 | `5321eaa6f716487db61bc069d6c4eebc` |
| 28.2 | 0 | 1 | 0.0 | -1 | `60256e0bafa848048ca09821de9525f5` |
| 29.2 | 0 | 1 | 0.0 | 0 | `6528361a17a846c19280c77d4fa4cbf1` |
| 30.2 | 1 | 1 | 0.0 | 1 | `d9e0043a86cb4a4ab8af657e3f31fe6f` |
| 31.2 | 1 | 1 | 0.0 | 0 | `909e3237f986439a975a239926781367` |
| 32.2 | 1 | 1 | 0.0 | 0 | `061a9a9afb8048f6af564349b7d78c5f` |
| 33.2 | 1 | 1 | 0.0 | 0 | `2aa8d2cb8ecf4635b24bedd862d22797` |
| 34.2 | 1 | 1 | 0.0 | 0 | `200e1bc7212a434fb4683acbeab65056` |
| 35.2 | 1 | 1 | 0.0 | 0 | `09adbd7e829149bebcff4252840c08a1` |
| 36.2 | 1 | 1 | 0.0 | 0 | `421b1a4227984d428792d25f5ec3a3fe` |
| 37.2 | 1 | 1 | 0.0 | 0 | `fbb7e714a4b54d2aaae98cd3c681ef98` |
| 38.2 | 1 | 1 | 0.0 | 0 | `11d355040caa44bc9c9801dd95e19a9f` |
| 39.2 | 1 | 1 | 0.0 | 0 | `c96fc0c1f6bd4f7ba01e1d7d639be7b1` |
| 40.2 | 1 | 1 | 0.0 | 0 | `709a5d6c09784d9ba2bb402359478c0f` |
| 41.2 | 1 | 1 | 0.0 | 0 | `1584b5f2275242cdb42373e76d0d48b5` |
| 42.2 | 1 | 1 | 0.0 | 0 | `5bbeb185dec14dff84c5043592b5546d` |
| 43.2 | 0 | 1 | 0.0 | -1 | `7cc45dd1a1bc450caf0652176dc8daa6` |
| 44.2 | 1 | 1 | 0.0 | 1 | `6f001db621f84922b4e181833e66b4c2` |
| 45.2 | 1 | 1 | 0.0 | 0 | `9f0a8df387b14f7da60f7d249246860f` |
| 46.2 | 1 | 1 | 0.0 | 0 | `4d0ee10494cc4ac7a59bc7c6312e6d91` |
| 47.2 | 1 | 1 | 0.0 | 0 | `67e2caebc8ba4d029c0330ca45284995` |
| 48.2 | 1 | 1 | 0.0 | 0 | `41aa3840e8ce459d87e31d4b37cd01e3` |
| 49.2 | 1 | 1 | 0.0 | 0 | `4fafa218b88245efbd025c446f71d238` |
| 50.2 | 1 | 1 | 0.0 | 0 | `293c37ea44e64148b3b329c6985a2f71` |
| 51.2 | 1 | 1 | 0.0 | 0 | `fcd68e860b9c41da88ce572de6cb7cfe` |
| 52.2 | 1 | 1 | 0.0 | 0 | `5cbd07a945b947b995b6fe4f90632c5d` |
| 53.2 | 1 | 1 | 0.0 | 0 | `cf888f406b54467b8f62863a9767a691` |
| 54.2 | 1 | 1 | 0.0 | 0 | `967ef0c9cfdd4cea9a8bc5f31ba2fb2c` |
| 55.2 | 1 | 1 | 0.0 | 0 | `62ca452b22e042af99d8a7129492cc83` |
| 56.2 | 1 | 1 | 0.0 | 0 | `1b21f20aff624ca1bcd87121caa98f08` |
| 57.2 | 0 | 1 | 0.0 | -1 | `5d4970f41399407fa01a48c2695030db` |
| 58.2 | 0 | 1 | 0.0 | 0 | `1bd9b14f99b349d393d9fd5c38dc795f` |
| 59.2 | 1 | 1 | 0.0 | 1 | `4e932e6c0d954931a0248427911e17cc` |
| 60.0 | 1 | 1 | 0.0 | 0 | `e2be0aa2f20e434090d10772ee906482` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | c754ca6365a34a3eade9d61666c1bdf0, 050eb0e91fac48c9bb260609659571e2, 15f891b8d7344f8cbbf982ccb81f463e, 3914d47a41984cbf9116798f9bdade65, c4bafcff74764bfea017c594e29d0ef7 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 87a415895dff44029ade8c0d58a5e55c, a811f490f6334c0080e1e4c35ca343fd, 19d982e4dd504e2693a1d373f6043e81, 51891e1700a7487b823b2cb908ca86d5, c3decf0d342e4a69b508d0b4b11251d3, 4f46b124a3464f9aac9dda2a82d27aac, 9ebbe85dc91d4ec3b3f603815c9d6644, edbaf2b8a7564eddb7410579cd704061, 758ac5d39e8746a2860bf3b56127e992 |
| repeated_stagnation | ineffective | 0.9 | 90fd9e34737343cf8461e33c1e255ed5, a6327b83827347e089eade892d1f116a, 8d7e0efac3c341db8fe3fc83295fbc67, be7fe571e27c40ac9712d6f826b3dd61, 567a5860b7374c3a8fce3fc2a73f98ce / action:2ddac5e22c8f2383 | e1ec9ff669b34eddbca96f3673315d7a, 01371549a64b4080b92a84f9e68f7960, 18ae59b011414d63b18f7e972953fe6c, 21088e6035b74610ae423a0ac4b404c6, c13090bde57241e7bcb7ad040bc33f9a, 9db3849e906c408b8508882f93f7e818, 786c4e91b1864ab3930e0fe5e766d5ce, f762e38f471f4e1e9f45daf0f75f5f92, e77891f1f8f245828b2a4c4628901094 |
| repeated_stagnation | ineffective | 0.9 | 90fd9e34737343cf8461e33c1e255ed5, a6327b83827347e089eade892d1f116a, 8d7e0efac3c341db8fe3fc83295fbc67, be7fe571e27c40ac9712d6f826b3dd61, 567a5860b7374c3a8fce3fc2a73f98ce / action:2ddac5e22c8f2383 | 73d84e9ab18c410587e0e2937171ca47, 01371549a64b4080b92a84f9e68f7960, 18ae59b011414d63b18f7e972953fe6c, 21088e6035b74610ae423a0ac4b404c6, c13090bde57241e7bcb7ad040bc33f9a, 9db3849e906c408b8508882f93f7e818, 786c4e91b1864ab3930e0fe5e766d5ce, f762e38f471f4e1e9f45daf0f75f5f92, e77891f1f8f245828b2a4c4628901094 |
| repeated_stagnation | ineffective | 0.9 | be7fe571e27c40ac9712d6f826b3dd61, 567a5860b7374c3a8fce3fc2a73f98ce, 614b0ba18aa14284bf54c216fb6f95da, 6cdda2015e4644ecb7452f2e9bcc886d, e2cf18f0bce447a88294e931f24f7dfb / action:2ddac5e22c8f2383, action:0d44223ff9a2d01f | f4df689d1a874af786bfb627ddd1fb22, f762e38f471f4e1e9f45daf0f75f5f92, e77891f1f8f245828b2a4c4628901094, 6505c82929f74d2484d9de35c0386ccf, 8f7e2382c9fd48feb03f2a6c3d6ba1e4, af66b83449b441769e7fd6ca3957ddb9, 350b6a1fcdf747c299a091cfa5057f53, 595fa1b27b9444149f619acf639c9ccf, 6e8b11ec51d040e3aa8686ba36bba44f |
| repeated_stagnation | ineffective | 0.9 | be7fe571e27c40ac9712d6f826b3dd61, 567a5860b7374c3a8fce3fc2a73f98ce, 614b0ba18aa14284bf54c216fb6f95da, 6cdda2015e4644ecb7452f2e9bcc886d, e2cf18f0bce447a88294e931f24f7dfb / action:2ddac5e22c8f2383, action:0d44223ff9a2d01f | a74e5b2accf6437a98490cdf504cecd7, f762e38f471f4e1e9f45daf0f75f5f92, e77891f1f8f245828b2a4c4628901094, 6505c82929f74d2484d9de35c0386ccf, 8f7e2382c9fd48feb03f2a6c3d6ba1e4, af66b83449b441769e7fd6ca3957ddb9, 350b6a1fcdf747c299a091cfa5057f53, 595fa1b27b9444149f619acf639c9ccf, 6e8b11ec51d040e3aa8686ba36bba44f |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ada3953c720c4891ab56b48f315a91ab` / `gga-1:blarglike:280` | d1405298c58f47118a10594e12d0e759, 96e50016ec2044069b9bf07a49458a27 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | 4f920b8dce134b04bb7986f79f8d95e1 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=1
- **Strategic LLM:** insufficient_outcome_evidence=4

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 0 | 0 | 0 | 0 | objective_model_unavailable=1, another_strategic_request_selected=2 | 0 / 0 | 0 | 0 / 0 | 0 | indicator_discovery_or_registration | no_indicator_definition_proposed=1 | 1a751e8d2bcd40debf65f4181b99327b, c046589e6542477c9c69c78901fa1145, 6da35d4b0ed742e18ff2a485d2d29ab5, 86e398d8ea5540e285efb53782765ec6, 29be0c7ba45346239305a23f97dae555 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 194 | 6 | 74 | available (108) | no_positive_active_gameplay_evidence=104, two_frame_activity_or_title_transition_confirmation_not_reached=104, no_confirmed_post_dispatch_gameplay_input_interval=102, feature_frame_not_fresh_valid_or_same_episode_scene=77, current_terminal_loading_or_overlay_evidence_blocks_active=13 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1221_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: f1d17c9ffd2246c4aeeb8f6357b4fe66
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 8 times through 1.8s; refs: 753ddeea932f488daad7bbefd1e19f45, 3f03d19efbf94fb9a7b73c9d7ba7f9cb, 60a7b9d2cd5c4d66a8ea60bc59887d96, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: aa193a8e1055470f9434e905a80ef690
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 36.8s; refs: 1a751e8d2bcd40debf65f4181b99327b, 6da35d4b0ed742e18ff2a485d2d29ab5, 86e398d8ea5540e285efb53782765ec6, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 6c3b32f7f44e41f19b898a82409f139f
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: e19efca0be8d47d4bbf48a35344a33a1
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 70d7b9f006f24e8ba2a20bd19ad537ce
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a7e3d2cd801140afbc1bfb8bd9624951
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 5 times through 1.4s; refs: b54acde12589425d86eb25ab60c48721, 81a53cdbe4284280adc700149d240a4f, 3c74ee117dbd45598b444a0bb5c14350, +2 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: c23f661d486f4efca1403c2a26c73aca, b88e2171fa9540c5a17a9db0f8c9f19b, 63af218ac20f4c5a98075ded5ecee682, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0d2791bfe9cd4883b9ad669666768aaa
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.30, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.3; entities=[]; refs: 97aaae8be1fc4abd8cd5537bf74069a2
- **1.20s | G6** Action trial ended: 5ded296cf0d64bb8b2ca31e7f7fd68c6; obs=gga-1:blarglike:24; refs: 222089e5656943a5a660500c77b2f895
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 9f5e2a56f6474fa1aca909b68031aa7c
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 8e006447eef74c8bb9b45e3257b96481, b207dc0043464371b0ffc1fa3adf89cb
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1ba5f22bc5cd49d2a119996fc8af9457
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: bb80fef6bfc544b092d9fe3c937497e9
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.0; entities=[]; refs: dfa17692681e4693b42215acc19875b8
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 2 times through 2.2s; refs: 6e9f2f22c7024ccfbdcf6134b3ac9e8e, 8bd31a8719374534bbe7b2f0dca2c0dd
- **2.00s | G6** Action trial completed: f008e106c77f41a6b4b9bf8082d97c22; obs=gga-1:blarglike:40; refs: 19d982e4dd504e2693a1d373f6043e81
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 3 times through 2.4s; refs: 787d35fd8fe741448bbab15be06aad25, 615ecac6c3824d2c8a764fd7daf20e6e, 693484f9162744aba051381134608b3c
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 81400945b7ca4cfd8e8b424bf8609c94, 42f134d3f93b4364af3563d0deb47d90
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.00, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.0; entities=[]; refs: 988a889b69474745b47d951e2fe56c22
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 52fd1e38cdc74eb9908bde10744c72e0
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.00, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.0; entities=[]; refs: 8c330d1ac2f443768e934f9c219a904d
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 2 times through 2.6s; refs: a280e37186c4480d841ffdce5a6ab527, 64c52766ddbe4a96b13575bc26ed1005
- **2.40s | G6** Action trial completed: cb079636a8e04fefbd6cff22a44c7b0c; obs=gga-1:blarglike:48; refs: bde9f644c7264e0daa20ca5aa23bdc7e
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: c1f311ba66f547caaa2ef9e25ad5b78c, fb2475bfd5124075ad9b101225d5c9b1
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.00, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.0; entities=[]; refs: 614ca92e5d4147e6845ae73e4cb6db45
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 1fd93b287e3747e19d9669a3d51adcc0
- **2.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:52; state="uncertain"; refs: 207f039ce39e4e1f88db56ca9e852840
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.34, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.34; entities=[]; refs: 10c018fdeabf47fe86d817c1ad970e84
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 2 times through 3.0s; refs: 37460322805a41f9a1ee93ef6857bbfa, 601868eb31c74d69b129ea071feaf851
- **2.80s | G6** Action trial completed: 0c252f2b9a864332a1db4b74fcd9a476; obs=gga-1:blarglike:56; refs: c3decf0d342e4a69b508d0b4b11251d3
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; repeated 14 times through 5.4s; refs: 3c4e6229a18f48b1a4d4594eadb9ac63, 0f3a63af8b7d470182e5026b49ff1740, 1fecebd861bf4e0782784458752fa382, +11 trace refs
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 7.2s; refs: a7572001419d4bebb84dc0d32b61f476, 0011d881fbba4f80a363b97bd629c109, 7f7d1a698fa74576b3d50c57e9619d14, +20 trace refs
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 0b6b9f8a74b14554b3f5aae1a7f5584c
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:128, identity=0.42, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:128"; player_identity_confidence=0.42; entities=[]; refs: 7829d8002d204246be72d24790ae8c88
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 21 times through 7.2s; refs: 9966a278dc2d46f6be3fc0b1e3450ad9, 024c258dfd2345628755ddbc406590ab, 3a13773d9f5349408fd71150f829f169, +18 trace refs
- **3.20s | G6** Action trial completed: 298121db56cd4e1c974ef99327f0e6a7; obs=gga-1:blarglike:64; refs: 45a9fe2ca2ce4f3baf21fc509d160b28
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.58, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.58; entities=[]; refs: 7959b889f273401c9d66ff0fc7494a69
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.4; entities=[]; refs: 01657587851b40ffa4ad7eff6b1f442c
- **3.60s | G6** Action trial completed: 7fca8cd2779346ffa0c983424f922b28; obs=gga-1:blarglike:72; refs: 1d9c0c9bd4a24c56ad0db4523fed1c38
- **4.00s | G6** Action trial completed: 7fdbb408a9ef438b9bdd01f3ab1298e8; obs=gga-1:blarglike:80; refs: 0d9856860ec24041a9863e4732018bdb
- **4.40s | G6** Action trial completed: 14b81cfbd2894c12b99d15b37d695b2b; obs=gga-1:blarglike:88; refs: 28f17ebc01e3486ba154f504dee0b4c9
- **4.80s | G6** Action trial completed: 103a87ac556147c688b7b65c87ef9365; obs=gga-1:blarglike:96; refs: 12a1c3de52bb49db97c8bb2217cb32ea
- **5.20s | G6** Action trial completed: 18eb3ab9f71d4ad085c5d6ff815bcfed; obs=gga-1:blarglike:104; refs: 3418ec37b31f43239e71b24d4277945b
- **5.60s | G6** Action trial completed: 37fd776c5cc8464682bdea8f6128f858; obs=gga-1:blarglike:112; refs: 4ce684cc18094c89b821a4e21f413712
- **5.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:112; state="active"; refs: 73d4f954c416422fbbde194e9afa41a5
- **5.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 72fea58a69174d9ebf037c2ee53d0ad5
- **6.00s | G6** Action trial completed: 4584e75178c740379324b79ca9a8ec73; obs=gga-1:blarglike:120; refs: 9300eada7e1a46a18af4cddf3fb17127
- **6.40s | G6** Action trial completed: 5b798883bed54471b4eaf4d07b42f1f2; obs=gga-1:blarglike:128; refs: 24ffc72be8bc48c2b2ba97c118c68318
- **6.80s | G6** Action trial completed: 1c3dc6ae5dd04ba297927f7b71722752; obs=gga-1:blarglike:136; refs: 99309f612f574429a737daa15fc8cc2a
- **7.20s | G6** Action trial completed: 7d87c61b4a6148e4889f164d8ba086c2; obs=gga-1:blarglike:144; refs: dd341b52196b446997fbc3f9b37ca751
- **7.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:144; repeated 2 times through 9.0s; refs: dec03102c5734225876e8ab3e8e86f32, 72a16f02de15466bac4a36049e367396
- **7.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:148; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 25 times through 12.2s; refs: d0f3bd264c9d40a6aad117c46fa0eeb1, 530552076d6649e7a2e4c5a156af8452, b08b0ec32c2c4ccc9411a1b5cfe20ed9, +22 trace refs
- **7.40s | G6** Action trial ended: 6ed30bd3420643458012a90fbe8c1b09; obs=gga-1:blarglike:148; refs: b9c119a11cd44914a0e1f439c071a176
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:148; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 12.2s; refs: b7f9f772cd2b427cb22746deec4c4e3a, 0b95e10acb1a47bfa3bbdc528dcee360, ac26356ecf884a20a8a455ca581b8d35, +22 trace refs
- **7.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 9264f10e005848d9b8ac5a7ffed949df
- **7.80s | G6** Action trial completed: c7c48a14aec84aa1b93d53274a2d09ac; obs=gga-1:blarglike:156; refs: 4f20f04a0379419788587d1c55fd73c4
- **8.20s | G6** Action trial completed: 5973ab16431844aa9887942571f3387a; obs=gga-1:blarglike:164; refs: d62c8a9273dc42c3bdabe466bcb35a63
- **8.60s | G6** Action trial completed: 8438a32f5a664382b1d423edb76f0ac6; obs=gga-1:blarglike:172; refs: 863db0fd0e064cbf8f8a10d07c7eeb01
- **9.00s | G6** Action trial completed: 5c7823d2f9094fa488665b9890c96c20; obs=gga-1:blarglike:180; refs: 7c3328bc36624b93b5ee290c6557f7f5
- **9.40s | G6** Action trial completed: 3ae7d02e7b40468cb60657cece4615a8; obs=gga-1:blarglike:188; refs: 215258981c27425e942e89273920f66f
- **9.47s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:148; repeated 263 times through 78.74941464397125s; refs: a5131799be104a0ab19802bff52eb75c, cc87f3237a8f4c268a3ff88f99eede47, 868ceb36405b4df7b09a37d253f1bef7, +260 trace refs
- **9.80s | G6** Action trial completed: d87ee92c445d4617b48a3b4a2906377b; obs=gga-1:blarglike:196; refs: d1fa24a8652b445a802918e3525b1080
- **10.20s | G6** Action trial completed: 7e8ff52554bb4981ac4f7f5cc5dff5df; obs=gga-1:blarglike:204; refs: f4b3c5921f914f7b99d26c6662ebb0c0
- **10.60s | G6** Action trial completed: 44c828ff59bb4ee9b649f915a0503b49; obs=gga-1:blarglike:212; refs: 18dc4928bce24c9d8c2f959cae7fd5fe
- **10.60s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:212; repeated 2 times through 39.0s; refs: 88ee056095e043dd85bc7a79808cdea8, 6b5a4240bd3d4aa18ecac94926143bfe
- **11.00s | G6** Action trial completed: 7d092b66ff9b419caa7b57646c9a9ed9; obs=gga-1:blarglike:220; refs: ee5a0a345d534115abd6349a96833d38
- **11.40s | G6** Action trial completed: 2766841d48f04060a82a843db74b01bc; obs=gga-1:blarglike:228; refs: 6f4d26612b4e4d27bbae9da90a240c37
- **11.80s | G6** Action trial completed: aa322efb207b4b139a751e7155232fdb; obs=gga-1:blarglike:236; refs: 0a6f8f28fbf742c19bce09b9f741f6c7
- **12.20s | G6** Action trial completed: a6faa428aef148839c0f1c3bc61d88c8; obs=gga-1:blarglike:244; refs: b6e59d755bf3468da8c5ac75f335a406
- **12.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:244; refs: 0bdb7dfa7f1c484593e70e044698bbfb
- **12.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:248; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 8 times through 13.8s; refs: f908ef00adfb44cb8678b317bc96d2a4, 9b0183d2b90e433fa8379100be4e330a, 5678b1c0225443738eb6d7fca3418aa6, +5 trace refs
- **12.40s | G6** Action trial ended: 57d88ea81eb24cc28e4f2a58371a6cb4; obs=gga-1:blarglike:248; refs: 9408f0acb7114869b37809a07e022c09
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:248; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 13.6s; refs: 9e0c3c21524e419a903008def6a1b472, 32c811ba12074b01b33c88ddb60c8a6b, 05ac0ee61b34430488fb0c7d175db7f1, +4 trace refs
- **12.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 2e4d506c1806402cb770e7885a58c3ae
- **12.80s | G6** Action trial completed: 35326aaa8ac14eadbabc10f142258044; obs=gga-1:blarglike:256; refs: 6f67e4f3025047e9ade31d3dc1ab1c51
- **13.20s | G6** Action trial completed: a32baf1ac5714c9ba52866043a5d35a8; obs=gga-1:blarglike:264; refs: 7b2276e207b84233a887824256b9eb9b
- **13.60s | G6** Action trial completed: 9ea9d63788e846bab6bac9403d83559d; obs=gga-1:blarglike:272; refs: 6b57b32889ac4d49b11e721cf04930be
- **13.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:276; state="success"; refs: 08bdede2ed074dbfaedc72f459d936e7
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: dee6565b68c24ba1ba8ff4f435dda778
- **13.80s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:256; refs: 37b0c63e85aa42669e714beb018b8376
- **14.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: ddf9ba6ed767464a88d80f9ba3ddc777
- **14.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:280; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 3 times through 14.4s; refs: b2929e8b83c9421197a58ef1728bb36b, de0e5f968f3f49cea497d12aa2154e36, 632ff3eeb2734a4395190efb8c5b7874
- **14.00s | G6** Action trial completed: 7d0742056760435bb36ec0010436be74; obs=gga-1:blarglike:280; refs: 4eee57d611df4841be989f3d6bf957c5
- **14.00s | G2** Lifecycle success; obs=gga-1:blarglike:280; state="success"; refs: 8878327003324a2790e358768120be3b
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 14.8s; refs: 50fc45c7f0334a95b0ff8b9dcb258e16, d52f80ecee6e4393b467fa149df7c4f6, cde5a2d5db004c49b88e5a1905a86f59, +2 trace refs
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: 6327ecfe49fc49ba8423207ac9a7bc7d
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: c5a35e2552b94f37bbe52ba0ede3ae1e
- **14.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:292; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 26 times through 19.6s; refs: 7ec58d877ef14041b009fbb2ea202812, 0f3a4ec4927541d38efa4dbab972a659, 25ded7e950934a779ff0daea56d78e37, +23 trace refs
- **14.60s | G6** Action trial ended: e7ffd702911143e38190ce0accc8e2a9; obs=gga-1:blarglike:292; refs: b9bf89ef92bc45d7acd4f2522e5d5032
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; repeated 2 times through 14.8s; refs: 2cd919d6cbab49cea41d56f2096908d7, 8053413e01474b998a49a433f4de17c3
- **14.80s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:276; refs: a14beea1536c490d99f13a84323e8e91
- **15.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: 428f423996d648d6bc5e83991cf980a7
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:300; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 19.6s; refs: 08019ceb4d9b4795929e860fb74fe41f, 6212fd6f7c07437da0ca4c1fb29ad4a2, 636f39ca2742432db6b6382d93d65d98, +21 trace refs
- **15.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5be060733c7b477199bb531970ff7e19
- **15.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: 489e903d727d4bf58041804a255851d4
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+55 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 43c3c7307b8c44d69972f4776b6e8b30
- **15.40s | G6** Action trial completed: 6e542ccf39124251abc0c3d11ee34f47; obs=gga-1:blarglike:308; refs: 9ebbe85dc91d4ec3b3f603815c9d6644
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 24ac98a928404cd2b52a64e1d7fadf0c
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4017, identity=0.43, position=unknown, entities=55 (+3 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:4017"; player_identity_confidence=0.43; entities=[]; refs: 57f6cc98032f4d4d88f4ea6fff91cc72
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 2fc59f332a6a40848bd21c967c91c74c
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4017, identity=0.43, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:4017"; player_identity_confidence=0.43; entities=[]; refs: c590171886ea4c96a6c20a92cd4671e0
- **15.80s | G6** Action trial completed: 202779ed474d463999ee048f0a7fa4af; obs=gga-1:blarglike:316; refs: 758ac5d39e8746a2860bf3b56127e992
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 05ce828e4dd84e959e1addbe191029a9
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4017, identity=0.43, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:4017"; player_identity_confidence=0.43; entities=[]; refs: cdb03690f4a34e5086c41008cbe68560
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: 08f484be7a1c406a84bb412374f84e94
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4017, identity=0.34, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:4017"; player_identity_confidence=0.34; entities=[]; refs: 2f3211866718414e9fca8177fcf1c1b2
- **16.20s | G6** Action trial completed: a8a589c3b9dd41e3bb31aa0bfb8e0be3; obs=gga-1:blarglike:324; refs: d350734a65e14e76829e0e2850c2aaca
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; repeated 9 times through 17.8s; refs: 4a1c48e8abdc4d39999d94c68e679a76, 6e7548387181470cbdf099fb4ac6d597, e1b1dfba4e904be090104b7e23f2665e, +6 trace refs
- **16.60s | G6** Action trial completed: e2289358f0cd4c328c29cb9eb1f09232; obs=gga-1:blarglike:332; refs: 5470aa18da3143e3916a2ea445e805b2
- **17.00s | G6** Action trial completed: 3a9e56b425db465faa279d791dc68e59; obs=gga-1:blarglike:340; refs: cb5c90eb87f049c1b9ee9e4a103618c2
- **17.40s | G6** Action trial completed: 478a8bd0dd4d43dbbf7d4442a33259e3; obs=gga-1:blarglike:348; refs: caa454c1456a4f109a6d2ec3f2394ed5
- **17.80s | G6** Action trial completed: c86a6a7cd684441a861db8e382713270; obs=gga-1:blarglike:356; refs: 3928a18a06d04beb8754be43f22642e6
- **17.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bcbcd6fb2b4b4b159725a51bd26ffbd4
- **18.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:360; state="active"; refs: e4e1a7db14424a8f82aa7868e8b55f54
- **18.00s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:344; refs: b0d2c536305d4fde85c0f73c9a9b6eca
- **18.20s | G6** Action trial completed: 253945c8d1a549be85010d86da7d0350; obs=gga-1:blarglike:364; refs: 84d4a44f235d4a43b85a4bc4009a41cf
- **18.60s | G6** Action trial completed: 1f59615e5c104257811f75dd2f7a171d; obs=gga-1:blarglike:372; refs: e16b67c8519b4a75b5c8e319fa348a60
- **19.00s | G6** Action trial completed: bed4c13a68234cbaa504bb2fc8240a45; obs=gga-1:blarglike:380; refs: 20d8358fff5e4f2fbdaee300c4c80d1d
- **19.21s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the dungeon, collect nutrients from flowers and batteries, and descend the stairs before battery depletion.', 'source': 'documented', 'evidence': {'k; obs=gga-1:blarglike:8; reason="Initial frame is a start prompt; begin safely and inspect the active HUD before planning resource-efficient movement."; refs: c25cb574171b43db9a5e9398acb46cb0
- **19.21s | G1** Objective validated: Traverse the dungeon, collect nutrients from flowers and batteries, and descend the stairs before battery depletion.; obs=gga-1:blarglike:8; refs: 23a28c29731941e1ac2d8bd06361c3d3
- **19.23s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:292; repeated 51 times through 77.96742763696238s; refs: 43a7dd98891f447cabcbc52bee8d8637, cf077c83dc5646cbb1fda7fa6e0f4148, 4a037809fbe841c5811e276ac42b0fba, +48 trace refs
- **19.40s | G6** Action trial completed: 98702f187f2940dda52daa8be31faf75; obs=gga-1:blarglike:388; refs: a97ce8fb33c147a6a6b6e296cdc4f77d
- **19.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:392; repeated 2 times through 21.2s; refs: 99bcf5a7fd9e43de8cb8db1c6283cefb, b52d5cdf768c4ec1a9bf002222b684ad
- **19.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:396; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 17 times through 23.0s; refs: 9bb4efcdf09a44908ded8a073c7b595f, 3ab2911c3a8b42bcaa231339b85a7a81, 69cee1671b2f41a791c6870f91e54984, +14 trace refs
- **19.80s | G6** Action trial ended: cae07e3b412549bcb59130c9229ee318; obs=gga-1:blarglike:396; refs: 3868782bb35d4faea520f496ad66a044
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:396; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 34 times through 26.4s; refs: 9e0d7b5e7af540e980121cbffbf49202, 592fa0368ff74f72b5d0938fab4bca91, 1e761f8ff40d451b850372497dc58fa2, +31 trace refs
- **20.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: c583c85f1787463e96b9898530e50eb2
- **20.20s | G6** Action trial completed: 85827dc272264d8ebc99c50b212b4566; obs=gga-1:blarglike:404; refs: cb31270d7b64460aa062f55556d7102f
- **20.60s | G6** Action trial completed: c0bb433bbd804e5f8ae7d972dc8c5689; obs=gga-1:blarglike:412; refs: 36211189ba92409daa38509b734232cc
- **21.00s | G6** Action trial completed: 5e9c63d6b3684b81b4a1ec6462ced8c8; obs=gga-1:blarglike:420; refs: 4ce649b924d14a19829cb988113145b7
- **21.40s | G6** Action trial completed: 7d55c02a61344e9698e8982a4c8aa29b; obs=gga-1:blarglike:428; refs: 4dbd39dbd181497b8f67680e75e0e4a1
- **21.80s | G6** Action trial completed: 40b6bcfd41a746d29b48a9fcd4d40208; obs=gga-1:blarglike:436; refs: ce8b221d98b14a31934d6ede3fded3d4
- **22.20s | G6** Action trial completed: 90dc216eb87c4abba198dc9f1c692b3c; obs=gga-1:blarglike:444; refs: 2d1752211b5a41a697a9cd2075c10412
- **22.60s | G6** Action trial completed: 951b4628ca2c4a8f8b8bfdf0a830e71f; obs=gga-1:blarglike:452; refs: 351409dbb39c458b98ca0077cd3de35a
- **23.00s | G6** Action trial completed: ce8fe96ddce747078af2a74861c718ba; obs=gga-1:blarglike:460; refs: 1d8b771d15c04683974cf222837f906f
- **23.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:464; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 17 times through 26.4s; refs: 93877b364a1b4099ac672b0f0046b249, 1cdfae582d244824860e1ea941fdbebf, 879a026efff343dcba31ab233b0f2ba2, +14 trace refs
- **23.20s | G6** Action trial ended: 887bbf0605cf4385927b4d07315a9cf0; obs=gga-1:blarglike:464; refs: 51f854dcda674b43a4dfda81705e2b15
- **23.60s | G6** Action trial completed: d4b38cffa52e4c22b970d0c52660ad87; obs=gga-1:blarglike:472; refs: dace62ce3e394ce7b830e1d6065555ed
- **24.00s | G6** Action trial completed: 66ad1ed587084ef89318d7c641c2d067; obs=gga-1:blarglike:480; refs: c9a4f35dc556439189fc2e5ee780cb47
- **24.40s | G6** Action trial completed: de58bcd6a4d44cc2ac85c83d5de4c4f2; obs=gga-1:blarglike:488; refs: f4da5ffdb4cc4ba1960ceeff2ba0bfce
- **24.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:492; repeated 2 times through 26.4s; refs: 2d3ab83c9c124263aac5c5096ed54fb5, 08ef1d0e2b514abcace38359a4c1389a
- **24.80s | G6** Action trial ended: c263ac9aa7fa4bf2956c570d6a54dbae; obs=gga-1:blarglike:496; refs: c26ed3d6e73b458b9359a8144aaf48ea
- **25.00s | G6** Action trial ended: 4515a0a1e6f742e8956630a69b5e6e24; obs=gga-1:blarglike:500; refs: 665ab02fbe0847178742fd0d2e1b45d7
- **25.20s | G6** Action trial ended: 2787b54645294ac7b99c4abd7c7bd993; obs=gga-1:blarglike:504; refs: 12efa969c12545d0a590f2468ac9e394
- **25.40s | G6** Action trial ended: fb736940f4844dd3b7a57a316dfbfc39; obs=gga-1:blarglike:508; refs: 690a46d00cda49daaeb27583929163a0
- **25.60s | G6** Action trial ended: d86f386080c8462aae0b901ace3918c2; obs=gga-1:blarglike:512; refs: 8054facfb30948348f2ec8d5087395d0
- **25.80s | G6** Action trial ended: e5295f3677c54b8f82689018910a2148; obs=gga-1:blarglike:516; refs: 7d9bba90941d4bed8f7dcd676a7bfd95
- **26.00s | G6** Action trial ended: 91789cae33944025b7cfdf29b2256515; obs=gga-1:blarglike:520; refs: f6a91becd05b471894303fd0e506debc
- **26.20s | G6** Action trial ended: 4d8c8de1ed554433a1f8ced6228e585e; obs=gga-1:blarglike:524; refs: 764448b271e941798aab21610b710561
- **26.40s | G6** Action trial ended: 31354526955d4b6d88585a5eb5919019; obs=gga-1:blarglike:528; refs: 1de2c5c5b7864a9b8319d55114774e26
- **26.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:532; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 26 times through 31.6s; refs: 5ec24e116a5041e9a674b3329064e41c, eca93144c475455db46ce37643e44e8e, d004caf651c14a7584547a82e9e79405, +23 trace refs
- **26.60s | G6** Action trial ended: 75f8f993a91645beb26f653a3dfa0af2; obs=gga-1:blarglike:532; refs: 73efd7940d5f4f2cbc3ab6bfafe0437e
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:532; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 27.8s; refs: 4af0d05c9e004cee92a8b38a87ef5b5c, a9c92f4e6acd48b79fb0194918ace844, 29be89e629254d8898e3f5db20c50cca, +4 trace refs
- **26.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 7a9f9a24f61b4bffacfb6d1ce56b1e0e
- **26.80s | G6** Action trial ended: 75285762f9f34c1786b3084d2938c3a8; obs=gga-1:blarglike:536; refs: 13926391e44a420dbb2bc4baa9e5cb54
- **27.00s | G6** Action trial ended: 821938532a8446a794dc8955cb36f9c0; obs=gga-1:blarglike:540; refs: 19e68d87a5e84dcfae714d6155092a95
- **27.20s | G6** Action trial ended: 48180a4d84d94e0d8ca5bf541352392d; obs=gga-1:blarglike:544; refs: b1fbbb6600d94c97aeb2ab83f4e710bf
- **27.40s | G6** Action trial ended: bb3a3fb5de6d4756b600e49f33e14a84; obs=gga-1:blarglike:548; refs: 7703f67aeb1a42c19f7fe92bb0cf238a
- **27.60s | G6** Action trial ended: 61b05d1304eb4fd6974bfe5435ced3c7; obs=gga-1:blarglike:552; refs: 660edd1f712d4c31a61bebdfe53461fc
- **27.80s | G6** Action trial ended: 2da11cb285da4525bfe0fe64adfb898b; obs=gga-1:blarglike:556; refs: 8e4576f012a5413d8e2211b88317ca34
- **28.00s | G6** Action trial ended: d5c00eb623c84c85bd7deab0cb9935d8; obs=gga-1:blarglike:560; refs: 0ce192bfdecf4f30806ed5a9c13e625c
- **28.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:560; state="success"; refs: b44a2cc53d1c4a419c7652e526733fd4
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:560; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 0a88f735a39d4ca887bb663aa6020d80
- **28.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: cde3a752182c4cceb7f8f322a79dcbb6
- **28.20s | G6** Action trial ended: 967877c497f74feb902f4f7a51de76c1; obs=gga-1:blarglike:564; refs: 6d4c39b525374173972d2be0bd31db8e
- **28.20s | G2** Lifecycle success; obs=gga-1:blarglike:564; state="success"; refs: 7f4e28e6bd234d219be5b5cdd46116c5
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:564; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 29.0s; refs: d78b581cb2d74c8ca22ec8be0917de86, b2584fc4718f46bd8bf7dde6752f1f29, d6069ee0551941d083782d33a5476752, +2 trace refs
- **28.40s | G6** Action trial ended: 0fae11788f1344f4997d44af4c7e96a2; obs=gga-1:blarglike:568; refs: 5c4df9f4ddf243dc9d3ec4ec436d2eaf
- **28.40s | G2** Lifecycle success; obs=gga-1:blarglike:568; state="success"; refs: f3722cd3e03a42968ba0d425fe0acab3
- **28.60s | G6** Action trial ended: 7fdeae82f27443ada09038bd5583504d; obs=gga-1:blarglike:572; refs: d968ba17ddb14cecbde6a4d6ab5a03b5
- **28.60s | G2** Lifecycle success; obs=gga-1:blarglike:572; state="success"; repeated 3 times through 29.0s; refs: 4567c7d4f34642e7a9d70eeaee9ea26b, 9b67cdb6378a4dcf81def34a7f4ce141, df9b748b583b48f49c0f2a4ec609dc42
- **28.80s | G6** Action trial ended: fe2f75b5c0774ec99057c49f44179abd; obs=gga-1:blarglike:576; refs: 2bf0094ab5aa491cb22229e52c03c43f
- **29.00s | G6** Action trial ended: ee996ef03ce94a38b469e9c13825b208; obs=gga-1:blarglike:580; refs: e409719f8abf463c817bd3bf845e43be
- **29.20s | G6** Action trial ended: febd39ea06434119850fa452aa087e1d; obs=gga-1:blarglike:584; refs: ddf2072240ee4412ad80d45d7805da84
- **29.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:584; state="uncertain"; refs: 69d2967e76354c73a2255e0dc57c90c7
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:584; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 13 times through 31.6s; refs: c29a0d19980c445ab4e8834070a83c7f, a5c20cb2ef564a4da679045e5edd621b, 5595f51be3724058a1879a72ebc22bce, +10 trace refs
- **29.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: a6b94d67150649eabfe397ecaa99a299
- **29.40s | G6** Action trial ended: ac608b5ac39f4407a5ff2d4b8f6079c4; obs=gga-1:blarglike:588; refs: 18ae59b011414d63b18f7e972953fe6c
- **29.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:588; state="uncertain"; refs: 1e5320038c6b453ba641e0b3e0d964c9
- **29.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+53 provisional); obs=gga-1:blarglike:588; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0548f5e3fbe2465db16977210caf60a1
- **29.60s | G6** Action trial ended: 469522705c2741b6bd4d70826537ad1e; obs=gga-1:blarglike:592; refs: c13090bde57241e7bcb7ad040bc33f9a
- **29.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:592; state="uncertain"; refs: 8ad88b447c5d430aa6343af47b5d3b86
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=53 (+3 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=53; refs: 32f09137066547489f5763ad2560b39b
- **29.80s | G6** Action trial ended: 7e080228157146aaa15e1632cb904fe5; obs=gga-1:blarglike:596; refs: 786c4e91b1864ab3930e0fe5e766d5ce
- **29.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:596; state="uncertain"; refs: d8f2237b49fd4e889c40a705a03403b3
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: a736f146144b4bef93145ab258096880
- **30.00s | G6** Action trial ended: 4f7b7500535e4be281006445117a35fd; obs=gga-1:blarglike:600; refs: e77891f1f8f245828b2a4c4628901094
- **30.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:600; state="uncertain"; refs: 8dd78a9cc2604b389fdc22a83d12a6b3
- **30.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:600; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 8b577be376cb4bfba9a98bcf06eec4a6
- **30.20s | G6** Action trial ended: 7ac9d9d9ca294c95b8dfbde5f676756d; obs=gga-1:blarglike:604; refs: 8f7e2382c9fd48feb03f2a6c3d6ba1e4
- **30.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:604; state="uncertain"; refs: 9b52be33c26146ae8149e72af62fc7f0
- **30.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f8f05894138e4276a7a2333d06f50fba
- **30.40s | G6** Action trial ended: d6f46b23190f4c629badab8caa3ddf9d; obs=gga-1:blarglike:608; refs: a8d24102dfa9420a9fc1c7dfdf648f2e
- **30.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:608; state="uncertain"; repeated 9 times through 32.0s; refs: 78920a5739c745b3a88edac1ad1e63d6, 16fd2619ec9d48b1b3cde251611eaf8e, d8709367362b4f40a568be838e38b2b1, +6 trace refs
- **30.46s | G6** Learning update: action_sequence; obs=gga-1:blarglike:464; outcome="repeated_stagnation"; repeated 5 times through 71.02319076796994s; refs: 87a415895dff44029ade8c0d58a5e55c, e1ec9ff669b34eddbca96f3673315d7a, 73d84e9ab18c410587e0e2937171ca47, +2 trace refs
- **30.60s | G6** Action trial ended: 81d6f5b0e2c24b538778fd2b46a152f9; obs=gga-1:blarglike:612; refs: 72068566a4fa4be6a6cf1569b95002ba
- **30.80s | G6** Action trial ended: 3b5427663aba4b44a11be13301b3c37b; obs=gga-1:blarglike:616; refs: a2bc371490894ab0a964e8e919ef6fcd
- **31.00s | G6** Action trial ended: a03a1adb4dd64991bba4b7fe85278a3f; obs=gga-1:blarglike:620; refs: 1987977aa9c745479fc98ff1945a7da0
- **31.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8366, identity=0.42, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="cpu-provisional:gga-1:blarglike:8366"; player_identity_confidence=0.42; entities=[]; refs: 43a254e1118447b391baa19c73316ec6
- **31.20s | G6** Action trial ended: 7d4faac37c3e460c951b458adf49b8bf; obs=gga-1:blarglike:624; refs: d3353d3792954bf0a5e3a10dff04ce9d
- **31.40s | G6** Action trial ended: 508975a367ea4faabe11ed5a7f1a1bee; obs=gga-1:blarglike:628; refs: 59afb5b2427143cca4dba8920552dfc3
- **31.60s | G6** Action trial ended: 226e747981654f65979c701e24e77f16; obs=gga-1:blarglike:632; refs: 2b382dc5a06d425dba8f10eeef1da003
- **31.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:636; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 20 times through 35.6s; refs: aee3e442d7274e74a3307035b998fc3c, f823d8a659114d76997bbe08a374e68a, 42badc3e209545b28ba0b5e206126c80, +17 trace refs
- **31.80s | G6** Action trial ended: d2306c34ddc241deadfa7dcc9cca8c6b; obs=gga-1:blarglike:636; refs: 92d5631b26c84ad28e3ce842d1957858
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:636; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 35.6s; refs: 603eedee9f624d628e463a9587a6816f, b8a9ef056ab94569a5b1d530cc4f967d, f7a721e649704340af30586e880750b3, +17 trace refs
- **32.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 3cf3fcac3871456db35a70878dd6211e
- **32.20s | G6** Action trial completed: 1bc489e52c4646098c0deb401a1082f8; obs=gga-1:blarglike:644; refs: 7ee68248ca9e4cc487e75ff7b40908f3
- **32.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:644; state="active"; refs: be8610b687ac4d71803f25e88b9eb2c4
- **32.60s | G6** Action trial completed: cadd8c4fe3a343e488a1e9072764ceb6; obs=gga-1:blarglike:652; refs: 9ed8d870f36441c5bf8768201e12d8c5
- **33.00s | G6** Action trial completed: 6f1cf40509a9477492caec38cd020bb1; obs=gga-1:blarglike:660; refs: 136be8563f4f44ae8886222efe7d725f
- **33.40s | G6** Action trial completed: 86d4fcc0050a40eb92cd239b1cfcdd08; obs=gga-1:blarglike:668; refs: 4f2a297c50e74e15b2229234803965c9
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0811cd5e617a442eb3b40912bf001c98
- **33.60s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:652; refs: 2c076d1dfef94f099423a4487606dc28
- **33.80s | G6** Action trial completed: 2025a56b8a0640828e2e6e4d76b29f26; obs=gga-1:blarglike:676; refs: bd81e3b1ac464b449c9750378f811dcc
- **34.20s | G6** Action trial completed: c7ecb20b26174174ba346185c6623a76; obs=gga-1:blarglike:684; refs: f81baef2acc64fe486dc4306f6c0235b
- **34.60s | G6** Action trial completed: 1d7ce82c65aa4c12af4f29bebe5b3cf4; obs=gga-1:blarglike:692; refs: 87a8eb67d834426e96d3fb7582660a8c
- **35.00s | G6** Action trial completed: 0de04c020b7441eab7b1e2079d2b2cf0; obs=gga-1:blarglike:700; refs: 7b0d2dd5995a461ab3d9a7019adfbbcb
- **35.40s | G6** Action trial completed: b37d4df2a7ee4c1f9c6310b91508a65f; obs=gga-1:blarglike:708; refs: 714f688535cf4ba48bd090c8c1bb80e9
- **35.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:712; repeated 2 times through 37.4s; refs: bf3ce53aa6ca41ae93ad79756aba56ad, 720a4e47301e43c880d0aa9f234d4dfc
- **35.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:716; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 40 times through 43.6s; refs: 6f979525718542499a8a5252951d58cb, 0c8ecdc015194ba1b046d8370d54fc01, 59eb75c9775f4f4ea0ce8ae9856f69b7, +37 trace refs
- **35.80s | G6** Action trial ended: e3eedc8711314652addc6e5ad319a481; obs=gga-1:blarglike:716; refs: 989c238a6ce244099dde8f50e82df25f
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:716; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 34 times through 42.4s; refs: 0f7e18a4a2dc4f88b2aaee2f990d8758, 4cf5057ba94642248528d8102ca18675, 5873f439aed04a93856ffbd6ac0e2a65, +31 trace refs
- **36.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 4229d8fdfab9493f88a798bdf0238d6b
- **36.20s | G6** Action trial completed: 207e56d07bdc48a588e091234078ac9f; obs=gga-1:blarglike:724; refs: 8cf4db68ef4c47489c40c22d751be445
- **36.60s | G6** Action trial completed: 48fa883310f448ee8d3de578ca8e8015; obs=gga-1:blarglike:732; refs: 01d31d0c72e441beb40714041ed9e0bc
- **37.00s | G6** Action trial completed: 9f6fb522010748439ca6eedce0156e3b; obs=gga-1:blarglike:740; refs: 6a691ebce12f40a9b417b36a5126287e
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: d9d0f1a8d9694f44b2f489da035223c8
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 03ce5e967bc84b358441b1b602ce969b
- **37.40s | G6** Action trial completed: 8d303d02757147d9be5f74e5889d3f3b; obs=gga-1:blarglike:748; refs: 8fd8fbe878c04d9787a66af6755905f5
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: dfa8fda5b6ff49b9951ea9615f3df666
- **37.80s | G6** Action trial completed: 5e07351c85764e3b8b7394a278206645; obs=gga-1:blarglike:756; refs: a296626e5cd74b508cef725b8d02e35a
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: ef639a0c2ec346bea23508a7201cc74b
- **38.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:760; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: bfecece25345409daabb3084e94a186f
- **38.20s | G6** Action trial completed: 53dd50389e464fd483c6484b431d1a12; obs=gga-1:blarglike:764; refs: 026cc48668cc40bca6f652c8d4b2b110
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: aea1fcf005f54c53a3f5a8423db78feb
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: bdbb6424356740ea976f8a583e265dfb
- **38.60s | G6** Action trial completed: a152e757d7914719ad45fac6fb7a938e; obs=gga-1:blarglike:772; refs: 8ad85bdb2bab4694998e715024e4c80a
- **38.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:772; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: c95a5345056d48c2a51dd7005b357445
- **38.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:776; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 58667b6676a9441d9d36758d1556fa23
- **39.00s | G6** Action trial completed: 061be4eb4e1947c79ee1ee710ff20014; obs=gga-1:blarglike:780; refs: 0fccc41e48a541e985bf6af6be9ea2d6
- **39.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:780; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 958dc2cada3a49bca27df6dceeb599d3
- **39.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:784; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 7c169f2516cc44ddb6d5e0d2f99fadac
- **39.40s | G6** Action trial completed: c6f648b696924362b188584a6c1ce6b3; obs=gga-1:blarglike:788; refs: 381785bcd5c34675ae388e3b59ac20e1
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 85511a3751794efa97d9d1c48ab463cd
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 2d268163faa74e9ab0df8cd04ef7f405
- **39.80s | G6** Action trial completed: 810a700d0c694737a8788e7fd5c8ea0e; obs=gga-1:blarglike:796; refs: 1ac698d050344e209a56dcd7228a1b37
- **39.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:796; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: d39073cf7a9a442db0a219ddf1f617e7
- **40.20s | G6** Action trial completed: 2f3af53fa93940dbbd195d36444fb04e; obs=gga-1:blarglike:804; refs: a2059e6430f543b3b086c3a8faa8b8e0
- **40.60s | G6** Action trial completed: f143ddcbbfd64149814d667056fbab38; obs=gga-1:blarglike:812; refs: 64474b20a0af4b57994cb14212c24b86
- **40.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:816; refs: b83443d5d6424f4295b78421adf0a3e3
- **41.00s | G6** Action trial ended: 297500fa0f364f2ebab858c0fa62502a; obs=gga-1:blarglike:820; refs: 43b4ff661da14270bd436e06bee568e5
- **41.20s | G6** Action trial ended: abf0f773469c4af7bb5951dc8c13f775; obs=gga-1:blarglike:824; refs: a3ef852c1742461a929a79c181160228
- **41.40s | G6** Action trial ended: 758fece3661542509321ababd4ed205d; obs=gga-1:blarglike:828; refs: 733d156db5324bd2b5bd62f1899382e5
- **41.60s | G6** Action trial ended: ff80b831f50e453bac9cd65a21837048; obs=gga-1:blarglike:832; refs: dc3b6d42c5b44fd2981052644a0b31b4
- **41.80s | G6** Action trial ended: 0d31c2d46a78487ca0d2d0be01fb2e28; obs=gga-1:blarglike:836; refs: c2f2c4b07eac4233884f5f4ad1b46478
- **42.00s | G6** Action trial ended: 6b7c178706e5453d8bf1d6e8e30e8094; obs=gga-1:blarglike:840; refs: 0dba28459b5d44818f3fbd63a6edbe4c
- **42.20s | G6** Action trial ended: f317226c490f453a8462eb9389c022b5; obs=gga-1:blarglike:844; refs: 328ff798dc1643b1a39cf4d0ca0e8919
- **42.40s | G6** Action trial ended: cf71fceac1f24b70bb4ea911701323b7; obs=gga-1:blarglike:848; refs: 491c8314da3e45aa8ed3f5577838dfa7
- **42.60s | G6** Action trial ended: af00cf73d5fa4ea6ae3b10310694f029; obs=gga-1:blarglike:852; refs: 28f3271a432b4c1d9fa907eac456ced4
- **42.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:852; state="success"; refs: 167554363540411094c200b639ca611d
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:852; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: a8abadf8ce7a4435825afd1fdff9c57b
- **42.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: fc7839664d7242ac98e7bbb0905dc13f
- **42.80s | G6** Action trial ended: 0818054495ef419bb128bdf219bc92eb; obs=gga-1:blarglike:856; refs: ca7caf52c37d494e9d98d9dcef628019
- **42.80s | G2** Lifecycle success; obs=gga-1:blarglike:856; state="success"; refs: 198b0de3f512466189eb6de43f5bae6a
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:856; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 43.6s; refs: df440dac9a7c4609bff3dee5308c1a14, 52da10a704d84f468dbd37c192e6c390, 6b32a8617d994a08903b2c0a0dce9b9e, +2 trace refs
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2385796c99294b62a820463f2bc3192f
- **43.00s | G6** Action trial ended: 2c8f5025cdbe48b380dfc7927819c4fa; obs=gga-1:blarglike:860; refs: 50535f2888b44256b66856862dc1a62c
- **43.00s | G2** Lifecycle success; obs=gga-1:blarglike:860; state="success"; refs: 1ebba8492e764494a90865f5be712e5e
- **43.20s | G6** Action trial ended: d5850c1d35a54c84bc8dfa2a593da088; obs=gga-1:blarglike:864; refs: 9acc1deff170456db7368c8b0dea7f1e
- **43.20s | G2** Lifecycle success; obs=gga-1:blarglike:864; state="success"; repeated 3 times through 43.6s; refs: 9f6eedc6105e4029a7e6721f0c2d6a36, cf9ba5c3e4fd49b98db99282027b6bc9, 5ab15a689a62478d877536b2ae35796a
- **43.40s | G6** Action trial ended: 157ef474e1f741bdbde0504ed9fa4ea9; obs=gga-1:blarglike:868; refs: d306f428fce34e12b9b7346440cb0895
- **43.60s | G6** Action trial ended: 875fe203b34541fdad3585e7769a548b; obs=gga-1:blarglike:872; refs: 032521a93f964db8a5859fb00b3a27df
- **43.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:876; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 27 times through 49.0s; refs: 1249eebbd2044ddab96de7930c9e62a7, 9e18696f4da846a6b7b1ba98b806a818, c218a2267aa84dac9e09764b28ce2f83, +24 trace refs
- **43.80s | G6** Action trial ended: 93a04ec05ed344569684db71e1f8683e; obs=gga-1:blarglike:876; refs: bb81acbb4def4968b3d9ad85aec31436
- **43.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:876; state="uncertain"; refs: 45899d46bff84a1da073173ec7b4c402
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:876; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 49.0s; refs: 538413b650d4437eaaebb8e01cd6b688, 8954e0e7302743d2acd2c1f08857bd39, 9dcfdd34cc2243dbba3d54d7afa9d617, +24 trace refs
- **44.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d837333838c143d2bc8b0a589c63ad1b
- **44.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:880; state="uncertain"; refs: 107b954a9ae74516ba42b9365e6683a2
- **44.20s | G6** Action trial completed: 283df239c1e5455c92f211030cfceba3; obs=gga-1:blarglike:884; refs: 350b6a1fcdf747c299a091cfa5057f53
- **44.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:884; state="uncertain"; refs: c00abc74ad6e4a2798727ae27130661a
- **44.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:884; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dfee4740ea9649aba083d9f762078f72
- **44.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:888; state="uncertain"; refs: 634196064da04370bf1db61849489e5a
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: ca06d14c62254e7d918218855e0d01ae
- **44.60s | G6** Action trial completed: e166798d358a4d41968b55de6003b434; obs=gga-1:blarglike:892; refs: 6e8b11ec51d040e3aa8686ba36bba44f
- **44.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:892; state="uncertain"; refs: 3cb7b8ffe8714cf39eb26c746bd1e5e4
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 4fdbd691ee2d44d78e7125e4b09caf37
- **44.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:896; state="uncertain"; refs: ed02e82ea4b64f3497012d09231633db
- **44.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8458, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:896; player_track_id="cpu-provisional:gga-1:blarglike:8458"; player_identity_confidence=0.56; entities=[]; refs: a75072a27a8e4d4c8bb6974fe6448adf
- **45.00s | G6** Action trial completed: d58d5b3955cb4044bb32b787f429224a; obs=gga-1:blarglike:900; refs: 4ba792ca855944ceb131dbbe342f4dc1
- **45.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:900; state="uncertain"; repeated 9 times through 46.6s; refs: cdc164c01ff841bdb2d5750846c03a86, f73a75d5a7ba4e759a9d3701238a9f7b, e501ecc78db84f22b1aa3ac91ff0a9b3, +6 trace refs
- **45.40s | G6** Action trial completed: a16cc520443b4bf5a1a0ca9edf22f097; obs=gga-1:blarglike:908; refs: d7e5bb7be864484ebdb5ff7f6bbae734
- **45.40s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:888; refs: 34ac4af2df224a2f8704540d84620375
- **45.80s | G6** Action trial completed: fbf6e3cb5dfd40a29dc4d2c62beead34; obs=gga-1:blarglike:916; refs: 92878313884b43059607f4bf3aa55f94
- **46.20s | G6** Action trial completed: 1563133115a44a079b337adc903d205a; obs=gga-1:blarglike:924; refs: a2371325a79648e2be43acaf4eb7a8c4
- **46.60s | G6** Action trial completed: c4f2ee5c757b4414983544a13163ce4e; obs=gga-1:blarglike:932; refs: c53794888df0494599c8603f2ab8d1eb
- **46.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:936; state="active"; refs: cde631ee42b7426591866587bacef814
- **47.00s | G6** Action trial completed: 277ef897728e4badbf6262918d46c7c6; obs=gga-1:blarglike:940; refs: a9a0aef9aacd4d719c0efa4e43ad03ed
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 27eb587b5802429ab43059f8e1e87fe4
- **47.40s | G6** Action trial completed: 068c34377c124008b9908da9a90579a2; obs=gga-1:blarglike:948; refs: 28d88924b676448fa1f39b50f0be5d89
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 3d2c6548c15246fc9cbc98d836eb1d82
- **47.80s | G6** Action trial completed: 4579a70d96b64d83aac0829887f4a09c; obs=gga-1:blarglike:956; refs: 82b9548a311840629d58580155cb519e
- **48.20s | G6** Action trial completed: 11b4b7a2e45a40488bdedf43665025b4; obs=gga-1:blarglike:964; refs: 3236d67493cc4ecda4034e5fcea23f0e
- **48.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:968; repeated 2 times through 50.0s; refs: d7de995be8dc4fe4b8fa325aa4a88fc3, 6c3098a9595d47039952d86ddd56b299
- **48.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:968; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 248adb7f88784f358a4dd24bbce81491
- **48.46s | G2** Entity state changed: threat appeared; state="appeared"; refs: 271f6ac2bc384d69862e5e86c8415e48
- **48.46s | G2** Entity state changed: threat appeared; state="appeared"; refs: c72c172bb76c455c82437e95d2f194a4
- **48.46s | G2** Entity state changed: threat appeared; state="appeared"; refs: 9c1f1773a13b426cb3fb0bc6d5df2017
- **48.60s | G6** Action trial ended: 1f34aa08c92c4d5396d834ae9278684b; obs=gga-1:blarglike:972; refs: 894936b2392f467d936de8983f10545e
- **48.72s | G2** Entity state changed: threat moved; state="moved"; refs: c31ef8f25ee942aaa0ab3ef70773830c
- **48.72s | G2** Entity state changed: threat moved; state="moved"; refs: bcf6b6d0119e4644b7c2d541ec998a37
- **48.72s | G2** Entity state changed: threat missing; state="missing"; refs: c4d4fc2df2b64b7792217bae3678753a
- **48.80s | G6** Action trial ended: 1b643b2bac9440e9bd33231ab9539096; obs=gga-1:blarglike:976; refs: 5f8c9638cebf4120b8b732e372215860
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 26f7f1cc91bf4408b28218ed3faac809
- **49.00s | G2** Entity state changed: threat moved; state="moved"; refs: 5735f8217ded48c88f17f67e4aeca7a6
- **49.00s | G2** Entity state changed: threat moved; state="moved"; refs: 19e8d8809087471eb96e7f220b6e62ea
- **49.00s | G6** Action trial ended: 7d6194aa7b0442839512507b5b99566b; obs=gga-1:blarglike:980; refs: 4f16b90d85b84c309b8960467b4cc1a8
- **49.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:984; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 32 times through 55.4s; refs: f0cff419b84f4c59ae91dcfa221db0d5, e64b88cae9964fbdace22f5503643069, c1198c0e199e4772b0d302e6391d5783, +29 trace refs
- **49.20s | G6** Action trial ended: fb37eb10e72047308c6de6321a635860; obs=gga-1:blarglike:984; refs: 6ced1d2ad56c43b1a9ad4ef8b1899750
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:984; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 32 times through 55.4s; refs: 4dbbe1bb6a9049948b306dd79193eff3, 538676716e484b43923e86859822e426, f0888e061dbb45e78782d19521de22ff, +29 trace refs
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 668b89d70b3b42af8ef68b156577b83c
- **49.28s | G2** Entity state changed: threat moved; state="moved"; refs: 1fa6991cff9c4a0290f39b3ed5339339
- **49.28s | G2** Entity state changed: threat moved; state="moved"; refs: 3076413bd5f14e3aaa6751449c543744
- **49.28s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 34ebd105d24a4a61bccb793cfef102f2
- **49.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: c8b57abf5a084c50a07d8e9aa8cb25bf
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 4f09490874d74904a8c95fece86dea59
- **49.55s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 49.84472215594724s; refs: 8806bad99b8444ed9286c2504bff20d2, 69769ba946f2484da80d79c03885784e
- **49.55s | G2** Entity state changed: threat moved; state="moved"; refs: c9236b68eeed441188de7a85f984de3f
- **49.55s | G2** Entity state changed: threat missing; state="missing"; refs: d4070fe4ea094301ac4f4ea73d5fbd45
- **49.60s | G6** Action trial completed: 7c228c2278f2498b9e0c6c4e5ec259d1; obs=gga-1:blarglike:992; refs: 552874907b2144caab32e172f2945049
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 43144d4d34ec488bb9fd6fbde4f83cad
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 4356f30a3766448da829dbac0ea50352
- **49.84s | G2** Entity state changed: threat missing; state="missing"; refs: 6d3f375073164168a6867f0bb61994f2
- **50.00s | G6** Action trial completed: aaeb037dfa6341c0bf5b8741e43c7947; obs=gga-1:blarglike:1000; refs: eba0ecbe81be49b8a17b4e45307adc39
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 26656605a9b14e2db68908f48c76ff80
- **50.11s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 50.38152406003792s; refs: c27a561ca1474487ac2d0b21bfb46f65, 3b561888610f461d961cd4fc8da86b71
- **50.11s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: f1ba75b2cddb4c0ab9b931fad8721352
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a21d87a5fe9b4b699ad7a1a1ee8a844a
- **50.38s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 25782c9437864151a1e8c2b04a69ab1b
- **50.38s | G2** Entity state changed: threat moved; state="moved"; refs: 9cf942b8ffdb4768987bc6ba3d66ba03
- **50.40s | G6** Action trial completed: faa30caeb7784949b96d85faef7f2955; obs=gga-1:blarglike:1008; refs: 13866c0165fd4378968404fd850ef01c
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: b6f8d618c6364e2ab5d44e4ff21b3a14
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: db4893b7b00141ee8c4d38c967241a49
- **50.64s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 50.909808599972166s; refs: 09a9975d8cc14e299ee04977e820f632, f82323d32b2c4f11873ee76400175b31
- **50.64s | G2** Entity state changed: threat moved; state="moved"; refs: b5aeaa8c4a864332a03ec3c5783b7c3d
- **50.64s | G2** Entity state changed: threat missing; state="missing"; refs: 2fb4bc1102d34c9aaa50f21657946f17
- **50.80s | G6** Action trial completed: ad968ae338234289a0f4404b271b6f36; obs=gga-1:blarglike:1016; refs: 8eaa3fba1f6d45c08c4c723b291f6179
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4260d2299d8b4091a4efd3c37f50bf83
- **50.91s | G2** Entity state changed: threat moved; state="moved"; refs: e52aa3aa47594d71abfec219bd7c13af
- **50.91s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 228d36f2c5864fc0b71c0e07f5edade8
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 5d3ec5365d194127929e6ce63d9090b5
- **51.18s | G2** Entity state changed: threat missing; state="missing"; refs: 5500b04c8fd446df8f3b935119488f81
- **51.18s | G2** Entity state changed: threat missing; state="missing"; refs: 37de10d51ee8434fb7f532126ccb56c6
- **51.18s | G2** Entity state changed: threat missing; state="missing"; refs: c8722fe40f314a3c9b2d4f6d81077015
- **51.20s | G6** Action trial completed: 6c48c8028cd841bb99146d3f074645f1; obs=gga-1:blarglike:1024; refs: 04b8e09b8bfa4bcfbd73e57b3b3b7dd5
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 300fcb52409b4728a94506c917be9a93
- **51.45s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 4e237bfef62543bc8da59b16a5f09b5e
- **51.60s | G6** Action trial completed: f6383c1659a94acc8cc58810ef8e18c7; obs=gga-1:blarglike:1032; refs: cf91ef2b561d41228ae7fd3a65d599de
- **51.72s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: b5c0c5711ec0445c9aece0aa6cc4d3b7
- **51.72s | G2** Entity state changed: threat moved; state="moved"; refs: 09f31358255b47a5b08fd4dcc77a3199
- **51.72s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: dba54b2ccc484121be671aa5393f02ef
- **51.98s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 52.238176368991844s; refs: 5e2d60dedf1f4db6abf0327076c28948, 446d443d14584b6e9e08b239cb2d1f4a
- **51.98s | G2** Entity state changed: threat moved; state="moved"; refs: 29afb4afd76445e6ab08b48af68eb7dd
- **51.98s | G2** Entity state changed: threat missing; state="missing"; refs: b6bb39f132db4a26bf7bf10db92e4a48
- **52.00s | G6** Action trial completed: 85f6eb51a369453d8f4eca08a07e3c07; obs=gga-1:blarglike:1040; refs: 91f257f45d024ee9ac990ea9c05990a0
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 533d619a29ef442f93a1eca3ffba7562
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 51cc4bc4a46a47cda756619d91f2cfd9
- **52.24s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 744b35e492814b2ab452e91b10aa1fe9
- **52.24s | G2** Entity state changed: threat moved; state="moved"; refs: 4d8a3967827447d6a9782ab233834f38
- **52.40s | G6** Action trial completed: 403907b8c25b49e1904258873b69a4b0; obs=gga-1:blarglike:1048; refs: 73ca4a55e309442da698120425cc0590
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 52888e5e54c547daa98deb6b22a59e8a
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 0c7217dbc70c49009ee72f625c1e5864
- **52.80s | G6** Action trial completed: 306d98c9b2c843ed85ec69a2afb92e21; obs=gga-1:blarglike:1056; refs: 98dcc49d9c76407994842b0e61c09a71
- **52.80s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:1040; refs: f5cdabf1d87d4d2695e40fa58444d707
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 6979e6b37cdc4a9d833f1d4678244005
- **53.20s | G6** Action trial completed: 7ca7bd6106bc4be7931b3384c4dc184b; obs=gga-1:blarglike:1064; refs: f7faf356d598425b93d901e8c472b45b
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: b4c38b14cf6c49d7b5c4bbf2f1f444b6
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 4fc652d43cfd4482b6ae1295ab6661e1
- **53.60s | G6** Action trial completed: 8ffbc6c4cc464ad7a6877053ac9ee0ac; obs=gga-1:blarglike:1072; refs: 7b991a0474be40d38f9fa29efed29e70
- **53.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1072; repeated 2 times through 55.4s; refs: 613b08ea307e422490abdb352cf4ccea, 07a2253cc6254ca48f4a772298559e2a
- **53.80s | G6** Action trial ended: 19cdd2a51b5b4180a87c73a3d0e28523; obs=gga-1:blarglike:1076; refs: 546197ebccdf4a5f8ab91668d9a9b097
- **54.00s | G6** Action trial ended: e4ed9daf9b2949dfbf930e1ef67c7b4a; obs=gga-1:blarglike:1080; refs: 11afd03fce3c473eab16853384bea085
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: b561b6cb8a7647b2a0e246c8d6e98219
- **54.20s | G6** Action trial ended: 1d0218291c094734b4beaebc59f4c38e; obs=gga-1:blarglike:1084; refs: 8359d5aa8c5f434688acbeaffa4c5b32
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 82266edfc9474e20be1b7dd03d344fc4
- **54.40s | G6** Action trial ended: ea8bad27e0654ebb85c9d47be0787f41; obs=gga-1:blarglike:1088; refs: 078b0f0f5cdd403b836288fbf712b8b1
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 349b90357f2349f699da1685086b5ecd
- **54.60s | G6** Action trial ended: e5850e19d2294d07966ddcf3396cdda5; obs=gga-1:blarglike:1092; refs: f860fa93a4454b2888519a30b42ee73e
- **54.80s | G6** Action trial ended: 1c550cfb607242d8997239586739d064; obs=gga-1:blarglike:1096; refs: 8d7d99fe08f54100a6028088a7cb3a96
- **55.00s | G6** Action trial ended: 3d5989c98b0d47c5b56f25850faded6a; obs=gga-1:blarglike:1100; refs: abae2ee5ba0a4818ab459d5d0df0b37a
- **55.20s | G6** Action trial ended: 10a3c8277aa140e18b5e066eecd0ce93; obs=gga-1:blarglike:1104; refs: 53dd986771ed4ddea893bb3a6808e8cf
- **55.40s | G6** Action trial ended: ea20ae9deb91456c90dfae2c6c03e7d2; obs=gga-1:blarglike:1108; refs: fb42c41c87d946f8b3b6fa252e19c6c7
- **55.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1112; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 22 times through 59.8s; refs: 04c15ecd162d450bb67e2e0c6592a890, 075845105280484297211b7d1c49ce8a, 3b344c6661994dfdbdd6f02e6048b90c, +19 trace refs
- **55.60s | G6** Action trial ended: e01ede7195d54bd09686c13124d995f9; obs=gga-1:blarglike:1112; refs: d1a6a07b014b4bfb8f7bd5d15f8f9995
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1112; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 56.8s; refs: ac41a4ef8cf549a591bc74062cb8f7cd, 0118ec94e9644e6885df14ff9198187a, 7d6320e710074b97ae0b784401a8b52d, +4 trace refs
- **55.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 542352c8bc904e399b77061d525b21c5
- **55.80s | G6** Action trial ended: d8d023af3ec0428897c9e1f73f951a84; obs=gga-1:blarglike:1116; refs: 5714eba6d0034c0fb17af1c09f71cbb2
- **56.00s | G6** Action trial ended: 549db1eca55949f094fdf3587ff5be3b; obs=gga-1:blarglike:1120; refs: 740202f34f674eed9384d5cae40a3bd6
- **56.20s | G6** Action trial ended: 065152a20f23437eb00d7a78127ca372; obs=gga-1:blarglike:1124; refs: 64e07b68efea4be7adb372d6e0a61d0a
- **56.40s | G6** Action trial ended: ddbeec0978614002aac054c84b22b846; obs=gga-1:blarglike:1128; refs: 6b82762096554942bb9bc00284647962
- **56.60s | G6** Action trial ended: 0b107d2c0d7941bd91e02ecaa37a25c8; obs=gga-1:blarglike:1132; refs: b38e37f187d14c2f9a6e93538a77225f
- **56.80s | G6** Action trial ended: 6bfefeef14b54e429729908d8999666b; obs=gga-1:blarglike:1136; refs: 64fab33c1ec94acdab6878ebc6f7ed3d
- **57.00s | G6** Action trial ended: e5bd219eb7c247b98514b44f02586196; obs=gga-1:blarglike:1140; refs: 3c615d54e9434f4cb8d9045ada2782d2
- **57.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:1140; state="success"; refs: ffa246601cce4b1fbca64936c09bfa1a
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1140; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b079dd18f94a4fc7a6e6db696a64555f
- **57.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 82fc40adff5641a295627fc6b1f05c7a
- **57.20s | G6** Action trial ended: 1ea79f95d98145f095f268737f945aaf; obs=gga-1:blarglike:1144; refs: eb3732074ee94f91b0087d34e98b8378
- **57.20s | G2** Lifecycle success; obs=gga-1:blarglike:1144; state="success"; refs: 60b5b566ee83426199912829161ab232
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1144; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 58.0s; refs: 1998d96b372e42afb10838afcd71df05, 0218aae962ec444a8b0203a81e7a27dd, eb73b40b69f9411da3e40a36553bc5cc, +2 trace refs
- **57.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1a715f5846a44a36859823ab62920f96
- **57.40s | G6** Action trial ended: ba803d4e73f64afdba7203c3fa4ab51f; obs=gga-1:blarglike:1148; refs: d7f1ad26c5ce456b8f2421710a68f5dd
- **57.40s | G2** Lifecycle success; obs=gga-1:blarglike:1148; state="success"; refs: ea411028f4fc43b38538c741171e5ed3
- **57.60s | G6** Action trial ended: 3adf2af26881410495c915d28f0a98c3; obs=gga-1:blarglike:1152; refs: 9ad16201eca346548a49e1752c199b55
- **57.60s | G2** Lifecycle success; obs=gga-1:blarglike:1152; state="success"; repeated 3 times through 58.0s; refs: 8a68f65f9c36436b957fe4ac8079963b, 652d327d5e8a4b5aa543decedfa84304, ce3e910d28114a4883dc7487a8f55ec0
- **57.80s | G6** Action trial ended: a6ab504c2dd54b86b05d87486f506f32; obs=gga-1:blarglike:1156; refs: a4e7c494ee9c4d83a9ec485552fb1411
- **58.00s | G6** Action trial ended: c9f2f28d80314e11b0ded692294f64a4; obs=gga-1:blarglike:1160; refs: 74381caf5577474c8d81946a7c78fbcb
- **58.20s | G6** Action trial ended: c3d12e891de34c1cb913a22e82bb170c; obs=gga-1:blarglike:1164; refs: 8f748de49a9d48b5a827a1ff4243ec5e
- **58.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1164; state="uncertain"; refs: c5730e83257047bda053969699b7c4f4
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1164; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 59.8s; refs: be9822a5bfff41b8af4988ef4a2b45fc, 989d21679bb04ec0ad387236439e301d, d8a589aa94c9424aa6533fc230c7d01a, +6 trace refs
- **58.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 787019ea3c9f4cfdb364e52b249cf4e1
- **58.40s | G6** Action trial ended: 6c7a640c98c84c7f916d4ec0002d298f; obs=gga-1:blarglike:1168; refs: 6cc59f77ef6e4ed7b4c61cae468a46ee
- **58.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1168; state="uncertain"; refs: 5eb3274047f244fc97b0bb45399ed40e
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+53 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 492ace53e93041d2af65aa6602eafcb4
- **58.60s | G6** Action trial ended: 86dfdb00986f4ca1a300880a7809929b; obs=gga-1:blarglike:1172; refs: 8758223f4367459e84711f8b661b39b0
- **58.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1172; state="uncertain"; refs: 46acc0938bd24689a27f86fe1e750eb9
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=53 (+3 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=53; refs: dad943e6be9e4a1aba53a0de1115e470
- **58.80s | G6** Action trial ended: da7b2703bb084433a9ba9a76e33ddebb; obs=gga-1:blarglike:1176; refs: 7a426ad787f84d908832b73d4b6fba13
- **58.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1176; state="uncertain"; refs: 2b3fd439e53a4bbb96b7b798d7ecad14
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 9fbd9c57c8ae4bee9a5ccf27b39efd17
- **59.00s | G6** Action trial ended: 010ea03701e248bc819e8d13a50dd2d0; obs=gga-1:blarglike:1180; refs: 84a3f17381934b62b5e17d8e2be9d345
- **59.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1180; state="uncertain"; refs: bd665ac822fa459c8f11c1a70eeb982f
- **59.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1180; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: b642a6b75d314a71bf8c19258757127d
- **59.20s | G6** Action trial ended: 5d433c3bc7874d0a9ab6c1e367d0b092; obs=gga-1:blarglike:1184; refs: f36c6273976147e88eaaf36c01ac086c
- **59.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1184; state="uncertain"; refs: a9e8b95885cf45e6922a6d4532db3d27
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a9ac3de3945c464380f20183db65fba2
- **59.40s | G6** Action trial ended: 3498f96879d84263b7ae1cc3c1b3aa04; obs=gga-1:blarglike:1188; refs: 7a65162119e74b29831438759db49753
- **59.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1188; state="uncertain"; repeated 3 times through 59.8s; refs: c0103b8cc9c84061a55e74d6d605affd, 7099aec5a36840549810359de725a33d, 9dccd25c70874310bd4ea839aa83cdcf
- **59.60s | G6** Action trial ended: 88dc66d60f8b4edda502ca0a105e0ddb; obs=gga-1:blarglike:1192; refs: 66f03b6972b94b27929e98cdd6eaeeda
- **59.80s | G6** Action trial ended: c0c0a139cea7499f95b018bcef274cf5; obs=gga-1:blarglike:1196; refs: b7f498d4e48349bc804ed4855179f514
- **61.84s | G2** Entity state changed: threat appeared; state="appeared"; refs: 432a125a19a2433782efbe478d277b32
- **61.84s | G2** Entity state changed: threat missing; state="missing"; refs: beea1f65f1534b4da8a22c8a64db6943
- **61.84s | G2** Entity state changed: threat missing; state="missing"; refs: c37c3af9ce9e49979d759b94ace275c4
- **61.84s | G2** Entity state changed: threat missing; state="missing"; refs: 2fb5d5f372d8496faa6798defc696c33
- **62.12s | G2** Entity state changed: threat moved; state="moved"; refs: 7c9d04d229e54fe3aed508396de48c67
- **62.12s | G2** Entity state changed: threat appeared; state="appeared"; refs: a21f674b337e43b1a86be12e25ff7777
- **62.12s | G2** Entity state changed: threat appeared; state="appeared"; refs: a0f04cb900684638bb868e37089c058f
- **62.40s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 62.67239109694492s; refs: d6603f8c51c44afab91055f258357311, df39160b268c400e85bf4253f86ab99b
- **62.40s | G2** Entity state changed: threat moved; state="moved"; refs: 898bb4c882dd469b975deb4783092c94
- **62.40s | G2** Entity state changed: threat moved; state="moved"; refs: c65a99c2efff42b998a6a5dc90186bd2
- **62.67s | G2** Entity state changed: threat moved; state="moved"; refs: 33b96e15fe1445d486900965a824b853
- **62.67s | G2** Entity state changed: threat moved; state="moved"; refs: b4d93bd03b0d41f785887a329e42f151
- **62.95s | G2** Entity state changed: threat moved; state="moved"; refs: de5e679e7b734c4c829721b5b80f1bbe
- **62.95s | G2** Entity state changed: threat moved; state="moved"; refs: 1568fd1f04564bd69cea9325c8f33ef6
- **62.95s | G2** Entity state changed: threat moved; state="moved"; refs: 52d069aaf8074a68868a3e4ac2a6cf97
- **63.21s | G2** Entity state changed: threat moved; state="moved"; refs: 3fbe08b2e05346aa9d411bcfc544765d
- **63.21s | G2** Entity state changed: threat moved; state="moved"; refs: a7719525f72042f4bfc2207aeca89c8b
- **63.21s | G2** Entity state changed: threat moved; state="moved"; refs: a8e4bebfd6c040219ed6fa9a7d625f02
- **63.47s | G2** Entity state changed: threat moved; state="moved"; refs: 1fa9d1ee147a4a2b8fef4511d758c484
- **63.47s | G2** Entity state changed: threat moved; state="moved"; refs: 05c68711040e44928f6faa022a8e7877
- **63.47s | G2** Entity state changed: threat missing; state="missing"; refs: 9fd08e63dcbe49409a229ef9e0d04be6
- **63.75s | G2** Entity state changed: threat moved; state="moved"; refs: 8e2eab234ee04fb2854938add57231df
- **63.75s | G2** Entity state changed: threat moved; state="moved"; refs: 20b1a6ed7c8f4e5db36759945d94189c
- **64.02s | G2** Entity state changed: threat moved; state="moved"; refs: e17a90a67ca7441a842701518feb316d
- **64.02s | G2** Entity state changed: threat moved; state="moved"; refs: 5be51b245a0f4a348fc05aa0955488d7
- **64.02s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: d7d3b7d3bb8e4615b6b1711b639cacdd
- **64.30s | G2** Entity state changed: threat moved; state="moved"; refs: 524f0c61c1f4470eaa0f9877b8681182
- **64.30s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 64.55909233202692s; refs: 494a225990de416088fb274db938e064, 63887f1e40d74996bf742008d2f276c4
- **64.30s | G2** Entity state changed: threat moved; state="moved"; refs: 67bc868595924be58f1338dff3ae49ee
- **64.56s | G2** Entity state changed: threat moved; state="moved"; refs: 9484ed15795b4aaea99f180312ca636e
- **64.56s | G2** Entity state changed: threat missing; state="missing"; refs: 4edbeafa0b9e48a4baadf7c0a0184fda
- **64.83s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 91d0de1c236740f99269a6fce684f878
- **64.83s | G2** Entity state changed: threat moved; state="moved"; refs: 5710e485efd24175b5d491ac485753ae
- **64.83s | G2** Entity state changed: threat moved; state="moved"; refs: 6be0de7866e04ed5832218017702dd1b
- **65.09s | G2** Entity state changed: threat moved; state="moved"; refs: 71f530f5ceec4a1892455725df55bcd4
- **65.09s | G2** Entity state changed: threat moved; state="moved"; refs: e6c1f5b92d5943d893954d930efbe5ee
- **65.09s | G2** Entity state changed: threat missing; state="missing"; refs: 933d1baf74d14262a0da783eab0b0346
- **65.36s | G2** Entity state changed: threat moved; state="moved"; refs: d2c1d9ad728b4911b0c9f9fa7fd3fcce
- **65.36s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 65.62529096496291s; refs: 9f3221259a084dcaa1067ab6cd27999d, 7dcad464d16f40ce97c9ad834dcdf5c7
- **65.36s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 0e0b360605ea49e68d1aa53be7907e43
- **65.63s | G2** Entity state changed: threat missing; state="missing"; refs: 39ab36db97054801a3d52df6bbd2b05f
- **65.63s | G2** Entity state changed: threat missing; state="missing"; refs: 50b8d686ce424661b4b7e098d9f25a03
- **65.90s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 7f1075aec8544b2faf88b2d675c1330d
- **65.90s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 8e40f955791649bdbf314b1cf402d67d
- **65.90s | G2** Entity state changed: threat moved; state="moved"; refs: d1023d54717447ae9de5071e0b94651d
- **66.16s | G2** Entity state changed: threat moved; state="moved"; refs: d120538671f2464f95b0f569fab33112
- **66.16s | G2** Entity state changed: threat missing; state="missing"; refs: eea80ec985f74452bb42837acd3f05b3
- **66.16s | G2** Entity state changed: threat missing; state="missing"; refs: a9bea095e57d4f879dd73e3ff0d7e34c
- **66.44s | G2** Entity state changed: threat moved; state="moved"; refs: ae48a10548894da792ecb3117659d036
- **66.44s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 55536b050ae541c49e2f35c954eafe5a
- **66.72s | G2** Entity state changed: threat missing; state="missing"; refs: d9dcc96aa4c9466190eb76d070fa8d04
- **66.72s | G2** Entity state changed: threat missing; state="missing"; refs: 2707d1ae4c14405eb0ec728c8e56646c
- **66.98s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: b1fab66a1b514e0d8b1352c70eaf044a
- **66.98s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: caf20a0b791046e3ab54cc29080cc774
- **67.24s | G2** Entity state changed: threat moved; state="moved"; refs: d42e6b8f0713407f9a0e5100aacb2918
- **67.24s | G2** Entity state changed: threat appeared; state="appeared"; refs: 70141e38df6f42a1b9eedaa9a507a25d
- **67.24s | G2** Entity state changed: threat missing; state="missing"; refs: 3b721008466446ebb4d46ff4ff3cd1b6
- **67.51s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 67.7967401619535s; refs: d60a7cb6200a49e0bc39d9d7e0b17a67, cca8b5c4940440d4a548d7fed0d9ce39
- **67.51s | G2** Entity state changed: threat moved; state="moved"; refs: b44ac4e251d44140933da23716938f2f
- **67.51s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 2bba814fb9734ea9b5ba74d6a4221d71
- **67.80s | G2** Entity state changed: threat moved; state="moved"; refs: 8d44b3e8a75d45d292572ad6f6cc9408
- **67.80s | G2** Entity state changed: threat moved; state="moved"; refs: 6b400b8cbe274bd0b737ea4f5afc12f4
- **68.08s | G2** Entity state changed: threat moved; state="moved"; refs: 110883f97800416baf652fbd1eae1815
- **68.08s | G2** Entity state changed: threat moved; state="moved"; refs: 5f5ddc7e7a4346eb94ff07e4834aa505
- **68.08s | G2** Entity state changed: threat moved; state="moved"; refs: c8a7162b996c4de382eed7163ccb849c
- **68.34s | G2** Entity state changed: threat missing; state="missing"; refs: f3d803539531420396e17a8a64368bf5
- **68.34s | G2** Entity state changed: threat missing; state="missing"; refs: 2aa251bcbdc44a728394d00b8e77d25f
- **68.34s | G2** Entity state changed: threat missing; state="missing"; refs: 6b2c40dae7954c048e541b1bf246def9
- **68.61s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 3b9ac707b635448da059803fc53853cb
- **68.61s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: a9b90b81e506494085b33fc1a76ee7eb
- **68.61s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: cb89c207e3f74998913e5beea9b76173
- **68.89s | G2** Entity state changed: threat moved; state="moved"; refs: 501f28ae95f043b8ab2f3074209d5b25
- **68.89s | G2** Entity state changed: threat missing; state="missing"; refs: 59697e6b0cdf4571aca253dfc5faf9e2
- **68.89s | G2** Entity state changed: threat missing; state="missing"; refs: 306201b669c949029752034622c271a8
- **69.16s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 6f424c26e7b1433e9e7815061bd32d87
- **69.16s | G2** Entity state changed: threat moved; state="moved"; refs: 6f7b9009fe054a28bd3bb87f54e0901a
- **69.43s | G2** Entity state changed: threat moved; state="moved"; refs: b6f44d770da846739346479e45a6755c
- **69.43s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: c7acfdb8fa844f5cbb5086abe9c141af
- **69.43s | G2** Entity state changed: threat missing; state="missing"; refs: baf0985e0991400b9c0ef92f2044767f
- **69.69s | G2** Entity state changed: threat moved; state="moved"; refs: 51a6a83ba20d4d1dbe93ad1581a30631
- **69.69s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: eae7b4188d554cce9e4ecc076486a7c7
- **69.69s | G2** Entity state changed: threat moved; state="moved"; refs: 577ca2ff039c4e63ab5afcfa583f51ea
- **69.96s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 70.22353900002781s; refs: 1120ffe1390e4632a5692d72ea303c45, d8b574dc2c714320a2995038854fb0c5
- **69.96s | G2** Entity state changed: threat missing; state="missing"; refs: 14409689f876426990a2df38880ca7d0
- **69.96s | G2** Entity state changed: threat missing; state="missing"; refs: abf92025f9c545709610d6b4938a54fc
- **70.22s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 4b483397dab249c999265cb812f641cc
- **70.49s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: cdc443541ef34496bc5fd926a44d12aa
- **70.49s | G2** Entity state changed: threat moved; state="moved"; repeated 3 times through 71.0300868069753s; refs: 579ce986ac7742d28045115f3d588739, 6341c5a9da5e4b8b9798f2a6415b8078, 9558e60990bf41a49192fdf429062328
- **70.49s | G2** Entity state changed: threat missing; state="missing"; refs: 0c62e78069a74010b0edef3ef8c7cb4c
- **70.76s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 91a31b7b81764bd486e5ec55404c6654
- **70.76s | G2** Entity state changed: threat missing; state="missing"; refs: 6cf0f41d7a05439baf35c08599902a94
- **71.03s | G2** Entity state changed: threat moved; state="moved"; refs: 8f2326d58a0145f4a4c8b80db762dd81
- **71.03s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: a92110a7ec1b492eb794055fec30b2fc
- **71.30s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 71.56009548495058s; refs: 518fe338c7424049a45d40c2ca15e0a1, 0ba05ab97b964575a360b6870fee78f5
- **71.30s | G2** Entity state changed: threat moved; state="moved"; refs: 48f358cf99624fcfb814184ad4647810
- **71.30s | G2** Entity state changed: threat missing; state="missing"; refs: 91c64ce9beed45f6b3ea85c865200329
- **71.56s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 71.82815273699816s; refs: 1c20aea1feb740a4936c6a6a98fe4533, b1ef27d36ea54e6093cdb09133aebaae
- **71.56s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 77d9b98ee6ee4d99ae5846bf1d14426f
- **71.83s | G2** Entity state changed: threat moved; state="moved"; refs: f3e7c0d426b342119b0e6f649dac7e1b
- **79.52s | G4** Inputs released during interruption; refs: b2f1472b58de4c9e867a3f7d8a313a60

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 2 | 0 | 2 | 0 | 0 |
| blarglike | tactical_llm | 1 | 0 | 0 | 0 | 1 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | tactical_llm | unclear | inconclusive | 0.97 | unresolved | `ddf9ba6ed767464a88d80f9ba3ddc777` / `gga-1:blarglike:280` | action_screenshot_pair.pre_action and post_action are absent; missing reason: confirmed_execution_not_linked_to_decision. | ddf9ba6ed767464a88d80f9ba3ddc777, 30a5b09672044e30a3db217309299c52, e2cb4c6234874a2b86a53359b015810d |
| blarglike | cpu | unclear | ineffective | 0.84 | associated | `7a781db6b2d741c581636df4d9269bb8` / `gga-1:blarglike:464` | action_screenshot_pair.pre_action and post_action are absent; missing reason: confirmed_execution_not_linked_to_decision. | 7a781db6b2d741c581636df4d9269bb8, ade14141ae934ecf9336b0473bdc6f04, de90e93f44fa4fbd85d5bb69bc44ef91, f5fd8b6ecf7a4fdb91c7c6588a355b52 |
| blarglike | cpu | unclear | ineffective | 0.82 | associated | `71d0cc71b03e4838ac2db80d0c4d4de1` / `gga-1:blarglike:620` | action_screenshot_pair.pre_action and post_action are absent; missing reason: confirmed_execution_not_linked_to_decision. | 71d0cc71b03e4838ac2db80d0c4d4de1, 6d58675e5e2642e3b7fbc86217d424db, 56d7b14b29314a78b67fe86483f8d4bf, 873fc0a8556e4701ae38b1ea8a65e72b |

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
| F7-06 | Exclusive execution ownership | Partial | R-08 | PASS |
| F7-07 | Intended versus dispatched input consistency | Not applicable | F7-07 | NOT_APPLICABLE |
| F7-08 | Execution completion and cancellation | Partial | R-07 | PASS |
| F7-09 | Key and mouse release correctness | Partial | R-08 | PASS |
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
| M-02 | Response contract and schema validity | Partial | R-06 | WARNING |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Partial | R-06 | WARNING |
| M-05 | Inference latency and latency outliers | Covered | M-05 | PASS |
| M-06 | Context budget utilization | Unimplemented | — | — |
| M-07 | Redundant prompts, screenshots and history | Unimplemented | — | — |
| M-08 | Useful proposal generation relative to inference workload | Unimplemented | — | — |
| T-01 | Trace schema and required fields | Covered | T-01 | PASS |
| T-02 | Event ID uniqueness | Covered | T-02 | PASS |
| T-03 | Event sequence integrity | Covered | T-02 | PASS |
| T-04 | Timestamp consistency | Unimplemented | — | — |
| T-05 | Correlation ID and reference integrity | Unimplemented | — | — |
| T-06 | Request, proposal and execution lifecycle reconciliation | Covered | R-07 | PASS |
| T-07 | Trace drops, persistence errors and completeness | Partial | T-03 | PASS |
| T-08 | Consistency between traces and reported aggregate metrics | Partial | R-12 | PASS |
| B-01 | Benchmark configuration matches declared protocol | Covered | B-01 | PASS |
| B-02 | Game and episode coverage | Covered | B-02 | PASS |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `77.972s`; investigation duration this resume: `525.023s`; cumulative investigation duration: `525.024s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1235.901s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-01 | incomplete | incomplete | 185.349 | 200.0 |  |
| V889-03 | incomplete | incomplete | 162.256 | 200.0 |  |
| V887-04 | incomplete | incomplete | 101.534 | 200.0 |  |
| T-04 | incomplete | incomplete | 75.885 | 200.0 |  |
| V889-01 | deferred | None | N/A | N/A |  |
| V889-05 | deferred | None | N/A | N/A |  |

Codex reported 6 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


