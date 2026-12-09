# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.48", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 98.0030510108918, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f7f48b3f45d0422c82cc3628f930c277` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `02098d99281c42a5ba87cc25db657581` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e6b56af6706d4847b242658bcb7c50ae` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `524b6097e952412dbbdfcf7f6bc79439` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0b229eab045044dea96ca12a1affe29e` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3be092c60ccb48caafc1885831a6bc20` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4d33e29e3e484b9ca500922ed41e7f3b` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `edeec41ce1cd4833812eb3dcd126d063` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `757e430d29134a5cb1a73efbf8be548d` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c523d6b72fe74d6387e635b1475b4153` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `33de2e704f004f65bcb7e5153d86d202` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9b549f4d9f51416781aa20f8fc054225` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 50, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 57, "motion_identity_observations": 49, "physical_input_events": 270, "semantic_identity_observations": 53, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2065718e2ac44efdba303874d7211c50` at `28.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `66b0c14571a64332b606a06325562ba1` at `28.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `51d3247662844ec49f9f5851223bc8a7` at `29.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a56775596461475e84123fee183bbb19` at `29.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2eab715ae865408c8c4be338713a2411` at `30.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a442b007418d4802aacb3c8d48c9bdda` at `30.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `afb771340b4b4cf4a0746c962dbcfb77` at `30.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `18f95c844aef4fc3b28b6b19b96d16da` at `30.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9fe2381659584aae9aba998199b818d7` at `30.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b3f6666205bf4ec684848bfe9f65fb1b` at `31.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a708e607623c43cca1861c74d554b4c6` at `31.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c84c35055d9b49e48a6c31b09e9f97c3` at `31.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0728_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.47"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6324, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [6.659476183005609, 27.576971920090728, 27.688952933065593, 10.244632132933475]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 5, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3399, "prompt_tokens": 96030, "total_tokens": 99429}}, "bytes_written": 22456721, "dropped": 0, "dropped_essential": 0, "events": 6262, "finalized": true, "flush_complete": true, "flush_duration_s": 3.864301834255457e-05, "instrumentation_overhead_s": 1.377407702151686, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 32, "saturation": 0, "serialization_s": 0.21942048147320747, "total_instrumentation_overhead_s": 1.377407702151686, "trace_bytes": 22456721, "trace_writer": {"bytes_written": 22456721, "dropped": 0, "dropped_essential": 0, "events": 6262, "flush_complete": true, "flush_duration_s": 3.864301834255457e-05, "instrumentation_overhead_s": 1.377407702151686, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 32, "saturation": 0, "serialization_s": 0.21942048147320747, "total_instrumentation_overhead_s": 1.377407702151686, "trace_bytes": 22456721, "write_errors": 0, "writer_busy_s": 1.3924839798128232, "writer_terminated": true, "written": 6262}, "write_errors": 0, "writer_busy_s": 1.3924839798128232, "writer_terminated": true, "written": 6262}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.075052, "p95_s": 0.0868, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.015342402006280701, "p95_s": 0.018860926968045533, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.111002, "p95_s": 0.13, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `131e0042be064a7c8a45d015dc2d8006` at `79.97850066004321s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.31517620105296373 s; successful requests 296/296; stage samples 1170.
Value: `{"recommendation_age_s": {"count": 282, "mean": 0.2877405844831093, "p95": 0.31517620105296373}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 282, "mean": 0.2877405844831093, "p95": 0.31517620105296373}, "inference_s": {"count": 296, "mean": 0.08892132735314048, "p95": 0.17466801300179213}, "preprocessing_s": {"count": 296, "mean": 0.031644252498596405, "p95": 0.08070727495942265}, "queue_s": {"count": 296, "mean": 0.03868422025029636, "p95": 0.09488686907570809}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 1, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 282, "selected": 1, "visual_view_counts": {}}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 270, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 296, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 270, "effective_actions": 273, "physical_inputs": 270, "selected_action_decisions": 273, "selected_decisions": 298}}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 18.910802, "p95_s": 27.688953}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 7.036179637070745}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.2626262626262627, "lifecycle_s": 59.39999999999999, "observed_s": 15.600000000000003}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 2, "cues": 14, "unattributed": 2, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 7.036179637070745}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0728_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 6.818006545072421, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.01488271402195096, "provisional_before_first_decision": true, "request_id": "167cef53287a45ffbc341f528de614d7", "stage_timings_s": {"commit_s": 0.14156484603881836, "eligible_wait_s": 0.0010060699423775077, "inference_s": 6.659476, "request_preparation_s": 0.00023582298308610916, "route_to_request_created_s": 0.0007411320693790913, "scheduling_s": 0.013535124016925693, "validation_s": 0.00046182796359062195}, "validated_objective_delay_s": 6.816410909057595}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 99, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0728_r01_01_blarglike_blarglike", "guidance_event_id": "193dba70c52c49159bd741c540564b14", "guidance_request_id": "167cef53287a45ffbc341f528de614d7", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0728_r01_01_blarglike_blarglike", "guidance_event_id": "fbd812a887cd480baead7ba14f887cee", "guidance_request_id": "167cef53287a45ffbc341f528de614d7", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0728_r01_01_blarglike_blarglike", "guidance_event_id": "c8f2abb69a214769aefb7257e39332c1", "guidance_request_id": "167cef53287a45ffbc341f528de614d7", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0728_r01_01_blarglike_blarglike", "guidance_event_id": "1e43f685fa07429e81ca9dc99c8ed90d", "guidance_request_id": "167cef53287a45ffbc341f528de614d7", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0728_r01_01_blarglike_blarglike", "guidance_event_id": "d0f5f1ca4eed4764b8e671fc79c60d63", "guidance_request_id": "167cef53287a45ffbc341f528de614d7", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `193dba70c52c49159bd741c540564b14` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fbd812a887cd480baead7ba14f887cee` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c8f2abb69a214769aefb7257e39332c1` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1e43f685fa07429e81ca9dc99c8ed90d` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d0f5f1ca4eed4764b8e671fc79c60d63` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f03356f4c6f447c2866c07c03ae9c62f` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `64dbcdc8fb8042d89e8c7d5981459a65` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cef03764dd75450fb50b3f323fa6f7ed` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4095819facea428cbc9532cf9803c870` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `410c4c9633c64433bb6cf52e56501637` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `73b847ab7a5f414ca4a5cb63656f0f9f` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ad4ff5aafb04407684b53fefbd4741a8` at `7.8s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 70}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 46}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 46, "invalid": 0}`

### V82-05 — Reward attribution: PASS
Expected: Attributed outcomes reference eligible physical executions.
Observed: Attributed reward events reference a physical-dispatch trace record.
Value: `{"attributed": 13, "unmatched": 0}`

### V82-06 — Objective reward learning influence: PASS
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: CPU updates require attributed execution, candidate identity and applied learning evidence.
Value: `{"invalid": 0, "learning_updates": 13}`

### V82-07 — Objective reward duplicate prevention: PASS
Expected: Each reward event produces at most one learning update.
Observed: Each reward event is applied no more than once.
Value: `{"duplicate_updates": 0, "learning_updates": 13}`

### V82-08 — Evaluator isolation: PASS
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 130}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 33, "pairs": 0, "reward_events": 1, "score_samples": 61, "uncertain_measurements": 32}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 14, "events": 341, "malformed": 0, "scene_transitions": 0, "trial_events": 327}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 223.56 | 0.009432397978130303 / 0.012520628049969673 | 298 / 0 | 268 / 30 | 0 | 0 | 268 / 0 | 270 | 0.23312476601934543 / 0.2566724040079862 | 0 | 0 (0.0%) / 146 (48.99%) / 0 (0.0%) / 152 (51.01%) |
| Tactical LLM | 296 | 222.059 | 0.12193893133056967 / 0.2597169119399041 | 296 / 0 | 1 / 281 | 17 | 0 | 1 / 1 | 2 | 0.2339605105225928 / 0.24446879304014146 | 0 | 0 (0.0%) / 1 (0.35%) / 0 (0.0%) / 281 (99.65%) |
| Strategic LLM | 5 | 3.751 | 18.04250825 / 27.688953 | 3 / 1 | 2 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 2 (40.0%) / 1 (20.0%) / 2 (40.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 270}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.009432397978130303 / 0.012520628049969673 | 298 / 0 | 268 / 30 | 268 / 0 | 270 | 0 (0.0%) | 146 (48.99%) | 0 (0.0%) | 152 (51.01%) |
| Tactical LLM | 296 | 0.12193893133056967 / 0.2597169119399041 | 296 / 0 | 1 / 281 | 1 / 1 | 2 | 0 (0.0%) | 1 (0.35%) | 0 (0.0%) | 281 (99.65%) |
| Strategic LLM | 5 | 18.04250825 / 27.688953 | 3 / 1 | 2 / 0 | 0 / 0 | 0 | 0 (0.0%) | 2 (40.0%) | 1 (20.0%) | 2 (40.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 146/298 | 49.0% | no attributable action-effect or objective-progress evidence (152) |
| Tactical LLM | 1/282 | 0.4% | no attributable action-effect or objective-progress evidence (265); recommendation rejected without an execution outcome (16) |
| Strategic LLM | 3/5 | 60.0% | no accepted, applicable guidance influence record (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 1 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 1 | 138 | 138 | 1.0 | 0 |
| 60.0–79.97869020607322 | 0 | 0 / 2 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `168a50932108482d9ce878cd97c6b2d2` |
| 1.2 | 0 | 0 | 0.0 | 0 | `45afeaf57aed4ab38b7042cabf1923f2` |
| 2.2 | 1 | 1 | 0.0 | 1 | `e95da695a366450ca4c3813a614b9ed7` |
| 3.2 | 1 | 1 | 0.0 | 0 | `60af9d42ecce4b1b9167b918f07795aa` |
| 4.2 | 1 | 1 | 0.0 | 0 | `beec71f58e10439d9abd3de58a28bffe` |
| 5.2 | 1 | 1 | 0.0 | 0 | `3385a2730be74f02b155772e464486b4` |
| 6.2 | 1 | 1 | 0.0 | 0 | `1f8684ca110e4f8d9c621e1dbb8258bd` |
| 7.2 | 1 | 1 | 0.0 | 0 | `16f2c88fe579496982addea227463320` |
| 8.2 | 1 | 1 | 0.0 | 0 | `62a91296ea5e4390b02b1b47f818b8a6` |
| 9.2 | 1 | 1 | 0.0 | 0 | `1f1ff199550240cba367bbfb622605e2` |
| 10.2 | 1 | 1 | 0.0 | 0 | `1967d4db78b94e5894902c8d624f9603` |
| 11.2 | 1 | 1 | 0.0 | 0 | `c65cf1e1eba84e8db95c35d2d006521f` |
| 12.2 | 1 | 1 | 0.0 | 0 | `fede47487e254d279404843581daf17f` |
| 13.2 | 1 | 1 | 0.0 | 0 | `73d6dd685c774dcc9d5a33e6a21a00e7` |
| 14.2 | 1 | 1 | 0.0 | 0 | `0d0303a9990f47079a73243462e7fa70` |
| 15.2 | 0 | 1 | 0.0 | -1 | `416c47ab5252462894e5240109944242` |
| 16.2 | 1 | 1 | 0.0 | 1 | `f016e0cd07c94a2f9925d8de8e38c28b` |
| 17.2 | 1 | 1 | 0.0 | 0 | `eb53ea777d6040e3a549970b87eef91a` |
| 18.2 | 1 | 1 | 0.0 | 0 | `28724ba682a04486ae068564b8364609` |
| 19.2 | 1 | 1 | 0.0 | 0 | `841b60cc162a41bbbf9aa9a7475d5931` |
| 20.2 | 1 | 1 | 0.0 | 0 | `107a9348f0734d2db4cb96b7589e805c` |
| 21.2 | 1 | 1 | 0.0 | 0 | `5facfae5fcbc4b1fb4cc503b259328a7` |
| 22.2 | 1 | 1 | 0.0 | 0 | `6af71084ee2b4a389f7f27fdb03c8f77` |
| 23.2 | 1 | 1 | 0.0 | 0 | `3a8d2ffcc1284faea11cdec56d9aad71` |
| 24.2 | 1 | 1 | 0.0 | 0 | `516a1027ad3a407b82de998862989461` |
| 25.2 | 1 | 1 | 0.0 | 0 | `983f5dce4ddf419ca96eae085adf3823` |
| 26.2 | 1 | 1 | 0.0 | 0 | `1d838a1c0e8c45869cdd6ea89ecfc390` |
| 27.2 | 0 | 1 | 0.0 | -1 | `d0b2c24968f4468fbfbef55856b1e17c` |
| 28.2 | 1 | 1 | 0.0 | 1 | `decaa6e3bcd64fa399a93db8d4037a2b` |
| 29.2 | 1 | 1 | 0.0 | 0 | `70c8a83de1fc40d5b055886a9fcbf5d0` |
| 30.2 | 1 | 1 | 0.0 | 0 | `4f266d34b5234f319eab88e4cb24d9d7` |
| 31.2 | 1 | 1 | 0.0 | 0 | `87a35b9901724a51b5587008d0c43412` |
| 32.2 | 1 | 1 | 0.0 | 0 | `5edffa037dbc458d83d1a15c6e2d560a` |
| 33.2 | 1 | 1 | 0.0 | 0 | `f34554ed8ad4461a8309011b6db31e3b` |
| 34.2 | 1 | 1 | 0.0 | 0 | `4f5e4a73b6054cd8bfb457eb3cb449fe` |
| 35.2 | 1 | 1 | 0.0 | 0 | `1bd3221c89cd41c297bc667209fcc870` |
| 36.2 | 1 | 1 | 0.0 | 0 | `e1a9fa3b8bbd43608607a1c148759941` |
| 37.2 | 1 | 1 | 0.0 | 0 | `e8ac7cc221604d37b4ada6d0238ceff9` |
| 38.2 | 1 | 1 | 0.0 | 0 | `fec89fa9dbe7409998b447080d8eb150` |
| 39.2 | 0 | 1 | 0.0 | -1 | `24ee6155d89d44589b57a1f7a5b84df4` |
| 40.2 | 1 | 1 | 0.0 | 1 | `592db237b8fe4602b9b32bd9dbfbcd37` |
| 41.2 | 1 | 1 | 0.0 | 0 | `38897f348bd84234be4eed5c18580143` |
| 42.2 | 1 | 1 | 0.0 | 0 | `421493adafd64e5e9fe0c9f8fd0c6991` |
| 43.2 | 1 | 1 | 0.0 | 0 | `453d226d6dc049a4ad489e343436e11e` |
| 44.2 | 1 | 1 | 0.0 | 0 | `4fe9784cfc6e4e479f6072ec068e7b50` |
| 45.2 | 1 | 1 | 0.0 | 0 | `83d1b6d86b53441f8e38dd0445e49990` |
| 46.2 | 1 | 1 | 0.0 | 0 | `5e182320723841ceb4bfd22fa6874e7d` |
| 47.2 | 1 | 1 | 0.0 | 0 | `fbbada372f4b4b7ea0cf45e1309d6891` |
| 48.2 | 1 | 1 | 0.0 | 0 | `3c3a95fc9964411e81a5e4b4fa43149d` |
| 49.2 | 1 | 1 | 0.0 | 0 | `ddc58cac60c244e79b97f8ff7a163e18` |
| 50.2 | 1 | 1 | 0.0 | 0 | `eb76b155034a440d98e95bedc57cd85c` |
| 51.2 | 1 | 1 | 0.0 | 0 | `db9287ab9ad94882995d0f999a7c8cbb` |
| 52.2 | 0 | 1 | 0.0 | -1 | `c3837beb472f43e39a923353f87de101` |
| 53.2 | 1 | 1 | 0.0 | 1 | `2214516a926846358b2b438a993494d4` |
| 54.2 | 1 | 1 | 0.0 | 0 | `3d48fd3873a2450d91ef8b467ee623a6` |
| 55.2 | 1 | 1 | 0.0 | 0 | `7a39b8cc6f04496a9997763a1b147639` |
| 56.2 | 1 | 1 | 0.0 | 0 | `c8849dcf95db406fabe93594d6586edd` |
| 57.2 | 2 | 2 | 0.0011098779134295228 | 1 | `3a65b6d5c0734f94a58be74a7407b8e3` |
| 58.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c30569ce9098460aa99aa88b90c693bf` |
| 59.2 | 2 | 2 | 0.0011098779134295228 | 0 | `51d21feb40c44ff2bd951f4e0f6ca46d` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 0 | `577024394d4341d8808c98522ca62f1c` |

### Representative erroneous and ineffective decisions

