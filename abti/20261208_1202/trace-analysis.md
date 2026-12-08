# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.18", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 23.47926702350378, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3cdfa7ebda3e47dbb0e4d9ed776c5636` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fe036a3a38a74887b0b101d83c43fb9a` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `00178cf554a142e09c5a2cc90b6a34a4` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dacebcb708b74f76b4ec8ae9c17d895d` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `441dec987b264395ac2b81d6022db33e` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `01eb88d343624132a8fe8221714883a1` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0782a05ebdfd4cda8998a117c0819381` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `63d33f5fa8284c8984c16be9243f8e57` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3ffc5c87b5fd4142b792662483f0c4ab` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1e75e9eddf7649d1a8dacd4a417e1e9a` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b96ce226a0254d82a167d12ff5731e0b` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `33fd9a54e0d046ecb202f63d9956d869` at `2.6s`.

### S-02 — Input-grounded player identity evidence: WARNING
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 0, "physical_input_events": 272, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a37ce640015d46d38ceb1922c65ee7d0` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9627342f43fb446cb052742d655a3161` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1fec06c8e1bb492fbce31922f57e9e19` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ef322022d843467b97d7ba9a118ce9a1` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0cc4275e3a9a462eb0153ae5efe2abd1` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a57e8123e0ce40249f2b9cae1dc6d28e` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a143f20f41fa4bf39df85c194a14a057` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e862a2a8529d4abb96a699e4c5fb666e` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e2436a2b6a8648348d4072e129805bc1` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7d7907ed8f5543bb8c55867d60801be7` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3a10d02082564eee9d94bbe19e29681d` at `3.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c69a2d68cef54a519e684546147b39ac` at `3.8s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1202_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.17"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5022, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [18.533890093909577, 8.7620564349927, 20.90986116800923]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 4, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2044, "prompt_tokens": 67934, "total_tokens": 69978}}, "bytes_written": 15980382, "dropped": 0, "dropped_essential": 0, "events": 4960, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00014567305333912373, "instrumentation_overhead_s": 0.7473301057470962, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.14815428166184574, "total_instrumentation_overhead_s": 0.7473301057470962, "trace_bytes": 15980382, "trace_writer": {"bytes_written": 15980382, "dropped": 0, "dropped_essential": 0, "events": 4960, "flush_complete": true, "flush_duration_s": 0.00014567305333912373, "instrumentation_overhead_s": 0.7473301057470962, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.14815428166184574, "total_instrumentation_overhead_s": 0.7473301057470962, "trace_bytes": 15980382, "write_errors": 0, "writer_busy_s": 0.45394239656161517, "writer_terminated": true, "written": 4960}, "write_errors": 0, "writer_busy_s": 0.45394239656161517, "writer_terminated": true, "written": 4960}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.077214, "p95_s": 0.0878, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.014094206956121446, "p95_s": 0.017472238978371024, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.11105, "p95_s": 0.1253, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `369eb2626e7e4ec68749a35d0ba9ddfe` at `80.49841841601301s`.