| Component | Quality | Confidence | Reason | Observation | Candidate / trial | Supporting events |
|---|---|---:|---|---|---|---|
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:40` / `86475659a89042239f95826748340050` | `action:88dec47c43791522` / `None` | learning.objective_reward:d9ba15dede0e484a93945c7d66d6cec4, action.effect_observed:36f83e65bf82446382e29246dcf73f93:action-effect:0, action.effect_observed:5491d68ac5fe456e9b3326052b05c4c9:action-effect:0, action.effect_observed:c400737b4ef14e2e8cbc2996f02ba942:action-effect:0, action.effect_observed:90e952d7c0414c6ba054ce47292ab08d:action-effect:0, action.effect_observed:e2f169bf83c2497cb2db274c75f745cf:action-effect:0, action.effect_observed:c91cb9325c95482c93622faea47b9692:action-effect:0, action.effect_observed:f7dc816787c84f02b2c7147cd371becb:action-effect:0, action.effect_observed:b6087e971017427a88cdf0a8e4cd65af:action-effect:0, action.effect_observed:c62b8f8e6eca494bae14bab9f3aaee80:action-effect:0, action.effect_observed:d1dea7d31f174ed2a49eaf399ca74dd1:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:44` / `bc4fcbf337604e52a40d8288673a562b` | `action:88dec47c43791522` / `None` | learning.objective_reward:d9ba15dede0e484a93945c7d66d6cec4, action.effect_observed:36f83e65bf82446382e29246dcf73f93:action-effect:0, action.effect_observed:5491d68ac5fe456e9b3326052b05c4c9:action-effect:0, action.effect_observed:c400737b4ef14e2e8cbc2996f02ba942:action-effect:0, action.effect_observed:90e952d7c0414c6ba054ce47292ab08d:action-effect:0, action.effect_observed:e2f169bf83c2497cb2db274c75f745cf:action-effect:0, action.effect_observed:c91cb9325c95482c93622faea47b9692:action-effect:0, action.effect_observed:f7dc816787c84f02b2c7147cd371becb:action-effect:0, action.effect_observed:b6087e971017427a88cdf0a8e4cd65af:action-effect:0, action.effect_observed:c62b8f8e6eca494bae14bab9f3aaee80:action-effect:0, action.effect_observed:d1dea7d31f174ed2a49eaf399ca74dd1:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:56` / `8e284ff47db24871be075b101aa639ea` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:2502dbae3af74cb28b3d30d09b57b28b, learning.objective_reward:1a7b80ace6034d70aa5e75d19a4f6f09, learning.objective_reward:62fe018ace6a428b9c3e3a73171e799d, learning.objective_reward:1a84ae3fdb344a0da381460805a16c04, learning.objective_reward:1797d290e7a843749718570f4146ef1c, learning.objective_reward:2145ef9069a246309bd6de5998d1931e, learning.objective_reward:9f8b40acf4ba4bf98914d5d623f19555, learning.objective_reward:b9c362ddccb241ada2561cb9f98249a0, learning.objective_reward:ec4bc21f503e47b4a4fce1cc1f5dfd9c, learning.objective_reward:4d4555868a874be291adf7f515118ca7, learning.objective_reward:e2b29bb95b3f447a929d94dbc270e3f9, learning.objective_reward:4eb80f7b8026447992ffa799e3234daa, action.effect_observed:c33d7d9f6e3e473984966de15ae9034e:action-effect:0, action.effect_observed:5a22825e8426421a8522d7a7d14d3880:action-effect:0, action.effect_observed:d3752b3bbfa3426c90c4e93ee97b3c07:action-effect:0, action.effect_observed:b404b81603e84d84b5071875b1296026:action-effect:0, action.effect_observed:67badfba595448369fec774a85766e54:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:60` / `f86c728f9e1c4531962d307b37874b43` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:2502dbae3af74cb28b3d30d09b57b28b, learning.objective_reward:1a7b80ace6034d70aa5e75d19a4f6f09, learning.objective_reward:62fe018ace6a428b9c3e3a73171e799d, learning.objective_reward:1a84ae3fdb344a0da381460805a16c04, learning.objective_reward:1797d290e7a843749718570f4146ef1c, learning.objective_reward:2145ef9069a246309bd6de5998d1931e, learning.objective_reward:9f8b40acf4ba4bf98914d5d623f19555, learning.objective_reward:b9c362ddccb241ada2561cb9f98249a0, learning.objective_reward:ec4bc21f503e47b4a4fce1cc1f5dfd9c, learning.objective_reward:4d4555868a874be291adf7f515118ca7, learning.objective_reward:e2b29bb95b3f447a929d94dbc270e3f9, learning.objective_reward:4eb80f7b8026447992ffa799e3234daa, action.effect_observed:c33d7d9f6e3e473984966de15ae9034e:action-effect:0, action.effect_observed:5a22825e8426421a8522d7a7d14d3880:action-effect:0, action.effect_observed:d3752b3bbfa3426c90c4e93ee97b3c07:action-effect:0, action.effect_observed:b404b81603e84d84b5071875b1296026:action-effect:0, action.effect_observed:67badfba595448369fec774a85766e54:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:64` / `b0cd74a22301443583d3a408a7e0f80e` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:2502dbae3af74cb28b3d30d09b57b28b, learning.objective_reward:1a7b80ace6034d70aa5e75d19a4f6f09, learning.objective_reward:62fe018ace6a428b9c3e3a73171e799d, learning.objective_reward:1a84ae3fdb344a0da381460805a16c04, learning.objective_reward:1797d290e7a843749718570f4146ef1c, learning.objective_reward:2145ef9069a246309bd6de5998d1931e, learning.objective_reward:9f8b40acf4ba4bf98914d5d623f19555, learning.objective_reward:b9c362ddccb241ada2561cb9f98249a0, learning.objective_reward:ec4bc21f503e47b4a4fce1cc1f5dfd9c, learning.objective_reward:4d4555868a874be291adf7f515118ca7, learning.objective_reward:e2b29bb95b3f447a929d94dbc270e3f9, learning.objective_reward:4eb80f7b8026447992ffa799e3234daa, action.effect_observed:c33d7d9f6e3e473984966de15ae9034e:action-effect:0, action.effect_observed:5a22825e8426421a8522d7a7d14d3880:action-effect:0, action.effect_observed:d3752b3bbfa3426c90c4e93ee97b3c07:action-effect:0, action.effect_observed:b404b81603e84d84b5071875b1296026:action-effect:0, action.effect_observed:67badfba595448369fec774a85766e54:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:68` / `69e3ca5df7d740909d5b2e9370c551c7` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:2502dbae3af74cb28b3d30d09b57b28b, learning.objective_reward:1a7b80ace6034d70aa5e75d19a4f6f09, learning.objective_reward:62fe018ace6a428b9c3e3a73171e799d, learning.objective_reward:1a84ae3fdb344a0da381460805a16c04, learning.objective_reward:1797d290e7a843749718570f4146ef1c, learning.objective_reward:2145ef9069a246309bd6de5998d1931e, learning.objective_reward:9f8b40acf4ba4bf98914d5d623f19555, learning.objective_reward:b9c362ddccb241ada2561cb9f98249a0, learning.objective_reward:ec4bc21f503e47b4a4fce1cc1f5dfd9c, learning.objective_reward:4d4555868a874be291adf7f515118ca7, learning.objective_reward:e2b29bb95b3f447a929d94dbc270e3f9, learning.objective_reward:4eb80f7b8026447992ffa799e3234daa, action.effect_observed:c33d7d9f6e3e473984966de15ae9034e:action-effect:0, action.effect_observed:5a22825e8426421a8522d7a7d14d3880:action-effect:0, action.effect_observed:d3752b3bbfa3426c90c4e93ee97b3c07:action-effect:0, action.effect_observed:b404b81603e84d84b5071875b1296026:action-effect:0, action.effect_observed:67badfba595448369fec774a85766e54:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:280` / `41f3cea5141d4e29ac20c87d63cfa40b` | `action:88dec47c43791522` / `None` | learning.objective_reward:d9ba15dede0e484a93945c7d66d6cec4, action.effect_observed:36f83e65bf82446382e29246dcf73f93:action-effect:0, action.effect_observed:5491d68ac5fe456e9b3326052b05c4c9:action-effect:0, action.effect_observed:c400737b4ef14e2e8cbc2996f02ba942:action-effect:0, action.effect_observed:90e952d7c0414c6ba054ce47292ab08d:action-effect:0, action.effect_observed:e2f169bf83c2497cb2db274c75f745cf:action-effect:0, action.effect_observed:c91cb9325c95482c93622faea47b9692:action-effect:0, action.effect_observed:f7dc816787c84f02b2c7147cd371becb:action-effect:0, action.effect_observed:b6087e971017427a88cdf0a8e4cd65af:action-effect:0, action.effect_observed:c62b8f8e6eca494bae14bab9f3aaee80:action-effect:0, action.effect_observed:d1dea7d31f174ed2a49eaf399ca74dd1:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:308` / `325db71873574558b90bada4a7bea9e7` | `action:88dec47c43791522` / `None` | learning.objective_reward:d9ba15dede0e484a93945c7d66d6cec4, action.effect_observed:36f83e65bf82446382e29246dcf73f93:action-effect:0, action.effect_observed:5491d68ac5fe456e9b3326052b05c4c9:action-effect:0, action.effect_observed:c400737b4ef14e2e8cbc2996f02ba942:action-effect:0, action.effect_observed:90e952d7c0414c6ba054ce47292ab08d:action-effect:0, action.effect_observed:e2f169bf83c2497cb2db274c75f745cf:action-effect:0, action.effect_observed:c91cb9325c95482c93622faea47b9692:action-effect:0, action.effect_observed:f7dc816787c84f02b2c7147cd371becb:action-effect:0, action.effect_observed:b6087e971017427a88cdf0a8e4cd65af:action-effect:0, action.effect_observed:c62b8f8e6eca494bae14bab9f3aaee80:action-effect:0, action.effect_observed:d1dea7d31f174ed2a49eaf399ca74dd1:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:312` / `36f83e65bf82446382e29246dcf73f93` | `action:88dec47c43791522` / `None` | learning.objective_reward:d9ba15dede0e484a93945c7d66d6cec4, action.effect_observed:36f83e65bf82446382e29246dcf73f93:action-effect:0, action.effect_observed:5491d68ac5fe456e9b3326052b05c4c9:action-effect:0, action.effect_observed:c400737b4ef14e2e8cbc2996f02ba942:action-effect:0, action.effect_observed:90e952d7c0414c6ba054ce47292ab08d:action-effect:0, action.effect_observed:e2f169bf83c2497cb2db274c75f745cf:action-effect:0, action.effect_observed:c91cb9325c95482c93622faea47b9692:action-effect:0, action.effect_observed:f7dc816787c84f02b2c7147cd371becb:action-effect:0, action.effect_observed:b6087e971017427a88cdf0a8e4cd65af:action-effect:0, action.effect_observed:c62b8f8e6eca494bae14bab9f3aaee80:action-effect:0, action.effect_observed:d1dea7d31f174ed2a49eaf399ca74dd1:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:316` / `5491d68ac5fe456e9b3326052b05c4c9` | `action:88dec47c43791522` / `None` | learning.objective_reward:d9ba15dede0e484a93945c7d66d6cec4, action.effect_observed:36f83e65bf82446382e29246dcf73f93:action-effect:0, action.effect_observed:5491d68ac5fe456e9b3326052b05c4c9:action-effect:0, action.effect_observed:c400737b4ef14e2e8cbc2996f02ba942:action-effect:0, action.effect_observed:90e952d7c0414c6ba054ce47292ab08d:action-effect:0, action.effect_observed:e2f169bf83c2497cb2db274c75f745cf:action-effect:0, action.effect_observed:c91cb9325c95482c93622faea47b9692:action-effect:0, action.effect_observed:f7dc816787c84f02b2c7147cd371becb:action-effect:0, action.effect_observed:b6087e971017427a88cdf0a8e4cd65af:action-effect:0, action.effect_observed:c62b8f8e6eca494bae14bab9f3aaee80:action-effect:0, action.effect_observed:d1dea7d31f174ed2a49eaf399ca74dd1:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:320` / `c400737b4ef14e2e8cbc2996f02ba942` | `action:88dec47c43791522` / `None` | learning.objective_reward:d9ba15dede0e484a93945c7d66d6cec4, action.effect_observed:36f83e65bf82446382e29246dcf73f93:action-effect:0, action.effect_observed:5491d68ac5fe456e9b3326052b05c4c9:action-effect:0, action.effect_observed:c400737b4ef14e2e8cbc2996f02ba942:action-effect:0, action.effect_observed:90e952d7c0414c6ba054ce47292ab08d:action-effect:0, action.effect_observed:e2f169bf83c2497cb2db274c75f745cf:action-effect:0, action.effect_observed:c91cb9325c95482c93622faea47b9692:action-effect:0, action.effect_observed:f7dc816787c84f02b2c7147cd371becb:action-effect:0, action.effect_observed:b6087e971017427a88cdf0a8e4cd65af:action-effect:0, action.effect_observed:c62b8f8e6eca494bae14bab9f3aaee80:action-effect:0, action.effect_observed:d1dea7d31f174ed2a49eaf399ca74dd1:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:324` / `90e952d7c0414c6ba054ce47292ab08d` | `action:88dec47c43791522` / `None` | learning.objective_reward:d9ba15dede0e484a93945c7d66d6cec4, action.effect_observed:36f83e65bf82446382e29246dcf73f93:action-effect:0, action.effect_observed:5491d68ac5fe456e9b3326052b05c4c9:action-effect:0, action.effect_observed:c400737b4ef14e2e8cbc2996f02ba942:action-effect:0, action.effect_observed:90e952d7c0414c6ba054ce47292ab08d:action-effect:0, action.effect_observed:e2f169bf83c2497cb2db274c75f745cf:action-effect:0, action.effect_observed:c91cb9325c95482c93622faea47b9692:action-effect:0, action.effect_observed:f7dc816787c84f02b2c7147cd371becb:action-effect:0, action.effect_observed:b6087e971017427a88cdf0a8e4cd65af:action-effect:0, action.effect_observed:c62b8f8e6eca494bae14bab9f3aaee80:action-effect:0, action.effect_observed:d1dea7d31f174ed2a49eaf399ca74dd1:action-effect:0 |

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 436381836eb14bf7b7ceeae203035436, 2fdfd27dc5954798af43b2ebd2339a2b, 7aa6e1b0cb924a2baea96f3484b14f04, 4ae89268d03644e0b237b42d4ae238b6, 461516f65b9249f482c7c1aeea9ffe31 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383, action:88dec47c43791522 | 618f9b3075714cafbedfdd958e24732c, d5e7a8ee80444601889a36a828b60c3d, 33151627d81b42218cd54b65521df1e2, acdb36319a7a413db87df50efaa0dbf2, 77136c444826471da47484084b766e28, 8cadd7488e8c48149fc6bbb336fa31eb, 5be57554b2bf433faacfb299b3852971, 6473cff67b7f405ba729f24f242bf613, f183645d30e44cfdb81112d17c270fce |
| repeated_stagnation | ineffective | 0.9 | 2f77624e0e4e4cda9bafa1a421b05694, b5c1d527f7434297afc31a70f60d86bf, 5718aaf330704b4f96d4277aaa7e7652, 8eff03697948428e98fa44cbbd59f104, 638369ffe5694b368bd11173ca93d562 / action:79f5e0b637a7b713 | 610eba59428f472ebb8b5d1c16d4f7ab, 54c86d1e353d4927a0b3140faa2eb4cf, 3d492f8ecd204a5585f06975aab254e9, 3e158bd0c2a24746aba5c51e741e362e, e0aa0ca64ad14ef1bad4420d95b23c6e, d0edaa11d5dd46eab0855ebb54cf44a4, bc6d065fde68414ca517bd26d6649856, ee0b94363b264983ac9b660fcfa19b3d, 3b9715acd453434b8393964562ceaa7b |
| repeated_stagnation | ineffective | 0.9 | 2f77624e0e4e4cda9bafa1a421b05694, b5c1d527f7434297afc31a70f60d86bf, 5718aaf330704b4f96d4277aaa7e7652, 8eff03697948428e98fa44cbbd59f104, 638369ffe5694b368bd11173ca93d562 / action:79f5e0b637a7b713 | 3290a0977813457cad038c6c1672d8a3, 54c86d1e353d4927a0b3140faa2eb4cf, 3d492f8ecd204a5585f06975aab254e9, 3e158bd0c2a24746aba5c51e741e362e, e0aa0ca64ad14ef1bad4420d95b23c6e, d0edaa11d5dd46eab0855ebb54cf44a4, bc6d065fde68414ca517bd26d6649856, ee0b94363b264983ac9b660fcfa19b3d, 3b9715acd453434b8393964562ceaa7b |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `b4da2bba51164c08a42a5de3399f1121` / `gga-1:blarglike:76` | d9ba15dede0e484a93945c7d66d6cec4, 36f83e65bf82446382e29246dcf73f93:action-effect:0, 5491d68ac5fe456e9b3326052b05c4c9:action-effect:0, c400737b4ef14e2e8cbc2996f02ba942:action-effect:0, 90e952d7c0414c6ba054ce47292ab08d:action-effect:0, e2f169bf83c2497cb2db274c75f745cf:action-effect:0, c91cb9325c95482c93622faea47b9692:action-effect:0, f7dc816787c84f02b2c7147cd371becb:action-effect:0, b6087e971017427a88cdf0a8e4cd65af:action-effect:0, c62b8f8e6eca494bae14bab9f3aaee80:action-effect:0, d1dea7d31f174ed2a49eaf399ca74dd1:action-effect:0 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `fc6bf1ca301e4cf987dbb9666f1141de` / `gga-1:blarglike:192` | 4ba6f7e600bc4e1ea93b76fd6c3cccdc, 5a08b81a2cef4313bff6d859b6051c07 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c0616b629b8e4af9b943538048fc7f15` / `gga-1:blarglike:204` | 779fbcbe78ec4524b5983d666358d5e2, f9bd6b7aa883412b89ecfd1bbb2a5383 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `01e2dc206a314b01b45dde71b842b02f` / `gga-1:blarglike:208` | 36bb65dc68e04aafa54ed3fdcaede011, 9cd1a5a2fade4a0b8329294afbd678ea |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `eb4682bdf1f441939ecc7db5d97bf68c` / `gga-1:blarglike:256` | 39ec9c2acd914701a164b4b7d9286a4f, 4fd1d9049c994035aeed2c7e59bb4232 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0d1b29c44caf47938c2b3479dd76558c` / `gga-1:blarglike:284` | cf3c3f0c276a48cb9e1a46ec4926a207, 1703e0fdf68e4b9c838feadf1a9b7429 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2e22ae298ef44ed6ab3e8f615a49d922` / `gga-1:blarglike:628` | f2319973c4a34ed78c85d376ca1ab762, 3bb56fdca44146b9a8ca831b16e92377 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `fd91cc34fb2040c9bd14196d25ca3383` / `gga-1:blarglike:896` | c2b66ba253fe493592e064c55808d1c2, 936ec61557284007a3a39067b7904eea |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `7d8a1a074a0c47c992219ebd8eb08773` / `gga-1:blarglike:900` | fe9ecd16d4e84a4a99ed41e8c73bd2bb, 15cfd9e2168345fdaf4e36fa7c5c5bb2 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `3b8f2fd793884e12af7ee94968d84150` / `gga-1:blarglike:904` | 75e8e6a705f04b708d3cf6e4f4923eb9, 4bbe35dfa9e74f1ea95d354cba3fbe3a |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e2c452a2d96c4689bdd6de1ff59e856a` / `gga-1:blarglike:908` | 783281b04963402d8035f82568a5387b, 1bf831748c8e4de5afed4558d4149321 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `cbf1a655e09e465fba075b05df8512ea` / `gga-1:blarglike:916` | 79d69c6a0c1947879e7f07b46acdad65, d4182b5a8835458b8f76ed10a15c00cc |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 4 | trace_explicit_signal | a446f04b6b16483580a04c016a28bb9b, ec1fdb9b2d644aa2919957e97647a373, c6d8958fbd554d6094f18881a0eb923a, baa97c5ab5e245a8ae85466ad03ae7c7 |
| learning_failures | 33 | trace_explicit_signal | b35db4ee55564fc4a26a2bc0a2ccb947, 74d268c4a78149b49982207f30f27d5e, b40e8427bcc8482abec2825074c7b458, 9f439a9255934e8ba4b39406c1d442d2, e3c3873033f3443db394b3e6233c8aba, 1268590544dd400c91ec8947a7f415b1, 94f5c607ed014197b8ab392bff7c6c9d, 7c3c0a7a5cfa4336b302fee1be44027e |
| objective_misalignment | 4 | trace_explicit_signal | a446f04b6b16483580a04c016a28bb9b, ec1fdb9b2d644aa2919957e97647a373, c6d8958fbd554d6094f18881a0eb923a, baa97c5ab5e245a8ae85466ad03ae7c7 |
| stale_guidance | 1 | trace_explicit_signal | 131e0042be064a7c8a45d015dc2d8006 |

### Component failure categories

- **CPU:** ineffective_decision=146, insufficient_outcome_evidence=152
- **Tactical LLM:** ineffective_decision=1, insufficient_outcome_evidence=281
- **Strategic LLM:** ineffective_decision=2, insufficient_outcome_evidence=2, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 2 | 8 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1 | 38 / 70 | 20 | 14 / 0 | 2 | 12 | 13 / 46 | 13 | complete | no_compatible_confirmed_baseline=4, extraction unavailable or outside expected range=64, change_met_confidence_or_repeat_threshold=14, unchanged_within_tolerance=20, lifecycle_epoch_or_applicability_changed=8, lifecycle_state_not_applicable:success=28, lifecycle_epoch_changed=2, lifecycle_state_not_applicable:uncertain=96 | a25de956040c408c9a1bc7fb3c2f3b36, 10b82478c6e746f5ac8775ebe612db65, f9eb7d1fcc4b4bf0a03f10f667e699e6, df5ffdea68464d0aae192b70b0850739, 9544c9cdeca04c6a990392a974104f82, a08dbe2f4be4434db6469d86d1b8dc51, 564b99c99f6348ce900f594456b5d0dd, 397cda3a9ee2412ba8e77f413c753743 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 190 | 6 | 78 | available (113) | no_positive_active_gameplay_evidence=108, two_frame_activity_or_title_transition_confirmation_not_reached=108, no_confirmed_post_dispatch_gameplay_input_interval=102, feature_frame_not_fresh_valid_or_same_episode_scene=79, current_terminal_loading_or_overlay_evidence_blocks_active=18 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 19 | 7 | 7 | 9 | 0 | 5 / 66 | 19 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=15; assessment_returned_unclear=2; confirmed_execution_not_linked_to_decision=4; not_sampled_within_assessment_budget=44.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0728_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 52ebf32a83ba46639478bd86a0b606e6
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 9d3811bf98da4936bc277acb004508be, 3212e1e2492748d88fa4cc481c44dfbf, 6a15e584ccd147048424c4fbe284b4cf, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 91974457eebd4440bd607a614308b0b9
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 57.8s; refs: a25de956040c408c9a1bc7fb3c2f3b36, f9eb7d1fcc4b4bf0a03f10f667e699e6, 9544c9cdeca04c6a990392a974104f82, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 0a43ed25e3cb454e8bb4e7626a34f5cc
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: f7f48b3f45d0422c82cc3628f930c277
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b80a9813abc940abba5c2eb366bcc4f2
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e5f133debf6f4ea29c8d7179158a2044
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 0995857ac10b4ff893fb3a25655dd285, 9ca8e52c882f4142b7377858c5466e44, c5d09227e6eb4e5982187f04b6539a5e, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 466acb9938df4b8b9dc8bf30a4552b71, d4045a5b2e7543c7be852b3a78650240, b2f5d4ee40f847fc83d92a0b9a3fc6e4, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 02098d99281c42a5ba87cc25db657581
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e6b56af6706d4847b242658bcb7c50ae
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 538e5726e97a427c81ef3031faeced94
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: d0bebdd419d14d2cb457dbdbf616e01d
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 524b6097e952412dbbdfcf7f6bc79439
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 9db80a407ae24fd8a5601458d518f0c5
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: ad650a07be66428b84fb40b5ca282743
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0b229eab045044dea96ca12a1affe29e
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 5fbabfccb3bd43df9fc3b116067a01aa
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 3dc447a82c0a48ba9109a49f1e73588e
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3be092c60ccb48caafc1885831a6bc20
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 19c4e6d02e8647578a1ff85d3ea6e00b
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 8ba07a44e1964315ab029e0aa707192b, c9038ffce28346f4a51661a676877e21
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 74a1e46662264d6da38f571a021f05c9
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: bc32c6b4fc934cd5af340a5edb682b88
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 90ce33c30f624f979c8cd5fa36971273
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 57630400217c4466ad38989581ca98f6
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: edeec41ce1cd4833812eb3dcd126d063
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 8b820db69d544a2989cdd38e88980960, 5a060421a1144a5dae61106e9b225dc8
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 33151627d81b42218cd54b65521df1e2
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: c89ced6292f54e5c8f5181c579a65757, 76bc6c442e8b4054947ea36bb4cbc8c5, 965eda16525e435eb255c54e51a80ba7, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 86475659a89042239f95826748340050, bc4fcbf337604e52a40d8288673a562b
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 0725699d94be4bc49e0cddb64b0d0493
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: 757e430d29134a5cb1a73efbf8be548d
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 0e3d07847e1d44ea85baad0353cb1243
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 4d77f3d83d3d46bbbd8e6a2a1d9413c6
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=4 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: c523d6b72fe74d6387e635b1475b4153
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 026a71fb44974f4280fb1af795b7999d, ce03ecd6558844568543e0938592a02c
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 5fdcbe5a8ded480181fa7feb4b21134f
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 70595e3791f045169ee4ef8c1df85aa4, 5c2a63f5982245c98b6e77dc11778ebc
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 924a1f8cc88d4bc09e194516b75115e9
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: 33de2e704f004f65bcb7e5153d86d202
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 9dca891fcfa34c549e37c73b3e705e67
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 591ad311743a4bf2be3c9bcaa66f0175
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: 9b549f4d9f51416781aa20f8fc054225
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: cd604f488b6943748c9edf5ca93cb784, 6da14e5ec33143df95b2e03222dd4c67
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 77136c444826471da47484084b766e28
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 267fd33369954bdc8789e9858d0132ec
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 3.4s; refs: 8e284ff47db24871be075b101aa639ea, f86c728f9e1c4531962d307b37874b43, b0cd74a22301443583d3a408a7e0f80e, +1 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 092cea6cfdcd43729d2c5ff1ddcf946d
- **2.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4937480a44f6467cb753d04620ed38dc
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: a7059c8896944c3892f2be03e37cfab0
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: 1aa9a064a3964fa4b6ac9888ed5590da, 54d6c2b4204846438668f25d351737b1, 9796ca6f0d7a43e7a698333b019a9173, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 6eae6cea30f444759ade51921771746b
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.42, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.42; entities=[]; refs: ab8f3b0b9f434123bc57a51881cbcacc
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.4s; refs: 094ba8389f9e4ea0a9aabddcae72a81b, d61ad0755949426b9e651ad337daafac
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 3.6s; refs: 81e507bd1c614f71b094f97f75fc330b, cf1577236ed14550a3971d15f4fd2e32
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 87a47ed26c2b4175a0e61016d8d86117
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.42, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.42; entities=[]; refs: a1b170e22e9b41fd847558a379970d24
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 546cfd8d4bfa4bf3837a6be0abe1b790
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:709, identity=0.34, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:709"; player_identity_confidence=0.34; entities=[]; refs: 8b996bb02c3641cb983c55a86874f3e3
- **3.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:72; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 81964a519200429faa9a43db2d506b39
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:72; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 8.2s; refs: 494afca1ae8a4fa598e9af627f16f780, e2fd69c8f9a942128d0536fd59db6d00, e50a582c3013481ebaa9cf7507012338, +21 trace refs
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 8bec91f91aba4817bdb8c2e76b99698a
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:709, identity=0.34, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:709"; player_identity_confidence=0.34; entities=[]; refs: 8f66b5881077431ba9894857b84036c3
- **3.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 8a29dd6056384d48b18ccd14f0ce00f8
- **3.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:76; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=appropriate; refs: 6081f1df2fed4738a300b98e9f8def9f
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 2349907f171d404e8c9fc736f10c39df
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 48587c50d54b4e8babf0dc9e9fb17788
- **4.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:80; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 22 times through 8.2s; refs: 6300d58314e546c689d83ad3f33da6f5, 9fe81ba569ac49d8aae6da66e21f771b, bb4d4172a19a4e719a2213fd1fe5d346, +19 trace refs
- **4.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:80; expected_effect="produce the documented effect of ArrowDown"; repeated 4 times through 5.2s; refs: 2169988dca5645dea51a7abc297d3dcb, 3b400c3370ba41cdad6cc95638f621ce, 8d1a8551b70d4a41a036351ae7c11e98, +1 trace refs
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 7eceb1d744aa4780b393e62ffd618763
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: d5a3a85f28524dcd9f45fe2963467395
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: c0000c9909874eaba2145e11defef831
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: ed1ff71337cc4adca6f147e3371a7049
- **4.36s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:72; changed_cpu_decision=true; visual=unclear; refs: 3866a8e9e750403797c02f4812bb7293
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: a4d4024ab40b4a82b29cd842effbd226
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 82ea27efe0fb47faab3907dde9c91705
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 6c9cccd537bf41e38bfc517d4513a468
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: a8c40ff97fe14eb2ac30cd92b9f1dd69
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 5898c03e77194eff8e8117c6a73ea3ea
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 52163e0384c94489bfa74a10f5794895
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: ad14140021cc4bbf889fa3fc21ca1808
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 32a238a5a0f349fcae48b4eb57087954
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 2fc247e93d324c209338be5eef18cd45
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: d8fb819e34224f6f8ae1c1980b2acbae
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: ac97b7b63ab243409560ad6279bc7e85
- **5.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:112; expected_effect="produce the documented effect of ArrowDown"; refs: 3e0fd7b9a92243fc9eaa9574af4218c9
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: ce500fe1f7b049499e0091c620d69297
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 6cdf51b9216d406dbbdff89f8861b8b4
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 0a5216424f3541079d6392cbe4b7753c
- **6.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:120; expected_effect="produce the documented effect of ArrowDown"; repeated 6 times through 8.0s; refs: a03cc729b4734ac2947a1ea3dd45d2e8, 009711311de94ed3bb365391ccd21220, ae0a6f2a2b424e88a869128ace058728, +3 trace refs
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 782117d8c29d4418be47877fd3c0f7a5
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 3cd10d183499401392aca8fa3ad324ac
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 40458792642c42f1bd150044587d47cf
- **6.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:124; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 4abe1a3a86394147a2d39dc30b7bab59
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 3d6aaf4dc76e4603ac7ca646eb12e980
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 7e702c4f1c034e72aab031c60031999f
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 820347b7f2c148e19a4e748d4dc056a6
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 9863efcf90b6482cae2727545d2af631
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 348548d1be2046209fefe7ec84751a21
- **7.04s | G1/G3** Objective refined: {'primary': {'text': 'Descend to lower dungeon floors by reaching the stairs before the battery runs out, gathering nutrients along the way; score is floor number × nutrients gathe; obs=gga-1:blarglike:8; reason="The instructions establish descent and nutrient gathering as the continuing objective; the current title screen makes s; refs: 54c920eaa4d344819bd8edb616e33a78
- **7.04s | G1** Objective validated: Descend to lower dungeon floors by reaching the stairs before the battery runs out, gathering nutrients along the way; score is floor number × nutrients gathered.; obs=gga-1:blarglike:8; refs: 6b592d5a4e054cd8a331527ee25a1eb1
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 2d13a26969234fb99202d390bcdf2b85
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: bb297d4467b34255b820efbfdd17d174
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: ce59b70e0b6b4a4b86e0bfdbe696dc6e
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: c8450cb263a64177b7d50a9077f8c238
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 3bebe7c1562f4b40a71933ae270cbc5e
- **7.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:152; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: de372bf42a8d4d42a43b9a24bf583389
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 9ffb09ad94204fde9664f86203b03018
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 99248ab2c1e74ae1b1ce78d157ad8c2b
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 16dbdb1402e9463ab1aee379525b9500
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: aaf4a9c355db420eb627ec308473ac69
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.0s; refs: 16902f435931405b8b54b5b2173ca1de, cc735298ba5544ebb66d143af76af9ab
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: d94d21cafc4f4eb29e60177de695695b
- **8.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 9.4s; refs: fa98a7c7e1c14030a3b41b87b92f56f3, 7f7e5cd3a11744e59aa7d2ef5bd95d5b, bd480509510144e8990ef9cd65148731, +3 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowDown"; refs: 1ffb4d4da42f44b7b3cee8c30f76dfde
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 13.8s; refs: 397d167a5e0249eb8709033f518c8ae6, 07f5cef99a3e4b33a8e20dfc53fae98e, a15e8ad1a965485db6a854db23f1f5e2, +25 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 1b9d3846cee34352835b7c8eb1f8c44c
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 3f82aea9cf354eb2a0fd5d11c1a9b9b0
- **8.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: e3f7ae6362e643c6822b18a2c2f5c65a
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 9dfa82641d8c4bd98ca903138b8e01dc
- **8.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:176; expected_effect="produce the documented effect of ArrowRight"; repeated 13 times through 13.6s; refs: 8062935533ca4832a419f1cb1162f1b6, 122ebb363e5b4223ae35e1feac9d9f4f, 423d73dc4abb4879a596a7f6c36af70b, +10 trace refs
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: eac2b5163faa4c838091efc7fe16cb6e
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: e0d9451e8cfd41889f457cfbd482b5db
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: e8d71df1bfc94a92b8a74603a1d92aba
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: a355a0e7456044debd063b094edefda3
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 394f1e0eafd34641942bc7f5c1af569b
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 2d9348ba20154c75b781b89a11bcdd74
- **9.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:192; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 9.8s; refs: 10bc0703883747d184672c3aac7594a7, 4318b670d74d4559b4ee42237acb363c
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 36c086f364cf47f28f03a36d46f83f26
- **9.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:192; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 04904f8740634af5af7e4158453334d3
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 9818309514ca4769a82fc6b898dcdf41
- **9.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: d1b99fe7aef840d98fa1e83e341e64cc
- **10.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:200; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 10.2s; refs: ed0a7c969ae7480893d331e0b90043b4, a12232fda63f49d3bbbc506cf2e5baf0
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 5863af24a290456488f1cf97666ecd5e
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: e2bb217c65d846aaa0f275234261156f
- **10.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:204; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: a50da042c9274d68bb297a423675a661
- **10.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:208; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 10.6s; refs: 8a74b0293f5349b68eec609b98b03691, 12fd6bfcb1f24639990e6958376f0776
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: de9626202a014320b031725b48547e2b
- **10.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:208; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 2e12052fb535431d9b741ec7c5b61902
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: efe60fa2d0ac40b5bcc5587d4e205303
- **10.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 06ff857daca948bdba48ff90099b1fd6
- **10.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:216; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 10 times through 12.6s; refs: 4aedfadf656e4c29b3f7dab279bd3f63, 35864703772041eab105dcebe031a525, dd16b843e03948ca9a5a7cde2c104790, +7 trace refs
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: e8569d7a296b4cb9bfba7bbca5071cc3
- **10.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: fbc7888226eb4bd3ad2d493decac4c95
- **10.81s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 258 times through 79.17407695704605s; refs: 2f6c0c7081fc47c18bf6dcb1ce6e2337, 669a70f0031345679b529754aa300fd9, aac31524c134422fa577df89ccdf75ec, +255 trace refs
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 6d53ab6f3dc94ca3881379844cf918e1
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: a12e4a4a34dd4a75834709f4bd1e8468
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: a8487974036d4d63800a000c1600f745
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 9973bb915788424688ac052aaa8ebb95
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: f0f6e8c246514218b92858b293ca2710
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: d4f95a702bc44c3d9e15a200f80ab770
- **11.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 254fc7168a1845d6b520d29c612c87b7
- **11.80s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:236; repeated 3 times through 50.6s; refs: 7dac5407573844599fca4e2f56882f5c, 82eef1084a7e427eb9630638d419a4e2, 7dfda9d247aa459fa43b4d91183c4685
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 514065dcf1c846dd91a23f8139d99756
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 494093e72a044671a90d93a8b76e3ac1
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: d4bc181bad1b48e38d530cace2cb1d35
- **12.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 05a1f035471849ab80ff4d02ec60ddc6
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 6e682e61df9145ee8a95beb78c228e2e
- **12.38s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:192; repeated 48 times through 79.18023213802371s; refs: 28dfb8add2d34335a80ff542e8c9b2e3, 5f3ad31092394a7689c98ab86b06d916, 9f0334ef0b6049c5bc905c3f62992d73, +45 trace refs
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 220a1e08c5724c9892ec862587f94e8a
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 3c3f6137877c4385bc0f93d1ad5a0831
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 349ee8227a2b4d839ad4196af5e6dd9a
- **12.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 23685173842d4d45aa8f5696a5524e8e
- **12.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:256; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 13.0s; refs: ccfd0ce2866d42218807decad9fd3202, faa845e12bde49f19e3278332f3976a2
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 3b1c3c0765aa42109f425bbb431a8d70
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 1fc62ed2caca493692d4ce54a69414a2
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 5bea3bc1cca54d189b98d886070846e8
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: a6451b507a0f4c50b10604e2cf462436
- **13.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:264; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 13.8s; refs: 14e69bfd0a924eda974676bb5c738cca, a059758b61844f8cb6e44283b610a7be, c4dd18431e904327a9ca9f28f7fe7abd, +1 trace refs
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 84c81bb3e4c34dedb986ddaf45a4322a
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 6418168767f145b689a3c4c6cda349b0
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 4b9aa49f749547448eaca46a3ac9eb00
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 170b503c8e254dac9997ae834ec4818c
- **13.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:276; refs: 34289e83f356414e968c1e4b8ae2bfb9
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: b05b07ef171048958f28a6f00d4eef86
- **14.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:280; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 33 times through 20.4s; refs: d97be0d8bf0f4494bbe655980d7569c7, 6d20b8ef66274f7b9d62491753899d94, 9a8f4b7fa81d4dc4a1a1c66b05614acb, +30 trace refs
- **14.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:280; expected_effect="produce the documented effect of ArrowRight"; refs: b38fa86b60e54f8096610970c0d87228
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 41f3cea5141d4e29ac20c87d63cfa40b
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: af0fffda294c433aa6b62a045414da57
- **14.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: fe2a37161fa540dfbdfb61ec61bb2c4c
- **14.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:284; state="success"; refs: 8a479eee5efb43af9d638734841611de
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 0a5edc7174294fcba69f9678e0b46a89
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 65c5662de3604bd5b72e68dfd21e9080
- **14.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 8248d4a6b58d459cad0c35e5cdec208c
- **14.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 319a880191db450bbbf8b6cd075f99af
- **14.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:288; expected_effect="produce the documented effect of ArrowLeft"; refs: a2cc821f425949a0ac4e0652a6fa5d99
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 5556ddac1c9e4d6290ea2d53403ddb6e
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.2s; refs: 46eef4bbaaae4cfeb06889ad71f7267f, 710f6c739c7044749bfaa9174ed07d36, 9f42c8171b9b4d00837a0e5e9ea35ba1, +2 trace refs
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: 2ea53c9114134467b7863312bab469ce
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 5e303fd4169d4033ab3b0aec6c4db356
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 5c1c2a0a633d40249687b8b7c1ef969c
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: 8badc251da1e4c008cac967906a11c62
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 774b22ebc17543da853e3cb114481222
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 455d62fe87fa475ba9f3a5f09e66918f
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; refs: 849a184c343a4e2fb427411e4a296ad7
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 09a7b691d1c34cb0b667bf2f62c8c807
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: 262c4f94ccda477a862030e0a4a2d8e6
- **15.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:304; expected_effect="produce the documented effect of ArrowLeft"; refs: 08d85e5718dc4a0b9f419cc8f6fdae91
- **15.20s | G2** Lifecycle success; obs=gga-1:blarglike:304; state="success"; refs: 5da47e59cb51427da3cb8e9e4b67d7d5
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: c8f6f8d1936b4d109dd78d5555b348bc
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.18, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.18; entities=[]; refs: a552266184614d229baf72e62afd0c62
- **15.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 27c6f19f2764424d9416a992bf6ace0b
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 20.4s; refs: 325db71873574558b90bada4a7bea9e7, 36f83e65bf82446382e29246dcf73f93, 5491d68ac5fe456e9b3326052b05c4c9, +23 trace refs
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 7a15e097ae2a467dab3d1ca057c97f7e
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4241, identity=0.02, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:4241"; player_identity_confidence=0.02; entities=[]; refs: 351cffbc8c5c4ff295eb5cc62fe6df0d
- **15.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e06ab817a9884ad8943b033b6615c03b
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 8c478ecf3e94480db5222f7dd89eba8d
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: c79f89c2e19c49e791f99aec25d6d37c
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3047, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:3047"; player_identity_confidence=0.12; entities=[]; refs: a5921c049e344442a76f04ddb85d487f
- **15.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:316; expected_effect="produce the documented effect of ArrowLeft"; repeated 12 times through 20.2s; refs: 5be57554b2bf433faacfb299b3852971, f183645d30e44cfdb81112d17c270fce, 688463f2227d4ffbb035dfe3dc092073, +9 trace refs
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 1c3d2efa93ee4979abe2b314a4e8e920
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: eb60c5aa90f0441c9184848cbbd69f7a
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3047, identity=0.12, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:3047"; player_identity_confidence=0.12; entities=[]; refs: e1a4f47f41fe4a4f983f922659d3d1a3
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: 4571a1a7a6f9440fbfd046e7e49ec025
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: 8a23bb4e025947f9b6a5770d9a410ff0
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3800, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:3800"; player_identity_confidence=0.0; entities=[]; refs: 0af99a07eeed4d3e9e3bf34bfcaab633
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 6846d135cc5a43f88c8148e391acfced
- **16.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:324; refs: b15da415c885477db1814be4e66a48f0
- **16.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4121, identity=0.32, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:324; player_track_id="cpu-provisional:gga-1:blarglike:4121"; player_identity_confidence=0.32; entities=[]; refs: f392b85b76e54b22b1242f838e35bc11
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: 97fff067e0544cfea71a22ff92196834
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 8384032be45b4c5293f69aa615a3e5ee
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4121, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4121"; player_identity_confidence=0.0; entities=[]; refs: b302dea8b553419892345761d9c4152d
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; refs: 8f98b66be74a42988033335a51e6f263
- **16.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:332; refs: df8d348bde9e47e7a174eaacd3c4f14f
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4468, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4468"; player_identity_confidence=0.54; entities=[]; refs: dfcfd1839545404c808a0c4ef6a5f560
- **16.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:336; state="active"; refs: 165baaa12c75408294574f3e968c13bb
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 3384318f82354c5cab69478c1486b580
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4468, identity=0.24, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4468"; player_identity_confidence=0.24; entities=[]; refs: cf16e36ab8134fb9a4b5b20304e192d6
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: e00b979849e14a038e8da6773991ba3d
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4394, identity=0.32, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4394"; player_identity_confidence=0.32; entities=[]; refs: 705b19ec20e9497ab41fe3f9622a2095
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: af30fa90c20743b9819991c3db6fae0d
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4394, identity=0.32, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4394"; player_identity_confidence=0.32; entities=[]; refs: 71c326a8e44944138de1d1bce2207bfd
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 95b2f69d1f48480e8981c60c7231d7b0
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4722, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4722"; player_identity_confidence=0.36; entities=[]; refs: c62d439b4c134686a76f0375931d5388
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 6d58638407c14ca194c7b79659819218
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4722, identity=0.36, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4722"; player_identity_confidence=0.36; entities=[]; refs: 1d2ce1d3c3f4422cac7eeb181509109a
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 85b790ca5b194664acfe71ba85e6a26c
- **17.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4526, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_track_id="cpu-provisional:gga-1:blarglike:4526"; player_identity_confidence=0.36; entities=[]; refs: 5d3c720d30a043eda150d63e53cd9fe7
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: b83f94263bf94e5ea942ed67a098ce6b
- **18.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4526, identity=0.36, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:360; player_track_id="cpu-provisional:gga-1:blarglike:4526"; player_identity_confidence=0.36; entities=[]; refs: c6f321235b3c4662a5d940a8c2512e59
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 09f24ee37f7045d9a65ba55408fa0d2c
- **18.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:364; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e6a82051a1bb4e0d94417120d28717f9
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 60518db3acd7403e9c3c763fcfa5a951
- **18.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:368; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8c9bbd5e1f1344019abdb7de802fb526
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 7c591a8281a8412c84f9191a8a8c8bc4
- **18.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e45a584f01fd4ad494791666b4d02f4d
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: fd82d11e1b18424f8da98c7ef7413667
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aaed29e34937465a82f5689e12e315bb
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 29a3bb985f844def883b6ec80db2083c
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 74b790ea835a4e7f856038a4571da6a2
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: e601f2b235a042899ceb59f9fb182498
- **19.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 46a99d6658cf43a7ad8f31e642e54f24
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 3b9fe54ccd1548788b7b0995030786af
- **19.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:392; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a44866b2f09346229d51af52c7b06c5d
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 9f8ad43c4c794faaab7e26493417f5eb
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 2e4025996a15460a83bcf546242131cd
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: b49db0ca14a444ebba1216ea68a7b7e8
- **20.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:408; repeated 2 times through 22.2s; refs: ea45f0c53808495ebe7f70ffd2927445, 73b16482326b474aa3984742fecaa492
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 1563a96d173c48dda904b3e581330ba5
- **20.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:412; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 36 times through 27.6s; refs: 8e62e0409cec45da931f1b4db7ac6058, 959d428d3af04396b8e8821fa010ce1f, b922bfcffcd4442c9e8da825bbc33751, +33 trace refs
- **20.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:412; expected_effect="produce the documented effect of ArrowLeft"; refs: 30a88dd7dfb840d9897766be118877a8
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:412; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 26.0s; refs: b2a6bebd7e1b46ed821a0b490714cc71, 70614314ee534ecdbf2fe8cdebd3d3d5, 278289bb8b0946a8bfbcdc286a3b3262, +25 trace refs
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 6184781621e14584aaf24eeae322a353
- **20.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: bbdd103818584ec183e39d20c82d3bf8
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: c6d026154e5f4c8d8f212aab90aaf092
- **21.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:420; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 23.0s; refs: 359fd419e395452ca2f96f88ec751327, 594c682ae7f846c8b49afae6e74473e6, e34f8a3ddf604eaf88d88f9d2af186a6, +3 trace refs
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 73ef5b9cfaa0489d81d45375ce4fb822
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 38681c7bad004641adc9f1bd795e4c6e
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: a1f66a639fa74ae3a2310787770715b2
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1d972669c8a847d9b5978f42d3d14a2b
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 57d8986d13fe409580450d8cd90c6d8d
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 4eb328d0b9bf4be4b19901ed86c3faf3
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 990d83818e4e4705ae9d26c6c44e8ca6
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 8c48b5778d88482abf7c5b72dcb0ed4d
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 3730e3a4dd8148cfabcb398783dfe684
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 23c3d0ee83ae4cf2bd792d2f80b0aa8a
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: bc2b3c2ac75b4566aab8990281f4498e
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: 1613060eab3242a2ae57e5de479287f5
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 936691eef0924c1ba060fb6d0f9ee0bd
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: f9c547c68ee94512b1ce83dae57224ac
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowUp"; refs: 4dc63c7a236d449c8d4d208e152039a2
- **23.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:464; refs: d4d3d83c75cf4ea5924aa131435465ef
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bf3101a20ab64e7495ab052f0472baf9
- **23.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:468; refs: c9dfe7bb9c684c11b49f5d605f2e79cb
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f541e9ef415f4147998e00baa3ce65c5
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 25.6s; refs: 64e4a2bee90b4edbb4e4a6f70082446e, 4dde503879bb427da7e1ae8bf18be741, ea9f5e1eaaa04aa691dfdb14d6c00d76, +3 trace refs
- **23.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:472; refs: 2787caf1bbdc41099decfb378477b0fc
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8eb23638fdb44cf6b646be63cb9fa017
- **23.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:476; refs: c2e972b846e640bf853d58f937703fd6
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e0bd2dd962874e578d242f36a553073c
- **24.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:480; refs: defca8addd004d598121a511c60016b2
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4ba8bb7b606f4fc0bf152ae1af48519d
- **24.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:484; refs: 253782e6f69347f0a9112925c87c625d
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b19e021f51aa46a9b8ff0ba47992f874
- **24.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:488; refs: fdf3af8fccd14ded90c8d90522d3b6d6
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ffb2187223644a2fb2aef84a6de1d83d
- **24.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:492; refs: 040c0473d1aa4958a30fe277f1757c89
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 115b222743fe4a289f0ddacb654c79a5
- **24.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:496; refs: e013e7b36a5c4137a92147b62410f4b9
- **25.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:500; refs: 8f77c9e58415418fb4232b935b7305e2
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6eb03a75392041829f8c90bc00927c45
- **25.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:504; refs: 4736c008933f48e89883632905c441d1
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 858e2b4f2a454f6bafb944def416943e
- **25.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:508; refs: 9209daced3a5408f9e5e2883b034b607
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: be79ac09593d4782996ba52e85bc8ecc
- **25.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:512; refs: dd4d1488e14c4147821f7fc7824b149b
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1bf2708f63fa4378a3e8f34bf9992053
- **25.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:516; repeated 2 times through 32.4s; refs: 3d92d2e44b484d618a5d2f9eee05f9aa, 3f80d4bde98c4de980a2ec196f03493a
- **25.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:516; refs: 3cd29576e3e243d8a2dda44b1eff37bc
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 128c7ea4b0374bba87f067541cff1fc0
- **26.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:520; expected_effect="produce the documented effect of ArrowUp"; repeated 27 times through 31.2s; refs: 083118fc9e6144c9ad0fd500a913881a, ed043f3e10524d4899d76cc89ef5058c, 6f68f731f9974fa5886baa4bac69f22b, +24 trace refs
- **26.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:520; refs: 40ece879f990493fbe0c197b541c3d4f
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 97233972e9b44d8f952a0f3fd41a4fbf
- **26.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:524; state="success"; refs: 7b144ad84ef24e7c9f307a299d078424
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: d14f49471a4e43acaad12a072e5ebec9
- **26.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:524; refs: 1bf5066494b5418f948bc88eb97e2800
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4f27995d2045428c8fb24afdf4857d4b
- **26.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 90efd4458a4d4509b7d651a2c9fd77b5
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: fc6e2d157d024d78b33946917842f1a0
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:528; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.2s; refs: 331e872650ea41b6aedffbc13f44f3f3, 73c37ca83239405dbe7935a8ea70602d, 4a938cef0ad9461a9d5a47bb2daac64b, +2 trace refs
- **26.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:528; refs: e45991b52b414953aea48407b7532a21
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bc440989136a446788dde517a2ca6c22
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; refs: 40e89891ffc34efdbb3aec7c5bd4eca4
- **26.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:532; refs: 77340ce93b234adb91f669047fd23749
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2efc062089134f84b6258c8e2b1e7ac7
- **26.80s | G2** Lifecycle success; obs=gga-1:blarglike:536; state="success"; refs: e03f1081ef524bc48c01b9e731310908
- **26.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:536; refs: ccebe7c9ef034f2ea5df85c9642f5481
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bd1c3b24a2ca4ad8a1f6ff599795a559
- **27.00s | G2** Lifecycle success; obs=gga-1:blarglike:540; state="success"; refs: 6c7da257703a442085bc05926ea481a5
- **27.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:540; refs: b960997668e54813857081fff1b5ee30
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7581, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:7581"; player_identity_confidence=0.0; entities=[]; refs: faa136ca581f4cd1923211cabebb18eb
- **27.20s | G2** Lifecycle success; obs=gga-1:blarglike:544; state="success"; refs: 3e6c41b709424571a9f4e7f6a886f67c
- **27.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:544; refs: 939d984a4ff44bd884b55e08cd7fa931
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7581, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:7581"; player_identity_confidence=0.0; entities=[]; refs: 97ae9b7bcda149c8b128859b7c959d53
- **27.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: 08d4b695f21542d3b094463b013df64c
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:548; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 31.0s; refs: 54f894f21ed448d18fa2ca9ea548e9e0, c33d7d9f6e3e473984966de15ae9034e, 5a22825e8426421a8522d7a7d14d3880, +16 trace refs
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: 78d4bfc1d1f7459b91dc785b263c9bf5
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4397, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:4397"; player_identity_confidence=0.0; entities=[]; refs: 679d019b0f6e44f1a2db741f1143d12b
- **27.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e15e86a9fe374c2bb5e6b5ee2379c1c3
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: 7ae9b97aaccc4b25a0a8b6f883c51b41
- **27.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:552; refs: e98653cbefee41909fc097af7f51c9b3
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4397, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:4397"; player_identity_confidence=0.0; entities=[]; refs: d1549bac1c094f7fb9e9ad4d57237125
- **27.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:556; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 28.4s; refs: b839bd676f634ba98b74c03779f9a9c2, b6fa9213374f43b7a1600274d807387b, 0af7b791ae114fe88206cf21fecd2146, +1 trace refs
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: 127f57f3756b420fb96181da805170d6
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: 8150c608b5c3443f8f44ba6e8d1ec5f6
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7776, identity=0.34, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:7776"; player_identity_confidence=0.34; entities=[]; refs: d8ca748a440740adb0c93e326f121c7f
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: 9dcc8351db7f48e887cd5427bb3361a4
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: ebe8a4451fd64b1ba59fad26ad2af4ce
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7776, identity=0.34, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:7776"; player_identity_confidence=0.34; entities=[]; refs: 553ee6f18a7246e1982e2379c3bba945
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: febec373f12a4706897156a9aa63239d
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: 2a49f992b57c4edea6dda2dcf487808c
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7776, identity=0.51, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:7776"; player_identity_confidence=0.51; entities=[]; refs: bf5b7fe176874453b633fbe7857d1d6d
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; refs: 8f597e02f0eb4045a9fd52d5a1c22b82
- **28.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:568; refs: e9e68602d5ef40b5926438d3de37f125
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7776, identity=0.49, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:7776"; player_identity_confidence=0.49; entities=[]; refs: 3c0bb29fb29a4b658551910033d968df
- **28.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:572; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 13 times through 31.0s; refs: 9f748a837ff64454873a94e233023e56, 61cb455536e94988b10afeeb029fede2, 2d57323a53cc49cc8cff3f800f154e3a, +10 trace refs
- **28.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:572; state="uncertain"; repeated 10 times through 30.4s; refs: f6622a3e476a4a42b9c3926acc68d9cc, 9bb8c84499814133b083c7eb61840869, 7793b26299db4ef9b95f3b5335e1438d, +7 trace refs
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: 7809d0c5534e48e5acbefec8f9eb21a8
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7890, identity=0.65, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:7890"; player_identity_confidence=0.65; entities=[]; refs: 2065718e2ac44efdba303874d7211c50
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: aadf227f6eec4d09a19569afa3c4dfea
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7951, identity=0.65, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:7951"; player_identity_confidence=0.65; entities=[]; refs: 66b0c14571a64332b606a06325562ba1
- **29.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:580; refs: f636fe6a93ed4e7691c572fa6d4c3e86
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8001, identity=0.65, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:8001"; player_identity_confidence=0.65; entities=[]; refs: 51d3247662844ec49f9f5851223bc8a7
- **29.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:584; refs: b12a7a11324049da86d7ea50a701e139
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8001, identity=0.65, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:8001"; player_identity_confidence=0.65; entities=[]; refs: a56775596461475e84123fee183bbb19
- **29.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:588; refs: d6a38e97d1904048b93a44bbe09984bc
- **29.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: baa10c53fb6a4fb589ead3369a330f28
- **29.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:592; refs: b89002376b1241a4b7f04dd059fca8fa
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b7aa4e96a09c4292b2652b145931ce62
- **29.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:596; refs: 5c30f5d81e764fa1ac202a719ac3b51a
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1c1140d8f9d7464ca30d08ed43aa9f99
- **30.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:600; refs: a9d359d81e4c44df92026961b7af8918
- **30.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.70, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:600; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.7; entities=[]; refs: 2eab715ae865408c8c4be338713a2411
- **30.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:604; refs: 2c7f6d94abdd45b6aa1eed20ac29fbd4
- **30.20s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.76, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.76; entities=[]; refs: a442b007418d4802aacb3c8d48c9bdda
- **30.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:608; refs: a169c46e8c6242b59f85367ea08087ef
- **30.40s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.79, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: afb771340b4b4cf4a0746c962dbcfb77
- **30.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:612; state="active"; refs: 08cfa648fece4d6cbfa90d20d1690708
- **30.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:612; refs: 2da8149db4bc40d59c8d6efa6ab50c1d
- **30.60s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.82, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.82; entities=[]; refs: 18f95c844aef4fc3b28b6b19b96d16da
- **30.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:616; refs: 5dfed62125ab4f16af7d2784fac6c802
- **30.80s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.84, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.84; entities=[]; refs: 9fe2381659584aae9aba998199b818d7
- **31.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:620; refs: 9a616de2c3144fb1ac0e188c423ad8fb
- **31.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: b3f6666205bf4ec684848bfe9f65fb1b
- **31.10s | G6** Learning update: action_sequence; obs=gga-1:blarglike:476; outcome="repeated_stagnation"; repeated 3 times through 51.40596590703353s; refs: 618f9b3075714cafbedfdd958e24732c, 610eba59428f472ebb8b5d1c16d4f7ab, 3290a0977813457cad038c6c1672d8a3
- **31.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:624; behavior="follow target:battery pickup:begin run:entity:018ce252ae:battery pickup:1"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before play.", "_behavio; target_id="entity:018ce252ae:battery_pickup:1"; visual=inappropriate; refs: 3605dd50c8e549728c25105f0e4982ac
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:624; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=inappropriate; refs: c72733acc0fc415093fe3f89e3db1e03
- **31.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:624; refs: 4e00ada795c04becaa52e6bc6687d29f
- **31.20s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.88, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: a708e607623c43cca1861c74d554b4c6
- **31.40s | G4** Physical input dispatched: ArrowDown; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before play.", "_behavio; refs: f67b68f3f2094369b683f47721860db8
- **31.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:628; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 96783f6aaeeb4b27b9bcfda5edcb8c5f
- **31.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:628; expected_effect="follow target:battery pickup:begin run:entity:018ce252ae:battery pickup:1"; refs: a54911f5848f469da0b06bfde145eeb4
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:628; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: defd53c3ea0d4066b483dd00a26dad86
- **31.40s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:628; refs: cad1e3d0cd274bfbb399732b2918ca09
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 43a157ca3c9945a89ebeaf8e6dfbc844
- **31.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:632; behavior="follow target:battery pickup:begin run:entity:018ce252ae:battery pickup:2"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before play.", "_behavio; target_id="entity:018ce252ae:battery_pickup:2"; visual=unclear; refs: 0528dbba41314bc1b3375d40fac45d91
- **31.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:632; expected_effect="produce the documented effect of ArrowDown"; refs: 105bd145a0c8485b8fbaecadf3aa835c
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:632; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 9c7e00a6e7414b6785c63e7ec922f0aa
- **31.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:632; refs: 78f89769f9eb4668aea4cf97ab37b3f4
- **31.60s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.90, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:632; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: c84c35055d9b49e48a6c31b09e9f97c3
- **31.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:636; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: c795106bd44346d381153178ed3316c7
- **31.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:636; expected_effect="follow target:battery pickup:begin run:entity:018ce252ae:battery pickup:2"; refs: 255419f486224c20924bffe8329507e5
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:636; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 843c9e0a33a84432b0285056c16e6492
- **31.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:636; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 8ebb444ecbdc4669a0ad138dd529e9a7
- **32.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:640; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 32.6s; refs: 259588a290874a68b06f8257e0d2ee65, 2bfdc81cb62e4ce9be10122e1bfcf017, 35dbb6aa28644cf183b1ef62637d74e2, +1 trace refs
- **32.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:640; expected_effect="produce the documented effect of ArrowDown"; refs: 83484086837742ddbda162704864223c
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:640; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 32.6s; refs: 916a2d65aefd4d66b67e5a0e161112ad, 1d866958711943cfbb1a6797412f348a, 99e1fc43a21142acb3454920e654a91e, +1 trace refs
- **32.00s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:636; refs: 8f402250ae9f497997c4453daf577df9
- **32.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:640; refs: 178420fbdcca4c83ba259f4a1a3e70bf
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 5729103748f24c2385e02c8f21011c00
- **32.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 5ac204ff23014d9e831495677484ab25
- **32.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:644; expected_effect="produce the documented effect of ArrowRight"; repeated 4 times through 32.8s; refs: 6d3c6527e91f407aa5c9bfc31a089298, cb3772811d574080baac6291562107a8, 1f0f6ce5608347c0b6ff2eb7ba41ae3c, +1 trace refs
- **32.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:644; refs: 2369c7314d29413fadee9e66f44a4079
- **32.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:648; refs: fa78103002144a1f82b798d9d483c622
- **32.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:652; refs: 5d59cba000824dd49bcb1b1a86a5c14a
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 34c7156f3e6f45a79a9c9b899082796d
- **32.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:656; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 10 times through 34.6s; refs: 770902d6f39046ddb1f2828e74be8bf1, 5c7dc0dc90634296b36ffd205bc8b040, 3884467cbf474042aa99f4c3981a5ce6, +7 trace refs
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 34.6s; refs: 3d2091e48f3149b9b2a0cc491cc60ec9, 6b45f800963f4bb0b9a84ac5468850b8, 09633a9f3c46418184c303aa13b8d627, +7 trace refs
- **32.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:656; refs: 83827dd94c304a5e92c11e41ef0acf4f
- **33.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f21be9cf61b844eeb3881afcbb86cbe5
- **33.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:660; refs: f1f833aad0a54f0ca4be0b7f4719c41a
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 44212f39c4754f78a61e63e7fc266869
- **33.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:664; expected_effect="produce the documented effect of ArrowDown"; repeated 5 times through 34.8s; refs: afbd0f5fea3c4590bcc6a62720815906, 652c89aa66814310beeaa1538075c3a7, 0cb00c8b035e43e88f4a9f28a404c407, +2 trace refs
- **33.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:664; refs: bddd062adaef4c38826bc0082c181057
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 76f02a11537545d0921488fab7a1759c
- **33.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:668; refs: dbfe7377e73e4e428df6e8ae8a3f5038
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 73e2a415013f4ff5a6e99f88d1a543c5
- **33.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:672; refs: 393315146be34f86a5a60314aa94fe4b
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4ad37cd062404880831607f8e5233f6f
- **33.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:676; refs: af65ee15a84d47e087e9e035db23f862
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4ed732cb8a5c4f8c9f12754f06bc2dcb
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=97 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=97; refs: 4f6c5c932ca24c678ad8a274da9b5371
- **34.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:680; refs: 138e29233fed43ada35db019c6550ad5
- **34.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:684; refs: 19f4fc6b1fb64a3a8c2ff0ea2825e092
- **34.20s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:684; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 20f96fb99d4a4bcda25a84c148736321
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=100 (+64 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=100; refs: 2bcd23d12be347c89c5c2b180a9ffba0
- **34.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:688; refs: afe3d0e202b144cb9883c64a163b8293
- **34.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:692; refs: c4357a8ad6b849a5803b57b22111f359
- **34.60s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.92, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:692; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.92; entities=[]; refs: 59cad20a21e2461fb9a9beef50355121
- **34.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:696; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 48b1380861b342ce954f345fd630bcea
- **34.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:696; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 35.0s; refs: 7fe849399cec4df2853ef4126df7c0a2, 915e9482e94c4cef808b04ea0edf178a
- **34.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:696; refs: c90a39fb9d6345d5a3841181071c7b33
- **34.80s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.95, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:696; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 269a30253102472fb290fbc04a398818
- **35.00s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: e4c24dd507694019879830bf079af503
- **35.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:700; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before play.", "_behavio; expected_effect="produce the documented effect of ArrowLeft"; visual=appropriate; refs: 5eb71ee53a264a7581958f88ff5bb8b7
- **35.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:700; expected_effect="produce the documented effect of ArrowLeft"; refs: a65f789344d642bc92c54cb79e3caf31
- **35.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:700; refs: dd65f310f3654f8aba1dd17b36d3192c
- **35.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:700; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 149d75f669c6451f84b303bded5d377b
- **35.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:704; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 35.8s; refs: 8a7a0433168449a0816749af34e6648b, 7cff639f176a46f786fb4271b239002b, 5a333b92af7f43f7ac272217291a06c1, +1 trace refs
- **35.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:704; expected_effect="follow path:region:begin run:general"; refs: b1a548ba1d0443b0bfc52fc509e15e15
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:704; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 35.8s; refs: 57fae438a7934e33ae2db3f6f46c9dcd, efec0bbadcbb4307a0e0e40868917912, 35dba3e8102d49d881fc3f0a3606c3d4, +1 trace refs
- **35.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:704; refs: df9899818fec4561a3b48073776a82b2
- **35.20s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:704; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: f43d43d900374296948416daedf01f7d
- **35.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 71a7f440d61b48a78e2873b047285601
- **35.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:708; refs: 7e92fcdf2ae541bd849c802d8d2605c1
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 4f2380d261fc4562af0942484fafcc4b
- **35.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:712; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 36.0s; refs: c39bba4e4135472eb2e70a5a412a27ef, b126f60ee9794c4d972f51f7e90f86d0
- **35.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:712; refs: 11650d707e504c2e871712c0b3c3c31b
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3e1fe00581d148509b3f4fc35c108de0
- **35.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:716; refs: 6e53d662b78f4619bdc6ad4188ada4d1
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=91 (+64 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=91; refs: 5127d73c473943eba16161e19c8921b1
- **36.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:720; behavior="follow target:nutrient flower:begin run:entity:74b17bd3e4:nutrient flower:33"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before play.", "_behavio; target_id="entity:74b17bd3e4:nutrient_flower:33"; visual=inappropriate; refs: bbc5daa9d44541deb2e4de9b3b894dcb
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:720; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=inappropriate; refs: 0f609f69d6de458ba66cacdabf3f6d78
- **36.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.96, position=unknown, entities=92 (+64 provisional); obs=gga-1:blarglike:720; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 92f8b10911974d2d9aeeb70d2b2cedce
- **36.20s | G4** Physical input dispatched: ArrowRight; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before play.", "_behavio; refs: 547b87eec38d4e439b1840640e18092d
- **36.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:724; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 19 times through 39.8s; refs: ca89782413ac4ad9a9398703508f6329, 8ea9b76bf80641a2b7ddb12ceba1d83a, 5c61aa51b1174d3da741382af4341407, +16 trace refs
- **36.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:724; expected_effect="follow target:nutrient flower:begin run:entity:74b17bd3e4:nutrient flower:33"; refs: a8896e2323a549b883c2250327d6c5dc
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:724; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 38.2s; refs: 6e79aecbbe2d4615b6dc90c23abb6890, a5a005f6c72b4210a987b055bced2069, 569f95a99cf044eab2e6f2c35ecb0243, +8 trace refs
- **36.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:720; refs: 4320aa5f3a5d4b44b87845891903f8b0
- **36.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:724; refs: 4e74e3b2408e4fd5a82899009d0be886
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=102 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=102; refs: 8347c9316e304f23ba86da5c87fa332f
- **36.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 81821a71d30e4a01b9bb84e23fbb90d5
- **36.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:728; refs: 5680ea40d0f8424eb36345bf6ce8844e
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d403dfca80514c4fb23e26bbb9599c5b
- **36.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:732; expected_effect="produce the documented effect of ArrowDown"; repeated 6 times through 38.6s; refs: 93ce660671254253ba759663305e2c17, 276c0584f33f412395c8d59ac56d3cc4, a3e5d1f2abff4a5cab4df3ee080c983d, +3 trace refs
- **36.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:732; refs: 05854d4ba6a84c1db9ecafad8353b06a
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a5edd4f66ef94b86b1821570eb849a50
- **36.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:736; refs: 89a172239ef944fd8654f7516c03f53a
- **37.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:740; refs: e5fbbce7c9ee4272a0f6f0eb534833c3
- **37.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:740; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: fc659ad74e3a40e1a232b5820e3939cf
- **37.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:744; refs: 27faa000047c4bb290f172a0202f1a67
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=93 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=93; refs: ea5a224125984a4e87015e584537cc4d
- **37.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:748; refs: ea81a6907ba646369989d32345026eaa
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=92 (+64 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=92; refs: 5782b0ebc98341d7b7e1d9e3e729069a
- **37.60s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:752; refs: 484371e4fec34f7880c7a608e4b8fc45
- **37.60s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=93 (+64 provisional); obs=gga-1:blarglike:752; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 97e92c549345469aa28ffa7206cb0838
- **37.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:756; refs: 99d9e81ba8f343b1a343dee1f14be3b1
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=92 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=92; refs: 753db67d6bb34abe914a0e4d6ce1797c
- **38.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:760; refs: cea0167e0afb408b897a79657e45ef76
- **38.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:760; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 00479b99dc4f40e39239f37d2d44997e
- **38.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:764; refs: 50765a4779d247b382ec18af1e3d5616
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 02129104955a4d55b51dd9e6e6a6df70
- **38.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:768; state="success"; refs: 8df44cb77dd64357af29fdd8baeeac93
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 7ef088e1196b48df9c138235359e0c3b
- **38.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:768; refs: 00d7439cee3b4de88e665842beb86234
- **38.40s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:768; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: ef754df30c9f43a8a6c136cab8f1cb6a
- **38.60s | G2** Entity state changed: player appeared; state="appeared"; refs: e36a7e5e0458464aa811771d479cc92e
- **38.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: aa2441246e694a5492c5474ea85fee1e
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; refs: c7515738394844f683596b0304b312da
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:772; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 39.4s; refs: fda9e829686141bd9f767b75c92d7385, f50c99ff6f52408f95e02e4ccfadade0, c09442dd16f44978a41e9dd77f3221bb, +2 trace refs
- **38.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:772; refs: 2c665e95144a45e2bc3ffbf01f82ae30
- **38.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:772; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 704c803585ab4de1837999d14d97b277
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: c4cc13df0f8441649a88a1e79699510a
- **38.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:776; refs: 49d9933423d34157bb20f6366acf81c6
- **38.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:776; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f64f67db5e984b8699011b32e9f9adee
- **38.87s | G2** Entity state changed: player moved; state="moved"; refs: 03cda3ca216442a1a5a594228cbffab7
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; refs: 1115fd2031b244cf9f80e2d3e836b821
- **39.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:780; refs: d8ae859434eb4269a3ce765f1699877c
- **39.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:780; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ceb4a6d457f241d0b8f88e1ad39e09d0
- **39.20s | G2** Lifecycle success; obs=gga-1:blarglike:784; state="success"; refs: 6eaeffc3c99049729135f9109af5f62e
- **39.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:784; refs: 2d97e96bce0944f7919fa81e4f01a6f3
- **39.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:784; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b92cbc504e0c435db345118136e1fe3c
- **39.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:788; expected_effect="produce the documented effect of ArrowDown"; refs: d3acc2ec91c042dca60d2f8b726bd646
- **39.40s | G2** Lifecycle success; obs=gga-1:blarglike:788; state="success"; refs: 0e769c7fb1a04878b69465ec8c8b5810
- **39.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:788; refs: df895d64adb74b2d9127f2edb8640fb0
- **39.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7766, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:788; player_track_id="cpu-provisional:gga-1:blarglike:7766"; player_identity_confidence=0.0; entities=[]; refs: a78de041ced8479ea89b3a63152f4df9
- **39.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:792; state="uncertain"; refs: cdfa78c70fc949938cd1d9b61316bd0b
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:792; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 43.0s; refs: 33ed52f6fe7b4dea99725e7688616ac3, 84d0cc4cf42e4e48bf7c78ed3d69875f, 03e9608041994d3381825e20444d5d52, +15 trace refs
- **39.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:792; refs: afad730232b84f028c0d169baae21cb9
- **39.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7766, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:792; player_track_id="cpu-provisional:gga-1:blarglike:7766"; player_identity_confidence=0.0; entities=[]; refs: 234d2a1b41394e87900a89afb21c18d6
- **39.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1489b65f5ff94e929158ce44acc6f353
- **39.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:796; state="uncertain"; refs: a14089aa8c7542b4b68408d3382ecfa7
- **39.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:796; refs: f8863d2f1d3f4fd1ae2388632c25d828
- **39.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:796; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9c7a2ef82c094c20a1473c46624124a2
- **40.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:800; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 40.2s; refs: 3d30b89c599543d3b8ed34c9d4e59609, 8896ae6c97ad48f19ed495dfff2373b2
- **40.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:800; expected_effect="produce the documented effect of ArrowDown"; repeated 8 times through 42.8s; refs: 6dbe2180ab3f4316ae4e891ea87ad256, f09b9ad33a994ac3a6c45352ed9c8371, 0eaf662ba05b4d59853dc07bbd09a476, +5 trace refs
- **40.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:800; state="uncertain"; refs: 8e7839fe24fb442591793942b1b85553
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: e27f3541b937454ea36f556ee5b38d62
- **40.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11265, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:800; player_track_id="cpu-provisional:gga-1:blarglike:11265"; player_identity_confidence=0.0; entities=[]; refs: 16e5b069c5df433aba2cebea5486997e
- **40.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:804; state="uncertain"; refs: 3474b921147f4599a3498487cd71b882
- **40.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:804; refs: a248b876272742bd8caf3bd550f7cde8
- **40.20s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:804; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 416d71c336e948878bca4e8a70b9fdd8
- **40.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:808; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 40.6s; refs: 756f9b40c3a4437c9cb416b5ee2639de, 4aed63e6f56a4c448d6f1e5e7b688b98
- **40.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:808; state="uncertain"; refs: 2690448f15e24fa082d6b9e793921596
- **40.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:808; refs: cbc0b72e424c4bc080b8575277af3510
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 7dd1974aab4c4ac6ab4d7f60de8a58f9
- **40.47s | G2** Entity state changed: resource appeared; state="appeared"; refs: 14a6824107a543389e1e086560f7b881
- **40.47s | G2** Entity state changed: resource appeared; state="appeared"; refs: f3952701cfde4be2aaa8105bf4640607
- **40.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:812; state="uncertain"; refs: d0587cf1597245be9ed7ce7cc0e50af5
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: a871456a8b6945948c12295769677e51
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ddf7866564624d0aa1f5ae38abdd499b
- **40.76s | G2** Entity state changed: threat appeared; state="appeared"; refs: e6c4df9eeac2432ba94d7cfae74c39a0
- **40.76s | G2** Entity state changed: threat appeared; state="appeared"; refs: d2e11e343a9544c9811cea459fd5658a
- **40.76s | G2** Entity state changed: threat appeared; state="appeared"; refs: c6d974050afe4ab78432b26110307b92
- **40.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:816; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 41.0s; refs: f0d772dbfec749d19b8df09b7245c4b2, 77e7f63320c043daab46bb194bbd36da
- **40.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:816; state="uncertain"; refs: 15c9502db4b2489a8ade01d43f8d2ac4
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: 95f7179ce9634e719ee2da1b023b5716
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a3de71f8df1b4824b1a07d9828f278d4
- **41.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:820; state="uncertain"; repeated 10 times through 42.8s; refs: 514041e3b6e949b49a17c2a86fc62cc6, a7f842b3a1a34e2caf1c8e9e8d7d49f5, c26e6ecb1da8454693a98fbb020c8fec, +7 trace refs
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: 3e4d70b1002b40eca9256b1c33bcc17d
- **41.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11429, identity=0.08, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_track_id="cpu-provisional:gga-1:blarglike:11429"; player_identity_confidence=0.08; entities=[]; refs: 33f3ea9b4f1d4dda9121729116eb427b
- **41.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:824; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 10 times through 43.0s; refs: 70ed776456bc40bbbc6af170aae76401, 821ea6e77ed947b89e04e8bebb973801, a1f164f769eb432999d25f7972e0a22b, +7 trace refs
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: a20b917dc4664236a7cac967c435d0dd
- **41.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11429, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:824; player_track_id="cpu-provisional:gga-1:blarglike:11429"; player_identity_confidence=0.25; entities=[]; refs: e48a8e6eade44c158ed885f0d1a68130
- **41.30s | G2** Entity state changed: threat moved; state="moved"; refs: c94b5c9229484c9fada51efe8cf4d117
- **41.30s | G2** Entity state changed: threat moved; state="moved"; refs: df6960e9ec04451f8d983603df45374c
- **41.30s | G2** Entity state changed: threat moved; state="moved"; refs: 4d39e31723474f68958b52a81edd94e2
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: 1df8537cf0104b739696319bc41008a2
- **41.40s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:828; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: fda0dc5cff234713b6c0f6f317d6343e
- **41.58s | G2** Entity state changed: player missing; state="missing"; refs: 37604906897e40dfb4f440fe99a30dee
- **41.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:832; refs: d992a5f01f7f4dd5ab10fb1ed7499a80
- **41.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:836; refs: 413bfa6bc9b940768b2de94901ac68a1
- **41.80s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:836; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: d612b6a89d674198b8a7d9782c1912bf
- **41.87s | G2** Entity state changed: threat moved; state="moved"; refs: b91014eee4b446e88fb5ee7ed22c9036
- **41.87s | G2** Entity state changed: threat moved; state="moved"; refs: aa7df6456a5149f2a86d8d31e21a5de8
- **41.87s | G2** Entity state changed: threat moved; state="moved"; refs: 56fb30d0e8bc4c54b15baa42c240be51
- **42.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:840; refs: 356b42887c88499d8331efe432223161
- **42.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:840; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 13f2114af69a493fb542c804bdf5fac3
- **42.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:844; refs: 567c2dd6cafc4a49b19571329a2c21f7
- **42.20s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:844; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 224cb9ee64e34dc98270c7080b52df0c
- **42.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:848; refs: b4f191fe13744af98594d08d99da0ab4
- **42.40s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:848; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 1b687966c61f46efb2b5b226e5f8d29b
- **42.43s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 706a974e0d5842b499a473bc47daf554
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5abdc95cb58d40e389b02b1b531d8fb1
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9c22cb9d676743269800405343b05316
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: c25e319885df4b7eaa966445665d7649
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: a01fb92a153e4ad58d4ba7e49a07b27c
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0158b95f8a09439689984da39dd6c6c1
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: e9fc67691484431e98fc706e8933f806
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: e7c97ef5b4214419b230b98b98a435d3
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: fd609f9aadb54634b372112c5f109210
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2adbf866d27a4726ba0d84b20a3f6f23
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: d7dd107f21be474d8d237cc7b488635a
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: de4164250a534e7d8d74aa11e06411c4
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: be408314832b41539ebe8354ee8e4e96
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: f351efeba8254b138a60c1364df3c5cc
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: fb8f5bdc1365453b9bb0fcddb022a35b
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8bb533ddb2f34998817e3836ce9a336e
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3429d5d2af874c1fa2e1a3e03f32edf4
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: e29665455be44857878e8b6d6732d072
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2812506be70d42caaf08947a09e6758e
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 90faba8c2bf14810a8c718132392c199
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 91849739443546c8a18cba5009822b4b
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7ec7562c1c55490f9779ea465f339270
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: c1d23e8307bf4b1aaaba0604503a803b
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: cd659bc7b1734bfeac652ee843e207ad
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: f609a80fd1574d678c426ccb9e123666
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 37bc377b550546a7a889119999e753bb
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 08822f803387476f85c2c17e456662a1
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: d7024108d5134890a5f482136b750a36
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4a848a79e904460e94ca190a1918a791
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: f78df6b122004c2594a2dd02d2b90cf3
- **42.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:852; refs: 28841098d4324480912dfde2496eed3c
- **42.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:856; refs: 7018d41dbcce465eb8a179e88d217bee
- **43.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:860; state="active"; refs: 653e9c25422f4e3d88e4fa40d45c20bf
- **43.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:860; repeated 2 times through 44.8s; refs: 9232edcfc97d4b45a14e55f9b07dad2f, 7cb48171226441388624dc18cfb64574
- **43.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:860; refs: c66a363b5419455294c30046f17260a2
- **43.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:864; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 43.4s; refs: 76248ea0325c4a178dc3124cba339d23, 50a17c0fcd2b47919c718447f74ad8cf
- **43.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:864; expected_effect="produce the documented effect of ArrowDown"; refs: 4f1b0a4109c743a79bf29eb1598ac40b
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:864; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 43.4s; refs: d94e761a5f974921a12dae62cdeea5b3, 20643c886cef449d8b4ae7880713a75e
- **43.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:864; refs: 9c840e1f351c48109dbb8bf1c4075202
- **43.20s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:864; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 3c0c6e5da17b48fd987f6a596333b0e5
- **43.23s | G2** Entity state changed: player moved; state="moved"; refs: f25471353bba4ed797ddd1a8dc6c13e4
- **43.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 0fcd54736c864c2eafbe860694d7660d
- **43.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:868; refs: 348b915d9d884634a630b2debbdc316e
- **43.60s | G3** CPU selected wait; obs=gga-1:blarglike:872; behavior="avoid threat:pink moth:begin run:entity:381459d58c:pink moth:5"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before play.", "_behavio; target_id="entity:381459d58c:pink_moth:5"; visual=unclear; refs: b1dcaf5aa9af4a97a123cace0c1ee52b
- **43.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:872; expected_effect="produce the documented effect of ArrowRight"; refs: 50b150a1150f4dfd85fdcab66ca30064
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:872; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 69d6731f62cd444189d1650866526fd6
- **43.60s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=95 (+64 provisional); obs=gga-1:blarglike:872; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: e44f9c987d2942449fd2b531ace5ca37
- **43.75s | G2** Entity state changed: threat moved; state="moved"; refs: 54c31c1af46b4b87a6954ca4706f036b
- **43.75s | G2** Entity state changed: threat moved; state="moved"; refs: a3c20785fa07428db54970f29940e31d
- **43.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: cfd2eec344c841589f81a85829b7eb89
- **43.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: b26d03b82e8345fd85c02317fc31dff9
- **43.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: d0d1b744d0cd4b2d989c58114885d94e
- **43.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: a91ab52078a549509b760fc3c9ed1edc
- **43.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: dd55d2013c6a4803a8747142afe93f6c
- **43.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5ca4858961b041c39a1925efbbeac21f
- **43.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: 89f89beec33d4a8694e0441f1c19e657
- **43.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: 55122e8221f2440b8c088492ff3157ab
- **43.75s | G2** Entity state changed: resource missing; state="missing"; refs: 584159a6fd5149e78aedb40027538dc0
- **43.75s | G2** Entity state changed: resource missing; state="missing"; refs: 1eba110f55744e1d81b50504af40b64c
- **43.75s | G2** Entity state changed: resource missing; state="missing"; refs: 8f835bfbdaa24c33950e4473f658a44d
- **43.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:876; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 44.8s; refs: a1f97c1c03604eae93cf3a505d593f4b, 8cfd34ff414b4e09bc9f51362880c750, e0180bee49824805b142cd62d282230d, +3 trace refs
- **43.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:876; expected_effect="avoid threat:pink moth:begin run:entity:381459d58c:pink moth:5"; refs: 22dff2d4f2d948f7b78e1460c0ffaf00
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:876; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 48.4s; refs: 6a4c420767d14ae2a5bb30b733d77080, b7eae299ee9242008b6e6b658c895ac0, 57518eb0d42e473e8f04fabaca12be1b, +21 trace refs
- **43.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:872; refs: c751a7409916410a8982fec3ae16579c
- **43.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:876; refs: 1220b67670eb4b348b4825f3fa3bd822
- **43.80s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 2f1372c7ee1a420db160b44d7a4f08a7
- **44.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=94 (+64 provisional); obs=gga-1:blarglike:880; player_identity_confidence=0.0; entities=[]; entity_count=94; refs: 68987c9f9ee54965b4f91382a9b11075
- **44.02s | G2** Entity state changed: player moved; state="moved"; refs: 219a7244a2f840f4b763c961cc40852f
- **44.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:884; expected_effect="produce the documented effect of ArrowRight"; repeated 12 times through 48.6s; refs: f63751c874594fcb953a28f36980efeb, d5689be981244d079805cc34a4d73403, 0152ac160d794dab84364175cfad97c0, +9 trace refs
- **44.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:880; refs: 80f1e37b86d5467796b570215ec2169e
- **44.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:884; refs: c1ff7cb3a8e34de88e2170f9dbf728fe
- **44.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:884; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b56783be3ef147c38f72779446759a23
- **44.29s | G2** Entity state changed: resource moved; state="moved"; refs: de7b0c79bac5467b8245e20b6e42e676
- **44.29s | G2** Entity state changed: resource moved; state="moved"; refs: 1041d8ec82884b57a7ec5324443de037
- **44.29s | G2** Entity state changed: resource moved; state="moved"; refs: c0f6fae8f5454476a81d5cec875810fc
- **44.29s | G2** Entity state changed: resource moved; state="moved"; refs: a2819f415e9344cb92507ce4977f01ea
- **44.29s | G2** Entity state changed: resource missing; state="missing"; refs: ef49ab20f06b40c79262bf1eefa84374
- **44.29s | G2** Entity state changed: resource missing; state="missing"; refs: dcf031a6ad45437a882bef106f4ee6e3
- **44.29s | G2** Entity state changed: resource missing; state="missing"; refs: c71f0e9012e84e8a84915f7f012103b5
- **44.29s | G2** Entity state changed: resource missing; state="missing"; refs: 874ca2698b7546dba1c5781a5e3f421c
- **44.29s | G2** Entity state changed: threat moved; state="moved"; refs: 271097d759e14f13b735ed119463024d
- **44.29s | G2** Entity state changed: threat moved; state="moved"; refs: ee9b817f57bc47d3a4d907013fdb9a2d
- **44.29s | G2** Entity state changed: threat moved; state="moved"; refs: f72eef50038448a29dcfa8469fa5c707
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=95 (+64 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=95; refs: 6dbe3de103844dab9cec680b3595133a
- **44.55s | G2** Entity state changed: player moved; state="moved"; refs: 2263ca004bf5436aba242313bea2bda8
- **44.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:888; refs: 6b53a82b6fcf46488ffe3de3d278d857
- **44.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:892; refs: 68ad7928c2774903bd9048148dd151a0
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ea5605c9f39044f3adea1f7dd5740d67
- **44.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:896; refs: 5dad528d898a4340925df34f2cea7313
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ab0459bb4ef24b018c48770e359d2e49
- **44.84s | G2** Entity state changed: resource moved; state="moved"; refs: f3912189fad2415f8174b55c6d900cf3
- **44.84s | G2** Entity state changed: resource moved; state="moved"; refs: cc8b2d7cd8034cb292cfee859a680dac
- **44.84s | G2** Entity state changed: resource moved; state="moved"; refs: 8f943fbe4f794e00b0d194ac827560da
- **44.84s | G2** Entity state changed: resource moved; state="moved"; refs: f1f29949df1b48a2a3a5762f4845a4a2
- **44.84s | G2** Entity state changed: resource appeared; state="appeared"; refs: d1be67a8a151470ba558654611b88ba5
- **44.84s | G2** Entity state changed: threat moved; state="moved"; refs: ca90849402ac455abd94cc1edc1de65d
- **44.84s | G2** Entity state changed: threat moved; state="moved"; refs: c34b513b81204cd5af3262d09543d8f5
- **45.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:900; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 45.2s; refs: a3ac314bba774e3f971d16ced6b1f49b, 73b59c9c1ca7469fa0dd339d006a1743
- **45.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:900; refs: 96689f357aaf4d6ca24d74fe3d123175
- **45.10s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 45.38368164305575s; refs: e23422734da54e53b89a50bc6918e44b, 2af4875da72442fa868bc533c230e10c
- **45.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:904; refs: d5ad98ca67614ffe929562f40e40e7ea
- **45.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:904; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f844ed42539f4864ab74cc30574e99f1
- **45.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:908; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 46.0s; refs: f012fd4b25114a34a899ed21771cfa25, 200d3a531db4427da9650d7043c3b209, 0a77cb8af7c3474993378c7f530a6b41, +1 trace refs
- **45.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:908; refs: 625abb6af63b45a9b30b2c5ecd9162c8
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 58871627e16a45e1945a0745283cd996
- **45.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:912; refs: c1196301f37f411bae41c7bfb4f83b1b
- **45.67s | G2** Entity state changed: threat moved; state="moved"; refs: 0e0d1dc674bd49edaf879422a868df8f
- **45.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:916; refs: 8fe8cc5932874560b87428666b865c0d
- **46.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:920; refs: 2d9e08681ab2466aaa2d48f330400876
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9e204ee7618041ebae7a54c4a4aa5902
- **46.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:924; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 46.8s; refs: f0b23f11ccdd45e3bbc0d082b179a7cc, d192331dc4f54f2c9ece1b4376e3834c, 2fd296af954a4ab98a759138f9f1cd40, +1 trace refs
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=97 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=97; refs: 8a8d52f16d1043dd9aaef3aa09f80ce4
- **46.22s | G2** Entity state changed: threat moved; state="moved"; refs: dc8ca44e662d46eeac79a87cdfd712e3
- **46.22s | G2** Entity state changed: threat moved; state="moved"; refs: 6ce5a3d20d104377af93ebe25479f4b5
- **46.22s | G2** Entity state changed: threat moved; state="moved"; refs: 084dcb8247d2439391450059ae0b4ad0
- **46.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:924; refs: 362476283a794810bfc6a1ec0741bd02
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 37b2c1d4044a4d08a6edc8b68d515c59
- **46.48s | G2** Entity state changed: player moved; state="moved"; refs: d08c5c75e816468bbd1ad52744f2a9dc
- **46.49s | G2** Entity state changed: resource moved; state="moved"; refs: 1ece57695cbe4478b51e1ce50d7bfa04
- **46.49s | G2** Entity state changed: resource moved; state="moved"; refs: 19334e6bc2a94c9d8ee431cbcd4c534d
- **46.49s | G2** Entity state changed: resource moved; state="moved"; refs: 84c98ec4b0a940948b88b127e10209ce
- **46.49s | G2** Entity state changed: resource appeared; state="appeared"; refs: 28f5a391793e4f5daf72695a3d02c7c7
- **46.49s | G2** Entity state changed: resource moved; state="moved"; refs: 9a88e0a5337d441bbe3ad61503584383
- **46.49s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7e2fb24acd844bcda96ff77c6b9a5eaf
- **46.49s | G2** Entity state changed: resource appeared; state="appeared"; refs: b573146e5f144a2aa6445ea5c0891419
- **46.49s | G2** Entity state changed: resource appeared; state="appeared"; refs: ec8bfb1450e84a61ae007c0421b90011
- **46.49s | G2** Entity state changed: resource moved; state="moved"; refs: 9a29305adfa24481a389dd9282d2d6ec
- **46.49s | G2** Entity state changed: resource appeared; state="appeared"; refs: d80a70a9851d40059bfb6845e42357d6
- **46.49s | G2** Entity state changed: resource appeared; state="appeared"; refs: f92420eda046428585b4b2c085428a2f
- **46.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:928; refs: 032ed73904844ca1827b1bfa9d63cb0c
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 7c5d8c82dfe2419bb7673634fa4464be
- **46.80s | G2** Entity state changed: resource moved; state="moved"; refs: bc866d16d3704b8fa6bcf5c479d33e45
- **46.80s | G2** Entity state changed: resource moved; state="moved"; refs: af2dd4a14f31477baaaa7a5712330508
- **46.80s | G2** Entity state changed: resource missing; state="missing"; refs: 455c40fd027c4bceb10fb55f0a60878e
- **46.80s | G2** Entity state changed: resource missing; state="missing"; refs: 9980af6ca4d44505b8f6091f807e5b05
- **46.80s | G2** Entity state changed: resource missing; state="missing"; refs: 2f2313c9f73e431ea433560ae439e97e
- **46.80s | G2** Entity state changed: resource missing; state="missing"; refs: fc759206afa94e36a522194f2d9dc9e8
- **46.80s | G2** Entity state changed: resource missing; state="missing"; refs: 3781a1454e2a48a3bde18f852b00749d
- **46.80s | G2** Entity state changed: resource missing; state="missing"; refs: 59c7360e6a3749608ffcefdbdb97a9d8
- **46.80s | G2** Entity state changed: resource missing; state="missing"; refs: 1ddb535041b145c1afb505e41d9d5c90
- **46.80s | G2** Entity state changed: resource missing; state="missing"; refs: 92e98ab33de543978719c81ff80e31f7
- **46.80s | G2** Entity state changed: resource missing; state="missing"; refs: 82698fa568ae446794c1d80d75f1a330
- **46.80s | G2** Entity state changed: resource missing; state="missing"; refs: 76386d88d6e84d3bac3121192144881e
- **46.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:932; refs: 7527a1f15cd24335b8e453fcd6e7c099
- **46.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:936; refs: 7c2db4e7a6ee451aa7ca940e9a25699b
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3d897802e987475eb00cba6ffd477aad
- **47.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:940; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 47.2s; refs: 5165c79dfd784ee8b47f1048876c72b8, 1c26c513b941469484542f7c0fc3037a
- **47.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:940; refs: ca3fc79d262c49209b928bac9de342b5
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 21e7f392cd7e4ee9be40643c8620f8d4
- **47.03s | G2** Entity state changed: player moved; state="moved"; refs: 3ea96851ab20405a8c1ab4351624a2eb
- **47.03s | G2** Entity state changed: threat moved; state="moved"; refs: 221e92ac5c36414b8eb79ebfab2228c6
- **47.03s | G2** Entity state changed: threat moved; state="moved"; refs: 7f6fe4188ee0449fb1b0bdc82c685bc8
- **47.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:944; refs: 7de70cfc2570482aa55147e649474081
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=96 (+64 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=96; refs: e7234a01adbf42af8f489753479ca7cb
- **47.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0fa22d925b254ba697261c8415dbb73c
- **47.32s | G2** Entity state changed: resource moved; state="moved"; refs: 1c88be0ef87d47b5a33a8caf9d4c43f3
- **47.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e7f1a818eb26496ca6d69f1b3c59753c
- **47.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 8c9467b2a25e4ec4be0e9a5e10c874b1
- **47.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 96278c1e65af4060b9a9e7fe5c3b000e
- **47.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c31dc2259f864080a6946aac874e46b5
- **47.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f9041e9f2b0349b2a20cd4c868ef27ec
- **47.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 3af357c8582f4845845942376e060bc3
- **47.32s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6feaf7da2a7049279b7c7daa76075169
- **47.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 38db72087e034a8280a4ca059e7da889
- **47.33s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: b3e4abc16183467c860ce314970277d8
- **47.33s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 47d3f8b4890a40f6b490a8d24d91d7af
- **47.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:948; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 48.4s; refs: 75eb64f85e7d403a8564fdab8ca4a68a, f518058d3b3e431982c2f83f0e23185f, 3cd4aaa4a15d4b82b682ba567ca481ae, +3 trace refs
- **47.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:948; refs: 980e88fe63eb4d52b1a8c978fdc24d9c
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 8ce17d58632c42389cff7a271bea045d
- **47.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:952; refs: a4623004c3084aabad9058bf70b22b88
- **47.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:952; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ffe8b03a5f5b4fefae2e33c51a2b46dc
- **47.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:956; refs: 4ffcb8ecba7f4eff8722f4a852144d84
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=94 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=94; refs: aa26426e19e245eeba6fac037b3e670a
- **47.83s | G2** Entity state changed: player moved; state="moved"; refs: 8e38b24046514731a95f77db6e8d2ec5
- **48.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:960; refs: abc25b3bb4d44e1a95ab9e2ce13a260e
- **48.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:960; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 1a26b27d56a64645b4a3eb0e55750701
- **48.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:964; refs: b7c8496a428c4fd8b7fcffb55731146b
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=93 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=93; refs: 122e7cd7bee34ca9b626d9a34331abe6
- **48.39s | G2** Entity state changed: player moved; state="moved"; refs: 0afe193279eb41a183da5dd45cb96368
- **48.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:968; refs: ae1924c8865547248d1ecf1cdcac3f09
- **48.40s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:968; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 2e0198c01ebe40b39dca6938b82c529b
- **48.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:972; behavior="follow target:nutrient flower:begin run:entity:74b17bd3e4:nutrient flower:36"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before play.", "_behavio; target_id="entity:74b17bd3e4:nutrient_flower:36"; visual=inappropriate; refs: 348342b3e5e54698984ad13dcfd5535e
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:972; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=inappropriate; refs: dcc9749a3b48485fa5de3253078e5cfe
- **48.60s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=94 (+64 provisional); obs=gga-1:blarglike:972; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 9cba87f23a834849a20751e923b8c0d6
- **48.65s | G2** Entity state changed: resource moved; state="moved"; refs: 423644ca896748e0963e6d4a2f55da84
- **48.65s | G2** Entity state changed: resource moved; state="moved"; refs: 2d286132fc5647d6a1db2d10e2e5a33f
- **48.65s | G2** Entity state changed: resource moved; state="moved"; refs: 5a73ceb67dcc4522a6125efd0b1c8e59
- **48.65s | G2** Entity state changed: resource missing; state="missing"; refs: f8fa97072d334d248d4285c4e8623b96
- **48.65s | G2** Entity state changed: resource missing; state="missing"; refs: ee59cdce1f1c4e3fa6e447faba363e83
- **48.65s | G2** Entity state changed: resource missing; state="missing"; refs: ce141ce839f746558d987c17dcb59989
- **48.65s | G2** Entity state changed: resource missing; state="missing"; refs: cfc35477979049a4a41c4f83ce32ee7c
- **48.65s | G2** Entity state changed: resource missing; state="missing"; refs: 67858203cc954ea7813c7967214396da
- **48.65s | G2** Entity state changed: resource missing; state="missing"; refs: 53498415784c4c14bdfb32661992625a
- **48.65s | G2** Entity state changed: resource missing; state="missing"; refs: 1b5620bc3044480d84ce4642b5724363
- **48.65s | G2** Entity state changed: resource missing; state="missing"; refs: 1e5363b19a154049b6319db90f6a2943
- **48.65s | G2** Entity state changed: resource missing; state="missing"; refs: b571967aee5c49788672a89905476b2b
- **48.80s | G4** Physical input dispatched: ArrowUp; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before play.", "_behavio; refs: b29f823cb159471286e1311c7bc61767
- **48.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:976; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 0a24f16b3c10407e99c870ee6e209173
- **48.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:976; expected_effect="follow target:nutrient flower:begin run:entity:74b17bd3e4:nutrient flower:36"; refs: 49c1f2d3a07b441287e110dd8336a2e0
- **48.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:976; refs: 03c4b38dd2b94982bee0c67d661bb0be
- **48.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:972; refs: 225f9be8e1fb4f4f8a3788729e040423
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:976; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: ab3f62612b0343758d3e301d4f84b151
- **48.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:976; refs: 12e039620d754c36a14d368df0fb4912
- **48.80s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:976; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 0f5af73f8262400e9a2ae7478a73b7db
- **48.93s | G2** Entity state changed: threat moved; state="moved"; refs: ea39e781d7104e28802ea1a902f44666
- **48.93s | G2** Entity state changed: threat moved; state="moved"; refs: 458476bed41c409d93c50e3e90692bec
- **48.93s | G2** Entity state changed: threat moved; state="moved"; refs: d81d2ec92657413e8e29d0bd8ae22828
- **48.94s | G2** Entity state changed: resource moved; state="moved"; refs: 9cfa8a537da24068aaa7a49c0d7f5cc5
- **48.94s | G2** Entity state changed: resource missing; state="missing"; refs: ab05529a72d743e9aa222424e6780b41
- **49.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 5094f8480fa9400eb48f7cbbba559d5e
- **49.00s | G3** CPU selected wait; obs=gga-1:blarglike:980; behavior="avoid threat:pink moth:begin run:entity:381459d58c:pink moth:1"; action={"_behavior_expected_effect": "complete The game is at its title screen; press any key to begin before play.", "_behavio; target_id="entity:381459d58c:pink_moth:1"; visual=unclear; refs: 640a1c67bc10486d885361d60d805c48
- **49.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:980; expected_effect="produce the documented effect of ArrowRight"; refs: e3fbbf1995664cffa3415d02e12fbbc6
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:980; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 5ee6cf32b53b43969d259a9eaebab6fe
- **49.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:980; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 5db8414b92814082935df443eabd4fb1
- **49.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:984; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 8 times through 50.6s; refs: dd389524f6e349adb2056d9ac03892e7, bbf339eb47da4ae8bb282207ccbac21f, c933c8c4b71f4778818a32a08c029c39, +5 trace refs
- **49.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:984; expected_effect="avoid threat:pink moth:begin run:entity:381459d58c:pink moth:1"; refs: 6446d1eac36a4ef3a21cd32ff756c2f3
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:984; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 51.0s; refs: 8288454fddfe48a2a75c89267a227f87, fa429f5993d7421b9650b0915fa989fb, c52db7d7a73d4ec190739b1a9168efd4, +7 trace refs
- **49.20s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:980; refs: fec95167434742188657bf8ce7831494
- **49.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:984; refs: 42d65844246748cdbc97228e9307c100
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a69f4b15e331439da4b41ddcd318bb72
- **49.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 2444c98602924234b67706d2e78ac750
- **49.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:988; refs: d1f4018e79554c55af07dbdcdb720d61
- **49.40s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:988; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: f8d91786cd5046c8abf8da4076f7bbac
- **49.50s | G2** Entity state changed: resource moved; state="moved"; refs: 07c36b1e78b84b04b92dce786a3c5cb3
- **49.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:992; expected_effect="produce the documented effect of ArrowLeft"; repeated 5 times through 51.2s; refs: abd2b7489a824778a181670d23eef2cc, 3f3d7142bb6b414aa37d85684cc895d9, 94ea08fb4efc48a18d8173d31c49414e, +2 trace refs
- **49.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:992; refs: fb9026e6482d446cbedbd9ca1771577a
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=101 (+64 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=101; refs: 173c33b62ee14c7c9be580fe88fc5982
- **49.78s | G2** Entity state changed: threat moved; state="moved"; refs: 1a74b96f32484431b39d5455c00e20f4
- **49.78s | G2** Entity state changed: threat moved; state="moved"; refs: 03ec32e581e44dcabdf25cd898c401c6
- **49.78s | G2** Entity state changed: threat moved; state="moved"; refs: 580888bb01354653a36be1ba79809f55
- **49.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:996; refs: 2b37287d7eb94f27a5eb8c9cd231be68
- **49.80s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:996; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 28dced5638ba41d08117ae08dae46b72
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 4e1906b85de142328c20be6832562caa
- **50.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1000; valid=true; value=0.04; refs: c7d743656a6046cea2e807ae5d02971a
- **50.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: 176c96c8c8d248689497968bbb0f93be
- **50.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1000; refs: 52aaa1358f364c8b87f218cd5fb1997f
- **50.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1004; refs: 133b97859f6343e9a87f217417df5940
- **50.20s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1004; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 75e02c0a42e545baa7b2e72c3340db2c
- **50.32s | G2** Entity state changed: resource missing; state="missing"; refs: d97bb46e5f3e4c33a2ba2d2a4ea8c0f0
- **50.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: 8af6686470ae47d3bf7f6a3aae07aa4c
- **50.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: 175bb197fc7b417b9987415db065ff05
- **50.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1004; valid=true; value=0.02; refs: a89570df717c4da18400d7c28ab3e89d
- **50.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1004; valid=true; value=1.0; refs: 2aac8b373f764635811ce80de28e0734
- **50.40s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1000; reward=0.0; refs: b35db4ee55564fc4a26a2bc0a2ccb947
- **50.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1000; reward=0.0; refs: 74d268c4a78149b49982207f30f27d5e
- **50.40s | G5** reward.objective_event: battery_remaining; obs=gga-1:blarglike:1004; reward=-0.00144; refs: b40e8427bcc8482abec2825074c7b458
- **50.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1008; refs: 096357869a214984aafa73e0a121e50e
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=93 (+64 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=93; refs: 163e803240c54f2b8b4ea3dec6e05f1b
- **50.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1008; valid=true; value=0.0; refs: 4271287b631a4c23940332377135a34b
- **50.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: cd360ebe210c4c4895773b1b10756d4b
- **50.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: c6d6acbafefd4ee8a518b7e2d41ec529
- **50.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: 67e439e9a580497db8c96c9b7a0129d1
- **50.60s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1008; reward=-0.00144; refs: d9ba15dede0e484a93945c7d66d6cec4
- **50.60s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1008; reward=0.0; refs: 9f439a9255934e8ba4b39406c1d442d2
- **50.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1008; reward=0.0; refs: e3c3873033f3443db394b3e6233c8aba
- **50.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1012; refs: 6df805ff071a4526a1dd1f21f11dccbb
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 48d6c26245424e4d9617c964020619fd
- **50.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1012; valid=true; value=0.0; refs: 74002aa9eff045bdaad3a4e7ba5a715e
- **50.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: a7896fdbadcc4477810099137c984384
- **50.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1016; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 6 times through 51.8s; refs: 57df6934501340e4bd90e833f7f35c4b, d4bc553f99984bd3bae388f70c5b1f95, f10e6f7b775745f783b06359df00625d, +3 trace refs
- **50.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1016; repeated 9 times through 54.8s; refs: 7c404dbb34b84e43bb45cc494e47ea53, 12b5929406fc40f98fae43459169c7a1, cf7e8b4ce79642f79995902f41a92881, +6 trace refs
- **50.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1016; refs: fd019b616f984c3888019c73b5b9bf96
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4d88c61c4dd040aaab65c8aaa6e65387
- **51.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: 6e82ac04f71f49bcaba63e9b47382990
- **51.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: 010925e5111047f38046de0ddd5ac407
- **51.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1016; valid=true; value=0.0; refs: 8425e3c8ec584ad18d0a461b1e9a7d48
- **51.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1016; valid=true; value=1.0; refs: da181d1d3153477a8e396982d96976ee
- **51.00s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1012; reward=0.0; refs: 1268590544dd400c91ec8947a7f415b1
- **51.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1012; reward=0.0; refs: 94f5c607ed014197b8ab392bff7c6c9d
- **51.00s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1020; refs: 1b6ff26d10454b74888ffb0d92b1e857
- **51.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1020; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: a33cbc76dee5454db41031339bdb2687
- **51.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1020; valid=true; value=0.0; refs: 9f4c30a66cda431bb763a9d1641b42f8
- **51.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: 79fdc4fbc6b741638ccf1bac9a74568e
- **51.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: bb5f3978390242449a3fd785457a6092
- **51.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: 1ad64a8cb3694f01969bdc85c12802f0
- **51.20s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1020; reward=0.0; refs: 7c3c0a7a5cfa4336b302fee1be44027e
- **51.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1020; reward=0.0; refs: cd43de29b089455f9480f644cc849226
- **51.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:1024; state="success"; refs: f2bba8b1facc4d17bb7119d99e78d4f6
- **51.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1024; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 067c3e82718b40b2b380987b220a81cd
- **51.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1024; refs: 36453401573b42f4919b402dbaab01e8
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 51cea7e4da28414c80fbec224ffd4255
- **51.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 4505e6710b454e06aa89f75244414975
- **51.40s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:1028; reason="lifecycle_epoch_or_applicability_changed"; refs: bd1e50ff51374362921d9b1a4b460ad5
- **51.40s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1028; reason="lifecycle_epoch_or_applicability_changed"; refs: dd7934dc480a42f1adba916f92769a90
- **51.40s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1028; reason="lifecycle_epoch_or_applicability_changed"; refs: 9817b38aeb294ddd97237b8aa4b8c8cf
- **51.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1028; reason="lifecycle_epoch_or_applicability_changed"; refs: 1d1775aa4fb3400689304627c500e972
- **51.40s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:1028; reason="lifecycle_state_not_applicable:success"; refs: 7defa1491bcb4e668ce13bb12f656e39
- **51.40s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1028; reason="lifecycle_state_not_applicable:success"; refs: f0e69af9b9624747a0ca98301ace5c45
- **51.40s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1028; reason="lifecycle_state_not_applicable:success"; refs: b02d6b5614b844bf917147ac158aab4d
- **51.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1028; reason="lifecycle_state_not_applicable:success"; refs: ac7365d1372648898928785700b3ddd8
- **51.40s | G2** Lifecycle success; obs=gga-1:blarglike:1028; state="success"; refs: b65205f7affa4534a4d5c4a06345182a
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1028; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 52.2s; refs: 013605840233456b98e0895bc6f96091, 0edecae161b14c78a19cb14ae1a5f2cf, 4dbe820835fe4e9b854eb27d83a4288f, +2 trace refs
- **51.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1028; refs: e0cde43dd8774e0f9a68d58741baea8e
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cda51f64f80749bf8a685b1edf0fe1d3
- **51.60s | G2** Lifecycle success; obs=gga-1:blarglike:1032; state="success"; refs: bda1fb9763724cdf8329ed29cf383080
- **51.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1032; refs: e186bd17719f4eccac377e639f99a0ca
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1ed16dd816564725a849fafda2523b8c
- **51.80s | G2** Lifecycle success; obs=gga-1:blarglike:1036; state="success"; refs: 42b5a67911ec4180ad74c830e575176a
- **51.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1036; refs: e6e287b03296468f99bcd78087ce7e98
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fda15d0ad29f4a0caf58f10363845cfa
- **52.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1040; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 16 times through 55.0s; refs: a626cb97b0664267b046d6064fc9e87f, 94dd57ebb1754739b13002227c48c2d3, b0fc6f5d426e4999a34765e93b471afd, +13 trace refs
- **52.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1040; expected_effect="produce the documented effect of ArrowLeft"; refs: 0eedf2c3fe2f45ae94160232a4f21200
- **52.00s | G2** Lifecycle success; obs=gga-1:blarglike:1040; state="success"; refs: cde9273573a9400cb80e1688e05ab3e6
- **52.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1040; refs: 24d927b8e77b4cccb22ea0366c7195f6
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c439b2ce45404f61a595d45f0dea2435
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: df285d83235d458289eeecc8dea6ad5a
- **52.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1044; refs: 334abeb126614679b919f85171d26a2d
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1984236ed4bd42a687c84cc03b1883af
- **52.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1048; state="uncertain"; refs: 2fb5d09b21ac4efba92d8bdc21c27f26
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1048; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 14 times through 55.0s; refs: 3e0845980cf84a3d9163c7573128428f, c91cb9325c95482c93622faea47b9692, f7dc816787c84f02b2c7147cd371becb, +11 trace refs
- **52.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1048; refs: 5810febf8c914121b9572782ad7353f4
- **52.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11255, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1048; player_track_id="cpu-provisional:gga-1:blarglike:11255"; player_identity_confidence=0.0; entities=[]; refs: b9499a052b5942c1b8d6da80c28510f3
- **52.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 4131e8f339884338acee565172ed0e32
- **52.60s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:1052; reason="lifecycle_state_not_applicable:uncertain"; refs: 2defd8cca548468d9b0e9a2b938f60df
- **52.60s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1052; reason="lifecycle_state_not_applicable:uncertain"; refs: 1e53394c2a8741e5a838a47d23a2f1a5
- **52.60s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1052; reason="lifecycle_state_not_applicable:uncertain"; refs: f96747446390471aaec41aa00376d6ed
- **52.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1052; reason="lifecycle_state_not_applicable:uncertain"; refs: d551a1319b554cff9c6c7457d59940aa
- **52.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1052; state="uncertain"; refs: 556e5fdd7a6544f29932d19f53dd120f
- **52.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1052; refs: b3630399a66a45ab94777536d654bc95
- **52.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:14828, identity=0.00, position=unknown, entities=64 (+58 provisional); obs=gga-1:blarglike:1052; player_track_id="cpu-provisional:gga-1:blarglike:14828"; player_identity_confidence=0.0; entities=[]; refs: 1f5f2d6ed49742318ab524e7fe09d570
- **52.74s | G2** Entity state changed: player missing; state="missing"; refs: 8f4d260982e541bfaa745e6d8e1dfcad
- **52.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1056; expected_effect="produce the documented effect of ArrowLeft"; repeated 7 times through 55.2s; refs: f1b887dbbf9042c29bb833691bd0caa5, 4f8f0dfaa26d45e48022478351abfb9b, 31a311ca06f346a8bcc92ad756666913, +4 trace refs
- **52.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1056; state="uncertain"; refs: 2cf2a6f00b014d5aa5c4272d8bd65090
- **52.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1056; refs: 18495d3abf864c399ba7cb87359f712d
- **52.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:14898, identity=0.00, position=unknown, entities=58 (+3 provisional); obs=gga-1:blarglike:1056; player_track_id="cpu-provisional:gga-1:blarglike:14898"; player_identity_confidence=0.0; entities=[]; refs: ddf86b9d0f9345fbb96ed4e162c93f6d
- **53.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1060; state="uncertain"; refs: c33724dc23c049dd8df0174266525356
- **53.00s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1060; refs: d09d564558da44b8822df78927ed6c89
- **53.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:1, identity=0.99, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:1060; player_track_id="entity:2c56ea6d7c:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: e4776d73ba2b466bafeb54a50c9adfc1
- **53.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1064; state="uncertain"; refs: 1d14a38525f94e7797196f74391bf9d5
- **53.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1064; refs: dd51952887ba4c6595a559bdc03b6c5e
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 6c19062615704f1eadad811a3b2421f9
- **53.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1068; state="uncertain"; refs: edb1670f8e5c4a3e8c375cb6ab46de6c
- **53.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1068; refs: c18df9466063416c8a8874d723837b11
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 997c2372e9064dcc9d7b9dbc557f1c4b
- **53.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1072; state="uncertain"; repeated 17 times through 56.8s; refs: e933667b16514528a0ac61be2662fcf0, 25518cdc05f945e380d712bffb13e691, 46e60eb6ca934bb5a5511d23487c461d, +14 trace refs
- **53.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1072; refs: 557f2d92dfc84845a0610922aff747a4
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 32bee3a0bf274a56ab952ed69cbc0f9a
- **53.69s | G2** Entity state changed: player reacquired; state="reacquired"; refs: dfe0f313f62648259a10acb119e81eab
- **53.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1076; refs: c0f6761bd93d430b9e4e4ff9ca3b9976
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 200c248d07714050b9b40dd920efd311
- **54.00s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1080; refs: bb10f2c5561d47c1b9b231c5dee701ea
- **54.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:2, identity=0.78, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1080; player_track_id="entity:2c56ea6d7c:yellow_robot:2"; player_identity_confidence=0.78; entities=[]; refs: 4dfe8fe4df4a4dbabeb04c5c7d83a6a5
- **54.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1084; refs: 569708fcc57d4ab5968a11037a16af55
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1e10f1f9767f43c8a95c69363edd3e89
- **54.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1088; refs: e814989eee6d4941ad59911eb6e5e6dd
- **54.40s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:2, identity=0.78, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1088; player_track_id="entity:2c56ea6d7c:yellow_robot:2"; player_identity_confidence=0.78; entities=[]; refs: 3c36ea062ab64edb9976624f06844af9
- **54.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1092; refs: c300438395464022856ea3b0f886ce13
- **54.60s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:2, identity=0.78, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1092; player_track_id="entity:2c56ea6d7c:yellow_robot:2"; player_identity_confidence=0.78; entities=[]; refs: 699e14ae09ae437e87d9bea1898420f4
- **54.80s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1096; refs: 780e829717cf4567b9871d44fb27b957
- **54.80s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:2, identity=0.79, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1096; player_track_id="entity:2c56ea6d7c:yellow_robot:2"; player_identity_confidence=0.79; entities=[]; refs: e2158ee2b8d7433e91218c8fe769159b
- **55.00s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1100; refs: 8da9a1b7d0ed4526999e1ff83684be1d
- **55.00s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:2, identity=0.83, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1100; player_track_id="entity:2c56ea6d7c:yellow_robot:2"; player_identity_confidence=0.83; entities=[]; refs: 6e1544aec45143bf8ed426cd0963a326
- **55.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1104; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 12 times through 57.4s; refs: ddff3c1cbac64e1d903b4ee417044cca, 3287d21d62034337b85739c6db1b5876, 7a970d73e194424ca38aee08f1c6ef63, +9 trace refs
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1104; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 59.8s; refs: 3de5fddb113a4c05b88a44ee0dfde969, ccac4d9286074f0b843da75e8f1f511f, 1d9bec510f2f403a850fd79659f5b820, +21 trace refs
- **55.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1104; refs: ccebe6747e414e68a6715c5a4fc38033
- **55.20s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1104; player_track_id="entity:2c56ea6d7c:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: 8821941904c54d8b94312ac5da2498f1
- **55.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 57920eaa9fe34ae29052ae6a43e45786
- **55.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1108; refs: 7d16acacab934c2f9fa44d978d2ece1e
- **55.40s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1108; player_track_id="entity:2c56ea6d7c:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: b7a15c6f964d4013b3ba0f89b2eebd63
- **55.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1112; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 57.6s; refs: e69a7136cc524221be09037eccb1cccf, 8862ccd8500d496c8b189a45f939fbc5, b39eb5ff39af49ebbf1d488373cfbe15, +3 trace refs
- **55.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1112; refs: 2d84225adca04df099bb78131b64f8c3
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7330b85438784c1b826614649f4c4f12
- **55.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1116; refs: 17058d2c676e4a7d9127b7e923176c36
- **55.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1116; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 17c7eb49651144099344a55cb200f726
- **56.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1120; refs: dfb863df48c7486cb2a4d9d65ac16fc8
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7fc697f5406d49c6804384bc1da2494f
- **56.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1124; refs: a1e05ac62da44a8c8e0b28957a44f0e1
- **56.20s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1124; player_track_id="entity:2c56ea6d7c:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: d2bfc2e948944f2a863c06c4a92def76
- **56.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1128; refs: 4b079a77d62d4ea6ae59486b942d2c64
- **56.40s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1128; player_track_id="entity:2c56ea6d7c:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: 0da92c89e77d45fb99cd27044d23b430
- **56.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1132; refs: f2f7beaab78645dbb8efccd8aa379080
- **56.60s | G2** Spatial snapshot changed: player=entity:2c56ea6d7c:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1132; player_track_id="entity:2c56ea6d7c:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: ac06969eed654586bb5003701d4582d1
- **56.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1136; refs: a5821149b93a46e098118e0f6d252afd
- **56.94s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 41b289bd3f544114b76452ebef2ab83b
- **56.94s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e3565971b0f7411a827b095a25819e0f
- **56.94s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 42bdac0b1cc741f7ab0949bbf7d360a5
- **56.94s | G2** Entity state changed: resource missing; state="missing"; refs: f2c48ce93302461fac1e00478a458e0c
- **56.94s | G2** Entity state changed: resource missing; state="missing"; refs: b635462adb0d4cf8ac678c6f90e54ebf
- **56.94s | G2** Entity state changed: resource missing; state="missing"; refs: d60622c73e3a40c58347107cb32feffc
- **56.94s | G2** Entity state changed: threat moved; state="moved"; refs: c469859a6ef7498191c9b01ae87cb636
- **56.94s | G2** Entity state changed: threat appeared; state="appeared"; refs: 7dc98d93ae424ab7afeca82ad169db8a
- **56.94s | G2** Entity state changed: threat appeared; state="appeared"; refs: a1e7218928b44629b63397d1ae5a35e0
- **56.94s | G2** Entity state changed: threat missing; state="missing"; refs: 2dce922511bf4a159fa593170ac5f993
- **56.94s | G2** Entity state changed: threat missing; state="missing"; refs: 7ff59f4baec342d5847766bffec9263e
- **57.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1140; state="active"; refs: 06571db9d9484fb186370926957df088
- **57.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1140; refs: e3a83bd205e742fcbcaabdce8335b7c0
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: fa5d40a5f19d47a1b8e047c2506cfd68
- **57.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5bc39a2d0b1e4019a452ba9ad866ec06
- **57.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1144; refs: 4777f2e076b746fba07a6539b818a0ef
- **57.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1144; valid=true; value=0.78; refs: 6ab5e6faddbc4017aa12ecf9df267d10
- **57.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1144; valid=true; value=2.0; refs: c440e83b1c7d437eb6f2a1c83bf4f9b9
- **57.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: d20154a969134c4fbce10e82540ecf72
- **57.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: 70b30baa1f384c1abcebd1e369db456a
- **57.40s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1144; reward=0.0; refs: b6b3cdb51e0f485d9e2d6775c59a36f4
- **57.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1144; reward=0.0; refs: 9ba9eddbab404a45859253de594129e3
- **57.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1148; refs: f9bba42dcd974ba2a87a5ef3b68fef33
- **57.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5554147b35de425fa84c704d4febffd9
- **57.47s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: be2d539ae929450094234d5eba2cdb78
- **57.47s | G2** Entity state changed: resource moved; state="moved"; refs: ca894bac8e464d58b9a4cb79fa2d7095
- **57.47s | G2** Entity state changed: resource missing; state="missing"; refs: 11cf8da78cda428f819cc1305658c204
- **57.47s | G2** Entity state changed: threat moved; state="moved"; refs: b70faec837d048f9a6487d504e85c354
- **57.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1148; valid=true; value=0.76; refs: e1ef3403d56b4aa687ea8117098df661
- **57.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1148; valid=true; value=2.0; refs: 81c2af2f652843f68e7401de34bb0c6d
- **57.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: 79e3e145bc5141f3a75cb1fa9b8b0f39
- **57.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: 5008ba4f3b364c8084fea09f9f9fb640
- **57.60s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1148; reward=-0.0014400000000000012; refs: 2502dbae3af74cb28b3d30d09b57b28b
- **57.60s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1148; reward=0.0; refs: 99fbe628bb91405fa288cf3a2e78c8c6
- **57.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1148; reward=0.0; refs: 6489989950ba4273a921d87835e74f8a
- **57.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1152; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 58.0s; refs: 2f32f4b2cef24fd684f443a71b3f3e21, eb832817f0ac407ebca06888a97cbca6, 03cb547bf10341b78dd9e5051c3605d6
- **57.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1152; repeated 5 times through 59.8s; refs: 47733fa158224488a1774785374b7aa5, cc1e956c62a14e268bf8131f80eb3cb0, 2beb0149a221485a880fdc7b86fa5554, +2 trace refs
- **57.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1152; refs: 7d2f13eb2f5c4ef8836830e5d67609eb
- **57.74s | G2** Entity state changed: player missing; state="missing"; refs: 5a888565e1fd43a5bcb34b6dc1108ed5
- **57.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1152; valid=true; value=0.74; refs: b91a3fd4fef24e398a8b319125726306
- **57.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1152; valid=true; value=2.0; refs: b4d27cc93e1d475285a865671667229f
- **57.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: 2116b753bd524e119273aec7e1f21c5f
- **57.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: 6c4c3790c45c47c39db8195609177484
- **57.80s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1152; reward=-0.0014400000000000012; refs: 1a7b80ace6034d70aa5e75d19a4f6f09
- **57.80s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1152; reward=0.0; refs: 36158febf791443d8fffb5108694e255
- **57.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1152; reward=0.0; refs: 13b203ddf2a546ac99f5d4633b43b11f
- **57.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1156; expected_effect="produce the documented effect of ArrowUp"; refs: e98927c8f8d44ed589992bddb93ae901
- **57.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1156; refs: 5ec2471a670e47259707cbe0d7da1f78
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2bec8dfc67454babb4e2be365af83ec9
- **58.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1156; valid=true; value=0.72; refs: b0c3c86f90434666985f07beaa968680
- **58.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1156; valid=true; value=2.0; refs: 39f85e3a9fff4658a72fc9c68bae1440
- **58.00s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1156; reward=-0.0014400000000000012; refs: 62fe018ace6a428b9c3e3a73171e799d
- **58.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1160; refs: 91b03ec915374b57adf5c65e0b42ecba
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eac1814ff4374ec3a822750cef21198e
- **58.02s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 37667f56ae2945f48e880f64f91eb4bb
- **58.02s | G2** Entity state changed: resource moved; state="moved"; refs: bcd55226a772453d99c9194ff63ab91c
- **58.02s | G2** Entity state changed: resource moved; state="moved"; refs: db5fa4c554dd411ba5b762810a8a60c4
- **58.02s | G2** Entity state changed: threat moved; state="moved"; refs: 6942009bcf6d4510a0ef0eaca5b7df6b
- **58.02s | G2** Entity state changed: threat moved; state="moved"; refs: da917528e525411abffb15f97a549b16
- **58.02s | G2** Entity state changed: threat moved; state="moved"; refs: 51d194ff4d8c4f79b666e92ef5238266
- **58.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: 9c47c3f9581f414cbba116c0a8d54911
- **58.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: 4e617e0d41a4457491b6fc7635bfde8a
- **58.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1160; valid=true; value=0.7; refs: 4d6e911b0670418cb81cbded9dc5ac3a
- **58.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1160; valid=true; value=2.0; refs: b1378b85ba034983a2f47f1c0f116a85
- **58.20s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1156; reward=0.0; refs: 6637f4bf6b24482689e550847050c9a2
- **58.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1156; reward=0.0; refs: 661cb6ce64694be297f48650664ca5ed
- **58.20s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1160; reward=-0.0014400000000000012; refs: 1a84ae3fdb344a0da381460805a16c04
- **58.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1164; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 8 times through 59.6s; refs: 7cdc07a7c58a48e99743b195d5835ec4, 1621c211242a4c63ab67435f752edbcf, 84e06164eac74d4e92ad1bbd2f4e7378, +5 trace refs
- **58.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1164; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 59.0s; refs: 4d5fe90953014069b1d1ab7a49ec49ee, 0a90845f0cdd4a5a869a60a100b3a4f2, 8d43327ce6a6480ea903b5532873871d
- **58.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1164; refs: 75d12174d1884125b8d5a8628a1f21e8
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0190a2bb224c4c869cddff2d7048fed5
- **58.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1164; valid=true; value=0.68; refs: 497282c17dfd412794edb5f1c26b52b6
- **58.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1164; valid=true; value=2.0; refs: 0456a447c69d46d286f5e6ed8f252149
- **58.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1164; reason="extraction unavailable or outside expected range"; valid=false; refs: 325d4d33796f40b5b6e2ad3ec36d7703
- **58.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1164; reason="extraction unavailable or outside expected range"; valid=false; refs: ae0401b664a2471983396a382e59c9ad
- **58.40s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1164; reward=-0.0014399999999999934; refs: 1797d290e7a843749718570f4146ef1c
- **58.40s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1164; reward=0.0; refs: f8827878178e4ecd84224081affffd5e
- **58.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1164; reward=0.0; refs: 259773b4a7724b128c8741d30111c5ce
- **58.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1168; refs: 48bfc479c58c4aa388df22c24473785c
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a5e9f2cef50d48eb9cc332aa77c64609
- **58.59s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 74931be82d424ea4beb19ad320b56a85
- **58.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1168; valid=true; value=0.66; refs: 6f74ce2237814c20a1c4cffcdb66574c
- **58.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1168; valid=true; value=2.0; refs: d50f9e04da9a47b1ba1c54c4735905a3
- **58.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1168; reason="extraction unavailable or outside expected range"; valid=false; refs: 021bda02f63a4bba9f7024da969668db
- **58.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1168; reason="extraction unavailable or outside expected range"; valid=false; refs: ad202b5dd23d4932a0d24627affc7521
- **58.60s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1168; reward=-0.0014400000000000012; refs: 2145ef9069a246309bd6de5998d1931e
- **58.60s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1168; reward=0.0; refs: 54d9b1d82fbd42d5885148b1a0a275b7
- **58.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1168; reward=0.0; refs: 3332eecaf6c04d9788cea26deea7c3ce
- **58.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1172; refs: a5ee93dc3f314da49cab07eefecb7b75
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 844a740665654d0983a4bbadfb2dd0ea
- **58.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1172; valid=true; value=0.64; refs: a0ff68baf6ca4dc0a5ff6b41694a51dc
- **58.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1172; valid=true; value=2.0; refs: fa7759107f9840a5bf6321a498c39690
- **58.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1172; reason="extraction unavailable or outside expected range"; valid=false; refs: 1afd08d8f7f94024a4cf95d9b7ee4c8b
- **58.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1172; reason="extraction unavailable or outside expected range"; valid=false; refs: 783c8e59433c421cae4db321e3483253
- **58.80s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1172; reward=-0.0014400000000000012; refs: 9f8b40acf4ba4bf98914d5d623f19555
- **58.80s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1172; reward=0.0; refs: fc71cead263d4a9c8a7875e7cab48db4
- **58.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1172; reward=0.0; refs: 2f492ca5bc10493bbc4ad5a91a425857
- **58.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1176; refs: 6d63de091d594f10b0e0e0c95e7488ab
- **58.85s | G2** Entity state changed: threat moved; state="moved"; refs: d1e070df946a45daa8e90ee98aaed356
- **58.85s | G2** Entity state changed: threat moved; state="moved"; refs: 1a9dfd60898a4b57bf3aaa58789133bf
- **59.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1176; valid=true; value=0.62; refs: 39be808236af46e483bc0f3afc8c1e8e
- **59.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1176; valid=true; value=2.0; refs: 8c2111339c2a493eae7e2111c5c4df8c
- **59.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: af6036d71fc6487390df707d4e9c601b
- **59.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: 47fcfcb5130f4ed59c0a3185a5a4e139
- **59.00s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1176; reward=-0.0014400000000000012; refs: b9c362ddccb241ada2561cb9f98249a0
- **59.00s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1176; reward=0.0; refs: 2dfc7dc853c44f87a6b3bd196be74d21
- **59.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1176; reward=0.0; refs: 58039405aab34bb3be87dd23a569a0cb
- **59.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1180; refs: 9da34b1b5094456b8e34efcfd72a7328
- **59.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 61a515f446d443c996c3a791761d9a31
- **59.12s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 54cb0195af1649419b781157b8802c1a
- **59.12s | G2** Entity state changed: resource moved; state="moved"; refs: eb693c2a7c094b43b3c788f6be4bdf58
- **59.12s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 035d88b052004ae19912c5daf39b51c8
- **59.12s | G2** Entity state changed: resource moved; state="moved"; refs: 35897c8941714f5a820820bc42c4e3e1
- **59.12s | G2** Entity state changed: resource missing; state="missing"; refs: 10f3af6bca0c480fab9ddef612d14133
- **59.12s | G2** Entity state changed: resource missing; state="missing"; refs: ca326893f7b6454eb6924be97f273bd0
- **59.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1180; valid=true; value=0.6; refs: 437af04d69444177b13d19480593352e
- **59.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1180; valid=true; value=2.0; refs: d04d19ecc4c94a188ff418ab0193de93
- **59.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: 4ed1dfc62e13491a8fcc79b78561cbd5
- **59.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: 52fcf9f22a0c40a08e6a57305bd3fda8
- **59.20s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1180; reward=-0.0014400000000000012; refs: ec4bc21f503e47b4a4fce1cc1f5dfd9c
- **59.20s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1180; reward=0.0; refs: 24b3e0e29df34727a23c2dec526e0b86
- **59.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1180; reward=0.0; refs: 7ff984de9b4e412ca4c63c4290d1309a
- **59.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1184; refs: b204c21196d3466a8bf5b3a056c5690a
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3052f8656566456cb1c86ff01ee30951
- **59.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1184; valid=true; value=0.58; refs: 7668fd779b8c449d8fed5995d5e58fd3
- **59.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1184; valid=true; value=2.0; refs: f65fd5495166470d91c53645feed7433
- **59.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1184; reason="extraction unavailable or outside expected range"; valid=false; refs: 8e5405e94ab947838422d713c0a75bb0
- **59.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1184; reason="extraction unavailable or outside expected range"; valid=false; refs: b7049a32a9914cac90a0e87ab16f0dfb
- **59.40s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1184; reward=-0.0014400000000000012; refs: 4d4555868a874be291adf7f515118ca7
- **59.40s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1184; reward=0.0; refs: 44842d6213bd4e6f8fa700bc8c7ffbec
- **59.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1184; reward=0.0; refs: f44a003925794940a37ffd782ceb7bd8
- **59.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1188; expected_effect="produce the documented effect of ArrowUp"; refs: b16e039ebb10479eaca37f3623620cb7
- **59.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1188; refs: 5c27afb7b0c34aa5b69f021fcd4fb490
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cb91315fdc4943708ccbb66f29b1e1e6
- **59.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1188; valid=true; value=0.56; refs: a35c11459c2746068e132f3b26db4473
- **59.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1188; valid=true; value=2.0; refs: 0147fd618b82417a83bffecee71b60e2
- **59.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1188; reason="extraction unavailable or outside expected range"; valid=false; refs: e3bb8f95087a4487927184ded879940c
- **59.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1188; reason="extraction unavailable or outside expected range"; valid=false; refs: b739a2ca57a548cd93c39c011f760a1c
- **59.60s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1188; reward=-0.0014399999999999934; refs: e2b29bb95b3f447a929d94dbc270e3f9
- **59.60s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1188; reward=0.0; refs: d0db523f5b474f4b8115248b31cf8e54
- **59.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1188; reward=0.0; refs: e245b38263114053bf04ff8db662b792
- **59.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1192; refs: 471f9cb20fa44559b7e9546d2dee1207
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 84f0e7ce9b404d96810634beec5934ce
- **59.64s | G2** Entity state changed: threat moved; state="moved"; refs: 6b07fdcd2ca44320802e42d53cf93963
- **59.64s | G2** Entity state changed: threat moved; state="moved"; refs: 7a74d4cb87f44285997e944496089bb3
- **59.64s | G2** Entity state changed: threat moved; state="moved"; refs: 7adcc527e1f748d280aacaeef0333cd5
- **59.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1192; valid=true; value=0.54; refs: 4f32dafeb2db435da5e10269e07e8b1f
- **59.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1192; valid=true; value=2.0; refs: 23615e37a10b4f77aeec97878122f6a2
- **59.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: 031509b256d44a8b8cc1a19e6c8ce962
- **59.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: 658ff420f1f6411fb0b174288bade569
- **59.80s | G6** learning.objective_reward: battery_remaining; obs=gga-1:blarglike:1192; reward=-0.0014400000000000012; refs: 4eb80f7b8026447992ffa799e3234daa
- **59.80s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1192; reward=0.0; refs: 534599e005e145a98ed5686cbfaac5c7
- **59.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1192; reward=0.0; refs: 02dd59983a63415bb18c5182ce9379c0
- **59.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1196; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: d12b391c48a1439eac9c2e818cb62946
- **59.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1196; expected_effect="produce the documented effect of ArrowUp"; refs: 05e25e0b967248fd8f814fb392d5ddb8
- **59.80s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1196; refs: 06e829eda63d4fb8990fff7b864d636b
- **59.93s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a8427f82882640cc92e042cb11e639b5
- **59.93s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 02b0162d350d42e7b829fdaebec584ef
- **59.93s | G2** Entity state changed: resource missing; state="missing"; refs: 532385b57b734614a9e5a050b01f5381
- **60.41s | G2** Entity state changed: resource moved; state="moved"; refs: 2f3fe98b09984f448cf76459675f8c7e
- **60.41s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a77d9ff789c840249029339d8245161c
- **60.42s | G2** Entity state changed: threat moved; state="moved"; refs: 16ba4c1c8f9a4b57a30faa1709f5805b
- **60.42s | G2** Entity state changed: threat moved; state="moved"; refs: 173e70ac36b14375923f66625db5b8ce
- **60.69s | G2** Entity state changed: threat moved; state="moved"; refs: 26a4d0334f9a49db89b20740a8585240
- **60.69s | G2** Entity state changed: threat moved; state="moved"; refs: 4bd56454e27e49ed98af558e1925450e
- **61.54s | G2** Entity state changed: threat moved; state="moved"; refs: 4949b6976edb4fb98fa2cfb8ebb15402
- **61.54s | G2** Entity state changed: threat moved; state="moved"; refs: bddaa03e0d2a412684ed1da96eaa1f3b
- **61.54s | G2** Entity state changed: threat moved; state="moved"; refs: b8088bd356c34adbbebd093bd6330d45
- **62.08s | G2** Entity state changed: threat moved; state="moved"; refs: 65a2753c071449cf9399904190ea7919
- **62.08s | G2** Entity state changed: threat moved; state="moved"; refs: df6285d194524f3b8cf0bddcbba647f8
- **62.08s | G2** Entity state changed: threat appeared; state="appeared"; refs: 822ecb567ada49b4b22b4c463ac6a836
- **62.08s | G2** Entity state changed: threat missing; state="missing"; refs: 955a8d143acf4fefb9ae75bb6de26db6
- **62.91s | G2** Entity state changed: threat moved; state="moved"; refs: d81455382a7b495ab71634f8f7d2aa11
- **62.91s | G2** Entity state changed: threat moved; state="moved"; refs: d228c68fdaa644f78b5c7aaa57f9779d
- **63.18s | G2** Entity state changed: resource missing; state="missing"; refs: 874e27d5492043dfba59321c4de1c719
- **63.74s | G2** Entity state changed: threat moved; state="moved"; refs: a636598adac84b289a55fc859a8b799d
- **63.74s | G2** Entity state changed: threat moved; state="moved"; refs: 1ea8d5c863524b45b02a5af236b8ebd8
- **63.74s | G2** Entity state changed: threat moved; state="moved"; refs: 2292b2694fa845ecaf68345fd3671001
- **64.29s | G2** Entity state changed: threat moved; state="moved"; refs: bb4b7293a8304f37abc1a932beb1a165
- **64.29s | G2** Entity state changed: threat moved; state="moved"; refs: b285f101fd6442d7b4e968f97d39cb42
- **64.29s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 60185683ba7d48289452a4ce7661f52d
- **64.29s | G2** Entity state changed: threat missing; state="missing"; refs: 85b117fff247463cb57725bb6000e78d
- **64.86s | G2** Entity state changed: player moved; state="moved"; refs: 07b9987b3ad84e2c830afa815344c741
- **65.14s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1447f71ec4af474aa815acf68376b694
- **65.14s | G2** Entity state changed: resource appeared; state="appeared"; refs: ee3ee6a2a26c4621a0b5f17c26cd04e9
- **65.14s | G2** Entity state changed: resource appeared; state="appeared"; refs: 70fef470ffe34f258b07482a51e5dca6
- **65.14s | G2** Entity state changed: resource appeared; state="appeared"; refs: 25739720066b4831b26f9e7aa2ac1330
- **65.14s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4e1c16419d814c98baa6774457d31a4e
- **65.14s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8087195a999e4621bc79c9f5d3bcf933
- **65.14s | G2** Entity state changed: resource appeared; state="appeared"; refs: 398fda99aab544b88dbd664fc5506185
- **65.14s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4c676c0b75f24fa4ab161a73fb1bd0f1
- **65.14s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a40a57e3ddff4545894a3b692cc03a7b
- **65.14s | G2** Entity state changed: resource moved; state="moved"; refs: 38301bd59f8146f7b21250f7a8bf1d38
- **65.14s | G2** Entity state changed: resource moved; state="moved"; refs: eb6c261a4930472988980e096ea9d5a2
- **65.14s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 42d6e30978144e9588b04cd5f5f757db
- **65.14s | G2** Entity state changed: resource missing; state="missing"; refs: 0f4ca93aef4344cf86c79ce994a89fb6
- **65.14s | G2** Entity state changed: threat moved; state="moved"; refs: 75126c11474a43b6b812799e1b2e7710
- **65.14s | G2** Entity state changed: threat moved; state="moved"; refs: 70d15e09789249f8bc6dc3e35684d6f1
- **65.68s | G2** Entity state changed: threat moved; state="moved"; refs: 5a0f971e2af84f8f95cfdede6b4826ad
- **65.68s | G2** Entity state changed: threat moved; state="moved"; refs: 213a3442836042328957686b0aaeef84
- **65.95s | G2** Entity state changed: player moved; state="moved"; refs: 9ed949d75b934481aaec1704ee68533e
- **65.95s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 57b7fbe5fbaa45b6926968db883a818c
- **65.95s | G2** Entity state changed: resource moved; state="moved"; refs: 8768fa2e1d59402c96420fbf5a372162
- **65.95s | G2** Entity state changed: resource missing; state="missing"; refs: f35dea7c0fd64bcabf206f177debecdd
- **65.95s | G2** Entity state changed: resource missing; state="missing"; refs: 5614e0c71b4d4182a94830e28ce19fb8
- **65.95s | G2** Entity state changed: resource missing; state="missing"; refs: 59d0a8c29f12462e939f0f082d1481fb
- **65.95s | G2** Entity state changed: resource missing; state="missing"; refs: a225f4ff0d904cefbbe5f959252794b8
- **65.95s | G2** Entity state changed: resource missing; state="missing"; refs: 68adbaa9092e4d7c82938a8c76c5dca6
- **65.95s | G2** Entity state changed: resource missing; state="missing"; refs: 6232ca681d7448878a38517cbd8dfa60
- **65.95s | G2** Entity state changed: resource missing; state="missing"; refs: 5c440f55d98d4c0d883e0ffc32cab2b9
- **65.95s | G2** Entity state changed: resource missing; state="missing"; refs: 1ae6ee8198494f1282f45fa2796e80ed
- **65.95s | G2** Entity state changed: resource missing; state="missing"; refs: d4cee78a46fd4ad0bd2e17377055b7fd
- **66.26s | G2** Entity state changed: resource moved; state="moved"; refs: a8118009c3ae460f9657fe917bd6ff7f
- **66.26s | G2** Entity state changed: resource moved; state="moved"; refs: 9e069c38f7204d6585953ee7f0ddf72a
- **66.26s | G2** Entity state changed: resource moved; state="moved"; refs: 58d59caa6d7c4d4e8770098a33e7a72b
- **66.26s | G2** Entity state changed: resource moved; state="moved"; refs: 0338f21de1dd4fb19184f5018dd47d40
- **66.26s | G2** Entity state changed: resource missing; state="missing"; refs: cd3a17b4cc284fbe942494339ffa561a
- **66.54s | G2** Entity state changed: player moved; state="moved"; refs: 0435e8e25adf4c709c779f0285f9ce11
- **66.54s | G2** Entity state changed: threat moved; state="moved"; refs: be0b47d75abf4e12903b27d5b4bf5540
- **66.54s | G2** Entity state changed: threat moved; state="moved"; refs: c0afe5d119f34b99916512f56b3fe2ca
- **67.10s | G2** Entity state changed: player moved; state="moved"; refs: 14bcd8f6744b44ac81a66a0c80a8ae51
- **67.11s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 3e6d156186304004989d47a02405c41a
- **67.11s | G2** Entity state changed: resource appeared; state="appeared"; refs: 358c7e07781843689a180830fc3da3ca
- **67.11s | G2** Entity state changed: resource appeared; state="appeared"; refs: c3709c24677b4be59af3ba2bcf5a30d6
- **67.11s | G2** Entity state changed: resource moved; state="moved"; refs: 45a41fc512d94df8923fa91790cb8a25
- **67.11s | G2** Entity state changed: resource moved; state="moved"; refs: f513126e526c4773afa48c9e268392c5
- **67.11s | G2** Entity state changed: resource moved; state="moved"; refs: cf4c57025ec94e1e9c3dfbafa33fe3ba
- **67.11s | G2** Entity state changed: resource moved; state="moved"; refs: d577f8ff2dc9481fbad58384c465ab39
- **67.11s | G2** Entity state changed: resource missing; state="missing"; refs: ccac7b85416f442a8d63012cdae22add
- **67.11s | G2** Entity state changed: resource missing; state="missing"; refs: 7510de6bf9f542189a01e99613d689e8
- **67.66s | G2** Entity state changed: threat moved; state="moved"; refs: 7a4fefd34c9a4188b93eae260c7694ac
- **67.66s | G2** Entity state changed: threat moved; state="moved"; refs: de7b63df20404e549d2c700f12fdfa0e
- **69.86s | G2** Entity state changed: player missing; state="missing"; refs: a718c61777ea45fdab59413f25712d02
- **70.84s | G2** Entity state changed: player appeared; state="appeared"; refs: d1cca51b583d4843b5958c9f8840ef11
- **71.11s | G2** Entity state changed: player missing; state="missing"; refs: 8bfd190912ca4d97aa84f42012415ee9
- **71.40s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 09bc1701308a463a8f5a13d4f0ac8e2a
- **72.76s | G2** Entity state changed: player missing; state="missing"; refs: b5cc805fca5f49da9adbfb655467127c
- **73.86s | G2** Entity state changed: player reacquired; state="reacquired"; refs: edebfe83818b46a9aeb1a852350e2603
- **74.12s | G2** Entity state changed: player moved; state="moved"; refs: 6c2347b65502473f9881929fdbeed1a8
- **74.40s | G2** Entity state changed: player moved; state="moved"; refs: 057f546c731e4c1f923640d01df760fc
- **74.68s | G2** Entity state changed: player missing; state="missing"; refs: d790d1a3d6804ed8a780910e765b9cfd
- **75.77s | G2** Entity state changed: threat appeared; state="appeared"; refs: 18cf9f5593064b74ba73339f371de620
- **75.77s | G2** Entity state changed: threat appeared; state="appeared"; refs: 68bee73a391049948b8525b5813cc6a4
- **75.77s | G2** Entity state changed: threat missing; state="missing"; refs: 8dd07c463e0646a29f2a651dc01a8253
- **75.77s | G2** Entity state changed: threat missing; state="missing"; refs: e604672689ae461caba85f1c3479946e
- **75.77s | G2** Entity state changed: threat missing; state="missing"; refs: 83ac393c8a2a4274b940545b5f622871
- **76.07s | G2** Entity state changed: resource appeared; state="appeared"; refs: fa7256d43a594a4e826fe26484bf078a
- **76.07s | G2** Entity state changed: resource appeared; state="appeared"; refs: e2a7923bd53a444594538b34d55319b6
- **76.07s | G2** Entity state changed: resource appeared; state="appeared"; refs: 144bc0bc86594a38b83932e15262cb33
- **76.07s | G2** Entity state changed: resource appeared; state="appeared"; refs: fd154e840d424cb18d63c3e6a878a0ba
- **76.07s | G2** Entity state changed: resource appeared; state="appeared"; refs: 81f4f73c49e84fcd87a7222a29474cc4
- **76.07s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3325cf99d4e04a62979fbb22adcee3a0
- **76.07s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4a08e1449ee04536bf57a6a16b09d63f
- **76.07s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7bd76d292770483e80fe6e60553554e2
- **76.07s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6ad88dd7cbb34e26b23982fb7da12cba
- **76.07s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 16653cd5b2c948079f0f0429d78d0fce
- **76.07s | G2** Entity state changed: resource moved; state="moved"; refs: 33346fbd6f6842e7be282988b611a5cd
- **76.07s | G2** Entity state changed: resource missing; state="missing"; refs: 1081e1540bd6478d9e226fab3cdee3fb
- **76.07s | G2** Entity state changed: resource missing; state="missing"; refs: a0398a1298e34b688f28e7de4b9ae517
- **76.07s | G2** Entity state changed: resource missing; state="missing"; refs: f8051f2403d54fee98ac85b2dd78da1c
- **76.07s | G2** Entity state changed: resource missing; state="missing"; refs: 67a35ee5e48d46f89d2808557a410eb7
- **76.07s | G2** Entity state changed: resource missing; state="missing"; refs: b832fd2f710b4ef3ac3474cbd35b445c
- **76.07s | G2** Entity state changed: resource missing; state="missing"; refs: 1d20b40a5f2b4a40b77055255750b106
- **76.07s | G2** Entity state changed: resource missing; state="missing"; refs: c15e78c61c5549e8b406902f9c247bb1
- **76.65s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 2c05825640364aff8d7f839580e845e3
- **78.63s | G2** Entity state changed: threat appeared; state="appeared"; refs: c5d4979ea0314fa4bbe0d80cc523ff9a
- **78.63s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 1c165e4b33da44a19aedde13532e248b
- **78.63s | G2** Entity state changed: threat missing; state="missing"; refs: 53fcb88eb1ec418883bde8b8dcc77d91
- **78.63s | G2** Entity state changed: threat missing; state="missing"; refs: 33a943e7d11b477ea17f1fcb99441042
- **78.90s | G2** Entity state changed: resource moved; state="moved"; refs: 4c509437da5b4ef4805ee679b58f3fe0
- **78.90s | G2** Entity state changed: resource moved; state="moved"; refs: 89c027c0b88948fba211d49338bc7e86
- **78.90s | G2** Entity state changed: resource moved; state="moved"; refs: 96acc016c4804b81b9dfa1c4904baac8
- **78.90s | G2** Entity state changed: resource moved; state="moved"; refs: 41cdd943d0cd43bf8422af683081dc8c
- **78.90s | G2** Entity state changed: resource moved; state="moved"; refs: 51cdee78a51f4776811179cefc4d7fe4
- **78.90s | G2** Entity state changed: resource moved; state="moved"; refs: 1416d4a190b24383868d687b8f79df51
- **78.90s | G2** Entity state changed: resource moved; state="moved"; refs: b8bf63ea7edf4a0aa728174bbb4bc108
- **78.90s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 9da1b63f34bb4a3fb9ea492860d51c7b
- **78.90s | G2** Entity state changed: resource missing; state="missing"; refs: a9a15e9c02f249e29fe30896ffc5c2e8
- **78.90s | G2** Entity state changed: resource missing; state="missing"; refs: 2f8b8fda414d422faa5a575978073f6e
- **79.19s | G2** Entity state changed: threat moved; state="moved"; refs: 4eb1a5931a7e41238391426389bf7ea2
- **79.19s | G2** Entity state changed: threat moved; state="moved"; refs: 85a8b7f602524cf0af44bd0d2b2e665c
- **79.98s | G4** Inputs released during interruption; refs: acb57aa2ebd1433b8b9424ae40d9f9dd

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 8 | 2 | 2 | 0 | 4 |
| blarglike | strategic_llm | 1 | 0 | 0 | 1 | 0 |
| blarglike | tactical_llm | 2 | 0 | 0 | 0 | 2 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | inappropriate | ineffective | 0.82 | associated | `3605dd50c8e549728c25105f0e4982ac` / `gga-1:blarglike:624` | The paired frames show no visible player movement or objective progress, while the action is associated with a stale title-screen objective during active play. | behavior.lifecycle 5be296a951fb4ddebe413b039464c8c0, input dispatch execution 12e2b92dd53d47298585b58ec532ebb4, observation gga-1:blarglike:628, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000624.jpg, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000628.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000624.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000628.jpg |
| blarglike | cpu | unclear | inconclusive | 0.7 | associated | `0528dbba41314bc1b3375d40fac45d91` / `gga-1:blarglike:632` | The pickup target is not clearly identifiable relative to the player in these frames; the visible battery decrease does not establish that following the target was appropriate or caused it. | 2d454c3e724047bf80a6e3c80910a69e, 0528dbba41314bc1b3375d40fac45d91, 8458f2108b044749a021e563fd5a5ce7, 1f86c184f18840709a51900f443d2d8d, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000632.jpg, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000636.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000632.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000636.jpg |
| blarglike | cpu | appropriate | effective | 0.72 | associated | `5eb71ee53a264a7581958f88ff5bb8b7` / `gga-1:blarglike:700` | The player shifts left from the right side of a passage into open navigable space; no immediate wall collision is visible. | behavior.lifecycle 06d9e88d60e94cdbab06913438a9eccf, input dispatch execution 7b34c71ccdd3443593a3bdffc25d00ce, observation gga-1:blarglike:704, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000700.jpg, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000704.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000700.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000704.jpg |
| blarglike | cpu | inappropriate | inconclusive | 0.78 | associated | `bbc5daa9d44541deb2e4de9b3b894dcb` / `gga-1:blarglike:720` | The selected rightward action is not visibly directed toward the apparent flower target in the pre-action frame, and the player position appears unchanged in the linked post-action frame. This judges the immediate recommendation, not downstream causation. | 5b3b8a4d54e74364afe2fb2174ce89b9, bbc5daa9d44541deb2e4de9b3b894dcb, f0ab809a04464afaac5c31bb323e98a0, b053cb0820b74f66bd82ebf995269b90, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000720.jpg, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000724.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000720.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000724.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.74 | associated | `348342b3e5e54698984ad13dcfd5535e` / `gga-1:blarglike:972` | ArrowUp was selected toward the stated nutrient target, but the target is not clearly aligned with the player in the pre-action frame and the player appears stationary after the linked dispatch. No nutrient or score gain is visible. | 08dee55585254625b21f2f9ab89018f4, 348342b3e5e54698984ad13dcfd5535e, d620088a5420495392b433523062880a, e54b2cf96f8b452d908dccdddcf4e52b, 64916015ceec457298e53c89aacfffa4, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000972.jpg, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000976.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000972.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000976.jpg |
| blarglike | cpu | unclear | inconclusive | 0.42 | unresolved | `b94b427867184b43984e82bf0ad82742` / `gga-1:blarglike:160` | The images show active play and counter change but do not identify the executed action from the listed event evidence or establish its strategic context. | b94b427867184b43984e82bf0ad82742, fff7b9085dcf43d3b7c11a3c2ca3b235, a32d416112264c67be5abab9587bce8c, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg |
| blarglike | cpu | appropriate | effective | 0.67 | associated | `6081f1df2fed4738a300b98e9f8def9f` / `gga-1:blarglike:76` | The visible player movement is downward, toward the apparent stair area and stated descent objective; the immediate scene contains no clear obstacle in that direction. | 6081f1df2fed4738a300b98e9f8def9f, cef24937408c4de2a06355625b7d87f1, 0397c69e8ffb43979cbc50c37048788d, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000076.jpg, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000080.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000072.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000076.jpg |
| blarglike | cpu | unclear | inconclusive | 0.6 | unresolved | `10bc0703883747d184672c3aac7594a7` / `gga-1:blarglike:192` | The frame pair is not linked to a confirmed execution from observation 192, and the trace's earlier dispatch is explicitly sourced from observation 188. | 10bc0703883747d184672c3aac7594a7, 8f1bac636ef5447590c4d270ccbbcf3f, 8ab631e36f1f4e958bbcc047d3ec2c98, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000192.jpg, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000196.jpg |
| blarglike | tactical_llm | appropriate | inconclusive | 0.59 | unresolved | `6081f1df2fed4738a300b98e9f8def9f` / `gga-1:blarglike:76` | The paired frames show downward movement through a visible open corridor; this judges the action’s local visual fit, not tactical authorship or later reward causation. | input dispatch 8a29dd6056384d48b18ccd14f0ce00f8, action feedback cef24937408c4de2a06355625b7d87f1, CPU selection 6081f1df2fed4738a300b98e9f8def9f, observation gga-1:blarglike:80, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000076.jpg, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000080.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000076.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000080.jpg |
| blarglike | tactical_llm | unclear | inconclusive | 0.55 | unresolved | `10bc0703883747d184672c3aac7594a7` / `gga-1:blarglike:192` | The frames show a confirmed physical action, but no trace evidence ties that action to the tactical recommendation under assessment. | input dispatch 8f1bac636ef5447590c4d270ccbbcf3f, action feedback 8ab631e36f1f4e958bbcc047d3ec2c98, CPU selection 10bc0703883747d184672c3aac7594a7, observation gga-1:blarglike:196, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000192.jpg, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000196.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000192.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000196.jpg |
| blarglike | strategic_llm | unclear | erroneous | 0.99 | associated | `b94b427867184b43984e82bf0ad82742` / `gga-1:blarglike:160` | No strategic recommendation was committed for this window; the post-episode inference failure cannot establish the quality of the CPU action visible in the paired frames. | strategic failure event 131e0042be064a7c8a45d015dc2d8006, observation gga-1:blarglike:160, CPU selection b94b427867184b43984e82bf0ad82742, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, data/experiments/V10.2.48/20261209_0728/episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `192.947s`; investigation duration this resume: `192.088s`; cumulative investigation duration: `192.087s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `1174.236s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10248-01 | complete | complete | 132.309 | 200.0 |  |
| V10248-02 | complete | complete | 59.778 | 200.0 |  |

Codex reported 2 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.