### T-04 — Tactical recommendation age and processing stages: WARNING
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is unavailable s; successful requests 0/29; stage samples 58.
Value: `{"recommendation_age_s": {}, "stage_latency_s": {"capture_to_arbitration_s": {}, "inference_s": {}, "preprocessing_s": {"count": 29, "mean": 0.01813047558294031, "p95": 0.02781057101674378}, "queue_s": {"count": 29, "mean": 0.024341208402645486, "p95": 0.03408448095433414}}, "submitted": 29, "successful": 0}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 0, "selected": 0, "visual_view_counts": {}}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 18.53389, "p95_s": 20.909861}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 18.83888057398144}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.2525252525252526, "lifecycle_s": 59.39999999999999, "observed_s": 15.000000000000004}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 3, "cues": 17, "unattributed": 3, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 18.83888057398144}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1202_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 18.578089489019476, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "late", "objective_request_delay_s": 0.014911870006471872, "provisional_before_first_decision": true, "request_id": "096e17fdbc6e40c7ac68eb3644c9eb34", "stage_timings_s": {"commit_s": 0.026744228904135525, "eligible_wait_s": 0.001462416024878621, "inference_s": 18.53389, "request_preparation_s": 0.00025766389444470406, "route_to_request_created_s": 0.0007477350300177932, "scheduling_s": 0.013647556072100997, "validation_s": 0.0007685230812057853}, "validated_objective_delay_s": 18.57655513798818}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261208_1202_r01_01_blarglike_blarglike/trace.jsonl` event `55a44a21ff0d43789940de3cce64cc0d` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 44, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_1202_r01_01_blarglike_blarglike", "guidance_event_id": "5476388245a4490c89e65324ae8eb3b1", "guidance_request_id": "096e17fdbc6e40c7ac68eb3644c9eb34", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1202_r01_01_blarglike_blarglike", "guidance_event_id": "0fb83aa1059342968ce20a382351eafb", "guidance_request_id": "096e17fdbc6e40c7ac68eb3644c9eb34", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1202_r01_01_blarglike_blarglike", "guidance_event_id": "b636328dd4f64217917bcba249e09ba5", "guidance_request_id": "096e17fdbc6e40c7ac68eb3644c9eb34", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1202_r01_01_blarglike_blarglike", "guidance_event_id": "5ab519f7fcaf4412bcbe1368119e1f85", "guidance_request_id": "096e17fdbc6e40c7ac68eb3644c9eb34", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1202_r01_01_blarglike_blarglike", "guidance_event_id": "63647289eb6a4c49b71cdccd2b59d188", "guidance_request_id": "096e17fdbc6e40c7ac68eb3644c9eb34", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5476388245a4490c89e65324ae8eb3b1` at `14.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0fb83aa1059342968ce20a382351eafb` at `14.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b636328dd4f64217917bcba249e09ba5` at `14.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5ab519f7fcaf4412bcbe1368119e1f85` at `14.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `63647289eb6a4c49b71cdccd2b59d188` at `15.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8a020ef85aa84c5eb2e504abb7d346ed` at `15.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `228aba9b46414e4584342c2902aa26cb` at `15.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ada7a984cb134bbf88247dcd211f2f12` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9bdec490e0fe4b708a3ee85e127ae831` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `918e208e05784020b10807a4cc6accb7` at `16.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3cf69c87768f4f3f80b60c32cdb58051` at `16.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c81749e8ab9a43b68e09d0853f692822` at `16.4s`.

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
Value: `{"context_reuses": 0, "events": 321, "malformed": 0, "scene_transitions": 0, "trial_events": 321}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 222.116 | 0.009083132386901385 / 0.011667378013953567 | 298 / 0 | 268 / 30 | 0 | 0 | 268 / 0 | 272 | 0.2358504958529546 / 0.25793692597653717 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 30 | 22.361 | 2.3910239805057967 / 2.5189421109389514 | 0 / 29 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 4 | 2.981 | 16.068602333333335 / 20.909861 | 3 / 0 | 1 / 0 | 0 | 0 | 1 / 1 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 4 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 272}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.009083132386901385 / 0.011667378013953567 | 298 / 0 | 268 / 30 | 268 / 0 | 272 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 30 | 2.3910239805057967 / 2.5189421109389514 | 0 / 29 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 4 | 16.068602333333335 / 20.909861 | 3 / 0 | 1 / 0 | 1 / 1 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 4 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/4 | 0.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 15 / 2 | 132 | 132 | 0.0 | 0 |
| 30.0–60.0 | 150 | 15 / 1 | 140 | 140 | 1.0 | 0 |
| 60.0–80.49864181492012 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `c7f1492ed1a14ba588dfaeb058bdf540` |
| 1.2 | 0 | 0 | 0.0 | 0 | `16335a7cf8bc480b8cd53222d7b566d7` |
| 2.2 | 1 | 1 | 0.0 | 1 | `0da6b087ea394f6184b44085ffba11ce` |
| 3.2 | 1 | 1 | 0.0 | 0 | `cb08a6d769234da3b660ae09717aba1f` |
| 4.2 | 1 | 1 | 0.0 | 0 | `fa3461c9d84d4b21bf4f050ed33b5e6c` |
| 5.2 | 1 | 1 | 0.0 | 0 | `b4464bd142da436d9e44756b16106934` |
| 6.2 | 1 | 1 | 0.0 | 0 | `36b3dcc9d9364f06850d57ac75da85d6` |
| 7.2 | 1 | 1 | 0.0 | 0 | `70a3508ffdaf4310aba5378d4a4b645c` |
| 8.2 | 1 | 1 | 0.0 | 0 | `fbeb2a531f9c4c03a2da9c0bc951efce` |
| 9.2 | 1 | 1 | 0.0 | 0 | `1b4384ca6d6a45dd917eb8e7f711ef3d` |
| 10.2 | 1 | 1 | 0.0 | 0 | `1af958b7fe95462d84a0a89b4e67f898` |
| 11.2 | 1 | 1 | 0.0 | 0 | `c516af7744584e66aea97c367ade537d` |
| 12.2 | 1 | 1 | 0.0 | 0 | `2347d599a2644293a1bbff57d725b520` |
| 13.2 | 1 | 1 | 0.0 | 0 | `5fc9b76040fe4fa39a029710a06d5004` |
| 14.2 | 0 | 1 | 0.0 | -1 | `4aac685484214ccca10b90abdbb524f1` |
| 15.2 | 0 | 1 | 0.0 | 0 | `77f2f0b96a574f6a9f19395e15fe7004` |
| 16.2 | 1 | 1 | 0.0 | 1 | `a56d511083ee404bbd960f35a0f530f6` |
| 17.2 | 1 | 1 | 0.0 | 0 | `72b0147c00e04c848eb141b69f43786a` |
| 18.2 | 1 | 1 | 0.0 | 0 | `88dc0a231bb7475eb39ebf6f6cab4740` |
| 19.2 | 1 | 1 | 0.0 | 0 | `42610d9a328840fea79adb9ed10c7caf` |
| 20.2 | 1 | 1 | 0.0 | 0 | `8dd857cb3ba54e8b8e18a782a19f3b8a` |
| 21.2 | 1 | 1 | 0.0 | 0 | `38ddf46af1b6464983548c816aec67aa` |
| 22.2 | 1 | 1 | 0.0 | 0 | `5ab8d9ef69174b69995e487f5aa29d73` |
| 23.2 | 1 | 1 | 0.0 | 0 | `42cd397f78e4451d857994a3f14f237e` |
| 24.2 | 1 | 1 | 0.0 | 0 | `93e7153574be4fe0a458701648ef269f` |
| 25.2 | 1 | 1 | 0.0 | 0 | `72e1b3272b5c4084a73f9e5cec78d288` |
| 26.2 | 1 | 1 | 0.0 | 0 | `5e8c27e5921b432cae72cc8bda405749` |
| 27.2 | 1 | 1 | 0.0 | 0 | `6aba6f1338514dec8647113a22029714` |
| 28.2 | 0 | 1 | 0.0 | -1 | `533468980b46402c810a2b96b29fdabc` |
| 29.2 | 0 | 1 | 0.0 | 0 | `70281bb3fd394884b087370cdc423200` |
| 30.2 | 1 | 1 | 0.0 | 1 | `cdbfcf0e1fa04858955d068e5b181452` |
| 31.2 | 1 | 1 | 0.0 | 0 | `59b8f713c7a141f9bf8dd6b9c68cdb24` |
| 32.2 | 1 | 1 | 0.0 | 0 | `b5b32fe510034702aaf81bcc1b1df47c` |
| 33.2 | 1 | 1 | 0.0 | 0 | `507bc6381fe54a719234598453f2cec3` |
| 34.2 | 1 | 1 | 0.0 | 0 | `0c16ba8444c349cfa50cc45c91bd589e` |
| 35.2 | 1 | 1 | 0.0 | 0 | `a787600db65c499aafb73ecd46d00501` |
| 36.2 | 1 | 1 | 0.0 | 0 | `68dc7d04f35d4b97af4ebcf03e577b7d` |
| 37.2 | 1 | 1 | 0.0 | 0 | `6356534ee1514707a09f3ade938f3f78` |
| 38.2 | 1 | 1 | 0.0 | 0 | `e7c15d141faa497d9c9baa0e55894446` |
| 39.2 | 1 | 1 | 0.0 | 0 | `26751f962c604dc4b0e294a3ccce0a8e` |
| 40.2 | 1 | 1 | 0.0 | 0 | `d3a6f1aa46984168b750a127064191c3` |
| 41.2 | 1 | 1 | 0.0 | 0 | `0fc7b97f120b434ca15540b11e6e2e76` |
| 42.2 | 1 | 1 | 0.0 | 0 | `6991710a1c8a40eb9724b150eacb5de2` |
| 43.2 | 0 | 1 | 0.0 | -1 | `b786d259f9324b1f930b12c4f73d1fea` |
| 44.2 | 1 | 1 | 0.0 | 1 | `bc7106ce5d6d45dda9d1fb40c9358d99` |
| 45.2 | 1 | 1 | 0.0 | 0 | `f4d25591407a402fb1700b67cff68d9b` |
| 46.2 | 1 | 1 | 0.0 | 0 | `e76234a74f9f4c0287c0ff3ff319eaac` |
| 47.2 | 1 | 1 | 0.0 | 0 | `26f6788eb7c34865b1a7fe372a98ecef` |
| 48.2 | 1 | 1 | 0.0 | 0 | `38b5ee188210400f99c4250da723d2e9` |
| 49.2 | 1 | 1 | 0.0 | 0 | `2b2f547751fd4071b956e1f61fabb31e` |
| 50.2 | 1 | 1 | 0.0 | 0 | `534f71e15f604d988ece4bb2f900e5c9` |
| 51.2 | 1 | 1 | 0.0 | 0 | `93b5b5d4b7274fb5a7b81a34ffb0b043` |
| 52.2 | 1 | 1 | 0.0 | 0 | `7b95836e440c4e87bf6d2513cd08c7d6` |
| 53.2 | 1 | 1 | 0.0 | 0 | `9295f272fb0c4e52ad54a8b08368e3ae` |
| 54.2 | 1 | 1 | 0.0 | 0 | `59bea0390e6540789d074485a1b749bb` |
| 55.2 | 1 | 1 | 0.0 | 0 | `2548ef3dd2f14583b9d2712bc42f0736` |
| 56.2 | 1 | 1 | 0.0 | 0 | `574fb03986b54bfc92f59551a0eeb466` |
| 57.2 | 0 | 1 | 0.0 | -1 | `746864f656b443e4bfc83a68fc321ec0` |
| 58.2 | 1 | 1 | 0.0 | 1 | `d5494d10dc4541519dbe83f9451e58b0` |
| 59.2 | 1 | 1 | 0.0 | 0 | `2d9eae385cc040c2b0d2c35752919f3b` |
| 60.0 | 1 | 1 | 0.0 | 0 | `389f0fc0ff4f488cb77c72814a80f9f0` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | a6bb4504090b46b3900c45d54e447347, c1d13a064c8f476084e0443da4dd2bd5, f341661ebb10478495ec1d61f47cc5d6, d8622e1525b54de6bcbe9d36dec3913c / action:0d44223ff9a2d01f | 9a2b75e3a5d949099e270142289f32c4, d8bbc74860674b008685e18b2fb6a66e, f68263403d2142dfbbcd897e92658321, 9ac777ebae844e4fa425b31fd4a67a4d, 0760f100dd6041ebb3268b80710e1725, ef7d8f1054da402da405b127f94d8c35, e074032143e94bc5aea229087cbc5475, 507af937c50b42ada36ec30c68f8d7af, ebe1a15f5118485cba64adf8a09353e1 |
| repeated_stagnation | ineffective | 0.9 | 36481cb673df4100bb7b4ef90aca79e3, 995504af929e475d81b6314a2faf559e, af32f6e982c4436e821e9ce831e23265, 01c893d250b945a6b0ed225ec36b5e5f, f2435e9456724e6d96f6e2c9156aa19f / action:2ddac5e22c8f2383 | e30dbdcadd3b45c9b98ea4dcbdc5ff62, 774383ff9c3446a5ae876d33a37c988f, 7a9c0c7c659a4db2a3ef0a3ba5ad408d, 9588f10233ee4c0fac725230880adeac, c0b9a27c13f041958c53f58c6c8df036, 3e17ff6668e04b8d8bd870504021ee09, e747dc54e58846939c9b062dfcc93c5c, 3fa0b7b475474675b4ee535935c544af, caecb6c493784f368c2c49df0b429176 |
| repeated_stagnation | ineffective | 0.9 | 36481cb673df4100bb7b4ef90aca79e3, 995504af929e475d81b6314a2faf559e, af32f6e982c4436e821e9ce831e23265, 01c893d250b945a6b0ed225ec36b5e5f, f2435e9456724e6d96f6e2c9156aa19f / action:2ddac5e22c8f2383 | 88a475ff7525432eaf7d7c12644ff5f0, 774383ff9c3446a5ae876d33a37c988f, 7a9c0c7c659a4db2a3ef0a3ba5ad408d, 9588f10233ee4c0fac725230880adeac, c0b9a27c13f041958c53f58c6c8df036, 3e17ff6668e04b8d8bd870504021ee09, e747dc54e58846939c9b062dfcc93c5c, 3fa0b7b475474675b4ee535935c544af, caecb6c493784f368c2c49df0b429176 |
| repeated_stagnation | ineffective | 0.9 | 01c893d250b945a6b0ed225ec36b5e5f, f2435e9456724e6d96f6e2c9156aa19f, f396eeea71f44618ad69371e525b4a89, 7a9e732655a74a2b8f494e9655f95430, c6e11af3082b4adfa9c5e6bedbe52c0d / action:2ddac5e22c8f2383, action:0d44223ff9a2d01f | d4f35a28db174c3181804740d9781bb5, 3fa0b7b475474675b4ee535935c544af, caecb6c493784f368c2c49df0b429176, 87ef735796f247e682df2067c2c8f672, 908c09ba15cf46e78cc569177dfed473, ee20fc09d6de4ddbb73283e33e7875e1, d49bfb02301442e1b08fe79bb8d5d868, 8417730ce0d545f384098fabd1533a49, c944912d6c194cd7afb34642c3c55283 |
| repeated_stagnation | ineffective | 0.9 | 01c893d250b945a6b0ed225ec36b5e5f, f2435e9456724e6d96f6e2c9156aa19f, f396eeea71f44618ad69371e525b4a89, 7a9e732655a74a2b8f494e9655f95430, c6e11af3082b4adfa9c5e6bedbe52c0d / action:2ddac5e22c8f2383, action:0d44223ff9a2d01f | ee04bb6be3a9465f82a332c10e06bf10, 3fa0b7b475474675b4ee535935c544af, caecb6c493784f368c2c49df0b429176, 87ef735796f247e682df2067c2c8f672, 908c09ba15cf46e78cc569177dfed473, ee20fc09d6de4ddbb73283e33e7875e1, d49bfb02301442e1b08fe79bb8d5d868, 8417730ce0d545f384098fabd1533a49, c944912d6c194cd7afb34642c3c55283 |

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | 369eb2626e7e4ec68749a35d0ba9ddfe |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** insufficient_outcome_evidence=4

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 0 | 0 | 0 | 0 | objective_model_unavailable=1, another_strategic_request_selected=2 | 0 / 0 | 0 | 0 / 0 | 0 | indicator_discovery_or_registration | no_indicator_definition_proposed=1 | 848cd4379b244886bbb5dc9e8a393aad, 28dfe21fb27e4101aa7517daf1a2ee17, e1880ca922664fd78f38fa92b1527c6a, 641ae0dbab264a2bafcdaafdddf86f95, 361763b7f6414b378cef42864d0e72bc |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 192 | 6 | 76 | available (110) | no_positive_active_gameplay_evidence=106, two_frame_activity_or_title_transition_confirmation_not_reached=106, no_confirmed_post_dispatch_gameplay_input_interval=101, feature_frame_not_fresh_valid_or_same_episode_scene=79, current_terminal_loading_or_overlay_evidence_blocks_active=10 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1202_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: b91b008ddccd4247831fce7a1bc8b5b6
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 8 times through 1.8s; refs: 7efd73177dd2434286770e52c0386862, 1a9456ff140e4fabb4201ec51ab2a5bf, 767ebd0586a14dff9cdcd4b5cc2031d6, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 38f91bb252e44b6dae31850a731d22b8
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 37.6s; refs: 848cd4379b244886bbb5dc9e8a393aad, e1880ca922664fd78f38fa92b1527c6a, 641ae0dbab264a2bafcdaafdddf86f95, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 0ee351d8264742958cc739a62f12b9f5
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 3cdfa7ebda3e47dbb0e4d9ed776c5636
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: a37ce640015d46d38ceb1922c65ee7d0
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 65706e3ca9bb4f0a957faab451cd1a1e
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 5 times through 1.4s; refs: 898dda6104ce40ef9d8810ba0b63d880, b2fad00480e5487a9a84fa3993ed99ae, eebb8625b1944174b6566c499967a5a4, +2 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 827394d1d9f74128a2eaa6f5e0ea7396, f31b6702d5d34c5489c606175e245a8c, 6b06499444a645d28a70afa22969d768, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fe036a3a38a74887b0b101d83c43fb9a
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.22; entities=[]; refs: dacebcb708b74f76b4ec8ae9c17d895d
- **1.20s | G6** Action trial ended: f092b18d9ebd45888f4717451bb560e3; obs=gga-1:blarglike:24; refs: 1e360db2944b488fb646b4aea1682320
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: c12673a9a6ba47b2af5d70401db2ab70
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: db9a1436bc83429cb8d847a24dc6bd30, fbb756c2b6654719a09b00ba49096893
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9627342f43fb446cb052742d655a3161
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 8426adc9bb1b491bbfc3f7ea0237a9ca
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:230, identity=0.13, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:230"; player_identity_confidence=0.13; entities=[]; refs: 63d33f5fa8284c8984c16be9243f8e57
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 2.2s; refs: 2fe5df5d947f4bc5b52b8c169b519221, f14759f180f34f70b706afbb56a3f10b
- **2.00s | G6** Action trial completed: 008d4a65a39c4f5fbfeacc573502f9e0; obs=gga-1:blarglike:40; refs: f68263403d2142dfbbcd897e92658321
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 18 times through 5.4s; refs: af023952c72a43c2acfaee255fa7504c, 88d2b108a2ed47b48253260ad6d1df1e, cb4bd31f335b47fea9ff72e299ad9736, +15 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: d748d667db1b4daaba0ce0bf17fe537f, b13a0c91fbf64cd2b1cf771ea6f30419
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:390, identity=0.13, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:390"; player_identity_confidence=0.13; entities=[]; refs: 3ffc5c87b5fd4142b792662483f0c4ab
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: ef322022d843467b97d7ba9a118ce9a1
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:390, identity=0.13, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:390"; player_identity_confidence=0.13; entities=[]; refs: 1e75e9eddf7649d1a8dacd4a417e1e9a
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 2.6s; refs: 98f7a85aca304faba4f33e6e6ca17c30, 4668129038a740728eaf54aad5867507
- **2.40s | G6** Action trial completed: d2092d22231d4da39c8feb754f8d5967; obs=gga-1:blarglike:48; refs: a91d60020e8b4db1b7c2c77909c44db4
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 1f2af3695e86419f8374b1ecae3f9dd1, 2a7660ebd29040f29d4e4ef802d0196b
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:390, identity=0.13, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:390"; player_identity_confidence=0.13; entities=[]; refs: b96ce226a0254d82a167d12ff5731e0b
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: a57e8123e0ce40249f2b9cae1dc6d28e
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.36; entities=[]; refs: 33fd9a54e0d046ecb202f63d9956d869
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 3.0s; refs: d4c646196a114d17904df23af539cdb6, 8eecfde52d1e4d2e8106f770aae79e61
- **2.80s | G6** Action trial completed: 7cf47647ed0a44fd81dcaf10a8b4fc75; obs=gga-1:blarglike:56; refs: 2761430a0bef4255955bc2b2feb9a936
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 7.4s; refs: 63a190ae86db41fca9d9e0d24be8f520, 44e10d65f4894891b778bb469cf6c6d4, 76dcfb0b509e4ce49d7431830e347c8e, +21 trace refs
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e862a2a8529d4abb96a699e4c5fb666e
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 22 times through 7.4s; refs: 3015e85c04aa4ab88108852923bd2432, 6f6afeff324149b491460a50a5135ceb, f5804d3db9404c398e6fd4699177de79, +19 trace refs
- **3.20s | G6** Action trial completed: 01870544f6a94adb83f749759f3a1c24; obs=gga-1:blarglike:64; refs: 58f0c1e9b34749a6bb41ef1c0c3f2deb
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.54; entities=[]; refs: 9f59b99714d343ff8bd2e35d1909d702
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.44; entities=[]; refs: fc829f1f1c78464187398e375a0c284b
- **3.60s | G6** Action trial completed: 45e967aabf5e40b4aa18ecb6325a4449; obs=gga-1:blarglike:72; refs: 4be9b08216c141199cd1cec0066b524d
- **4.00s | G6** Action trial completed: 50473b560abe42c39640f38adf85d4de; obs=gga-1:blarglike:80; refs: 4e6a1a2439cd4dad99de95aea8589f1a
- **4.40s | G6** Action trial completed: 6118eed66bfd41659b8de519d10b344e; obs=gga-1:blarglike:88; refs: 57eff6b01c5e413992ec4d419b8d3b9e
- **4.80s | G6** Action trial completed: af1001e727fd40f29bf4dcb4785bbb08; obs=gga-1:blarglike:96; refs: a81fe4e269bd4c30aea9252225a4dd79
- **5.20s | G6** Action trial completed: 722bc6e600044a9987a99ec8bcb5d338; obs=gga-1:blarglike:104; refs: e0fbf9ddcefe401d947a271bfae7638e
- **5.60s | G6** Action trial completed: 579c4469b12846acbacf684530c5388f; obs=gga-1:blarglike:112; refs: 308eb0c8c6f3463ab6cd805b7ffad3f4
- **5.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:112; state="active"; refs: fb1b0b25dc334fa59e98b121a00704c9
- **5.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1d572408f9b045ad88a83b6772e18614
- **6.00s | G6** Action trial completed: b0065a5e2a1044a1b7442d0c8e88cc7a; obs=gga-1:blarglike:120; refs: 75dfb0d75d304d5d83308813a7ddc94a
- **6.40s | G6** Action trial completed: acda0a77967a4270bbdfbc3293199ecf; obs=gga-1:blarglike:128; refs: e30198e82ef243cbb0154237ec7de3eb
- **6.80s | G6** Action trial completed: 57d993b844e74ef2a17cbc740e458061; obs=gga-1:blarglike:136; refs: 0d988d1d00a4412bb44364fccfbb565a
- **7.20s | G6** Action trial completed: bbe1061339b7445aa10d1b799041de19; obs=gga-1:blarglike:144; refs: 4dff2fe7903f44e1809d1ed5e27f28e9
- **7.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:148; repeated 2 times through 9.0s; refs: a33f2bd80b734ffc98d59b5e9f57861f, 65e7ae68cff94929973d98a1dc340677
- **7.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:152; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 24 times through 12.2s; refs: ec305d95754d4ad5b8ed4a0c765c25ae, 9edce7f689364e779152709e9833a803, 87062b75872144eda225a40a0853b9cf, +21 trace refs
- **7.60s | G6** Action trial ended: 70fa8d828e9947afb32112bc825faa7b; obs=gga-1:blarglike:152; refs: 34750225a4974134a1447a0778257c0b
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:152; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 12.2s; refs: 107b07cceb9a4be6b1f54a8fb43eac8e, 171d580547ed410cb8092d5a2aaa4c6d, fd59507c3f9e4e31ba2543869c079714, +21 trace refs
- **7.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: f0e5a8464bba48a5bd072ccef1767bce
- **8.00s | G6** Action trial completed: 30995525eb994983b0d2121e66b77cee; obs=gga-1:blarglike:160; refs: 20f21d64a1b94025aa4815e766009b42
- **8.40s | G6** Action trial completed: d39d25fc2e88420d8f034fe32a6f4bc5; obs=gga-1:blarglike:168; refs: 1930b9dc3bc8402b826134044e435ca9
- **8.80s | G6** Action trial completed: f676393ea790452ab2f219c4b52b4486; obs=gga-1:blarglike:176; refs: 7fe8f6207b2b4ba5994d5e7bc12a79f3
- **9.20s | G6** Action trial completed: 01caaef1630c44b5abf22cfb26f00365; obs=gga-1:blarglike:184; refs: e369c35434894d889fcf164e586c51b0
- **9.60s | G6** Action trial completed: 2b6f0f2f17c14185a81d692c1e6e84d8; obs=gga-1:blarglike:192; refs: cf39a9a447484dc9938e7b530f722053
- **9.83s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:152; repeated 262 times through 79.50529664498754s; refs: fd3c3a1687924b7599cd0c4fae956576, f6d9025c1dfa43dc82bc5b79196bbacf, c3c9eee0bac5478980fa47ad7c146bad, +259 trace refs
- **10.00s | G6** Action trial completed: 83642dc2a4ab42c69a6c16ee67455826; obs=gga-1:blarglike:200; refs: fd68dcfbd31c4f5f9486887e7c8e4f9b
- **10.40s | G6** Action trial completed: d663b44337c64e5099e05b768f04f168; obs=gga-1:blarglike:208; refs: 6a6780db27a642c5b7b2988c879f0f20
- **10.60s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:212; repeated 4 times through 51.4s; refs: aeb8c49651f142e6901c0554ae557cf6, 11b7f467cde14a2196cd328dc802d3f4, 6c96a22bd5434f34bb351499e2bc6085, +1 trace refs
- **10.80s | G6** Action trial completed: 75ae931868f1427b8bef3f92af2cb45b; obs=gga-1:blarglike:216; refs: 35f9dc69276544b59a7c1221ec308ccb
- **11.20s | G6** Action trial completed: e0970bc1b25946a6b0c21adbca21d1a5; obs=gga-1:blarglike:224; refs: a166e66ef51f472e9b08a2398f38661d
- **11.60s | G6** Action trial completed: b5615e9191e949fcbec59cdbd6faec93; obs=gga-1:blarglike:232; refs: 5b4715c0a4e64155bc108f974775a5e9
- **12.00s | G6** Action trial completed: b2c7279b0c2d43978a523b7213c97e12; obs=gga-1:blarglike:240; refs: 6a123292f5114027bbc43f9f8c502a6a
- **12.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:244; refs: 50d2621ae8c849ea87541f7df7225796
- **12.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:248; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 9 times through 14.0s; refs: f14e089e41404786ba5668d593581949, bdf3248980654b89b7b1b7fd6f56cb44, e66a4e17c41446e2858072c4f37e111d, +6 trace refs
- **12.40s | G6** Action trial ended: 3aed8a0bfaa84cd89f6f8bb84271af0c; obs=gga-1:blarglike:248; refs: 3115b35f6d074a1297e945bb4e172508
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:248; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 13.6s; refs: 16c9bce1f493464a8b7d4d7668c7c0c2, 238439a3382e499580a8b15cd52f56e2, 1f0de5b4ec7b419a8e2ca7e59419f713, +4 trace refs
- **12.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 1b7cadfeaf3c4c13bdbe19943440e1be
- **12.80s | G6** Action trial completed: e32215c0c0ef4a21bcb739a929fb2cab; obs=gga-1:blarglike:256; refs: 8de3f0449bc848b7b2f7b3ebbf3b8ce1
- **13.20s | G6** Action trial completed: 3aeebb8f0ced48dcbf39ff4a115434fc; obs=gga-1:blarglike:264; refs: 0098a7f8bbd044509cb3c88278439683
- **13.60s | G6** Action trial completed: e1f76f2e75354cb59888478a558523ed; obs=gga-1:blarglike:272; refs: 343727719e1048a59dd314b27cd03899
- **13.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:276; state="success"; refs: 0ca3ce99980240c6a02e28e4c4402226
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b391e488ec6a4f19af1c78b051e5d2ca
- **14.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 1d0d0e77475c4548983810516b0fe9b8
- **14.00s | G6** Action trial completed: 473ae6ae393248f680493f4941b994b9; obs=gga-1:blarglike:280; refs: cb84826fedfe409bb2b291f01be26bc2
- **14.00s | G2** Lifecycle success; obs=gga-1:blarglike:280; state="success"; refs: e1be5fddd7bd40b4ab9a4614ce126bcd
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 14.8s; refs: fadbaeae6f7842039970ea805ba0c44c, e406a7a87dc14b699d0832095de70379, cb362c0f9a1a4d9b91dd09ed3b12ce48, +2 trace refs
- **14.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:284; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=0.2"; visual=unclear; repeated 28 times through 19.6s; refs: 91c653c681d245ccb4fe930698c9a3bc, a0fe971de3294540869068c223d7a991, faf06596b4c249d7a0830e819c5832ac, +25 trace refs
- **14.20s | G6** Action trial ended: 99938039c72d4ff0a732a56e21443d55; obs=gga-1:blarglike:284; refs: 75c85c04930b4414b5b2a82cfefd9fe2
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: 6afae5f44ac84e6d9f99027895d9f8fd
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; repeated 3 times through 14.8s; refs: 090793c91f1846929c68cd00c63ab3c5, df7140d7e250468381f29f59f632195b, b729e257074c489fb4ef6303fcc9b23f
- **15.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: 7df7968809fc4b86a0bb195b58620cd4
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:300; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 19.6s; refs: 083545b3471f4e10bce2cdc59fb570e8, 95775d94e17f4cd7828065a210c108f8, 2c232eb44f3c450c97d1562ce09594e8, +21 trace refs
- **15.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b475e590676941d49aa051c92b9a5560
- **15.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: c79ce6a3546344fca992ebf4a0fa2c32
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+55 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 148372dd97a3401f9a806aba21c7515a
- **15.40s | G6** Action trial completed: 923688ec318843b4a87c1f119f3ca650; obs=gga-1:blarglike:308; refs: 0760f100dd6041ebb3268b80710e1725
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 5c81b1f781a04bf6b8baf86fe390beae
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=55 (+3 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=55; refs: b36ef95f10f7451a9873c573bd215057
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 7e5e1904e8eb4bf4bc7263455285bf2e
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 1c015d87c6ab46519268221ad480d09e
- **15.80s | G6** Action trial completed: 6d47bf2386ce4aa29223e04c6fae4245; obs=gga-1:blarglike:316; refs: e074032143e94bc5aea229087cbc5475
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 9b32816f87ce41c7a4a7d0a67ebd0006
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 133d3e8751c84261b80e99e8512b789b
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: e9617b3d28a242f696276d4ae2dcd959
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3919, identity=0.27, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:3919"; player_identity_confidence=0.27; entities=[]; refs: 85437f0daf9a430e8b9ce7b73e59303c
- **16.20s | G6** Action trial completed: 3764ae0592564fc089dff3cbcd999ebd; obs=gga-1:blarglike:324; refs: ebe1a15f5118485cba64adf8a09353e1
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; repeated 9 times through 17.8s; refs: a5daa32c860d497aaad7df60747d8cd6, 3c4b695ac8fe4594aa71d0f6f764dd62, 78e1d0afe16f4650af54d40f29f36ac5, +6 trace refs
- **16.60s | G6** Action trial completed: 7fa8c96632594373ba157cfdcfe605a7; obs=gga-1:blarglike:332; refs: fcc9893e136e44a6b5bb61bc5084a94e
- **17.00s | G6** Action trial completed: 079ef2c9889545daabec0a899d40c599; obs=gga-1:blarglike:340; refs: d292748905c54c97ab523c642beb6098
- **17.40s | G6** Action trial completed: ce04e6aeea6c46adb96b1b00dde65b50; obs=gga-1:blarglike:348; refs: 5e9fd9b081e1499c8b7ed5d8496a5d40
- **17.80s | G6** Action trial completed: be2f817edeaa415983157416c24597d1; obs=gga-1:blarglike:356; refs: a36dba905fb04da3b1be52048eae3b58
- **18.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:360; state="active"; refs: 131be5b7f6cf492a9541c73ae0fe3cab
- **18.20s | G6** Action trial completed: be578927fb464c67b31077bc27790707; obs=gga-1:blarglike:364; refs: 7e64f0a43d92451bb7b604d4682e4edc
- **18.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:368; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1ef1d33d7f924adb8d716291a10bfb58
- **18.60s | G6** Action trial completed: 3f6181e89945420e812c9f5a019b74eb; obs=gga-1:blarglike:372; refs: 69d89c6c1f36406bb361b3a0a410bd56
- **18.84s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, collect nutrients from flowers and batteries, and reach the stairs down before battery runs out.', 'source': 'documented', 'e; obs=gga-1:blarglike:8; reason="The informative screenshot is still the title screen; first begin play to inspect navigable dungeon state."; refs: ccc487c5f12240d48f94dc21a55355b1
- **18.84s | G1** Objective validated: Traverse the turn-based dungeon, collect nutrients from flowers and batteries, and reach the stairs down before battery runs out.; obs=gga-1:blarglike:8; refs: 55a44a21ff0d43789940de3cce64cc0d
- **19.00s | G6** Action trial completed: 434251cba9d043d7936b55d6f29ce063; obs=gga-1:blarglike:380; refs: b1e19ce0a1c740ccbf601530e4df55bb
- **19.40s | G6** Action trial completed: 7acf4b4334ce4086b9196777b247514d; obs=gga-1:blarglike:388; refs: 3f0670463198460e86553c86ed6b7d3c
- **19.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:392; repeated 2 times through 21.2s; refs: 6d1ada0697c749ec828f30f8790df6a3, f9e73f7bc4224c9d98d83746301b862d
- **19.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:396; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 16 times through 22.8s; refs: f32ffffd0416493aa44976b42955179c, ac7250a77e0c440fba8f93d27c794641, e6235bce9fdd42dbab3220f3ba04a394, +13 trace refs
- **19.80s | G6** Action trial ended: 7e903d8adc7a4e14b7b665be2d73ce72; obs=gga-1:blarglike:396; refs: 95bf2fadc6fb4f608c44c31e32d7d7ba
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:396; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 34 times through 26.4s; refs: 67a80b2e55cb434bba986a8df535bb33, 6d611947a4d8453a8509ba55e9e42e27, 9751ecbf5fc148e49e070c4c4641f3e0, +31 trace refs
- **20.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 4b37c8fc0b6c4f2db74bed97ba606966
- **20.20s | G6** Action trial completed: 3aae1ee251424fffbd1ef573aa6ec79f; obs=gga-1:blarglike:404; refs: 23181a8be9e048e58c2a326a012b83ae
- **20.60s | G6** Action trial completed: 1d34c495fddc48b7ba9cedd8e2979e07; obs=gga-1:blarglike:412; refs: e0211778c69e44c783489fefa664dbdc
- **21.00s | G6** Action trial completed: 5d89b0bb8a744da89869ae592d8cea9d; obs=gga-1:blarglike:420; refs: ba7aa599ea3c4e7badc30d5a9f84d075
- **21.40s | G6** Action trial completed: e023fc48d6a0448dab9fd39228a3b8ea; obs=gga-1:blarglike:428; refs: e383bbf3c99d4e2ebec4e3317bbb1d8e
- **21.80s | G6** Action trial completed: f28af39fd98249bbbeaaff651410bae4; obs=gga-1:blarglike:436; refs: 0ed259c55d2c4a6dbc660a000aa987c2
- **22.20s | G6** Action trial completed: 7ca10295e06743dbbd59509153fd6d65; obs=gga-1:blarglike:444; refs: f22f7743e2c94d138192bb6d0c650341
- **22.60s | G6** Action trial completed: 687cb19ee29a4b879b164b7ab4fbcbe9; obs=gga-1:blarglike:452; refs: 5fc0700f458841308d229a7264f2a873
- **23.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:460; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 18 times through 26.4s; refs: c078ef1c4f0f43fc807ed2d27b91ce59, d3789bf16f634775bfeb66646900c10a, 95f36d5b5d0e4268b54ea2e6eb5d4eb9, +15 trace refs
- **23.00s | G6** Action trial ended: b330f087d6384a47bdefadc5945b6cd8; obs=gga-1:blarglike:460; refs: d07918d070f141b683b8f17e3f94d5e7
- **23.40s | G6** Action trial completed: e1f8f4e7e759485faed315685a497481; obs=gga-1:blarglike:468; refs: eaa5ae967c174cc5a4b93a693b255b7d
- **23.80s | G6** Action trial completed: 03d3cf98c0d144aa9f86bbe330bd6350; obs=gga-1:blarglike:476; refs: 8de1587a60dd40a1b812695a64bc4e65
- **24.20s | G6** Action trial completed: 728b73e668f4459485439404a5b03756; obs=gga-1:blarglike:484; refs: 4e8f9bac0c644f3f8ba99d2c64a47855
- **24.60s | G6** Action trial completed: faff0ada81be4a47bdc9c8aa5f3fed3a; obs=gga-1:blarglike:492; refs: 0be93c452fa04bc1a61f44bbb4d70461
- **24.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:492; repeated 2 times through 26.4s; refs: 2cc8283da34b442190c6320f9a59f5b8, 0bc3a3741b7a4ee7814041436accf973
- **24.80s | G6** Action trial ended: c4a68ecac1a1432f9667fa27b86ac11b; obs=gga-1:blarglike:496; refs: ecf8e31ff40145ac96663f59f5826cea
- **25.00s | G6** Action trial ended: 1192e3ae86e246188aeb5d047de5e638; obs=gga-1:blarglike:500; refs: b0d112c6a2cf4ad3a05477c35204ef72
- **25.20s | G6** Action trial ended: dc08f33edd9d4925b30610779eff8f63; obs=gga-1:blarglike:504; refs: 9fcaef188bbb44eea9b4787d62b9fa27
- **25.40s | G6** Action trial ended: bcb1717c161b4d24a97e71a1ebc63906; obs=gga-1:blarglike:508; refs: 015aca761d1949a8bf6cae0374183bf8
- **25.60s | G6** Action trial ended: c75c9df6a44e41d4981b45226158b1db; obs=gga-1:blarglike:512; refs: 39886a0b1c2d42a38a3cf8574ff941b3
- **25.80s | G6** Action trial ended: 9a3616b557d044cb802a8ad63980f71d; obs=gga-1:blarglike:516; refs: b1789d6a74f945db8f575d913aeff771
- **26.00s | G6** Action trial ended: c5801ecdd90b41e3abd40b8a2c47cf27; obs=gga-1:blarglike:520; refs: 84293e5721b04cb9a59d514111b313cd
- **26.08s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:396; repeated 20 times through 58.883560521993786s; refs: 3589b72bd8044b37ace84450ced64696, 280c81ad292846258453a17d999e9f5d, 82e660c924d946bf8545e5121c47d7c9, +17 trace refs
- **26.20s | G6** Action trial ended: 79e310f7d96c4ee6914d00834a22d068; obs=gga-1:blarglike:524; refs: caf90174466a4681a2cab0570392ba9f
- **26.40s | G6** Action trial ended: 52ee4e73000f4193ba39135a68ae2d9c; obs=gga-1:blarglike:528; refs: a21d40d867294028a9836381a65d68db
- **26.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:532; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 26 times through 31.6s; refs: c3ccaed1ce0a449f9a3d34c3e6569049, e8b18980a8ab414384a883e92d1dc4a3, a4ff9aacfb664355881b20358ad9702d, +23 trace refs
- **26.60s | G6** Action trial ended: 53cba3c59d884df9afd182e3bb2b33e8; obs=gga-1:blarglike:532; refs: 8637b77bced14ead892a349ad831db31
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:532; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 27.8s; refs: 3cd533b43cab407688fac4289418a340, 3d4359bd177f49899ed6b55c1e989adb, eb296aabd2b24dcfa44bacc1ae1d5587, +4 trace refs
- **26.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: f4ecb6738bde418596474f351e863dc9
- **26.80s | G6** Action trial ended: 4b52602b159b4d2d99abc1c27a96086e; obs=gga-1:blarglike:536; refs: 3b9fc87c7b234799ba63e5c7bd05f013
- **27.00s | G6** Action trial ended: cb680ce2eaef417db7c13a314d4fef15; obs=gga-1:blarglike:540; refs: 3fbbc9bad255466eaf86651c13c78a6a
- **27.20s | G6** Action trial ended: d6b5c7e7247147a686628022bf7f4d7d; obs=gga-1:blarglike:544; refs: 96a02877a59e4242912e01679df61658
- **27.40s | G6** Action trial ended: 30a6eef8f3214c37a4515822d73ba5e1; obs=gga-1:blarglike:548; refs: c645bb3910d845c6a57a4fbf7a591953
- **27.60s | G6** Action trial ended: 3ef1650f43fa45dcac7f25b58c64299b; obs=gga-1:blarglike:552; refs: 66951ea6a52f4b18aff90cce1724973c
- **27.80s | G6** Action trial ended: 3a107f35abe44955b6a754bb0586edd7; obs=gga-1:blarglike:556; refs: 2bcca8656168413789025250a8b29180
- **28.00s | G6** Action trial ended: 0c190d3b2654424691f7ddf88983f788; obs=gga-1:blarglike:560; refs: 8d21c3c720d649a8a98f69171f9d90f7
- **28.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:560; state="success"; refs: 257cab773a6a4592aaaf53a8de5b5661
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:560; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 5b90b8aa93824370b287e521d66ced07
- **28.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 4b34861992fe482188246383d8c92fa8
- **28.20s | G6** Action trial ended: 83151487f375409ea133a650aa76fa19; obs=gga-1:blarglike:564; refs: 5dcb0d62ee0844d69e6b9a33caba67ca
- **28.20s | G2** Lifecycle success; obs=gga-1:blarglike:564; state="success"; refs: f5e16efe1660405f8276c43714cdacd2
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:564; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 29.0s; refs: 0bdc599bd35848eb84280508a523fbf8, b91b83d3c0ab4d2ca83cd646e25f81d0, 87aa235a9f344cd2b61afa74b77dfd14, +2 trace refs
- **28.40s | G6** Action trial ended: bf22100f76d748299bcdfaa69961ada1; obs=gga-1:blarglike:568; refs: 07951174c1bd4b789619406bb37cb460
- **28.40s | G2** Lifecycle success; obs=gga-1:blarglike:568; state="success"; refs: 8e06729f9ecc427f82915790af74d478
- **28.60s | G6** Action trial ended: 6aa6002751b144ba8ac9f06a566dfc04; obs=gga-1:blarglike:572; refs: ea8773ba24124a98bfe9dc0bce961a81
- **28.60s | G2** Lifecycle success; obs=gga-1:blarglike:572; state="success"; repeated 2 times through 28.8s; refs: 65922e916051414f9d7d5b551fe4c805, 44230a3b3ac64d8fa46318384833b8de
- **28.80s | G6** Action trial ended: a4b7f10696b44d95a4cf6d6e4985ab0a; obs=gga-1:blarglike:576; refs: 2fb420fb3e5f456687c12a47fd24d3c2
- **29.00s | G6** Action trial ended: bd9e5fe13fed4d719523580f529f5ddc; obs=gga-1:blarglike:580; refs: c1055cdac12b439fa81d53b0ff2eca89
- **29.00s | G2** Lifecycle success; obs=gga-1:blarglike:580; state="success"; refs: 28c5cf4c7b5e4b68ae1a6ad15c05fb12
- **29.20s | G6** Action trial ended: c35f5a849ea24c36821eb807c0684ee7; obs=gga-1:blarglike:584; refs: 3ad0e9ab1b7d44b7baacf749b9f31d43
- **29.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:584; state="uncertain"; refs: 005cf612ccb74c889e2c6671869e301f
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:584; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 13 times through 31.6s; refs: 31d83c89efa84ad48bf5223ec943a246, a69cb41cabc24d13b85ce93fb7ee6a84, 928b6d2dc1914becb0c6cededaa745d0, +10 trace refs
- **29.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 9f340cbfbcb34047b8de1c2109b1dd17
- **29.40s | G6** Action trial ended: cc5185c502d54a0fbb6fb6c9d8481bfa; obs=gga-1:blarglike:588; refs: 7a9c0c7c659a4db2a3ef0a3ba5ad408d
- **29.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:588; state="uncertain"; refs: 07eed8f38021495799e34b8620f59bef
- **29.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+53 provisional); obs=gga-1:blarglike:588; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c92dd9d47dcd4cb78c50055c42b88ecc
- **29.60s | G6** Action trial ended: 3e70ef0bb08146bc860aab264fc0db61; obs=gga-1:blarglike:592; refs: c0b9a27c13f041958c53f58c6c8df036
- **29.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:592; state="uncertain"; refs: 5019ecac1b3949cf8366b392969c0f6c
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=53 (+3 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=53; refs: 804b2c8cdb61479eb49e1fdbaec28d41
- **29.80s | G6** Action trial ended: e74f04eb6d4b4b03ba98a49bffcc5071; obs=gga-1:blarglike:596; refs: e747dc54e58846939c9b062dfcc93c5c
- **29.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:596; state="uncertain"; refs: 69e1af22964a48fba6a4fbda32bd5278
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 62f052fb4211413b84a105c8e16d0239
- **30.00s | G6** Action trial ended: 398666460476408389a7c3ce90134cf3; obs=gga-1:blarglike:600; refs: caecb6c493784f368c2c49df0b429176
- **30.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:600; state="uncertain"; refs: 16ead59d3ce84bc182f73500e00cf09d
- **30.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:600; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: c638166c29cc4c5e91f3cc664933ad79
- **30.20s | G6** Action trial ended: e6781395b3014b06a5d01adb98e49317; obs=gga-1:blarglike:604; refs: 908c09ba15cf46e78cc569177dfed473
- **30.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:604; state="uncertain"; refs: 247460e4e68f4b5496db42ec45000213
- **30.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2edbc41d4f1540419d70402ede19c9e7
- **30.40s | G6** Action trial ended: 73f180158caf4176861df74e2c268da4; obs=gga-1:blarglike:608; refs: d2f3da6ce0cd4b73801341ead07ed45b
- **30.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:608; state="uncertain"; repeated 9 times through 32.0s; refs: 75d367997e01487398b12ad4190f957e, 67f81a21ed364ebb8ed149c5db6e2156, ce3d6ee09cf849e0a931fba4c94f13f2, +6 trace refs
- **30.60s | G6** Action trial ended: 713f258f611249e0af0c824e29fe7d5f; obs=gga-1:blarglike:612; refs: 94ca8dc50362442b985272d62646808a
- **30.71s | G6** Learning update: action_sequence; obs=gga-1:blarglike:464; outcome="repeated_stagnation"; repeated 5 times through 71.33353371196426s; refs: 9a2b75e3a5d949099e270142289f32c4, e30dbdcadd3b45c9b98ea4dcbdc5ff62, 88a475ff7525432eaf7d7c12644ff5f0, +2 trace refs
- **30.80s | G6** Action trial ended: 1ec225c63ec040699ce7d77163645281; obs=gga-1:blarglike:616; refs: c5cb0137be7d4ab78a2271ce442fbf1b
- **31.00s | G6** Action trial ended: 5446bbcb052a417a8573f0ed2088535b; obs=gga-1:blarglike:620; refs: 75f37e2aa57c4ac8a1bbea1d262a14fc
- **31.20s | G6** Action trial ended: 52dd151eddfe47f68f49b391cad66172; obs=gga-1:blarglike:624; refs: 4c3d5c4b2d674707b62c138f972249d6
- **31.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: 5dc5e00d68e44dbc9a97c7df337c2fac
- **31.40s | G6** Action trial ended: bae0b626b6ee4c7e9bc1bb982b8d123d; obs=gga-1:blarglike:628; refs: 2216dac3fe184875a40b9d51d2dbb06c
- **31.60s | G6** Action trial ended: 391919d2cf514852b90410887b5f7c60; obs=gga-1:blarglike:632; refs: b444e5da54304ef590d4b6ed4674be01
- **31.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:636; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 27 times through 37.0s; refs: aef443dd5b014b93aeccd457e86abf8c, 4386b4c55c654fc892cd92b12c239537, ea488258f8634116a7fa3ec39f1dd976, +24 trace refs
- **31.80s | G6** Action trial ended: 13f224a614384ba8b9b9af8c99dbd7b0; obs=gga-1:blarglike:636; refs: 3b559f8d158e493a96235fa1854c6490
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:636; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 37.0s; refs: cd8dfd42cf974c0980abf3494bde8b5a, 5e32943d4e074ea6809efddb9d507ee6, 6f1ba908b659424a94c2b7a78676c3cd, +24 trace refs
- **32.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: a4aeadd511e94d00a6a8d4985958f0a1
- **32.20s | G6** Action trial completed: fa2d126bda5147d1b72d8c766fcfa754; obs=gga-1:blarglike:644; refs: c9ef219253074743967a3962a4bb4dbd
- **32.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:644; state="active"; refs: 225deff2cda0418fbfc213600e09a704
- **32.60s | G6** Action trial completed: 0c58170c383248d9901f8786760fb315; obs=gga-1:blarglike:652; refs: 96cebff5cf77403487f21cb3b0170288
- **33.00s | G6** Action trial completed: 6c3c6b56cd664907b91ed44e3992109c; obs=gga-1:blarglike:660; refs: 1d51225d547b417d81ce122a6de753eb
- **33.40s | G6** Action trial completed: d2fef17d5d894383b43a2e7a4eeda8a3; obs=gga-1:blarglike:668; refs: d837d6c4a462458aadd8c35af2740397
- **33.80s | G6** Action trial completed: 5693ae496a7449d09502c5e93d14730a; obs=gga-1:blarglike:676; refs: a6f164ca43c04330bd9085db8aaa8256
- **34.20s | G6** Action trial completed: 2b05adc85ad544f29c978d1be42fde53; obs=gga-1:blarglike:684; refs: 884f42f962404b7fb10af76c4fa64cb5
- **34.60s | G6** Action trial completed: cd29e73e02114405aa973897f85fa985; obs=gga-1:blarglike:692; refs: c07cc3c7c0b845858175317a2a9bfb57
- **35.00s | G6** Action trial completed: c575ca59a0a4436496a87559cf03538b; obs=gga-1:blarglike:700; refs: c4715060dbe34fba99756931f795d1fc
- **35.40s | G6** Action trial completed: 17b6934a33b64f56995af7a8074b3ec7; obs=gga-1:blarglike:708; refs: 6ee87958acf84d4197a26b112d318853
- **35.80s | G6** Action trial completed: ad1d09b0701c42a3a8d965bb7b25e700; obs=gga-1:blarglike:716; refs: c62b0a29f6d542c38713ae2a96639bc4
- **36.20s | G6** Action trial completed: 5e90e065fd5d45cfb91ab226187f1c29; obs=gga-1:blarglike:724; refs: 957bcb0f848241a2834bdbc3fd9bc7dc
- **36.60s | G6** Action trial completed: 7f99b06233d0404a881c4ee5d31ee3e5; obs=gga-1:blarglike:732; refs: 00591cbf87324a6dacf573ecd8778569
- **37.00s | G6** Action trial completed: da24af6f3fa54c6eb15385828b85e759; obs=gga-1:blarglike:740; refs: 1461a4f102a048d59498b551081a52d2
- **37.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:740; repeated 2 times through 38.8s; refs: 450a6788c7ca472ea73734ade94a65e0, e4f40389927e4ae48ecd616047f05845
- **37.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:744; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 33 times through 43.6s; refs: 31cfadf7df2943e89979e71e77e991e6, dcb0581ac65a4e4380d721dea237c0e3, 79968647b3244919924c206ff5031c0f, +30 trace refs
- **37.20s | G6** Action trial ended: ac1c216a94604c3badd395c64d8a3c5a; obs=gga-1:blarglike:744; refs: 4f9f24bb42ef401d8dfe8b2ebcf50835
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:744; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 42.0s; refs: b934f182482c421d9fcfb49714c0e6c9, 12a166ee45504d71a0cf96cc7805bd99, 8a6a8abf18f34012838f7abb1dabea97, +22 trace refs
- **37.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: fc5d8e2834b541bb95a75835e07db209
- **37.60s | G6** Action trial completed: af27840b3044462894f08d0840516741; obs=gga-1:blarglike:752; refs: 750395fbfd1d4cf5a9389b43024dccd4
- **38.00s | G6** Action trial completed: ed29ab7026df4d6e9b6b87fc2beb4f35; obs=gga-1:blarglike:760; refs: 78dcd5d7683547e1918879f1ed76c609
- **38.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:764; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: f3d2ce5fa0e14170b397810006a4c04b
- **38.40s | G6** Action trial completed: 688b529589e74bbc9d5df76f07620b77; obs=gga-1:blarglike:768; refs: 970f318819674189b9ea9db2affbc54c
- **38.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:768; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: 25ddd9712ba94ff09c761d1130a41891
- **38.80s | G6** Action trial completed: ba27418dfa3d46079a5f3c5c14424165; obs=gga-1:blarglike:776; refs: 77dca86496fe4190a46d844b89bad0ab
- **39.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:780; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: 633513d0748e4494b3613429777af81f
- **39.20s | G6** Action trial completed: b76eb0cd44434dd48a8a83ed93f81406; obs=gga-1:blarglike:784; refs: f24435c0ce324c819daff05152c0e253
- **39.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:784; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: 7aefc79e7230425689b3bfc7c02bc879
- **39.60s | G6** Action trial completed: 8434fb4145d246ddaea465b51689d341; obs=gga-1:blarglike:792; refs: f6488cf3588b44aabe88d4fa962e6c21
- **40.00s | G6** Action trial completed: b26155c6dd824837ad5af1d180bc54e2; obs=gga-1:blarglike:800; refs: 556ce2fb545f4f7b8ff505d5499bef25
- **40.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:800; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: 793327a4a4464de3a52944b9a1f406d3
- **40.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:804; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: 36e27c96a9c8466c98cb719ba2e72b63
- **40.40s | G6** Action trial completed: 776e2ea47e294221815556aaa4f8766b; obs=gga-1:blarglike:808; refs: 8f53a48a8ba6482eb459a202e39e0add
- **40.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:808; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: 79242fe69f294faa8e8f16248c4a5c4b
- **40.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: bcac305fc289479897ed71dc0647054b
- **40.80s | G6** Action trial completed: 2c578297d7d740a38591eb600d80054b; obs=gga-1:blarglike:816; refs: 63aa997898344d46810f5dfc2adf6bd8
- **41.20s | G6** Action trial completed: fd7e7c737ba44108bff9b2b5a7c98b3c; obs=gga-1:blarglike:824; refs: 02fc88d9432f4f758009a741f9d25037
- **41.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:828; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: 8c08da4ea71a4b5e8b6cb0dfe6cbbc60
- **41.60s | G6** Action trial completed: cfcac6a6b809461f9fe2ff6ae10987bd; obs=gga-1:blarglike:832; refs: db068c0df1be47dca9d90597eb2ee2cd
- **41.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:832; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: e3bfbb0e259543e79885ed76076087cd
- **41.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:836; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: b9ff29c7c3d844918c8740f20b5795b5
- **42.00s | G6** Action trial completed: befe25bcc5c546dfbd311234ff2644b4; obs=gga-1:blarglike:840; refs: 044abf57fe25484d97e7fad386d8b16a
- **42.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: 8abcc0276866425593c4666f9f846c15
- **42.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:844; state="success"; refs: 6869e1e1a64c45099743bbf3b340bca6
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:844; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 1bc47c23fd1541cf99c5a1cdfaa8fe32
- **42.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:844; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: cfd46a80901d4b449d519ed761a84d05
- **42.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 9cbc83e2c95d4f0dbcda9dc6fcdff5a3
- **42.40s | G6** Action trial completed: 95fd9441daad4cbeba8466e61f1adcd7; obs=gga-1:blarglike:848; refs: 05e8d6671f714a4aa30781ac94baef3d
- **42.40s | G2** Lifecycle success; obs=gga-1:blarglike:848; state="success"; refs: 30454b6ddd30416cb815c62ef1cd14aa
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:848; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 43.2s; refs: 65ffbdc6db954cb1a66980a8129423b8, 3bb93c858d73472cb6a0200ae0f281b5, e2892fa7fcc944d8ada71d0f87ba073a, +2 trace refs
- **42.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8348, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:848; player_track_id="cpu-provisional:gga-1:blarglike:8348"; player_identity_confidence=0.25; entities=[]; refs: 4923b9050f444ff48e2f70a2e5b9429f
- **42.60s | G2** Lifecycle success; obs=gga-1:blarglike:852; state="success"; repeated 4 times through 43.2s; refs: 93fc10c67a0d4bb581384ebd6d7d4dfa, 456eb8b9ab8a41bf837aa0a7201997a1, bb62dc77c81c49b99da0480fb5b80a94, +1 trace refs
- **43.20s | G6** Action trial ended: e042e948f97e4df0acf88d02278c5f82; obs=gga-1:blarglike:864; refs: e41ebb658eba46aa8931dbebaeaa3534
- **43.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:868; state="uncertain"; refs: fd62e39a5ca74a999efb4185e8850437
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:868; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 43.6s; refs: 5fde6fea737f45d4b0a87f85f6cb3791, f06dc00fdb0949f6be23359e7b2eff0a
- **43.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 79adb98f27e445b5892bce486ee3d2da
- **43.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:872; state="uncertain"; refs: aaedce7266504fbdb868b7c748153402
- **43.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8409, identity=0.49, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:872; player_track_id="cpu-provisional:gga-1:blarglike:8409"; player_identity_confidence=0.49; entities=[]; refs: 37f18fe23ab64142a627b2002a89ddc5
- **43.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:876; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 22 times through 48.0s; refs: 492f461871dd491fae924c28f06dbd32, 17985aa6fe2443b1b54a0d94d86c168d, 87a58857a1f34704a6c5a41d472d219b, +19 trace refs
- **43.80s | G6** Action trial completed: f7a881c75ae2441bb59fb1f803e18f38; obs=gga-1:blarglike:876; refs: d49bfb02301442e1b08fe79bb8d5d868
- **43.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:876; state="uncertain"; refs: 380a87f138a948369f2bd75b15f72dbc
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:876; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 22 times through 48.0s; refs: 0eec95d45ee04b4c966dbae83d0409a5, 47f4f720dc154f3fa654296c863e588b, 626b1182fe734202a83e1faa3326cb9a, +19 trace refs
- **43.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8409, identity=0.49, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:876; player_track_id="cpu-provisional:gga-1:blarglike:8409"; player_identity_confidence=0.49; entities=[]; refs: 6ba042d087494b5698febe8c8b7f11aa
- **44.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 93bc8f9ee2fc47408eb112413c2df9c4
- **44.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:880; state="uncertain"; refs: 6211396c997949a9b96a54a40ca6fb08
- **44.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8409, identity=0.49, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:880; player_track_id="cpu-provisional:gga-1:blarglike:8409"; player_identity_confidence=0.49; entities=[]; refs: f90c83d6d92043ca9f4aad88c99e620a
- **44.20s | G6** Action trial completed: d22be2013c434a5e8580764859d403db; obs=gga-1:blarglike:884; refs: c944912d6c194cd7afb34642c3c55283
- **44.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:884; state="uncertain"; refs: 6808232f157342e79475bc2ddaede0bd
- **44.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8409, identity=0.49, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:884; player_track_id="cpu-provisional:gga-1:blarglike:8409"; player_identity_confidence=0.49; entities=[]; refs: 35bd2fc95ebe4348b3fd07193a5847a4
- **44.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:888; state="uncertain"; refs: 9a6e635282df409691bd55096041ff91
- **44.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8409, identity=0.49, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:888; player_track_id="cpu-provisional:gga-1:blarglike:8409"; player_identity_confidence=0.49; entities=[]; refs: 444f5e8c8b864369b3405bac31d72404
- **44.60s | G6** Action trial completed: e20c2e430e8e415780dedaa554f785fe; obs=gga-1:blarglike:892; refs: 6931a38b2f8743eea92658a90888ffd5
- **44.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:892; state="uncertain"; repeated 9 times through 46.2s; refs: ec84a3172149452cb2d4b3d870ddf784, f4b6f48878d9490193d20bbcd6c50bfc, 39234bb814f947b6a7450f49d08fbbce, +6 trace refs
- **45.00s | G6** Action trial completed: a8f3d528f2ef4154865e14a6a1e1de4c; obs=gga-1:blarglike:900; refs: a957b18b7f4d4e2383d23512209bfbcf
- **45.40s | G6** Action trial completed: 79518de5159348bd9b60bc16e3640b50; obs=gga-1:blarglike:908; refs: 68e9032563a646c88ddacd4807a3eb0f
- **45.80s | G6** Action trial completed: b39fe6ffde974de28bc4fcfe34413d6b; obs=gga-1:blarglike:916; refs: ff5f70963afa4ee398ea73cece5ec82a
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8200df11a58b4cf981575d7ec50715b6
- **46.20s | G6** Action trial completed: 6d03746c946645a0bb1fa18528e165af; obs=gga-1:blarglike:924; refs: 47459d3d4662496ca7f79af94a5f4c6a
- **46.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:928; state="active"; refs: 463268b10c304c9a838bd22a9f856111
- **46.60s | G6** Action trial completed: fa6a5e127a2c4f05b0c612e2a0c74a09; obs=gga-1:blarglike:932; refs: fa11347977524e76b09bd471b0ed49bd
- **47.00s | G6** Action trial completed: 6f2c42db33184b67b9dead3d2704aefb; obs=gga-1:blarglike:940; refs: 29424ebb64e74cf6997310aa19e30e32
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 46c09b8cd0f74577911284386d0bb0b5
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 998fcb86bc474427b9e7a28ee7e95e71
- **47.40s | G6** Action trial completed: dab0db7ec9274eb9adc9491df9a00a13; obs=gga-1:blarglike:948; refs: 5b032220394248438c92203778b821dc
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 58411151185a43aab8db377a708d04b6
- **47.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:952; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 11e49c42fcd441f68426c3d8e92c8682
- **47.80s | G6** Action trial completed: 7e3f1a01feeb4da998dc8a322dfbc413; obs=gga-1:blarglike:956; refs: a42a7baf06c64423ba2560831f2bdde9
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: dad2128c7e8e4af8baa1aa45d008040c
- **48.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:960; repeated 2 times through 49.6s; refs: 3d739abc90314175b9e469821e31c08a, 40612b78adf14faeab405077a1b56cd3
- **48.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:964; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 26 times through 53.2s; refs: ad3fa1dc37cf46c7b8ad0143132759d9, 50fe75f9cea046f2aa21d06f72c3b47e, a4213e20bd1843b0921ab2d591568c47, +23 trace refs
- **48.20s | G6** Action trial ended: e7065f7bdbd24bfa81758d9d05141ec7; obs=gga-1:blarglike:964; refs: c39a9d9cdb6b481dae6a1efd8079b4ec
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:964; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 53.2s; refs: 68b2f5b129334a7ba7b6fce31e56af3a, 28371f1d641c4fe4850679695bea8aae, bef39ff73cbd4d51a7899ca7f94563ae, +23 trace refs
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 404ede2d5fd0461c937487536cc3a59d
- **48.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 69f30093a4f9448ebfe2e8372d619ed0
- **48.60s | G6** Action trial completed: 0c3b0b92bae64343af07a2926bf2338a; obs=gga-1:blarglike:972; refs: c61cf68099994512ac32269b4006ba65
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: b7437295d209427da83f639351f931ae
- **49.00s | G6** Action trial completed: 92c6364898d94ca5b598ce9c68684887; obs=gga-1:blarglike:980; refs: 57c026f790dc4ab195e078a6555dac5b
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dc5fa03c30bd4cd2a59774caac757662
- **49.40s | G6** Action trial completed: 42d3d2a3c87c4c3ca91c7d1ec30b68a3; obs=gga-1:blarglike:988; refs: 1d1e4a175e4d40e4a908fdc7b4b6d395
- **49.80s | G6** Action trial completed: 825f3bfe5df44c2797ac6c9feb915d7a; obs=gga-1:blarglike:996; refs: 4d48a1149599433cb24994ec3de514b8
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 813daf2629c6468a993c2198c105f980
- **50.20s | G6** Action trial completed: 4ea1976a5ee041808f3a402ecafff2e0; obs=gga-1:blarglike:1004; refs: 3a682808ff464def845e76a22abe9e8e
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 69a9fa73878945d79bb99015bdc0480f
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 4a60dea822de4e5387286b1bb861efbd
- **50.47s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3f030d1db5304808b343fd90bed6db3f
- **50.47s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4a2c24e6da014460b356ea544b152f37
- **50.47s | G2** Entity state changed: resource appeared; state="appeared"; refs: ab17f05b687a483c88abda2a70253bf3
- **50.60s | G6** Action trial completed: 470f0d64c0824d4095ae842d60b19802; obs=gga-1:blarglike:1012; refs: f8925fc733524e48b5a24d6e717532a7
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 82d2d0a8736a4a1db0b69be81fa0c49b
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 66e4ef65ee8e4e6cae26d00baf8133ad
- **51.00s | G6** Action trial completed: db8f329cf3334cf5b74d3a063b4ed48a; obs=gga-1:blarglike:1020; refs: 007c21e5cde54b61be8aa47db7576a34
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 03a24bfdd0554cb193a5938e6e47398f
- **51.40s | G6** Action trial completed: 0ae3ed290b9047b1874c9a5bb981f93f; obs=gga-1:blarglike:1028; refs: 2df2b71c34b54339961c9c836041aebc
- **51.55s | G2** Entity state changed: resource moved; state="moved"; refs: a05f76ccbfe14bcb9ad8ddcf2fccc4c2
- **51.55s | G2** Entity state changed: resource moved; state="moved"; refs: acee8464a5f44c87879c842e24bff420
- **51.55s | G2** Entity state changed: resource moved; state="moved"; refs: b63e6aadb82c4047bcdb1273f9a45dc6
- **51.80s | G6** Action trial completed: ccfd879152d34f7cbb0fc63f5a35b57b; obs=gga-1:blarglike:1036; refs: 8ccc28b3190c4fea9b37ae18e1c86a97
- **52.20s | G6** Action trial completed: 8252520300e346109d879463adebc4d9; obs=gga-1:blarglike:1044; refs: 5e217e91fcd74d0cbe3f420527544bf3
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 21f00e0e3b874a8b8db79a82a758ed2f
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8e795a4d97134ea4b2b0855694e60dbd
- **52.60s | G6** Action trial completed: e1aabce5dac5455bbd4b2b9bbbc7ca8e; obs=gga-1:blarglike:1052; refs: b213c49cb9fc43c18060f615ee507942
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 64e54da3fa6d44808372a2ebdbff6272
- **52.92s | G2** Entity state changed: resource appeared; state="appeared"; refs: 010392833acc4b94ac5b35e62e60560f
- **52.92s | G2** Entity state changed: resource moved; state="moved"; refs: f34d7727f11b400dbe28a157a90dade2
- **52.92s | G2** Entity state changed: resource moved; state="moved"; refs: 72b1fc8ac91b49bf88a1049b4e62423f
- **52.92s | G2** Entity state changed: resource missing; state="missing"; refs: abd73292f6a74bc2b1230dbb9b91674c
- **53.00s | G6** Action trial completed: 4f2d2c7196b8488aaa8b466599499a5a; obs=gga-1:blarglike:1060; refs: 4c9d333e79a5406093eae05fd92167ad
- **53.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1064; repeated 2 times through 54.8s; refs: cc28cd7ecd184b059e7a70b01f5ab517, 161910aad33b4e7eb37441eccf7503ac
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4a69a9ce166748e6a6270315235dbabc
- **53.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1068; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 33 times through 59.8s; refs: 22d82a8b907040a088b49df9743ecee8, 8fadc0e6c78f4a76a0528a4a0bad9ce7, e4fe25f51a404a4b9a0c7b0e3acdd7b8, +30 trace refs
- **53.40s | G6** Action trial ended: 9cea0905dbfa40159325aded6d4e0ef6; obs=gga-1:blarglike:1068; refs: a70b38691a76458189658ab27b2bdec1
- **53.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1068; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 56.4s; refs: de81b9b56fa34be49b22d3b02d9bff07, a97b5e00e33c4fc2a6e518ac0f781f27, a395c97ebc76494aa6898bff16c7e12e, +13 trace refs
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 02d42306f3194e438b2bf26d1ed2facf
- **53.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a985a5d044cc4b65ab8257630f266561
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 79c10bc5fc5a41c7b3a9988db11f2be0
- **53.80s | G6** Action trial completed: 251405424cdd499ea7b662bc89139e74; obs=gga-1:blarglike:1076; refs: f400401ed98e479dafe91338d9ab497e
- **54.20s | G6** Action trial completed: bcef78923452455c94d832002609251b; obs=gga-1:blarglike:1084; refs: 45ff2f506b0140ad8d5442d73192ef17
- **54.60s | G6** Action trial completed: 934941f1a65242f68c50b7cc313917bf; obs=gga-1:blarglike:1092; refs: e53c20f907b2460e8628671cafd76ef5
- **54.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1096; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e4f2f7a266024c7b9d1a1046d3780fb1
- **55.00s | G6** Action trial completed: 195fa633d0484e81973847a2c3cebcbd; obs=gga-1:blarglike:1100; refs: 3cbbc29eac7b4509b798e562e895ad38
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8eba1743ad914b0abd577120337b276d
- **55.40s | G6** Action trial completed: e537cccb700e4f85a054e5a8e307964e; obs=gga-1:blarglike:1108; refs: 7bfb834bcd1f4e4493d379db83e87ce7
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: c522b91701b84a49b5c5447931985810
- **55.80s | G6** Action trial completed: bcda782d76824a48b7a56e4e86b76437; obs=gga-1:blarglike:1116; refs: 70f1bfe6b83a4d6a8bdff7bda4b918a0
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1a4b9a7e09fa4f348542d42bc5dab905
- **56.20s | G6** Action trial completed: ee5bedf7831d4892a33a69675c0d12fc; obs=gga-1:blarglike:1124; refs: 92e62c5359574485bec2ef80f498dec2
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a9ad9ffdfcab49fdac46383376c42c3a
- **56.60s | G6** Action trial completed: 30b46abfd7b241bdbaf20e5bb0aa5129; obs=gga-1:blarglike:1132; refs: a1f56dac49e644b395a8bbae00b189fb
- **56.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:1132; state="success"; refs: bf475fba6d874a3d943a474276fc1ac4
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1132; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 972fedd819954306a89a4043165dc8c7
- **56.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 61a3032a21964421a084f6a7f18cdee6
- **56.80s | G2** Lifecycle success; obs=gga-1:blarglike:1136; state="success"; refs: 127b3dec70224a8bbb4080fba4d7bc0f
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1136; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 57.6s; refs: 208514c68b964381b1f3247994968ea2, 739e5eabba764e04b57813b4878e2941, f672f73e2e274f7abb8c000178c7c8ee, +2 trace refs
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0b592ea32791466882e1eaecdc167f87
- **57.00s | G2** Lifecycle success; obs=gga-1:blarglike:1140; state="success"; repeated 4 times through 57.6s; refs: 5d10384494e04968986ed75e340f64d7, 4f43b5aacd614de39e9cc2b966617842, 5bad2987a40142d5b24b1090b6e33df4, +1 trace refs
- **57.40s | G6** Action trial ended: ffca9c43adb8430d9485056336456cd7; obs=gga-1:blarglike:1148; refs: f43226e4ab234f099ac77856bef2dd41
- **57.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1156; state="uncertain"; refs: b0b19f3051a34b03a432b8982f79b0ee
- **57.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1156; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 59.8s; refs: 765ee31c7e3e43678962fdf9fa026723, 840c6ec8a1d44b9db493e8a1bb67fd53, a29fca8256a24affb4ad05255a992c2c, +8 trace refs
- **58.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 586d78c9ad9041468f9a3800e96c1072
- **58.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1160; state="uncertain"; refs: 66cfae73063f470b8f42eb4c9f3a80dc
- **58.20s | G6** Action trial completed: 13f5d8352eda43148dd273caacfb4a4d; obs=gga-1:blarglike:1164; refs: 83fff56086c4468b9b76717eee36ff57
- **58.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1164; state="uncertain"; refs: 773e00770b4b41388becf781bc1a3c62
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cc8db7d0aeda495686f11fa795d9dca8
- **58.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1168; state="uncertain"; refs: fd26a5790e3a4376ba22725a67b617db
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 8f49e6f63e1a48338f34af0dd6973c49
- **58.60s | G6** Action trial completed: 436e03c2191b4a0f961093bfa7fb5563; obs=gga-1:blarglike:1172; refs: 282483dab7124a76aa7a2398c78fa87d
- **58.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1172; state="uncertain"; refs: 7464db8c4f8d442ba7bdeb47b9359910
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 72011525350f4bc58c46d5547955f5bf
- **58.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1176; state="uncertain"; refs: dcdd356a44a04193bea9217d32b5cefb
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5546cadcea184f6f93b70c07fc10d3f5
- **59.00s | G6** Action trial completed: 4480d02197954afc85d938ea08b515a4; obs=gga-1:blarglike:1180; refs: c7d5929fff36456c842732cf83e909cf
- **59.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1180; state="uncertain"; repeated 5 times through 59.8s; refs: 502e2e0f41a24ff5b68a7391059c70ab, 0123310d058c46a39b2d3603cd302609, fa7544f88b224211ae73a09ff74c5edf, +2 trace refs
- **59.40s | G6** Action trial completed: 26182715f2094a2ba84497d934667e1f; obs=gga-1:blarglike:1188; refs: 2b6349ba9f864ac28db500424dad9e1a
- **59.80s | G6** Action trial completed: cbc855d19914445490c1e5ac7a880019; obs=gga-1:blarglike:1196; refs: 0559bdf8260f44b8940dd7cc24b57dbb
- **62.15s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e03674fe93c84fb0a42b61ea3bde5755
- **62.15s | G2** Entity state changed: resource moved; state="moved"; refs: 1fb8d4a6d37f4b949ed1c7bc2e646c67
- **62.15s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0f7177a970154d82b9ea75a296bb6e13
- **62.15s | G2** Entity state changed: resource missing; state="missing"; refs: f7bbc877e26049178e19cd3f644fa783
- **62.15s | G2** Entity state changed: resource missing; state="missing"; refs: 05483b0224854e0f844598174c4ac72b
- **62.68s | G2** Entity state changed: resource moved; state="moved"; refs: 0525712106c84b7a92c8c2a55103412f
- **63.23s | G2** Entity state changed: resource appeared; state="appeared"; refs: 08422724a46643f583ee31cf024ba893
- **63.23s | G2** Entity state changed: resource moved; state="moved"; refs: 23b23db326344fc9a42121c572cad333
- **63.23s | G2** Entity state changed: resource moved; state="moved"; refs: 0db970ef170346ee930e452d6665d071
- **63.23s | G2** Entity state changed: resource missing; state="missing"; refs: c1b2a63701a7479d8e76075763d086d0
- **64.33s | G2** Entity state changed: resource moved; state="moved"; refs: 47345b8ab3f64477a6da5660558479fd
- **64.33s | G2** Entity state changed: resource moved; state="moved"; refs: b6a322eee902431f8a2c740104d29ad3
- **64.33s | G2** Entity state changed: resource appeared; state="appeared"; refs: df999b98c98b44e18e3fc41ae276496d
- **64.33s | G2** Entity state changed: resource missing; state="missing"; refs: f42a76426be04963bdf90d455224c7a9
- **64.61s | G2** Entity state changed: resource moved; state="moved"; refs: 72abcf0f396a4932aaa910dff1caa664
- **64.61s | G2** Entity state changed: resource moved; state="moved"; refs: 3c47883b660444a7bdf6cc8390c08559
- **66.24s | G2** Entity state changed: resource appeared; state="appeared"; refs: fd3df889ae75418f801ec99409e143f4
- **66.24s | G2** Entity state changed: resource moved; state="moved"; refs: d596fe7dcd7942fb849143968304b523
- **66.24s | G2** Entity state changed: resource moved; state="moved"; refs: 8d0d4b23b1c5469cb82ee9ae78a38b30
- **66.24s | G2** Entity state changed: resource missing; state="missing"; refs: eb4085f624c1461f9afa4fbd3b137a27
- **66.77s | G2** Entity state changed: resource moved; state="moved"; refs: 755df30ef45a46b3b20c25e4fc026633
- **66.77s | G2** Entity state changed: resource moved; state="moved"; refs: e754cb40da9841c987438607335e1095
- **66.77s | G2** Entity state changed: resource moved; state="moved"; refs: 7449e501481b4f938fb5537faa044873
- **67.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: dff904df76194a66aa64bc6f7cfc8d5a
- **67.32s | G2** Entity state changed: resource moved; state="moved"; refs: 93cec83285034bf893b426e2f1c23b12
- **67.32s | G2** Entity state changed: resource missing; state="missing"; refs: 3dc994fe1e764a4aaa19a6654d06ebc6
- **68.63s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 3eecd827a395435084d5a04eb91f670c
- **68.63s | G2** Entity state changed: resource moved; state="moved"; refs: 3bcef495892a4fb0b28e7c29189c400a
- **68.63s | G2** Entity state changed: resource moved; state="moved"; refs: 3cec70feb1754ccab1adc86d33829153
- **68.63s | G2** Entity state changed: resource missing; state="missing"; refs: 3a747c406ad5429eb2cee08523439f87
- **69.18s | G2** Entity state changed: resource moved; state="moved"; refs: 31eb8d63dea34709bcbec126c78eff6f
- **69.18s | G2** Entity state changed: resource moved; state="moved"; refs: 049e1b7386244e3bab2b3e24831b8cef
- **69.19s | G2** Entity state changed: resource moved; state="moved"; refs: 8701c12aa6ac4184bbb604f0d04aa468
- **69.99s | G2** Entity state changed: resource appeared; state="appeared"; refs: e08e392f829a4fabac12125cd2e2f4bc
- **69.99s | G2** Entity state changed: resource moved; state="moved"; refs: 171c21c91d9e4b559fec564d06ea9e79
- **69.99s | G2** Entity state changed: resource missing; state="missing"; refs: 82c67cf4a9c741ef9dddba80ba8cda29
- **70.78s | G2** Entity state changed: resource moved; state="moved"; refs: 4557e11e4fe54a029b71d10d1ab505ea
- **70.78s | G2** Entity state changed: resource moved; state="moved"; refs: 48c4b9dbfced48968eae9d5deb98407f
- **70.78s | G2** Entity state changed: resource moved; state="moved"; refs: 5e20a8548810496db23ae6d77c925db8
- **72.15s | G2** Entity state changed: resource moved; state="moved"; refs: bce76686f1784d408e02a57e69cba4dd
- **72.15s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: eefc8f448bd346caba82d4ff9a8748b6
- **72.15s | G2** Entity state changed: resource moved; state="moved"; refs: 18282e3de0d74df8b03a09ff9342ee8c
- **72.15s | G2** Entity state changed: resource missing; state="missing"; refs: b07afb8886d64b1bb8f036faf20445e9
- **80.50s | G4** Inputs released during interruption; refs: e247c6fd51534b619ff08861d2d5f97f

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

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

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 1, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 1, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `49.787s`; investigation duration this resume: `424.605s`; cumulative investigation duration: `424.605s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1339.804s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-01 | incomplete | incomplete | 109.665 | 200.0 |  |
| V887-01 | incomplete | incomplete | 104.69 | 200.0 |  |
| V887-04 | incomplete | incomplete | 107.153 | 200.0 |  |
| V10-02 | failed | failed | 103.097 | 200.0 | ValueError: updated_classification.target_version 'V10.2.19' is absent from the authoritative roadmap and current benchmark version |
| V10-03 | deferred | None | N/A | N/A |  |
| V10-04 | deferred | None | N/A | N/A |  |

Codex reported 6 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


