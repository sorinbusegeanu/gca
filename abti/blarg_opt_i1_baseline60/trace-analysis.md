# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.16", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 21.512314910069108, "source_observations_complete": true, "updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `27c9c252805b457fbc068e5a23961e02` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a39a5a2636d54bf09d61ba5786ec2c4b` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `719b0d58eed1425b868b593bc2321f14` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `923a838f91a64ae19a0cbe96aef4be56` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7c12a805a80843f684e198ca98e4e467` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8cbb0a24ea8748819c6e0f2bd2625981` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2c6e1806faaf4a49be982c52bde76c00` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d8c47a68f77d43dca6bbb448417f73f0` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f40a74eb4aaa4206869d574ff98032e6` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `063b38172f5d43e29c674c519214f468` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f9008758335b49588f94777fc936f8d1` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ca43b73952444ef2a2d9d5bc950bb980` at `2.8s`.

### S-02 — Input-grounded player identity evidence: WARNING
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 0, "physical_input_events": 268, "spatial_updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3dc16d609ffe488c80cc2878bbac805c` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f6e470b1ccd647ea814b0f0f55a76df3` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a771f55c199c4485b6cfe2e2bcb896fa` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `eca3d25f201245048ba56c434e3c80d3` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f0467d72f18c46baa77e7f14448ebba9` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d62e98cd53b84c6693f6e2c2f21ef962` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7af632bba4964743ac89644824384e37` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f8a4654a06924cbca42730ea179ba710` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cc671836e06945468a188d42eed4b5d6` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cea2492b3c57446a901bc7c0fbafae93` at `3.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2774f9e558bc4d3ba8c018458eb628f0` at `3.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `270e12c315a040389966470a3509bc95` at `4.0s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "blarg_opt_i1_baseline60_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.15"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5817, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 3, "samples": ["TypeError: cannot use 'list' as a dict key (unhashable type: 'list')", "TypeError: cannot use 'list' as a dict key (unhashable type: 'list')", "TypeError: cannot use 'list' as a dict key (unhashable type: 'list')"]}, "inference_latency_s": {"count": 2, "samples": [22.605588513892144, 4.909843284054659]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 6, "rejection_reasons": {"macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 1215, "prompt_tokens": 57002, "total_tokens": 58217}}, "bytes_written": 17552961, "dropped": 0, "dropped_essential": 0, "events": 5755, "finalized": true, "flush_complete": true, "flush_duration_s": 5.3419964388012886e-05, "instrumentation_overhead_s": 0.7631648891838267, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.17112568696029484, "total_instrumentation_overhead_s": 0.7631648891838267, "trace_bytes": 17552961, "trace_writer": {"bytes_written": 17552961, "dropped": 0, "dropped_essential": 0, "events": 5755, "flush_complete": true, "flush_duration_s": 5.3419964388012886e-05, "instrumentation_overhead_s": 0.7631648891838267, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 13, "saturation": 0, "serialization_s": 0.17112568696029484, "total_instrumentation_overhead_s": 0.7631648891838267, "trace_bytes": 17552961, "write_errors": 0, "writer_busy_s": 0.5901617050403729, "writer_terminated": true, "written": 5755}, "write_errors": 0, "writer_busy_s": 0.5901617050403729, "writer_terminated": true, "written": 5755}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.077872, "p95_s": 0.0882, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.013613775367017597, "p95_s": 0.016700901091098785, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.112494, "p95_s": 0.1263, "threshold_s": 2.0}`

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
Value: `{"completed_requests": 2, "failed_requests": 4, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 6}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `688dcf14cf70489e8e427ac9e72a1759` at `8.379985500941984s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4f6e76a60dbf477a88e196c144ead6e1` at `35.02557992201764s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6830a1f378404b05a7e9ffb916c62375` at `64.07517602294683s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a7921c156b2547aeb3dada643835865a` at `80.47414229495917s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.8732985120732337 s; successful requests 185/185; stage samples 739.
Value: `{"recommendation_age_s": {"count": 184, "mean": 0.7231498312973165, "p95": 0.8732985120732337}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 184, "mean": 0.7231498312973165, "p95": 0.8732985120732337}, "inference_s": {"count": 185, "mean": 0.41860295727886765, "p95": 0.48339580406900495}, "preprocessing_s": {"count": 185, "mean": 0.012848944926785457, "p95": 0.027614674996584654}, "queue_s": {"count": 185, "mean": 0.14486266506798062, "p95": 0.25815048394724727}}, "submitted": 185, "successful": 185}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 2, "cpu_agreement": 0, "dispatched": 180, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 184, "selected": 143, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 6, "responses": 6, "unmatched": 0}`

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
Value: `{"blarglike": {"decision_count": 297, "lifecycle_samples": 297, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 268, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 297, "cpu_suppressed_by_lifecycle": 31, "dispatched_actions": 268, "effective_actions": 273, "physical_inputs": 268, "selected_action_decisions": 273, "selected_decisions": 297}}`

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
Value: `{"deadline_comparisons": 2, "games": {"blarglike": {"count": 5, "median_s": 8.093064084998332, "p95_s": 24.719286172068678}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: FAIL
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {}}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5433d0a9ec26448d9bf8827f971fc078` at `0.4s`.

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.34343434343434354, "lifecycle_s": 59.4, "observed_s": 20.400000000000006}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 2, "cues": 12, "unattributed": 2, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"blarg_opt_i1_baseline60_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 72.98154664703179, "first_observation_id": "gga-1:blarglike:8", "objective_request_delay_s": 10.037072028964758, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/trace.jsonl` event `f661c4a005f04dea8d1e52f688792fc1` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 25, "association_rate": 0.0, "associations": {"count": 25, "samples": [{"episode_id": "blarg_opt_i1_baseline60_r01_01_blarglike_blarglike", "guidance_event_id": "1f763a731a154d00865416670a51415a", "guidance_request_id": "615460bf52db4a059f8ecbc5eb9d4ec4", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "blarg_opt_i1_baseline60_r01_01_blarglike_blarglike", "guidance_event_id": "2fd19ce65ab5449a9339bdc3f4e5f834", "guidance_request_id": "615460bf52db4a059f8ecbc5eb9d4ec4", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "blarg_opt_i1_baseline60_r01_01_blarglike_blarglike", "guidance_event_id": "b0f2174dc8f747128272d4d0e3438768", "guidance_request_id": "615460bf52db4a059f8ecbc5eb9d4ec4", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "blarg_opt_i1_baseline60_r01_01_blarglike_blarglike", "guidance_event_id": "4775536586dd45bd900eb0e978f157d7", "guidance_request_id": "615460bf52db4a059f8ecbc5eb9d4ec4", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "blarg_opt_i1_baseline60_r01_01_blarglike_blarglike", "guidance_event_id": "d06b4fc7be93471693fa2f4b025776af", "guidance_request_id": "615460bf52db4a059f8ecbc5eb9d4ec4", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1f763a731a154d00865416670a51415a` at `55.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2fd19ce65ab5449a9339bdc3f4e5f834` at `55.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b0f2174dc8f747128272d4d0e3438768` at `55.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4775536586dd45bd900eb0e978f157d7` at `55.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d06b4fc7be93471693fa2f4b025776af` at `55.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2f704ac801dd432a911904aa3f6b1b64` at `56.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `30caf76bd2674c7ca69a0aff82ab86ee` at `56.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9977200d697c4559805c45786efd3895` at `56.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `802b360cb95149c3968e66abc704862b` at `56.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f0c84e73990b46d9ba53eed5eff30086` at `56.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `be47fc1a10eb4fe6a3255ba061173d53` at `57.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1286fb580f9549d884ba99d73327dae4` at `57.2s`.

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
Value: `{"context_reuses": 0, "events": 313, "malformed": 0, "scene_transitions": 0, "trial_events": 313}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 297 | 221.437 | 0.008771366312369227 / 0.011307173990644515 | 297 / 0 | 266 / 31 | 0 | 0 | 266 / 0 | 268 | 0.23730428837441297 / 0.2570230229757726 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 297 (100.0%) |
| Tactical LLM | 186 | 138.678 | 0.43160374349461417 / 0.500911790993996 | 185 / 0 | 143 / 41 | 41 | 0 | 2 / 2 | 180 | 0.23685989351037684 / 0.2554031100589782 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 184 (100.0%) |
| Strategic LLM | 6 | 4.473 | 13.305629239408853 / 24.719286172068678 | 2 / 3 | 1 / 3 | 0 | 0 | 1 / 1 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 3 (50.0%) / 3 (50.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 268}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 297 | 0.008771366312369227 / 0.011307173990644515 | 297 / 0 | 266 / 31 | 266 / 0 | 268 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 297 (100.0%) |
| Tactical LLM | 186 | 0.43160374349461417 / 0.500911790993996 | 185 / 0 | 143 / 41 | 2 / 2 | 180 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 184 (100.0%) |
| Strategic LLM | 6 | 13.305629239408853 / 24.719286172068678 | 2 / 3 | 1 / 3 | 1 / 1 | 0 | 0 (0.0%) | 0 (0.0%) | 3 (50.0%) | 3 (50.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/297 | 0.0% | no attributable action-effect or objective-progress evidence (297) |
| Tactical LLM | 0/184 | 0.0% | no attributable action-effect or objective-progress evidence (143); recommendation rejected without an execution outcome (41) |
| Strategic LLM | 3/6 | 50.0% | no accepted, applicable guidance influence record (2); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 147 | 91 / 0 | 131 | 131 | 0.0 | 0 |
| 30.0–60.0 | 150 | 95 / 1 | 137 | 137 | 2.0 | 0 |
| 60.0–80.47434518497903 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `0db0ce9282544fd0aef25b6dac64fd10` |
| 1.2 | 0 | 0 | 0.0 | 0 | `697f76cf646747aebe2ee4f91e33f40a` |
| 2.2 | 1 | 1 | 0.0 | 1 | `fbe696041ccf4e64ac41265dd9c4b163` |
| 3.4 | 1 | 1 | 0.0 | 0 | `c70426e34a914a108dfea24a663bb16e` |
| 4.4 | 1 | 1 | 0.0 | 0 | `3b7f88127cd742bbb97bc1b78c2ea771` |
| 5.4 | 1 | 1 | 0.0 | 0 | `da4c755c61fa4a84b73846cc732dbb95` |
| 6.4 | 1 | 1 | 0.0 | 0 | `eecfe2a4ac7e433e99ee3af6ce71cfa5` |
| 7.4 | 1 | 1 | 0.0 | 0 | `f489a95f28214cb59241d6383113a098` |
| 8.4 | 1 | 1 | 0.0 | 0 | `b6c37fbcdb7a427f8a851582f890d3f0` |
| 9.4 | 1 | 1 | 0.0 | 0 | `f08b00a922474fd4962479a353a0ee52` |
| 10.4 | 1 | 1 | 0.0 | 0 | `cd90b0ac9833498898c03fc9d14d0a08` |
| 11.4 | 1 | 1 | 0.0 | 0 | `5e5f0f30c4aa4af6a80de41a0677bc9f` |
| 12.4 | 1 | 1 | 0.0 | 0 | `5b48a0c65c0e4fe192f7d11b8afe7534` |
| 13.4 | 1 | 1 | 0.0 | 0 | `e8dd746e6a674c3b858686582dbeccb6` |
| 14.4 | 0 | 1 | 0.0 | -1 | `343bbbd4915c40afb2d1e8eb1d6dba64` |
| 15.4 | 0 | 1 | 0.0 | 0 | `12675fee31ed49e6a16380d64bb8c153` |
| 16.4 | 1 | 1 | 0.0 | 1 | `bdeb02d11ea649619e5bf2cd374162ab` |
| 17.4 | 1 | 1 | 0.0 | 0 | `b1950a370c9046889bb96ace052d36ab` |
| 18.4 | 1 | 1 | 0.0 | 0 | `4e0511cc43534e2a8ddd98a6815c1f96` |
| 19.4 | 1 | 1 | 0.0 | 0 | `17745e2986b74deea92b7ea7f7ef80fe` |
| 20.4 | 1 | 1 | 0.0 | 0 | `19f825fa873e4c5dbd35456703c198d4` |
| 21.4 | 1 | 1 | 0.0 | 0 | `11caca4595af4c6ab1a439284e7b7852` |
| 22.4 | 1 | 1 | 0.0 | 0 | `8612802030ab4e6e9bfd68b614cfa29b` |
| 23.4 | 1 | 1 | 0.0 | 0 | `f12dc3aa3d5e44139091d00f67cff04b` |
| 24.4 | 1 | 1 | 0.0 | 0 | `868783d6e12b4355a0119ec1af9a5e8f` |
| 25.4 | 1 | 1 | 0.0 | 0 | `638f81348aed4b4eb64e622bbf80a66d` |
| 26.4 | 1 | 1 | 0.0 | 0 | `76358c04a12f4fa99d6882b73f4a5cdb` |
| 27.4 | 1 | 1 | 0.0 | 0 | `e761a87e0349465f9674bcdcc1c0abc6` |
| 28.4 | 1 | 1 | 0.0 | 0 | `2bb8d4de537c48ee843f83a4b7cd84ca` |
| 29.4 | 0 | 1 | 0.0 | -1 | `f126f826476848e48932618f1942a8a8` |
| 30.4 | 1 | 1 | 0.0 | 1 | `39626a66a9ef4a538fce46dccb713844` |
| 31.4 | 1 | 1 | 0.0 | 0 | `ada387cd4d294280b90ef543a5bf3843` |
| 32.4 | 1 | 1 | 0.0 | 0 | `9740948c7fb54e0ba15a5789293c35bc` |
| 33.4 | 1 | 1 | 0.0 | 0 | `e8f2aabd2fa14a76a39011a3d694b4e0` |
| 34.4 | 1 | 1 | 0.0 | 0 | `fa7a09e4f0da48b6b35a50933e82ab76` |
| 35.4 | 2 | 2 | 0.0011098779134295228 | 1 | `a1ebf471fe504dc5bc4611cc821025ec` |
| 36.4 | 2 | 2 | 0.0011098779134295228 | 0 | `ae8171abf1a34596bab267e59ed6b64e` |
| 37.4 | 2 | 2 | 0.0011098779134295228 | 0 | `1b4cc53694964853abe78d958f2f7518` |
| 38.4 | 2 | 2 | 0.0011098779134295228 | 0 | `ccb990b2b503498790e53fbe084391f4` |
| 39.4 | 2 | 2 | 0.0011098779134295228 | 0 | `d5342d4c7c4c4f5fa8457f4dd31f5cc9` |
| 40.4 | 2 | 2 | 0.0011098779134295228 | 0 | `feb2d44a82ab466a8fda4c37d60a39d9` |
| 41.4 | 2 | 2 | 0.0011098779134295228 | 0 | `2f2993a0ff2b4d068bad4a6ef92f9c21` |
| 42.4 | 2 | 2 | 0.0011098779134295228 | 0 | `641059e07bd44a81a5379df3df30d77c` |
| 43.4 | 2 | 2 | 0.0011098779134295228 | 0 | `5cb1f91431de44b5b8355d6d290ac983` |
| 44.4 | 2 | 2 | 0.0011098779134295228 | 0 | `9825d6979b1642b2bddafc8c9d79487c` |
| 45.4 | 2 | 2 | 0.0011098779134295228 | 0 | `d8af71a2618b4464a6b92a12d97d1c96` |
| 46.4 | 2 | 2 | 0.0011098779134295228 | 0 | `8cafde488f9f40168a5a8b58ac42af63` |
| 47.4 | 2 | 2 | 0.0011098779134295228 | 0 | `d14c6ea8f2c7476f929ea4f7ea7f22f0` |
| 48.4 | 2 | 2 | 0.0011098779134295228 | 0 | `23581c6443ae440995ae6ab24d51e877` |
| 49.4 | 2 | 2 | 0.0011098779134295228 | 0 | `ba515b834b6246589c62eeae429050fd` |
| 50.4 | 2 | 2 | 0.0011098779134295228 | 0 | `132068a7ebda45958982ec1305e159d8` |
| 51.4 | 2 | 2 | 0.0011098779134295228 | 0 | `a46c2f696ff644048221482d4169ebfc` |
| 52.4 | 2 | 2 | 0.0011098779134295228 | 0 | `55be8491f9834454b871808934f5e73b` |
| 53.4 | 2 | 2 | 0.0011098779134295228 | 0 | `a1ff23fc636743aeb92281ea236554c1` |
| 54.4 | 2 | 2 | 0.0011098779134295228 | 0 | `f28aff53aba244eaa3a596897e765b75` |
| 55.4 | 2 | 2 | 0.0011098779134295228 | 0 | `43adc69708be42eca16d03ff92cc22a6` |
| 56.4 | 2 | 2 | 0.0011098779134295228 | 0 | `99fe0f034862471bb73ff5e62553abe6` |
| 57.4 | 2 | 2 | 0.0011098779134295228 | 0 | `db56a82e16da4052935553cec6d7cd8c` |
| 58.4 | 2 | 2 | 0.0011098779134295228 | 0 | `3ab98d0d6c0343e5937240ae10cd5a4a` |
| 59.4 | 2 | 2 | 0.0011098779134295228 | 0 | `defc135dc19f48e8b714c3a051d5fd73` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 0 | `d5e9b0dc8e7a4d8cb9b0d279839e251d` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 2f15ac54b27b457eb2b0fca4a4064de4, c8c576bceea74603b4aedfda7154443c, 505120223ae448b79663b90f5f8fb9a0, 3b0df8e2fe3647129672cbc980f541a5 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 97b93fcca5a144f89a7806d7fd9060d7, 473b8dd80aba469a83775e34653a97f1, 5b3e907ed7d4499c913db549ef09e8b7, e8e7baaf16a148a19f2b5cad91bbd9ef, bbbc6e14971943e3893e428d2432cbb5, 3ef0e30ffbb34fc7889504ba12e5f529, 2b2e65fca6344f629725a03bddf944e8, 51daecf4def04bea99df83fcc5045c5b, cf717a39ffc748889c278893819670ae |
| repeated_stagnation | ineffective | 0.9 | 505120223ae448b79663b90f5f8fb9a0, 3b0df8e2fe3647129672cbc980f541a5, aae2a756269a4f98b29fe1a1464b2de4, 37ddc45db13340679278a8cf2e16fbd7, f68741194cee4549b37a4a76a9b9b4d3 / action:2ddac5e22c8f2383, action:88dec47c43791522 | b2bbb7c4fcf44b6d838c8aa7d01e8779, 3ef0e30ffbb34fc7889504ba12e5f529, 2b2e65fca6344f629725a03bddf944e8, 51daecf4def04bea99df83fcc5045c5b, cf717a39ffc748889c278893819670ae, 75edbad33b974840b1ae3b0d70544890, 620231a4facf4ee999d95b6c9ba0679e, ccaff29e63b24475810f1f091fd3d88c, e843897cc489457d9c8848d6ebc47332 |
| repeated_stagnation | ineffective | 0.9 | 505120223ae448b79663b90f5f8fb9a0, 3b0df8e2fe3647129672cbc980f541a5, aae2a756269a4f98b29fe1a1464b2de4, 37ddc45db13340679278a8cf2e16fbd7, f68741194cee4549b37a4a76a9b9b4d3 / action:2ddac5e22c8f2383, action:88dec47c43791522 | f98ec4309e104079ba5b1a329bccf407, 3ef0e30ffbb34fc7889504ba12e5f529, 2b2e65fca6344f629725a03bddf944e8, 51daecf4def04bea99df83fcc5045c5b, cf717a39ffc748889c278893819670ae, 75edbad33b974840b1ae3b0d70544890, 620231a4facf4ee999d95b6c9ba0679e, ccaff29e63b24475810f1f091fd3d88c, e843897cc489457d9c8848d6ebc47332 |
| repeated_stagnation | ineffective | 0.9 | 505120223ae448b79663b90f5f8fb9a0, 3b0df8e2fe3647129672cbc980f541a5, aae2a756269a4f98b29fe1a1464b2de4, 37ddc45db13340679278a8cf2e16fbd7, f68741194cee4549b37a4a76a9b9b4d3 / action:2ddac5e22c8f2383, action:88dec47c43791522 | 3efb7b068e894d1c8ddcee8eef7083a4, 3ef0e30ffbb34fc7889504ba12e5f529, 2b2e65fca6344f629725a03bddf944e8, 51daecf4def04bea99df83fcc5045c5b, cf717a39ffc748889c278893819670ae, 75edbad33b974840b1ae3b0d70544890, 620231a4facf4ee999d95b6c9ba0679e, ccaff29e63b24475810f1f091fd3d88c, e843897cc489457d9c8848d6ebc47332 |
| repeated_stagnation | ineffective | 0.9 | 505120223ae448b79663b90f5f8fb9a0, 3b0df8e2fe3647129672cbc980f541a5, aae2a756269a4f98b29fe1a1464b2de4, 37ddc45db13340679278a8cf2e16fbd7, f68741194cee4549b37a4a76a9b9b4d3 / action:2ddac5e22c8f2383, action:88dec47c43791522 | f61330bc34ce4f939a391aab5287104d, 3ef0e30ffbb34fc7889504ba12e5f529, 2b2e65fca6344f629725a03bddf944e8, 51daecf4def04bea99df83fcc5045c5b, cf717a39ffc748889c278893819670ae, 75edbad33b974840b1ae3b0d70544890, 620231a4facf4ee999d95b6c9ba0679e, ccaff29e63b24475810f1f091fd3d88c, e843897cc489457d9c8848d6ebc47332 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6b129665c2a6470284f938d8368129d5` / `gga-1:blarglike:40` | a156a3ec015d42a2a695809eecd05af1, 3dfba9b0816f445cb2dd2d4d8315d4fe |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `11fb4bccc2ba4c21bfbf9e94eafda371` / `gga-1:blarglike:48` | 4d1fa7ca89504654b09cd2b5fe1fe3fb, daa9db3c54024ce5a48902ece6eb4974 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `4e2e2ae1d30a49b4806699f4a7f14aaa` / `gga-1:blarglike:56` | ba98cf727d0a4e4abb8c960c6fe3f708, 6782bc5b2b554a5aab0bb6595809f17b |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `62fb7113851248f8831169fee7b61710` / `gga-1:blarglike:60` | 61d49a763eeb46159d38adac7077e8f2, e16e855f023c4024962f24b9af8ed056 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2ec062bb06cd4e408d1dd7c6480e3b2e` / `gga-1:blarglike:64` | b5c7ad0b973d45b0ad56f0714c92e509, e3407a149d0c4c7aae9c6fd33b966e8e |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `62b71eb855e54c29ac1038e3c60966e2` / `gga-1:blarglike:76` | 1d6d69e8250f4792b09a2567669b2c73, 81378f9ae0ec4b2385ca883b884e3aee |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2931c45313db4ade8a264887bba2f1dd` / `gga-1:blarglike:84` | 126e03680c954d60920d875ff2378244, 6c33d85d34be4ac1b5e119e0a64e9e83 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e2ee897d4087460b9fc282fc75c4c39c` / `gga-1:blarglike:188` | 4134feba067e40c090c23e1fd50b272b, adb87689329e413c891bb68c6b7ad1ef |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `8f0a08e860f2448f8f2d8f340a3c5492` / `gga-1:blarglike:192` | 925e550037674ddeb957fb61ad23d5ef, cf2c484b24b243e794749f71dd58da97 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `25fd37294ce849c0bff081db4c47914e` / `gga-1:blarglike:208` | 80741a2a865c43c989c1b5d47cc3cb1a, c8a841a877c54f89af763ed78cc3fdbb |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b8da7c402ab94d73b4b058c89cbbd846` / `gga-1:blarglike:280` | 57c646ea9f9f4a0bbe764a5dcf70111c, 1d2f71a0ecff4411aacd5675390118f1 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `7687535460e449da99216dde6e6fb924` / `gga-1:blarglike:288` | 9bfd3b4ffb914793b81760761cd02f75, 4fd45c90371b43c79f7b19dc102d4046 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | a7921c156b2547aeb3dada643835865a |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=297
- **Tactical LLM:** insufficient_outcome_evidence=184
- **Strategic LLM:** insufficient_outcome_evidence=3, invalid_or_erroneous_recommendation=3

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---|---|
| blarglike | 6 / 0 | 0 | 0 | 0 | objective_model_unavailable=6 | 0 / 0 | 0 | 0 / 0 | 0 | indicator_discovery_or_registration | no_indicator_definition_proposed=1 | 5298a3c12d8f4705b8f3a61f1f3cb883, 00d667cde05145a3b74f10b9dcc737c3, e8e70b9cbf524118a59352a1c5297834, 296bee787ac84114a584f581148b4dc7, 221a29f36b3c479b91033a5b9b4fd7cd, 4452767b12eb4f3a9f044e8526dbf88e |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 133 | 6 | 101 | available (167) | no_positive_active_gameplay_evidence=164, two_frame_activity_or_title_transition_confirmation_not_reached=164, no_confirmed_post_dispatch_gameplay_input_interval=161, feature_frame_not_fresh_valid_or_same_episode_scene=149, current_terminal_loading_or_overlay_evidence_blocks_active=50 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — blarg_opt_i1_baseline60_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: f661c4a005f04dea8d1e52f688792fc1
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 8 times through 1.8s; refs: 27b63b605a2d4a5ea8ee687a5fa3bf40, d368af62b8994e2a8d2cf67e0cdb0a3a
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 0673ec99bbed4101a34b3b366cc1d461
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 6 times through 58.6s; refs: 5298a3c12d8f4705b8f3a61f1f3cb883, 4452767b12eb4f3a9f044e8526dbf88e
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 5433d0a9ec26448d9bf8827f971fc078
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 27c9c252805b457fbc068e5a23961e02
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 3dc16d609ffe488c80cc2878bbac805c
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5c17f767185742efa850f4616acbe085
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 91e5e23acc1d4b7ea6cdae92009fd083, 50d8e1a056634889b0733fd8a2803554
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 4a626939759c4af6b4af59fe7fb335a3, a7995af97a9848399b11371dec9814f1
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a39a5a2636d54bf09d61ba5786ec2c4b
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.22; entities=[]; refs: 923a838f91a64ae19a0cbe96aef4be56
- **1.20s | G6** Action trial ended: 293898e9ccb946dc9b35362688875cae; obs=gga-1:blarglike:24; refs: 7739faa8d1254d879644fee8ffbcfb6f
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 24bbbd9109884432b70e6bf25f4530ec
- **1.40s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:8; refs: 97702b80e8e2465982defa1547936a63
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 32096cb76e7142cb9348feb44f9d9903
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 895fc05fc1294bab9e61b161a653a1ba, 6ca5beac324847fbbce402b60ecf4a88
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f6e470b1ccd647ea814b0f0f55a76df3
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 7cd209f62d944271911015e338bc6d80
- **1.80s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:28; refs: 1af451d9861045f6a5d0cc0beafbd571
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:230, identity=0.13, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:230"; player_identity_confidence=0.13; entities=[]; refs: d8c47a68f77d43dca6bbb448417f73f0
- **1.81s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:32; changed_cpu_decision=true; visual=unclear; repeated 2 times through 4.353427357971668s; refs: 8a30bb9e686243789afe952b11ecba43, f71bc065be2247248e9739f64cab9317
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 2.2s; refs: f083707f9a71495c8addf4d49750b57c, 7eb7ead31d78442b903edebbad6d863c
- **2.00s | G6** Action trial completed: f365b96ed0d64f00848415bdb013e344; obs=gga-1:blarglike:40; refs: 5b3e907ed7d4499c913db549ef09e8b7
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 17 times through 5.4s; refs: 6e3915a24a96459db01c920dd737a65b, 630e09b471cd4084876e85c2abcd4e23
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 6820e0636f214b0db695af3a212dc22a, 315c13e36fc54dd29147d04b17dca595
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:390, identity=0.13, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:390"; player_identity_confidence=0.13; entities=[]; refs: f40a74eb4aaa4206869d574ff98032e6
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: eca3d25f201245048ba56c434e3c80d3
- **2.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:36; refs: bc27ee9d02044858845aaa32350fb629
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:390, identity=0.13, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:390"; player_identity_confidence=0.13; entities=[]; refs: 063b38172f5d43e29c674c519214f468
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 2.8s; refs: 2a0ff208822b40c2bdfd6a4645431eea, c12a6cc7c3f5480ca8acc8e40de830b3
- **2.40s | G6** Action trial completed: 977cfd9ac43f40a0ad3a7a74e4b0de63; obs=gga-1:blarglike:48; refs: 53daf17cf06249089073f2f0d0e593e2
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.8s; refs: cc9bf749eb1b4345bb9c1ffea9183aa7, e73a2274b48748028b472062fd4cfe30
- **2.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:44; refs: 9b4d22d8c9b24d54b66ff2363d09fa39
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:390, identity=0.13, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:390"; player_identity_confidence=0.13; entities=[]; refs: f9008758335b49588f94777fc936f8d1
- **2.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d62e98cd53b84c6693f6e2c2f21ef962
- **2.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:48; refs: a9ea81727ccd407ea2f3f239647a575c
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.36; entities=[]; refs: ca43b73952444ef2a2d9d5bc950bb980
- **3.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:60; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 3.2s; refs: d27115b781c449b0b5d03b3226549555, 32311a98e5d241d4b536e22e2e4bcca7
- **3.00s | G6** Action trial completed: 3815284fdaf8483088a16e3c47fe7555; obs=gga-1:blarglike:60; refs: 7f54e7527bf749a0af32921ce1eb6f05
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 3.4s; refs: 46ad70af6ad14affaabee0e1f8350441, 0d5583a40ef740a98f6190ef01f20745
- **3.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:56; refs: 4ad36c2e56c74458bae314f972715bf9
- **3.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: f8a4654a06924cbca42730ea179ba710
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.54; entities=[]; refs: 424d13abd9cc42b5aeefbfd243f14032
- **3.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:68; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 31a58d7665d248e6a6fb56f9bb566157
- **3.40s | G6** Action trial completed: 21805554a7ba43f5a463913fb000a36e; obs=gga-1:blarglike:68; refs: c025b92d055c42539f7dd353e79e2bbc
- **3.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:60; refs: f0f841e5a2ec4ee290cc913ff223d0d3
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.44; entities=[]; refs: a24fd82735a248a48e1e8b6701c58109
- **3.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:72; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 3.8s; refs: a572bfe57e9a40289ac8fa76933f009c, 271e9e83113a4fc4900cf6ae3644d4ad
- **3.60s | G6** Action trial ended: 8e3e72af60234c19bdb4686cd9f8e479; obs=gga-1:blarglike:72; refs: 650308fce11c4de79f778872e80eca0a
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:72; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 9.0s; refs: 5f9b8d6447d04e2fb7464c6e846fb630, 5ef0e827c6b645e793e806723e5a18ec
- **3.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:68; refs: ff0564f4888e4671949ed3d1094223f0
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:485, identity=0.26, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:485"; player_identity_confidence=0.26; entities=[]; refs: 448cc7ebf50444f8b7cd0584805e7f72
- **3.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 2774f9e558bc4d3ba8c018458eb628f0
- **4.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:80; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 4.2s; refs: 849513fb7f4e4de28a6cf01d5319934d, 59255dc600114d8ba67429e9c2a3d642
- **4.00s | G6** Action trial completed: 204bd91dedf44c44947804fd4d0399ab; obs=gga-1:blarglike:80; refs: 63b87d4c95184d158d7376c6fcd54937
- **4.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:72; refs: bea574a0b7754a0cafcaa8b76a08c12e
- **4.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:80; refs: 76b205c50d3542cbb998c672e45f9c5c
- **4.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:88; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 5.0s; refs: 6d68ee44518a4874827628fd1d0b423d, 26ed144ca8ce4cc5890f1b79c94e71fb
- **4.40s | G6** Action trial completed: ea182a9a2ad54daf88915c40856f1dc7; obs=gga-1:blarglike:88; refs: ae581d5e58c541b88fd7d5acba8a18d4
- **4.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:84; refs: cc90c7b53783436a88b654998eddc61c
- **4.80s | G6** Action trial completed: bbfb5486b8b442559a275e2b8e150b8e; obs=gga-1:blarglike:96; refs: 192c1303103b4022ae8120f0b863ef80
- **4.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:92; refs: 7107f5be35374121a8fb850fc459389a
- **5.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:104; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 5.8s; refs: d9a7480201f9406fb1a84bdf04d65903, d7b09ea1a079436e81215f52039c47e5
- **5.20s | G6** Action trial completed: 1a15b2c4f0344899af98bd2a3d70ca9c; obs=gga-1:blarglike:104; refs: 0fd023e438154422a3084c3bfd72bde6
- **5.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:96; refs: eca7888cec57416a96834d5d17cb3313
- **5.45s | G3** Tactical recommendation selected; obs=gga-1:blarglike:88; changed_cpu_decision=false; visual=unclear; repeated 16 times through 11.657684479025193s; refs: 94d142583a0b4d5f8d580dec6b0cace2, 2dda0788271c482cac191f13ab61a135
- **5.60s | G6** Action trial completed: f99e1543d46c4654abe2f152a1aded5d; obs=gga-1:blarglike:112; refs: 08634f5d2d744f35a60c8125ea591731
- **5.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:112; state="active"; refs: 5c279ee8c7e14a7a894fab249f25f645
- **5.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:104; refs: 4a1ea04a2e9b40af8416a5130b8672a2
- **5.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:112; refs: 0bf3ee5dbdd742538a585e480752400a
- **6.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:120; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 6.6s; refs: 292d1c9d74464bc4b2ed001ab428de8d, 3b3a349b7e334f3eb19eade209c6ad23
- **6.00s | G6** Action trial completed: c9155fd881434b2f9b88229108367877; obs=gga-1:blarglike:120; refs: f478fe7681834668a34ed02f4d8f5829
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8db0ff7e513d45a8ae1e0b921b25b5d5
- **6.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:116; refs: b610584f584e4d4c8c8a38b4f9b05769
- **6.40s | G6** Action trial completed: 3246fe339d7b420db1c7993019e43db8; obs=gga-1:blarglike:128; refs: e814e74dab084d84ab4620d8d935328f
- **6.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:124; refs: b754321470f649caacaf746cf527a283
- **6.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:136; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 7.0s; refs: 774df95171f34850ac0688ed27812974, 2ec417b9479747a9b22d81e3d9b38024
- **6.80s | G6** Action trial completed: bc0099b32f584c15a85a676fda956065; obs=gga-1:blarglike:136; refs: 09e65d4f56a94d0aa0237a84be5f9c4f
- **6.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:128; refs: ee9d43a93ebf40aabfe0c1ccb6072150
- **7.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:136; refs: 7209409f10d74e0cb45ad2b0eb81b922
- **7.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:144; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 7.8s; refs: ce65f99d95df47e8ab7240a3e003bdbf, a64addb2baca4037b0b0de54eece9f51
- **7.20s | G6** Action trial completed: 00a9aa89a3c54e7786fd4f7305597e49; obs=gga-1:blarglike:144; refs: 968c01f7614543ca8b69536f18c06de8
- **7.20s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:144; repeated 2 times through 23.2s; refs: b534fe899461457d8776179f75da59c3, 1752aaf3a9814161bb8d2a90711bb5bc
- **7.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:140; refs: a6dbe70b73b54c3389f72eefa15693f5
- **7.60s | G6** Action trial completed: 4f238299339f4cfc80bf1e37c27fa1b6; obs=gga-1:blarglike:152; refs: 0be606f0268c4001b3972ce17997a178
- **7.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:148; refs: f51b7154da184d46aa75ad2bca33d525
- **8.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:160; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 8.2s; refs: 25ec4fde213641a3b145b73f938988a0, 990f3a68b3e842739cdd284019c0fdfb
- **8.00s | G6** Action trial completed: bb910ae6ae6c4c1f960e9852de3c5831; obs=gga-1:blarglike:160; refs: 621689ebbdb445978cc9f387a7206de8
- **8.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:152; refs: 9d26be4f040e40a0b141e1dfeca65d9a
- **8.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:160; refs: 88b26ff9bae140f385bd5bff263d411a
- **8.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:168; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 9.0s; refs: abbe2d8151d346efb8ce642905a82242, bdaeb61197ac4e9187085d10e3fb94b2
- **8.40s | G6** Action trial completed: 86eab198f1034490a0f7ad3046c136c9; obs=gga-1:blarglike:168; refs: a7e481938e7b4ee69b98b3544f8fc023
- **8.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:164; refs: f1118501fa92472f8b62923f027a65e5
- **8.80s | G6** Action trial completed: 6b7f62d0d3bc49f6a204aec99f5f9160; obs=gga-1:blarglike:176; refs: c67d761156a745b99666f8ba1ec940c0
- **8.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:172; refs: 0e742f26f34542a69ed2cdc92048adef
- **9.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:180; repeated 2 times through 10.6s; refs: c2ef3ae71b4b40b395fbdb491cc43b5d, b63ea1c8b5864c7e8d9cc8902fb70854
- **9.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:184; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 9.4s; refs: c76bcb5b9cbb459698e0611a380e685b, 14a1d86b88594f62a94b70323f2c0a4b
- **9.20s | G6** Action trial ended: 673cc873fb5340ad81752fab1df7d2fe; obs=gga-1:blarglike:184; refs: 23f934047df94f98a3d20e7c708587a1
- **9.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:184; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 13.8s; refs: 1572f060115543d4b37db361c86270cf, 71396db947c7492da1814e847b35d604
- **9.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:176; refs: c4dd6117b7f4455f81e0e0deea3977d1
- **9.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 09d3bbed4aeb4bb38af2cd9f42c99a6f
- **9.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:184; refs: 8280c5144fbc4f8fb84f7e0a2c07b2fd
- **9.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:192; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 9.8s; refs: 639fd6450f6440648a163808d5df2dc7, dc3072720e5a46abb2adc7fca71549e6
- **9.60s | G6** Action trial completed: bab96a9483ea4505b7ee0d006e690907; obs=gga-1:blarglike:192; refs: e063336d850c4efcbec5d83292e670f2
- **9.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:188; refs: 927207d4ff4a4fc68b93709181e82b0b
- **10.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:200; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 10.2s; refs: 5c6c6a4342664d71857293e782ffd47f, 0b81d3e8936c42b58214d8d19964dfee
- **10.00s | G6** Action trial completed: 3fb523390acd4e1e8836e4026fadea90; obs=gga-1:blarglike:200; refs: accb65bf071a4ccda8b58b041054eeac
- **10.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:192; refs: 231e9decd0b64e948acfa6efb905af5f
- **10.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:200; refs: 7d681bd485ae4943810b912d97b182b0
- **10.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:208; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 10.6s; refs: 49684315c0044d41859da68f931ce98d, 4b5ee99041194448baa00a40a6db10f1
- **10.40s | G6** Action trial completed: 029bbf6e8e244386b2f5833c2c498492; obs=gga-1:blarglike:208; refs: 62591e8b57b043019751c7298a34cd97
- **10.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:216; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 10 times through 12.6s; refs: 3f7ac88693d24c00b2ee1ebec998698a, c33748be0c7f4d74b684ae878de01e83
- **10.80s | G6** Action trial completed: 9be095e507da47159910075d3e442192; obs=gga-1:blarglike:216; refs: 51d294e1e5934d6abd1047fc2fb518be
- **11.20s | G6** Action trial completed: f475c689759b45c0b447c9f751c644c4; obs=gga-1:blarglike:224; refs: 7c610dd7c08340639623d21664a34507
- **11.20s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:204; refs: 4d76cf83cd2941279adbda0024ce1df2
- **11.60s | G6** Action trial completed: 16d4a15d450645919ba9a341a84675fa; obs=gga-1:blarglike:232; refs: 4f1f73daab94462ab0a19bf5ff618cd0
- **11.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:224; refs: 40bf69f3b5c34e5ab67b808867c95909
- **11.96s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:184; repeated 254 times through 79.7794724899577s; refs: 9dd21a056155461a82b53ab6ea4e5177, 9dd524db763f426982072bbf4a521d44
- **12.00s | G6** Action trial completed: 3660fda0e9404f67abd038c2c25b1a66; obs=gga-1:blarglike:240; refs: b2bca5e4f2b2441b84e6306d158aab40
- **12.40s | G6** Action trial completed: 699cec4e4c4b44168567ecf9e4fc02dc; obs=gga-1:blarglike:248; refs: bb982ed56d37445fb961d65cb0a58230
- **12.40s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:232; refs: d40311946d71488f82473861d1e5c85f
- **12.54s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:192; repeated 20 times through 59.43558991898317s; refs: 74fedb21006149d1b0838c1170be5c95, ac77f83c350341aab27e8babb419eecb
- **12.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:248; refs: 879a732fddc34d27973bce17306bcfae
- **12.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:256; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 13.4s; refs: 47dba14913024039899bb04463514c5b, 0ed166460ca24828a92fa2646033b6ac
- **12.80s | G6** Action trial completed: 3ade56be7b714df48236ba2d5405d7af; obs=gga-1:blarglike:256; refs: 95d3cd5d36ab4393aea54b89431ad4bf
- **12.81s | G3** Tactical recommendation selected; obs=gga-1:blarglike:196; changed_cpu_decision=false; visual=unclear; repeated 9 times through 18.170577017008327s; refs: 496d97767482495aa817523d2c8006ef, 1ccdc3950e2947ab8ae101976498c996
- **13.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:252; refs: 95ad5b6060c045f7be24b283725e30f4
- **13.20s | G6** Action trial completed: ee27e55eaf9e45109554ae96673a52af; obs=gga-1:blarglike:264; refs: dc8868b2f5d54f108ebf35f9cff8565b
- **13.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:260; refs: 2fa1e7043a704f50aea97f81c9c773ed
- **13.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:272; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 13.8s; refs: 420f793a05034d9a80ef5a4dcdf4c31a, eb10395ad2e242e7ac62850cbd57df00
- **13.60s | G6** Action trial completed: afa34be175484258850e37de6b5545b3; obs=gga-1:blarglike:272; refs: 2835b338c3ee48d9864225c179463513
- **13.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:264; refs: b67a9c4f91f342bcb0374c479359a96f
- **13.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:272; refs: f89d785cc80f4d9497d328e74e7767d7
- **14.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:280; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 14.6s; refs: 99b9abdc174e417aa2913afe394e4895, c522f61a5b614f74a2b4358646c3115d
- **14.00s | G6** Action trial completed: 608bc7d5ddea4fdbab1db5b2fed6bcce; obs=gga-1:blarglike:280; refs: f8c2309f418742d68aa6fa69f823714a
- **14.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:280; state="success"; refs: 5de919724cd646beb25f30234dc2526e
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: fd034096dad2481993c5ba3523b732ce
- **14.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 698e0bdfc79d419aa5a55d6c30d8eddf
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: 0822c369348242c8be86de364de0ddfe
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.0s; refs: cb404cc0370d4413856d075868a070d5, 7785a6a0af3247838b90bf37c679a78e
- **14.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:276; refs: 812a2c0e4a4d46c1b89a3fe39b65e8d3
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 96e02efbcde449509f725986a6e02aef
- **14.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:284; refs: 5bd6f90f1ec548489b48e069ce87be28
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; repeated 3 times through 15.0s; refs: df4e6052e88546eaa624de90f6b0bf42, 5f6a9aa4538b4aa4b6cc4b4f7286ac73
- **14.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:296; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 15.4s; refs: e80f473b9f4645fa972a78ac84566812, 2e41c90742e848319fbea66d5eb058de
- **14.80s | G6** Action trial ended: 7b08547db801444889cced096f199411; obs=gga-1:blarglike:296; refs: 00141ef0799042fd9f1cf486e2191a60
- **14.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:288; refs: 00e2510cc80d4850829980700c9ca89a
- **15.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:296; refs: 5bce8ed23c6b42eebcafd6a06fc99f11
- **15.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: cf9afcf5444e478baa07ad10d3c971ba
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:304; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 20.0s; refs: 78b8d0e1986a4361bb0450be1049c6f3, 553762ff9c6e4f08ba839a27386ed7a7
- **15.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 9d652abebf2b42189ffc5ee71ccfb3a7
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 05b8ab33dbe64e2982d43699722e0a4d
- **15.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:300; refs: 04929c99d1844620980a2d3b3ba24773
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+57 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7ba42cae4bd340ebbabfdb2211848878
- **15.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:312; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 17.0s; refs: 153ff42cac84492fb990bfea7444dbc5, cc206c1c6ee74a7894f2f916b3a4e9b3
- **15.60s | G6** Action trial completed: f3cf856a589c4b91aa4f4df3b6d5ee25; obs=gga-1:blarglike:312; refs: bbbc6e14971943e3893e428d2432cbb5
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 58fa35332b3f48d0976daf7663a4791d
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=57 (+3 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=57; refs: 32967fbe74c847cca8be47685adcaf30
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 46fc3a50e4d8403db9f9c35ae75c829a
- **15.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:308; refs: 0318109944c74073a2dd2cebf87bf017
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 4b932e143ef24aac9ae832d314e43c97
- **16.00s | G6** Action trial completed: e8c12779826e496cabaaad9ce5dd4763; obs=gga-1:blarglike:320; refs: 2b2e65fca6344f629725a03bddf944e8
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: 288dc22a20994195a8065cd7fc3d3627
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 86a7f51c882c434aab470ba8f12a8a9a
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 84c61f2087704b7287fcbe4415360132
- **16.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:316; refs: 4d1207847972450bbf069127d5622561
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bb68d784517942a680cc1187912b10ad
- **16.40s | G6** Action trial completed: afccb4037dce46a0a4f33025ff82a7f8; obs=gga-1:blarglike:328; refs: cf717a39ffc748889c278893819670ae
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; repeated 9 times through 18.0s; refs: db0877bf6d17431885a529bf98c86467, cc6d19b51c844c67a686b1773d2e9ccf
- **16.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:324; refs: ec20758dc94448c384d0b0f6db43d71b
- **16.80s | G6** Action trial completed: 8abe6ca3f03840d6bf0a5f8090860ba7; obs=gga-1:blarglike:336; refs: 869cec188a054127b24a2bd52f765cdf
- **16.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:332; refs: 2db7a01690124af0a24bc2bf219f3bfa
- **17.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:344; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 17.4s; refs: ef1136b582a046e598f1a45d2134fdb0, 74abe8f2cfa54544b56ca4f07e9206ea
- **17.20s | G6** Action trial completed: 62f3ef51f3834547a29f1635296d3abd; obs=gga-1:blarglike:344; refs: 036d09a59394475189c31c84940c263a
- **17.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:336; refs: 3c6228308ceb4656b3c6c0d947c90add
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4300, identity=0.26, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4300"; player_identity_confidence=0.26; entities=[]; refs: 01d259a837b64916b8f6bcd7faa11f4c
- **17.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:344; refs: 30d16697484a439993bee7fdda26c331
- **17.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:352; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 18.2s; refs: 1b6f6f8b799c41d2b8ab479dd3ab2582, 18909b4326224394b1af647c1640a365
- **17.60s | G6** Action trial completed: a024bfff6c3c41b2a628050acfe8f83d; obs=gga-1:blarglike:352; refs: d9914a085ceb4f8196735a510b200323
- **17.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:348; refs: 6dfd06ada2874abf84d162567acb1e46
- **18.00s | G6** Action trial completed: bb15dd98e1fd4ab1816cffb70a2cd80a; obs=gga-1:blarglike:360; refs: c9b6794dd30848f08dccc8da94f0e187
- **18.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:356; refs: e65397d51ad74a8b9a9b39bba999b296
- **18.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:364; state="active"; refs: ae0841a714cc48ccbd190bf7b5f36454
- **18.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:368; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 18.6s; refs: 76c4f518f99747a1b3ce32a2f84b947e, a4cd6be75bd04cce9639e5a5f19d291c
- **18.40s | G6** Action trial completed: 8d9ed209f6e641bf9b6054998d39cac1; obs=gga-1:blarglike:368; refs: 58ba10b991654062915b02904d385bd8
- **18.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:360; refs: 7d137beea4aa4ae9b5d2018187a35037
- **18.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:368; refs: 12e934f4183642de84c396fe28d1daad
- **18.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:376; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 19.4s; refs: f8de14c3417b462c889d4caf3b482b28, ae28118c781d49098ddc359ceca85287
- **18.80s | G6** Action trial completed: 8db09ab419a84be6a536e612e9bc6af8; obs=gga-1:blarglike:376; refs: 18a5261190094472a25412347ddab90d
- **19.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:372; refs: b67308e7d8d84095ba46327d272e8ea7
- **19.20s | G6** Action trial completed: 484b61ffdef64236b0a1735330795639; obs=gga-1:blarglike:384; refs: d4711d97eb6e43c0866f0d036c74d1fa
- **19.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:380; refs: b1bbe6afe4c24d9fb753ef4e533e43dc
- **19.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:392; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 19.8s; refs: da784df9032949689f38e87f92b4078b, 0b5da747cd894db188babe361336fd16
- **19.60s | G6** Action trial completed: 3823327ec6f24c469c9d456cece67b50; obs=gga-1:blarglike:392; refs: 62deb57fc3914803bc0a6cbd826c2227
- **19.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:384; refs: 3e3ce11a6d4a44e4804f54974c7ce59f
- **19.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:392; refs: ae01e91964194b6392e912f17d3c665c
- **20.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:400; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 35ef4dfe9f3d49ac82efa5faff3fff45
- **20.00s | G6** Action trial completed: 40706fe1ef2c43f58d2ca2f3e2e97236; obs=gga-1:blarglike:400; refs: 3061bab02d3d4a90bfc6a0cb3031968b
- **20.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:400; repeated 2 times through 21.6s; refs: 9d17c89693de4c0d8a2c8cea437f6401, 6cc8d9fc8c124fe99c46d09d33700cff
- **20.03s | G3** Tactical recommendation selected; obs=gga-1:blarglike:304; changed_cpu_decision=false; visual=unclear; repeated 16 times through 26.187887790962122s; refs: 5a230bc1f2264e7383260abcabc7e404, 5b14c13bc78048d98ae924fc0cbff7e0
- **20.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:404; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 20.4s; refs: 3ed88d825df54cf88fa050f121c7b875, 9a7e593f636945edaf66d120d7eab122
- **20.20s | G6** Action trial ended: f6ef13cfada04efe9c42d972dc9f52a0; obs=gga-1:blarglike:404; refs: 774a1f942ea844babd50f53856fa4588
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:404; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 25.0s; refs: 58c070ea95614908a8fcc0d90ef9c1d7, a3ebc92a352442bbbb065848bbe3ffa0
- **20.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:396; refs: e3af3b6d960f4697ab386530cf4b2766
- **20.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 95341e5f62754e8cb8f0ba8a843de0c2
- **20.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:404; refs: cf0c25bd4f374600aecb598b9a4ca085
- **20.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:412; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 20.8s; refs: c2f1b0ff88734ddbbe37f8cfb38f091d, 6eb9a54dea134220828d0d5f41c0efb0
- **20.60s | G6** Action trial completed: eeee99718069467a8d886ca5dbe94cd5; obs=gga-1:blarglike:412; refs: 0c356b0436db4a8f9110a6105c73d86d
- **20.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:408; refs: 9a65d20e16c74e75a73e15341ff6d1b9
- **21.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:420; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 21.2s; refs: bcd418af04c14636abac08ed1772de53, 1d3088c6f8bf48f6b11797914576ffc9
- **21.00s | G6** Action trial completed: fe08b98c6baf4666abfb3e1e2439a300; obs=gga-1:blarglike:420; refs: d6abf1b2bab54c1a86c8afc5dfbb897b
- **21.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:416; refs: ea1fc3851cab439295b54a3021af8235
- **21.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:428; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 21.6s; refs: 536debe5dbda43b1b8a583374d9dff07, 69c2c139f0d9455a982a16342ae694f6
- **21.40s | G6** Action trial completed: ab0f57c1cd804a828b9f8ad836997765; obs=gga-1:blarglike:428; refs: 0f179e138a8d4ec19eb2c6505866fd66
- **21.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:420; refs: 7337195adc134fd58669b40b8a06ec63
- **21.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:428; refs: f5e7105578da4b0bbacca20bc4fcfc75
- **21.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:436; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 22.4s; refs: ae9b923575204e149f54c5c8718a6ff9, bd957ef056bd4a738bedb80ad1d358e6
- **21.80s | G6** Action trial completed: df4d43ef26934471bc2567fbc590de93; obs=gga-1:blarglike:436; refs: 3f2048c3b6684d9f8974122ce88f81ae
- **22.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:432; refs: 35cb28f48f2444bca6034ed80c48b178
- **22.20s | G6** Action trial completed: a6348309a3b94fa49bbe5309c42fca09; obs=gga-1:blarglike:444; refs: 1c6c67a3781c4621851e11b6c9d63d6e
- **22.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:440; refs: 659b126698ce43a6b5aefc550ba212c8
- **22.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:452; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 22.8s; refs: 964c8c5e14ec4c71ab944fa337e4ccc8, 906bc10b2ee2426d95f773bbec2cb4a8
- **22.60s | G6** Action trial completed: e4b499e0bb6448cfbc483ac6fa98cf24; obs=gga-1:blarglike:452; refs: 6d533dab032a4a12a5cb0ccf386eb7ef
- **22.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:444; refs: 1bce3058490442fcae253656fc00114f
- **22.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:452; refs: d8d1d4bf797b44caab84b98be95c8750
- **23.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:460; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 23.6s; refs: 8cd5a98741bd48788ccbe296fe204438, ab35164fe1ee4641b6537aafde871ddf
- **23.00s | G6** Action trial completed: 2cc2380226ca4cd38d3e5de43ff30800; obs=gga-1:blarglike:460; refs: f7dfcf7eb5f140b8b5d3db7936984067
- **23.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:456; refs: dd27858aece0482d8ddf969201ddddb4
- **23.40s | G6** Action trial completed: f995e97df16d4d50ae8d5a95863df32d; obs=gga-1:blarglike:468; refs: 3b6deac5a37f491fb6338f7037f8f221
- **23.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:464; refs: e5bb18637bf54e459ad0336af6f25a86
- **23.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:476; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 24.0s; refs: d9bea94b89354b25aaa8f4a0ffcc92aa, 43fd16ab397343ee9a86dbe67ad2d821
- **23.80s | G6** Action trial completed: f903d31467c54c039672cac69efca957; obs=gga-1:blarglike:476; refs: 67e99bed24e145df87919e90f46d37f5
- **23.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:468; refs: 16ebc47c10064112a08f89fd7589eded
- **24.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:476; refs: e58e14c03cf84000aca9f5321c3dbb37
- **24.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:484; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 24.8s; refs: f8fbb362b3c644488526af83f3f97e04, b97c4c828fdc44ad9843852aad5ceff6
- **24.20s | G6** Action trial completed: 5e2bdfc8f176439c9a2f4ab3f70a39e9; obs=gga-1:blarglike:484; refs: 95fda69335154753955155b553e1ffdf
- **24.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:480; refs: 2a5d5298f520480bb2952f42702b48ed
- **24.60s | G6** Action trial completed: 7a8725a8a6044a3885c48e07342838a9; obs=gga-1:blarglike:492; refs: ce07dbbc3bcd42dfa44c2adb236c8de7
- **24.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:488; refs: 22ffecfcb10b45f59d2ddf1d28ba8db2
- **25.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:500; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 7b889f76931f496894ee3875e71476f2
- **25.00s | G6** Action trial completed: 1177fb8bc1f94ad798c817795f030c3f; obs=gga-1:blarglike:500; refs: 1c97b7cc7d1c4ba8a7ca98c63b5880ca
- **25.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:500; repeated 2 times through 26.6s; refs: 2be1f5d0adf34309a80f4c1620f9c520, 0ccaba202bf64bfbb29534e96b2e7ea6
- **25.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:492; refs: 6d8085f7cfef44e496a23345bfeb35a0
- **25.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:504; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 25.4s; refs: bac2dfc335b5456d895d008234a32ea0, af8bbf8add8b407985874c25a5dd746b
- **25.20s | G6** Action trial ended: d00de2e02e294f95aaeac2e1a166f4c8; obs=gga-1:blarglike:504; refs: e99b4bd2a6b6493fa4d62efb94894915
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:504; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 28.2s; refs: a633e04094a6419b99ae6f2e6e42fd63, 1058f64aefd74244b0ade3f858fba952
- **25.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:500; refs: fd47c49cab3c4ca7a423cec2861d042a
- **25.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6412147ee49f4d2ea990a61d36da7de8
- **25.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:512; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 25.8s; refs: b02bff8a20ad48f8ba70cf9e44905bd1, 475d9dc7e9b24c05be2e06b0f1f8e0ad
- **25.60s | G6** Action trial completed: b63bbca91f294a49a4ec00b37f128144; obs=gga-1:blarglike:512; refs: ee5e61a143574bcea469beae6238c598
- **25.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:504; refs: bc3d32e6cede44688618fe0edaa0c192
- **25.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:512; refs: 1cd159454f3c46799d969db013f378d5
- **26.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:520; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 26.6s; refs: fb424d06ad3744b4be00ec884f833638, 3259277bf01848ecb2ab4a7ff787b0e6
- **26.00s | G6** Action trial completed: 9fc2b7a027334326a1c795d07e6f558e; obs=gga-1:blarglike:520; refs: 378570cb5846490bb94ecf42b465acbc
- **26.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:516; refs: 66135f1e627f4b9eb6776eb88b055cbb
- **26.40s | G6** Action trial completed: 045f12fd8c6940d183e9a8e4832da9ab; obs=gga-1:blarglike:528; refs: 9fc00ccf78cd404281f19c061f64779c
- **26.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:524; refs: bcde5a71b1eb45e0b325b51a45ee253a
- **26.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:536; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 27.0s; refs: 281b92c621334e8497e8c911be986500, 7052dd593329469fb46fa1cd44812aba
- **26.80s | G6** Action trial completed: e462441153f84f3aaac62b8a1644709d; obs=gga-1:blarglike:536; refs: 6feb39f5986848448469504054d2160f
- **26.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:528; refs: 9cf59611c4a64ff187613fae5936b28c
- **27.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:536; refs: 9dfdbd9f0f8e4f93ade2b351a544298e
- **27.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:544; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 27.8s; refs: 42f32072278b4673add0eca44900e30f, 6c71d9d04c99422badc19fef3416eea1
- **27.20s | G6** Action trial completed: 9a959a9a6e8d470d8295af8e76c86f45; obs=gga-1:blarglike:544; refs: a2b6bbb7efc44fe5ac3cae3f92252d5b
- **27.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:540; refs: da0b331b862044adb1b52438179208a8
- **27.55s | G3** Tactical recommendation selected; obs=gga-1:blarglike:420; changed_cpu_decision=false; visual=unclear; repeated 13 times through 32.67325104796328s; refs: c1a61bb943ee4c199c43c136ed42e79c, da1997e4cdb84e0db0ca1027020b48cc
- **27.60s | G6** Action trial completed: d23701d1a8a34ecf90575391d8f33a76; obs=gga-1:blarglike:552; refs: 28d38e5b4e3f4678883ab5f28a6a5048
- **27.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:548; refs: 0678c9231c09462a8a6f6316ef1abfe6
- **28.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:560; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 28.2s; refs: bc2bc70531ff4a2682478220b82a03eb, 1f84e71aed6246cdac62d38ece9f6b6d
- **28.00s | G6** Action trial completed: b6bf88aad71043f8928039cafe5b84c1; obs=gga-1:blarglike:560; refs: 52b4754554174df58ffa0aec22296e48
- **28.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:552; refs: a73e1b2338564358b3f9e4e2d63f7883
- **28.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:560; refs: 591f66493f1e472f80bb1954e4b2d755
- **28.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:568; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 29.0s; refs: b6c9266c69e245489a19dc7aa57a97df, 6f287594ca0542f085982217b7041160
- **28.40s | G6** Action trial completed: da40d914f51c4015b40ae22a1a9940e8; obs=gga-1:blarglike:568; refs: 822d3d7e9aef493ab81a4a516072a742
- **28.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:568; state="success"; refs: 97b515581f1c4efdacef438e1c89d708
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:568; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: e0102e9bf8cd46bbb9e876d51747f7a9
- **28.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 1d63724e78d344adbe9c9bda21a64dfb
- **28.60s | G2** Lifecycle success; obs=gga-1:blarglike:572; state="success"; refs: 6996e8c2e6d14dd99693a6a26739a7e3
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:572; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 29.4s; refs: fc04a31ac9654deda0f4024785e19d6e, 15f46e970498492b994dd3b806391013
- **28.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:564; refs: 5d6f5f5a224443afbce5da19441db1af
- **28.80s | G2** Lifecycle success; obs=gga-1:blarglike:576; state="success"; repeated 4 times through 29.4s; refs: 1d7479f4295a4f1484173acfea622ccb, f8a2ba9e056f4055b7df1902c8d22be6
- **28.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:572; refs: 09cf45975d5a4413819da8756ef300ab
- **29.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:576; refs: 78b0eedcf4264828b0fd92288e982901
- **29.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:584; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 29.8s; refs: 0a07d61ff1774b85891f26a76a2f8318, dbd1f06b681249f3b95886e55baa5b97
- **29.20s | G6** Action trial ended: 0ee1807ea5764d17bf0662edb8c6e49b; obs=gga-1:blarglike:584; refs: 671b1a021c874ec98db28b76aa479bb9
- **29.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:580; refs: 93db155dd4164dbeb1a227481abbe20f
- **29.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:592; state="uncertain"; refs: 5c7d2c16aea642aba4fddd8330ce92de
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:592; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 33.6s; refs: 273fc0362dd64b75834d0c9806047a89, 6c71659efd17457fb18503a0c3476574
- **29.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: db0b0257bffb44bf8e78e7f5517f2e31
- **29.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:596; state="uncertain"; refs: 8183f33c2ee74224a10ef0c030156fe8
- **29.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:588; refs: df014fe5887b41ce9164a217958c495d
- **30.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:600; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 31.4s; refs: 383e5d7bc820487b99fbbe98a478b099, 0c2f07b8053a42ea95c86a2182628315
- **30.00s | G6** Action trial completed: 64d73dc18e664cacbc1c3d3711d49aca; obs=gga-1:blarglike:600; refs: 620231a4facf4ee999d95b6c9ba0679e
- **30.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:600; state="uncertain"; refs: f1fb77d238ac4c59bb98a38f9936138b
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4300, identity=0.26, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:4300"; player_identity_confidence=0.26; entities=[]; refs: cc72dc59adc148fa92cfa0ff29bcdf5d
- **30.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:604; state="uncertain"; refs: 61cb210727c64c5383d6f32685b8987c
- **30.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:596; refs: b38f873a0d18434caebc2acd31f64e04
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4300, identity=0.26, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:4300"; player_identity_confidence=0.26; entities=[]; refs: 3347f197f89f487d8e2cc3f679003e97
- **30.40s | G6** Action trial completed: ef1c0d4fb6b84573ad5597cc321ec510; obs=gga-1:blarglike:608; refs: e843897cc489457d9c8848d6ebc47332
- **30.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:608; state="uncertain"; refs: 3ec0679be0404b33aa1c558c9466c90d
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8074, identity=0.39, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:8074"; player_identity_confidence=0.39; entities=[]; refs: 40bcbb0c953440bcb31ac6c5b1db98e5
- **30.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:612; state="uncertain"; refs: d9ab85c4775441c48b1d179a164ae040
- **30.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:604; refs: 9173d4c1725240b39a845b198d9d8811
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4300, identity=0.26, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:4300"; player_identity_confidence=0.26; entities=[]; refs: d30e319bddd34cd199d8119ae977947b
- **30.80s | G6** Action trial completed: a81b098464b74af99a900ed9962b02c3; obs=gga-1:blarglike:616; refs: c877a8c4c7dc498da6b60f73270a0d79
- **30.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:616; state="uncertain"; repeated 14 times through 33.4s; refs: 9836b42c66c046a9bba35fa4883ee889, cc17028a07134396979144eb27259b97
- **31.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:612; refs: ab775513ecfc4ff8b1f958b76a369d16
- **31.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4300, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="cpu-provisional:gga-1:blarglike:4300"; player_identity_confidence=0.25; entities=[]; refs: 203382b9980a40adac2b20518548ef98
- **31.07s | G6** Learning update: action_sequence; obs=gga-1:blarglike:472; outcome="repeated_stagnation"; repeated 5 times through 71.64139483904s; refs: 97b93fcca5a144f89a7806d7fd9060d7, f61330bc34ce4f939a391aab5287104d
- **31.20s | G6** Action trial completed: bf456feb123648d592424d4f21d14921; obs=gga-1:blarglike:624; refs: debe5f0fc9254e088c166547ba33fdd8
- **31.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:620; refs: 50410fabf24948ceb8558324cfaf2d96
- **31.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4300, identity=0.26, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="cpu-provisional:gga-1:blarglike:4300"; player_identity_confidence=0.26; entities=[]; refs: cb3ee424fb4f4d0c98ae024862123362
- **31.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:632; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 31.8s; refs: 2eadcfc38eb94e7b9fe58c022fc0dfe1, f7c2bc774f2a40dcaf81b8d20f25c7a0
- **31.60s | G6** Action trial completed: 41f959ff45c9407e85b3e0a5c1d760b8; obs=gga-1:blarglike:632; refs: 98a50fa5b04b45aaa42ef75ca364d857
- **31.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:624; refs: 967b03dd57c7472ebd802222132d0469
- **31.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:632; refs: 48fa791235a347ce9a2af8a9dbeca5d7
- **32.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:640; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 32.6s; refs: 40d951646e8e481ba18450d5951fa071, da4bc103ead44e2290e4fee5c5331d2d
- **32.00s | G6** Action trial completed: 078bc5e1057b40e898eb824c6492b19a; obs=gga-1:blarglike:640; refs: 0b5a373c421f41ac9871972378df99a6
- **32.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:636; refs: 9f77dcc29e604a5b947ace0490f8bc02
- **32.40s | G6** Action trial completed: d677194ce8c74036a2a2b5542a20e81c; obs=gga-1:blarglike:648; refs: 4cffe69edd5d48c382535bb37c8074be
- **32.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:644; refs: f171f30c11f6425ab008e8aff95aade9
- **32.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:656; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 33.0s; refs: a2bc3dbfd65a4f3abdbb7fd99edefd67, f91b48f29e8c434e9d987742f182d7cb
- **32.80s | G6** Action trial completed: 7c1c964cab3043709c606848596ff92a; obs=gga-1:blarglike:656; refs: 92dca5f15a584fe8a35f325a9a381cf2
- **32.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:648; refs: 94fcab5a7ebd42dfaa2aa7a1dbd22cc0
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a14d5a7a4ec443cbb827118e94418dcd
- **33.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:656; refs: 018052f5f08a4820b8453d3aeb6b4208
- **33.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:664; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 3 times through 33.6s; refs: 74a8309017fd49d4b78c17871362d232, 84e7ca3d013c4687a3e27168d618e64b
- **33.20s | G6** Action trial completed: c54fa4dd01b444178d05be50e1e0ba35; obs=gga-1:blarglike:664; refs: e188c9024bff49eebfb08ce3dd683734
- **33.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:660; refs: 708d3d8be8c84b06babdf3250c0a825a
- **33.60s | G6** Action trial completed: e7365b29b58e47bd9775caf466e6d315; obs=gga-1:blarglike:672; refs: 73114a386f4f45719f372b7d7d309d64
- **33.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:672; state="active"; refs: 441a2794b8604087a334289f4501e9c2
- **33.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:672; repeated 2 times through 35.2s; refs: 298deaf092624c9c85b8948b7f0bdff0, 7ab0c9772f324abcaaa232437476a2d8
- **33.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:668; refs: 2ba303b78ab046d89d1f34ebbde44c89
- **33.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:676; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 34.0s; refs: aa8fc6c6fc524c6da7e10383b047692c, eba0b5d2269d40e8ab33cd3f629939d5
- **33.80s | G6** Action trial ended: 298db23b86c7494fb94b9ae6be5c7bfe; obs=gga-1:blarglike:676; refs: 6fe8a295a3814137976ae54730d5ea73
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:676; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 39 times through 41.4s; refs: be14a59b34a3404bb4ca09bf147cde47, c30b2532a7f04cafb10fa2947a4ee40d
- **34.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 3 times through 44.2s; refs: 76f165a7f1204ec3b4c561b445abfc80, 601f5a49afd34b0081dacc6f1f7cd96c
- **34.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:672; refs: 793d426488ea4ae388e7a49b1c97a3f5
- **34.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:684; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 34.4s; refs: d240d9d0e6c7453fba28e98635b06807, 4aeb6aea37d8424497ff8b635daf1cb1
- **34.20s | G6** Action trial completed: b4ac616c7dc54b5f84f8a1046df53531; obs=gga-1:blarglike:684; refs: 52949280268342dab53c4adefb09f428
- **34.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:680; refs: 671c9c2ac8ee4154a5db50241f932fac
- **34.27s | G3** Tactical recommendation selected; obs=gga-1:blarglike:520; changed_cpu_decision=false; visual=unclear; repeated 20 times through 44.29054769594222s; refs: 1ac373b09af74d5e808a1137f905324f, 94dcb02acd234976b95925334a74681e
- **34.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:692; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 34.8s; refs: b3c270d0a1d44023833c3d451412679f, 1485b92d217844838b6436905cc4791e
- **34.60s | G6** Action trial completed: c0d79fc3af2b440ea5ef3085c58e458a; obs=gga-1:blarglike:692; refs: 46e988be95064b30832c3e317155c48e
- **34.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:684; refs: 5b13b434047341ae8103718eaf159b54
- **34.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:692; refs: c83c4188736f4fbca14824ddd60fa8c5
- **35.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:700; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 35.6s; refs: 8b86c172c3e047cf921f6f83c03508d5, 86ae30a18f784ccabcdc275fbbef6792
- **35.00s | G6** Action trial completed: 16e98169cc144f25abee1ab1ae83305b; obs=gga-1:blarglike:700; refs: f2188539eb12413298d4cf8763425ca5
- **35.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:696; refs: 797d3b8c775f44a58e35cb3cae1bfafa
- **35.40s | G6** Action trial completed: 65242bbf47ce4b9494e8421678605ba7; obs=gga-1:blarglike:708; refs: 735add7c856a41208e2216d4ba971c12
- **35.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:704; refs: 121c3a64a64b42bda826e7594029554a
- **35.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:716; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 36.0s; refs: 578d2c6816614308899a1a1e9e8e271e, f564e9044f9b435a8bd2560b04599e22
- **35.80s | G6** Action trial completed: ab9c7182ec6b4241bb1d255def5d2486; obs=gga-1:blarglike:716; refs: 1a212719fb654c5e8c28b375e1a7101b
- **35.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:708; refs: de1b733ed3fa4840a4862564ec8f88f9
- **36.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:716; refs: b3fac23f0f6a409d8f84b8ee0b8318b4
- **36.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:724; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 36.8s; refs: e55b9ffe4e3246a59e82a159a712541d, 8bfd53b5fffe4149ad5e5c401d577bf7
- **36.20s | G6** Action trial completed: aa390c2a34b6437e9657396abb0d7954; obs=gga-1:blarglike:724; refs: f4760b397e3c419e9deacdb2061a15e2
- **36.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:720; refs: 2deb57b6a6c34696ba422c7da093a6ba
- **36.60s | G6** Action trial completed: 9131cfbd6be24e1495ce9fd41d4fc27e; obs=gga-1:blarglike:732; refs: 6704c247d56c4839ac08e414c570ab24
- **36.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:728; refs: d1f4f7b48feb4c74b6a2f3532364ff70
- **37.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:740; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 37.2s; refs: 448cbe35b9a548cf9dff31aa0d8d55ab, c4ce03b932b64555b74ca6e2bf071746
- **37.00s | G6** Action trial completed: e3304e71b0704f2d9819ab571e67924b; obs=gga-1:blarglike:740; refs: cc0845e6ec654483860f05ac5a3ae827
- **37.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:732; refs: 02340b25a9c840abb5369bf892a1074e
- **37.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:740; refs: c84ea3e626d1447da7128040c555745a
- **37.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:748; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 38.0s; refs: d567d6c597a440a2b218df4beb082399, b25b0ccd15ed4c7eb6838fc808dbf7a4
- **37.40s | G6** Action trial completed: c786de6752b14ee485eae9223128c0bf; obs=gga-1:blarglike:748; refs: 05a0620ead7943549d31ee314e226dce
- **37.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:744; refs: 15af486fd26b44c0807676a5782e591e
- **37.80s | G6** Action trial completed: 9d656179a7d6485eb099f8cb22cea9e6; obs=gga-1:blarglike:756; refs: 80e5d2f5328c470d9a6386b6a9575d88
- **37.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:752; refs: 50b98a19fb404c6faa420fe8ea237d4f
- **38.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:764; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 38.4s; refs: e1de58ce7a0645629605157d01abc453, 88405ec54b664f10a49843af0253740b
- **38.20s | G6** Action trial completed: a7999eb890004a69a424c1afed1feee3; obs=gga-1:blarglike:764; refs: 291b591c3a2443b5bb600ef6e051a8c9
- **38.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:756; refs: 2a83fc48931e43b696ea4b55faa52d46
- **38.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:768; repeated 2 times through 40.0s; refs: 0c3dabc762964a82a8b24a7950305a7d, fcb32968790440f290fd889e4d96f6d9
- **38.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:764; refs: 4087c32ca2364140946bf063d2411721
- **38.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:772; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 2949574939ef4ea389fd15ba8343fc92
- **38.60s | G6** Action trial ended: afaefc9646cb4a86ade5359be1f49075; obs=gga-1:blarglike:772; refs: 06830e5045ed41b880b293dc1367ce47
- **38.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:776; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: deb3813f52764c93b112276967423161
- **38.80s | G6** Action trial ended: 2e41933c3a3b4e22817d8df09ded75d9; obs=gga-1:blarglike:776; refs: 8b1dcc4fae7c449a862e5459aae0c5ca
- **38.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:768; refs: 6cffc9bfb9a34d7fa499f195feea3f84
- **39.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:780; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 3 times through 39.4s; refs: 504f517888e044beaf3f064e3d733534, 424b079bd844450aa703ddb7e22df758
- **39.00s | G6** Action trial ended: 2e58e76146d24e559e7de4563bf8192a; obs=gga-1:blarglike:780; refs: 1dab61361c4640a58e9204509ac04aa1
- **39.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:776; refs: 4907f90ad8404ee68f67ece5b0147857
- **39.20s | G6** Action trial ended: 438bb24a46334b89b66b81adee2909b6; obs=gga-1:blarglike:784; refs: 43d8c85175114566ab5d18169d1a7415
- **39.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:780; refs: 086fdec3f68049c9a9d69f25fec5a406
- **39.40s | G6** Action trial ended: 7e4cf09dacd24dd8b18315df43a3453e; obs=gga-1:blarglike:788; refs: 5153300d14fe4a9cacc9fb28a9ba85cc
- **39.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:792; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 1744e94b3910479baa1ef129194c3193
- **39.60s | G6** Action trial ended: 4a2636a8594943e59bba416338093870; obs=gga-1:blarglike:792; refs: 36ee8fa19b14416e8dcc15bb2b0474f8
- **39.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:784; refs: eb5197f52d114b0ebdea2ea18fe6d273
- **39.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:796; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 40.0s; refs: 755cc780fe1d42bea1fe0ee773b6c188, ce667738d9c54990bbab3d4363296ff0
- **39.80s | G6** Action trial ended: 18853136831c43b99d7d89d8a51223c6; obs=gga-1:blarglike:796; refs: 0edb7e3535234f36a2ec5fd0d1508159
- **39.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:792; refs: f3ac1b40fe354ea69fd699cc2ea7a367
- **40.00s | G6** Action trial ended: eb2208c61cf049b290600ece93bcc845; obs=gga-1:blarglike:800; refs: 95e6d03df0c843e4b3fda3c330976298
- **40.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:804; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 04f0c22257114c19a92fe692869648f6
- **40.20s | G6** Action trial ended: cb335f77888e4eecb1b68278717063e1; obs=gga-1:blarglike:804; refs: efdad7d7ace44b6189961952a9e0cff8
- **40.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:796; refs: 176b1aa8509b4656b37e2b5e4e6a782c
- **40.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:808; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 40.6s; refs: ee0b466c9b844b0885a8b814b4e23055, 8b8fd82b100842aa9ad673fffdf2601b
- **40.40s | G6** Action trial ended: 5a57ceaf12cc4964b26281361504f595; obs=gga-1:blarglike:808; refs: 3a38018267fb4a8eaddaec838766fbc2
- **40.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:804; refs: 0303d7c792a14a8cb62819c20b00c9ad
- **40.60s | G6** Action trial ended: 15767551e65c4c75a99d04558d58a086; obs=gga-1:blarglike:812; refs: 5a3eb6066514490d89163be00229e8c2
- **40.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:816; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: e21a87886ed9459994b03ecbbccbc88a
- **40.80s | G6** Action trial ended: 3c4cdfe823734d91b04763983a0e885c; obs=gga-1:blarglike:816; refs: 07c793ec067f41f4bf5e34bbd19fbfea
- **40.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:808; refs: 8c143b7177444a578fd71d7b7ba4a05a
- **41.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:820; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 41.2s; refs: c1e555c5a3e44a7ebf4a43172e1f19b0, 8851249c511f4b12996f0cde9699b51b
- **41.00s | G6** Action trial ended: f56ad35c862a49ffb51e360ab25cd1ba; obs=gga-1:blarglike:820; refs: 0dea4b2b70944586865dd30e4756cf8f
- **41.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:816; refs: a0af33a5febc48869122e64512903e87
- **41.20s | G6** Action trial ended: 59b44d0a18ca488581e1d8a31d894600; obs=gga-1:blarglike:824; refs: b23737827b0a471d85b2016300994a91
- **41.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:828; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: ae554a0c6ceb4b6fa236b07ccb05d1f8
- **41.40s | G6** Action trial ended: cfec5d406ef7413c9f65350c65288eb8; obs=gga-1:blarglike:828; refs: 6f3f1407e2bb4f5583ceaf28310e3c00
- **41.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:820; refs: 723bc82fe35b4d1199c398f776569f44
- **41.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:832; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 41.8s; refs: 1916ddfdfc774f41b1bfa79c4894965b, c6d9cbe6202240b9afdfbc2409bb657d
- **41.60s | G6** Action trial ended: 5fce8500d1a64912899350a695ca9612; obs=gga-1:blarglike:832; refs: bfc07945da3e43618fe1b5ee62a2de6d
- **41.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:832; state="success"; refs: 354674a3b77b43e1bf7f003bcc6de90b
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:832; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: e2366c6e59ec4d7c8993c6c1513b8405
- **41.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:828; refs: 0f8d93d6fa654688b4e9c872aaa18ed2
- **41.80s | G6** Action trial ended: cd37119f60564f5191fb5bbc3e9fad8e; obs=gga-1:blarglike:836; refs: bb676d79a4144d6290dbf70ac91bab12
- **41.80s | G2** Lifecycle success; obs=gga-1:blarglike:836; state="success"; refs: 6d2c65bb31884ac6ad9fc07e71c377ac
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:836; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 42.2s; refs: 076cee162665486ba3b7043d53549011, 35efbc19a92948bda80d9db02900dc89
- **42.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:840; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: eb3a651027104f2dbd0303befa0c9dde
- **42.00s | G6** Action trial ended: ea55d682becf4c3eb478a75b1f5ab9fb; obs=gga-1:blarglike:840; refs: 3de1706a09da430693087a94812c3f2a
- **42.00s | G2** Lifecycle success; obs=gga-1:blarglike:840; state="success"; refs: 6aa45b763be441ddbe186143211bcc60
- **42.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:832; refs: b0174539887041bbb84d868fba3ea038
- **42.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:844; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 42.4s; refs: a696555b78af43399e1d3e683c59f437, bc99943f1b7b471ea0ad0bd341dec4fa
- **42.20s | G6** Action trial ended: 43c62496e6534d759e9b5362479fe186; obs=gga-1:blarglike:844; refs: 0df9ee223bc84282b2e82f6092413dd7
- **42.20s | G2** Lifecycle success; obs=gga-1:blarglike:844; state="success"; refs: de9a3daff7a94eda98074bc4747f052d
- **42.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:840; refs: f3a30c7fd7b6431d898ebe176d6199ac
- **42.40s | G6** Action trial ended: 824721ba37b24244acd00ae1cb8a28c0; obs=gga-1:blarglike:848; refs: f20e36d2323a4efbb03c2c9937613472
- **42.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:848; state="uncertain"; refs: 417d51fe5c664a40aaa0812156db3f9a
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:848; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 43.0s; refs: b97a61525dde4983b9f9a4c623fc0438, 928426437b254af7990d30551b0fcde5
- **42.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:852; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 7b3874fe44014dc3839091d439f2f2db
- **42.60s | G6** Action trial ended: 652c9eab77574ae1a702cf9e7d973f85; obs=gga-1:blarglike:852; refs: 71346f512df64d9e9c00971c5dc6fc84
- **42.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:852; state="uncertain"; repeated 3 times through 43.0s; refs: 79026fe8248546aeb494044784590d04, 1888343c0c5448319e72b15e93c4ddc8
- **42.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:844; refs: 72d2b687196b42c2a0daebb4e2319c7e
- **42.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:856; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 43.0s; refs: a0d37f99b6174a66b9e8ad34769f6a05, 74ce3d6462e141799ecb46ce80c9c729
- **42.80s | G6** Action trial ended: 118fb481e4f14f00ae66bf893b5bdab0; obs=gga-1:blarglike:856; refs: 7e59b9529a2b4726953657492d1e030b
- **42.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:852; refs: a44ccc1f939b47caa1b8dc9fcd9f2db9
- **43.00s | G6** Action trial ended: e461d13119584b8f9fb38685777d5ead; obs=gga-1:blarglike:860; refs: 6b5728da29ca4f438e432f5cdcbcc098
- **43.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:864; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 690be253d94e4a4d8ecf28a347f01eae
- **43.20s | G6** Action trial ended: 17fd17d44d9049db94b24301637f641a; obs=gga-1:blarglike:864; refs: 9b87bc8a4d304c538f65afbc964a99de
- **43.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:864; state="success"; refs: a27e152c6e7a4e3c8d13f7643c7870a3
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:864; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: d55f7d1783e94dc2b3a54ea09af620ea
- **43.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:856; refs: 44b22bdf9f7949578ffe97664162b31a
- **43.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:868; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 43.6s; refs: 92e29bd4aef54d24af2d8944b1ba877e, 06122b032ff442ec8555ac352966206e
- **43.40s | G6** Action trial ended: 18eb0725b51740769cad5917040df769; obs=gga-1:blarglike:868; refs: 13f74366e27a4f8bb8d614f7bc66da8b
- **43.40s | G2** Lifecycle success; obs=gga-1:blarglike:868; state="success"; refs: 33394bcf40c0445583652ec1ba865de2
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:868; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 43.8s; refs: 8d9d9a46fba248a69ca374736f6baddd, bf2791527d5f4f7faa9b9b1fd9870d3b
- **43.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:864; refs: 2381ebc5378d4028b13147c7514d546d
- **43.60s | G6** Action trial ended: 8ba1d15216804d928c5bea4fbaee2ab8; obs=gga-1:blarglike:872; refs: 517fadd6a6fa49aca9a546cf370f7ade
- **43.60s | G2** Lifecycle success; obs=gga-1:blarglike:872; state="success"; refs: 4c7029b7037041b290cc2f326a9ac363
- **43.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:876; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: c2f6a8e5f32b4ab4a891dab81a39c196
- **43.80s | G6** Action trial ended: 940c6d39a58942d5a7a6c730ba8c29b0; obs=gga-1:blarglike:876; refs: dcc1b9b35f5047c885f012fa206cf5b6
- **43.80s | G2** Lifecycle success; obs=gga-1:blarglike:876; state="success"; refs: ee6933e098e04b468b8c47f1bbe3c5cc
- **43.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:868; refs: ce043e13bc114ca49254b9ea0bce5d1b
- **44.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:880; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 5e507ba2ef4b44758ab84bf5dac13bf2
- **44.00s | G6** Action trial ended: ddf84632364e428f90b38beba53e118d; obs=gga-1:blarglike:880; refs: c648f21f027d4a06a452e7d1626dd403
- **44.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:880; state="uncertain"; refs: 2ac18b0d816447eebb27fb6b3c7876ad
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:880; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: b34bc4c29d8c418c9be2f20f9643cd5a
- **44.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:876; refs: dd5fbd6a57e443329b6388293c353fd5
- **44.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:880; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: bf2b0e14b19d4008a9ae8362bfb34fd5
- **44.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:884; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 44.4s; refs: 6c6a5cc71d5d426d9c29cdb2e68b7627, f32f3f817d944b07964453f66895074c
- **44.20s | G6** Action trial ended: c5e80813db584927b7513aa2c2abffc8; obs=gga-1:blarglike:884; refs: 597158662b8443c58925dd3ac2a6ad90
- **44.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:884; state="uncertain"; repeated 3 times through 44.6s; refs: bb3e0c3a1ff84022a56d9e54992ba50b, 07ea12c38d4448bb9e9b09574dce7f30
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:884; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 44.6s; refs: e031c31eadc54b93aeaa4abc5eea3ddd, 9ace00e7e39f4e339af06dbe107027c8
- **44.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:884; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f8136cbde168432ba4dfdf346cada7d2
- **44.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; repeated 2 times through 45.8s; refs: 0d6f539129d34ebab0571ece0fa9caad, 8468780f629644eb8fb342f97a7989b6
- **44.40s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:880; refs: 06ea78eaf22442d0ad23e308207dd7f5
- **44.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:892; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 44.8s; refs: 8e87c8e3da6c474b97a8859bfcf99b8d, deb96a851be8413d92393f80ade84ea8
- **44.60s | G6** Action trial completed: 6aad9c26795d4b32adec243c976d3ab7; obs=gga-1:blarglike:892; refs: 72d42cf859d54dccaeaa0c339b9e78ec
- **44.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:888; refs: 436619ed959d41b5bf17232d268f849a
- **44.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:896; state="success"; refs: e08c1b6ab2f049d1849c0ae34efca2d3
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:896; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 733e303b28734bd6a0adc9527e938877
- **45.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:900; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 7 times through 46.2s; refs: faec7291d2924b5f89c9c6f2b63473fc, 80da4793fbe345c6a5f88080ff0570e0
- **45.00s | G6** Action trial completed: b8195fecf04245fa80a6823a0781771b; obs=gga-1:blarglike:900; refs: 0fb056373d934d2d97bae4a6271fe697
- **45.00s | G2** Lifecycle success; obs=gga-1:blarglike:900; state="success"; refs: 8a3062a8c468436289f935bf58c6ed6e
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:900; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 45.4s; refs: f71a58fcd5f245f3a8f24091cde9478c, 8656500966b647a2acb93ad028788b42
- **45.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:892; refs: b7af4b3e01e34dc8aa4c0cf59096146b
- **45.20s | G2** Lifecycle success; obs=gga-1:blarglike:904; state="success"; refs: 6e3dde95287c44a39e096168fd9edbf5
- **45.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:900; refs: 083842265bd440e696a145607c766e11
- **45.38s | G3** Tactical recommendation selected; obs=gga-1:blarglike:688; changed_cpu_decision=false; visual=unclear; repeated 28 times through 58.35106012795586s; refs: 25023feb4c7a4d308bde5b9a913dd22b, b783218173ee4f5aa1c6d9a1dd51fac4
- **45.40s | G2** Lifecycle success; obs=gga-1:blarglike:908; state="success"; refs: 8e4cda38131a433da0c70750459dddc1
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: dbec2e84d9714eecae95849e13467d39
- **45.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:912; state="uncertain"; refs: 78057ae88dca4780b3487da43378d739
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:912; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 46.2s; refs: 36f009df05a14372b50116598ec08720, b01552f42d4d4e5183e0342b87b155f7
- **45.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:904; refs: 4374e6cf3c6746c88bef6cd062413cea
- **45.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:916; state="uncertain"; repeated 3 times through 46.2s; refs: 8cdf3d849ba3471bb3d50dce00754756, 4b848ac9d853401883d807836a794297
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9eeadad414554720ba297b3ed25872e8
- **46.00s | G6** Action trial completed: b1bd53746b0949b58646c004926b9d29; obs=gga-1:blarglike:920; refs: 6ad679bccb0b40638a8bf1b7b38ce7ce
- **46.00s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:912; refs: 2db5b9cc86344e87847a6f3bc9c830f6
- **46.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:920; refs: b82cf580a6904aa3baacd7d2c087db49
- **46.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:928; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 5 times through 47.2s; refs: 3faff8a237934e8084d4fcae0d00dbb2, 50df74bb66614c2abdc197409ac082ee
- **46.40s | G6** Action trial completed: cd7ddf3811944131996c9f1ae53ef5ab; obs=gga-1:blarglike:928; refs: 83f4021d795c4110bc29ae40a8b132e0
- **46.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:928; state="success"; refs: c4153e4cb3e54e69b9c48ae95e46899e
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:928; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: d976d99e891c486cb708444ec291d05e
- **46.60s | G2** Lifecycle success; obs=gga-1:blarglike:932; state="success"; refs: 0b7f0c09eb8842009d5af3ad8b75f772
- **46.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:924; refs: ef21353d41634aeebb99df8c32990ffa
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:932; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 42 times through 54.8s; refs: 4b892e24582e445dbc37bf2e3e1f24e4, 6f9a157de97245c48180fc4bd07f9493
- **46.80s | G2** Lifecycle success; obs=gga-1:blarglike:936; state="success"; refs: 0d084fdc322c4ad39303b48fcb3e041e
- **46.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:932; refs: 7fd40d4914f64eb18902dd4089e567ed
- **47.00s | G6** Action trial completed: 10a0855829954a2a975837db0b5c9512; obs=gga-1:blarglike:940; refs: a211f2dcb06743208dfa880362d9f355
- **47.00s | G2** Lifecycle success; obs=gga-1:blarglike:940; state="success"; refs: 697a02281aae47ba957da5a0a7a37bdb
- **47.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:936; refs: fe13d34dcba549a4ba1b53d54ada413b
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: a8feb68adc3247dd975010193bb03afc
- **47.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:944; state="uncertain"; refs: 007bcc4f803041fc8c71ca95d300048e
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: abf9551251ff4e9baa8ee975e3cffbff
- **47.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:948; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 48.0s; refs: d1a9cbecd43d41218c473bc6a79cce12, 02eb46e037e747078394e9e036db6a86
- **47.40s | G6** Action trial completed: 67be1ad5463a435ab2dbfd4fe58bf91a; obs=gga-1:blarglike:948; refs: e02998aa5ad9443e993306ec0c315f82
- **47.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:948; state="uncertain"; repeated 3 times through 47.8s; refs: b93df58a5e51472da88218d2d707b1cb, 6e15855c073646c29cfc79de8b1392ce
- **47.40s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:940; refs: c322a857574a4a16b90113c8028ddf9d
- **47.80s | G6** Action trial completed: fd9d8c5001274500b44d9f338889ccdb; obs=gga-1:blarglike:956; refs: f3dde6cbe8d44a45b15dcc26ee807299
- **47.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:948; refs: 653ad65070144fc9af3f6f28371e205a
- **48.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:960; state="success"; refs: 7e1e5be7240f4d5aa7e99e874adf39be
- **48.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:956; refs: c4f4f57a1b234054958b86795555ece1
- **48.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:964; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 48.8s; refs: b01d753ba6154a4fa837b534e782b099, 84e314a6d4364cdc9818e9780b0d57cb
- **48.20s | G6** Action trial completed: a1c87bd945b6485d882a0abb8d4bacae; obs=gga-1:blarglike:964; refs: 81b3499a51e04490a3a213bc6c142e7f
- **48.20s | G2** Lifecycle success; obs=gga-1:blarglike:964; state="success"; refs: b0d7e8816cb54282a2c2821d7fcd13b7
- **48.40s | G2** Lifecycle success; obs=gga-1:blarglike:968; state="success"; refs: 01e58632a2df4612b8e17119807b8235
- **48.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:960; refs: 566a0e95c2164288a9c0aed463ffdb25
- **48.60s | G6** Action trial completed: 07de88a14f4641079cdc21fe3e376af5; obs=gga-1:blarglike:972; refs: ca157c2b2ccb4ae8816c2ce8bdcb5e47
- **48.60s | G2** Lifecycle success; obs=gga-1:blarglike:972; state="success"; refs: 1bf37abac1a44a2cb99a644928ecd905
- **48.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:968; refs: 7c50a4dad23b44b18b44365dd236297f
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: eda95665f7334527a079bff570688e5d
- **48.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:976; state="uncertain"; refs: 7a66348627f04c36a3d7c01d9b8f73c7
- **49.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:980; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 49.2s; refs: c3244a1b40054b1f88d46bef020493d6, d027df4d63cc473f944a29e6d298a6cb
- **49.00s | G6** Action trial completed: 3a5d8c3ebbe9491bb4b66c5b982e5121; obs=gga-1:blarglike:980; refs: aa26c48210274927856f97703b368beb
- **49.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:980; state="uncertain"; repeated 3 times through 49.4s; refs: 5bcfc0a595bc427ba7cd46208e14f248, 984f95615f334d08bec41cce3639cf17
- **49.00s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:972; refs: 81dc0f371ea744d4b2b4aa7dfc53cecc
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 90fcfee87a534e6a9cc739a7108c624b
- **49.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:980; refs: 645f7a8814484cd0b7027b045ac0febf
- **49.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:988; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 50.0s; refs: a79955ea647d428abec30962003272c4, a85983c35e204a3ba4431ecfad4d150e
- **49.40s | G6** Action trial completed: ef147aa3762d4f8c9b9498163e1e110a; obs=gga-1:blarglike:988; refs: 0b15a888833844d9bf71ebee6df45cec
- **49.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:992; state="success"; refs: 918c674267ab4f70981c2cb2daaee2c2
- **49.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:984; refs: 9134c889a62d449eaa13b77e79f0c685
- **49.80s | G6** Action trial completed: d4beb492ca3c42b19f6d69a3e1aa20da; obs=gga-1:blarglike:996; refs: 9042c473cdab4285b139d244f73533c3
- **49.80s | G2** Lifecycle success; obs=gga-1:blarglike:996; state="success"; refs: 37eb09ae198244648faa88a34ae3e803
- **49.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:992; refs: 568b6a277adf4cc2aedd2850631a7f37
- **50.00s | G2** Lifecycle success; obs=gga-1:blarglike:1000; state="success"; refs: baaf9613b1344444971f644005660cb8
- **50.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1004; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 50.4s; refs: af67c07dc7aa4da3a144550f5eeeb01d, 1e74a8d6ec4c420ca5b42e7eb220cfc1
- **50.20s | G6** Action trial completed: b8b8bf5702fe46a78dfcf4570f1fcbfc; obs=gga-1:blarglike:1004; refs: 4eceb9b90fa24916a6059b4f4c03ad1f
- **50.20s | G2** Lifecycle success; obs=gga-1:blarglike:1004; state="success"; refs: 8cd3f874ecd7415e82af1a4a07e0176e
- **50.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:996; refs: 291781d4752b4653ba36a6496128d7a4
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 6f09d3b1764647b7b8da865908e6bc16
- **50.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1008; state="uncertain"; refs: 02f7c6c1defe4f8792f5956bc9ddc17f
- **50.40s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:1004; refs: 3c4df866378a487f87f96338ac7bc0f2
- **50.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1012; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 6 times through 51.6s; refs: 94bbbd7db5f145a6b6b5c669e14871c1, 5da58fd26c144a7a89824a46bca506e5
- **50.60s | G6** Action trial completed: f2fc3220a97243248e1e425067aa1b84; obs=gga-1:blarglike:1012; refs: 17ec13400e3d4da0aea21b492c738e7c
- **50.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1012; state="uncertain"; repeated 3 times through 51.0s; refs: 652a549ac08f4a4b9d27c8db3e13b7d0, a8e243462bdd4954aada15d939778fe6
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 06c6b4141b864a3fb193c5e6701914ed
- **50.80s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:1008; refs: 1395d1474b2d495db04744877b64b9ef
- **51.00s | G6** Action trial completed: b588357046a04993bd19c89f90aabc82; obs=gga-1:blarglike:1020; refs: b8400ac76e984127922a4804b21d87e4
- **51.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1024; state="success"; refs: e0d53d40837d454e87878165b6aa1249
- **51.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1016; refs: 41efb87685474f17be91b7cc00457084
- **51.40s | G6** Action trial completed: 4e98ee69d07d46489f4805f6d9eaf8a8; obs=gga-1:blarglike:1028; refs: 5ee472aac91842898a6ffee1f921f791
- **51.40s | G2** Lifecycle success; obs=gga-1:blarglike:1028; state="success"; refs: 179a96f4111f4ac3807688dbac3de465
- **51.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1024; refs: 0a6feb9501354b0095cda99d2cdc8844
- **51.60s | G2** Lifecycle success; obs=gga-1:blarglike:1032; state="success"; refs: d5b15aea39804c0a8d505bf4f9b3e107
- **51.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1036; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 52.0s; refs: acbef0f29cc14dc3ad13f5c7312119d4, d1b6852aca0e45c8bb2decb497f794b9
- **51.80s | G6** Action trial completed: 575b1660af2f4eae9c14a39f93270a28; obs=gga-1:blarglike:1036; refs: 2976339530ee44549a239668d610a2d9
- **51.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1036; state="uncertain"; refs: a45c935a98a348e1beec32c7e8f1f804
- **51.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1028; refs: 1315106ed9924752a3cf4baca834918b
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 8b912d88783c43c8b62d39ac455dd908
- **52.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1040; state="uncertain"; repeated 4 times through 52.6s; refs: a798be695358427f8040833e2cc434fd, 7788fed9fe9b400f997b8696d15a40ad
- **52.00s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:1036; refs: 473b8a218d8f43cf8470c0f147193022
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 38caff6ce1e24663a1b160ab4fdad557
- **52.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1044; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 52.8s; refs: c3d62371b5fa41ed88da0b0913155d0b, 2d4d4a0727424148bc86ca7c63f055c8
- **52.20s | G6** Action trial completed: 854969209e0a40b29c3ec66e7252e1e1; obs=gga-1:blarglike:1044; refs: e6163adec4d7413593ae59f5e1c2644c
- **52.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1040; refs: ebd65a777b744f27bea411d0e6591c94
- **52.60s | G6** Action trial completed: f617ba74a4954bb7a78fbdeb0064c88a; obs=gga-1:blarglike:1052; refs: 7d4d4c1df4cb45a8844810f890c47cce
- **52.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1048; refs: 5cf507364fba4b528c1fe4a8d3ea7429
- **52.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1056; state="success"; refs: fe926669c00646a38b1326f1200afa5b
- **53.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1060; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 53.2s; refs: c48048831e7e432d93ee8aade51deb9c, cd4a51d7e59e402f82f12da73eada4e4
- **53.00s | G6** Action trial completed: 00c6acdcdb2d41efb99cbde2572d4e55; obs=gga-1:blarglike:1060; refs: 7fca35f79def4065ac6ea9e373222200
- **53.00s | G2** Lifecycle success; obs=gga-1:blarglike:1060; state="success"; refs: 3481f95c6d234542ad6cae01f2d0e018
- **53.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1052; refs: c59b3a9f01de421c97430957767c163a
- **53.20s | G2** Lifecycle success; obs=gga-1:blarglike:1064; state="success"; refs: 7c8a155e50d34e709da48aca1cc22597
- **53.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1060; refs: 5abd971afcc84a45aa0ab53b6d0ff557
- **53.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1068; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 53.6s; refs: d1d5168920b340d2aeff58dd7cd7e63c, 9094b9e11a0648b6942028e34c83cd28
- **53.40s | G6** Action trial completed: 4d58a02b97304cb5a25f6c76cc18337c; obs=gga-1:blarglike:1068; refs: aa183091478d4ca7b93b813785149d54
- **53.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1068; state="uncertain"; refs: 713337664b9648c59ec2dc09951f02ae
- **53.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1064; refs: 70915aad09494e5eb0a3515f27accf96
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: f4ca859c55044e4783bbdd034e973eb9
- **53.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1072; state="uncertain"; repeated 4 times through 54.2s; refs: 5d02e21448194859acdbc3a75460194b, b36485dffb504a58ad71db45d3d44db3
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a9cd985b136b49a893b93b29610a37ca
- **53.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1076; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 54.4s; refs: a22123a80d4641a5b74c15d96f424130, f3d40ab1e2f24d2694325a1a714dc753
- **53.80s | G6** Action trial completed: 52c90786912d46b2b44b742c35aac968; obs=gga-1:blarglike:1076; refs: ec1916a126054021bad8eaaad4854681
- **53.80s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:1068; refs: b9e055c80a0243ac88b2a2e0b7b79542
- **54.20s | G6** Action trial completed: fe4771df48c247f087342d143831f495; obs=gga-1:blarglike:1084; refs: 72e60af36dcb405d823d0c0c85ce3ac4
- **54.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1076; refs: 51f22d3d5a6247e694f2e3575a64783c
- **54.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1088; state="success"; refs: 37b32726e47146cbabd5c94ebc4f3955
- **54.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1084; refs: 217e05009edf4d4bb4adaabe305e99c3
- **54.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1092; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 54.8s; refs: 82fc415826024a7d8091639d498d788a, 7fbd6547b7dd43b79f226c488aadcb63
- **54.60s | G6** Action trial completed: 97e0a69146d744358e1964212550b884; obs=gga-1:blarglike:1092; refs: 9d45bfb1e08042da8101876c6ac47d79
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; refs: 2ed8b1cdf6c24e46973bcc48fce2f8fe
- **54.80s | G2** Lifecycle success; obs=gga-1:blarglike:1096; state="success"; refs: 9c0a818afbf640fe9af39aa97e9dcb17
- **54.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1088; refs: 1373ad31374747f391e7a85e6e9e9f8e
- **55.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1100; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=0.2"; visual=unclear; repeated 2 times through 55.2s; refs: ff9396b845604966a8fd17e99085b4bd, a28164a7ffa541a0a363a0cd1d14733a
- **55.00s | G6** Action trial ended: b2d09c317a3d46ad876fd8180e6c4631; obs=gga-1:blarglike:1100; refs: dcbb6d8b95d04f60bcead90a25e7a85a
- **55.00s | G2** Lifecycle success; obs=gga-1:blarglike:1100; state="success"; refs: 48259cbdfc304c4fa08507aaedd5af96
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1100; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 59.8s; refs: caf309a375474f9bb0987c67cd104dd4, 448c2372c2e74faa901d6d1fd3950a11
- **55.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1096; refs: 82e42843a15b44778e1e90c165f385ad
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 049f4c30e1774f0080ba78bf2ec6d6bf
- **55.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 11ca5bb9b0e9407d905c5cadef62c01f
- **55.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1104; state="uncertain"; refs: 26b84deb70b84bbeacdf778af6f9a34b
- **55.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1104; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9a7404f96efe4e2aa94181e1937925d0
- **55.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1108; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=0.2"; visual=unclear; repeated 2 times through 55.6s; refs: 353f34b58c0a465280f3040a0ed126a4, 5a2719fe33b7409dac53115b0e85d36a
- **55.40s | G6** Action trial completed: dbe62ae23d0343cdab932dd3ae11bbc3; obs=gga-1:blarglike:1108; refs: 3c9e3cdefd7c425fa1e8e0a6d07e89fe
- **55.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1108; state="uncertain"; repeated 3 times through 55.8s; refs: 5dbf1444110943ab9098e061ab800106, 13666eb1fb14400f8b91a1396aee69b5
- **55.40s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:1100; refs: c2192a8cf1be4e99a6b2d89fe45c8ca4
- **55.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1108; refs: 75371197a4a448ddb0e93640c21d2a22
- **55.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1116; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=0.2, tactical_preference=0.12"; visual=unclear; repeated 4 times through 56.4s; refs: 8a6576318e484a69b89d3a14ae2875a4, 3d1b7627d7be4215b7a12653a92ed80b
- **55.80s | G6** Action trial completed: 83f52f603b9549809763bc91a0419866; obs=gga-1:blarglike:1116; refs: 3a6ac8dadfa74423bbe7e4b339526ff5
- **56.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1120; state="success"; refs: b92d54516b3b44d3a8c93e2083f63da9
- **56.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1112; refs: 6c3713e11b1d4da89c084919c62d3fb5
- **56.20s | G6** Action trial completed: 1ca0442646ca40d9bc90993864387bcc; obs=gga-1:blarglike:1124; refs: 88b0278cc6374669a4e9e8218e962349
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: 628f1a9547724290802322e030d38962
- **56.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1120; refs: 24ecb3256ecd4eba981dc2bb44ae034b
- **56.40s | G2** Lifecycle success; obs=gga-1:blarglike:1128; state="success"; refs: 31189ac58fd44258b3910ecfad948c67
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: afbce9cc43e94d15908083b242b9823b
- **56.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1132; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=0.2"; visual=unclear; repeated 2 times through 56.8s; refs: f87382cbed1f40058b4609c1761703e3, 12a27acaa152484c8d30e42c9f6da2d9
- **56.60s | G6** Action trial completed: 737b284eac7a4045bb64bcaa4c6a9475; obs=gga-1:blarglike:1132; refs: bcfa281b4d074ac09da9bfffd30a906b
- **56.60s | G2** Lifecycle success; obs=gga-1:blarglike:1132; state="success"; refs: a5a225a54c044832b1879d22917f9416
- **56.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1124; refs: 3e26cef2c3214a7e9b7bec92cc4ea2b4
- **56.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1136; state="uncertain"; refs: fdaba80568be4ae4be198a247561fa5e
- **56.80s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:1132; refs: 3c7e596112a74cdb95a318425d868ef4
- **57.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1140; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=0.2, tactical_preference=0.12"; visual=unclear; repeated 4 times through 57.6s; refs: 2fd56769bb3440fba1a2a8021b98117a, 5fc6963ccb41434e8aa94eaea2d08bb4
- **57.00s | G6** Action trial completed: 8fd44812bc0d4758831c2b90fea8c004; obs=gga-1:blarglike:1140; refs: 8cf975e8a27f4839a7561a6475be7f55
- **57.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1140; state="uncertain"; repeated 3 times through 57.4s; refs: 42f2d001363b4161b3fbe43e9b2737e3, 0dfe099cb9f34203bf5b201a87f37447
- **57.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 87b0662e89404abb8ec862183c94082f
- **57.20s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:1136; refs: 049d208cacf64c30b399bed7ac48e4c1
- **57.40s | G6** Action trial completed: 94de5d24672b499b8238c2f56dfc149d; obs=gga-1:blarglike:1148; refs: c3ee23dad03741848d7c3ed4d26fd18e
- **57.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1152; state="success"; refs: ebfde6e1084e444787f013157b3103ee
- **57.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1156; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=0.2"; visual=unclear; repeated 2 times through 58.0s; refs: 1a6002a967e64a4aa6f361fb72544095, 80301988c38a4e1ab856ca28658a2517
- **57.80s | G6** Action trial completed: 9d14777636214c24965c12d12e00463c; obs=gga-1:blarglike:1156; refs: 925ab8f1fe1f4d25a8b9a6256cc2fc1d
- **57.80s | G2** Lifecycle success; obs=gga-1:blarglike:1156; state="success"; refs: 69daf10a61854b4c95436747e18b878f
- **58.00s | G2** Lifecycle success; obs=gga-1:blarglike:1160; state="success"; refs: a3b97c04c7a2423e909d9212a26e98bd
- **58.00s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:1144; refs: dd54c9614bbe495987076c28d742f288
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 583d6f26a6f84103b6c1222581929180
- **58.10s | G2** Entity state changed: resource appeared; state="appeared"; refs: d863e1bb165c46cd8d59807d45974afc
- **58.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1164; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=0.2, tactical_preference=0.12"; visual=unclear; repeated 6 times through 59.2s; refs: 922f1c3e4daa41bc94ec565083aa6988, 88bf2bad23604f78a2fe3f236ff2ce9a
- **58.20s | G6** Action trial completed: f9f8dfccce75493294b85a039a588a28; obs=gga-1:blarglike:1164; refs: e6abce9a102a4cd4aaf536cc525ee96b
- **58.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1164; state="uncertain"; refs: b46ac44d36934da9b7fa54f97385efab
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fc8a1d1c81e443eeb5bff44c2b6a6c77
- **58.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1168; state="uncertain"; repeated 4 times through 59.0s; refs: c2903f7ba14b43358c5fdbe80a5170e0, 1964a7c03bc34d7aa31c9ce63cfaa939
- **58.40s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:1160; refs: c70280b693e5455ba84904cb7c157f87
- **58.60s | G6** Action trial completed: e8e4e36234c7426089c45ed0d29ec1ff; obs=gga-1:blarglike:1172; refs: 5336daf4d6364c43aecff88ce9ba9f5e
- **58.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1168; refs: c099a65b13094d668b32f2b069302685
- **59.00s | G6** Action trial completed: 2c0743a3486f48a3b2b98be6047d4e49; obs=gga-1:blarglike:1180; refs: 7178a9bb0eee40728c2cba00431f1471
- **59.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1184; state="success"; refs: 0eb3719ea6d741fb8db34d3c07fbba8f
- **59.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1188; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=0.2"; visual=unclear; repeated 2 times through 59.6s; refs: 0b6587c60251499ca99ab4c830123a9a, 7f44fc1359e6482fb7564c066659c239
- **59.40s | G6** Action trial completed: a2af34d0305a4824913d1ab430277c50; obs=gga-1:blarglike:1188; refs: 5a131627faf146f381652dcb976a1869
- **59.40s | G2** Lifecycle success; obs=gga-1:blarglike:1188; state="success"; refs: b25d1a85caac48d09b45c1c164dd5166
- **59.60s | G2** Lifecycle success; obs=gga-1:blarglike:1192; state="success"; refs: d3ad67879bfc494db8279c9b825784fd
- **59.60s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:1176; refs: 6588f1d181d54744b0aeceea5eb2f0cf
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: a6cc355bf22c438494daa93daaf4c8d0
- **59.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1196; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, strategic_preference=0.2, tactical_preference=0.12"; visual=unclear; refs: 865204c13c8d4a99a23fe58ab073a89a
- **59.80s | G6** Action trial completed: 45f4e3dfefc5426a9950b214d80f5cb3; obs=gga-1:blarglike:1196; refs: 632e1638195042bb83a7773ae4f966e5
- **59.80s | G2** Lifecycle success; obs=gga-1:blarglike:1196; state="success"; refs: 33d2848a5e064547b893276d471aef14
- **59.80s | G3** G3 inference context validated at 37% utilization; obs=gga-1:blarglike:1192; refs: e4ce119109ca44a2b20025262e886ea2
- **60.77s | G3** Tactical recommendation selected; obs=gga-1:blarglike:916; changed_cpu_decision=false; visual=unclear; repeated 29 times through 72.71371300402097s; refs: ce600f4da1f04536b9d8e64ec286eebb, 7e1d16da3e79441abd236374bc4959ac
- **74.32s | G3** Tactical recommendation selected; obs=gga-1:blarglike:1116; changed_cpu_decision=false; visual=unclear; repeated 10 times through 79.78584930894431s; refs: c5473b583989456c9f2a953c6c14aab1, 1005944e283b458b9ca28552698bcb9f
- **80.47s | G4** Inputs released during interruption; refs: 8b6beb7ccfeb494c87ed973d92a963dc

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 2 | 0 | 0 | 0 | 2 |
| blarglike | tactical_llm | 3 | 0 | 0 | 0 | 3 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | tactical_llm | unclear | inconclusive | 0.98 | unresolved | `5b3e907ed7d4499c913db549ef09e8b7` / `gga-1:blarglike:40` | The supplied paths identify a pre/post pair, but the image files were unavailable for inspection; acceptance or rejection does not establish whether the recommendation was appropriate. | 5b3e907ed7d4499c913db549ef09e8b7, a771f55c199c4485b6cfe2e2bcb896fa, 52f1ef3f34004a8c91c4542de98c7996, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000040.jpg, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000044.jpg, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000040.jpg, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000044.jpg |
| blarglike | tactical_llm | unclear | inconclusive | 0.98 | unresolved | `53daf17cf06249089073f2f0d0e593e2` / `gga-1:blarglike:48` | The supplied paths identify a pre/post pair, but the image files were unavailable for inspection; completed CPU dispatches do not establish whether the tactical recommendation was appropriate. | 53daf17cf06249089073f2f0d0e593e2, f0467d72f18c46baa77e7f14448ebba9, 94d51cdcc2fb499a98380b97d378f726, 77e3a03ed0184881bf9ffca7e0ea8da4, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000048.jpg, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000056.jpg, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000048.jpg, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000056.jpg |
| blarglike | tactical_llm | unclear | inconclusive | 0.98 | unresolved | `4c4b0dcd282c4e99aff4a3baea5bb1f0` / `gga-1:blarglike:56` | The supplied paths identify a pre/post pair, but the image files were unavailable for inspection; the physical CPU action outcome does not establish whether the tactical recommendation was appropriate. | 4c4b0dcd282c4e99aff4a3baea5bb1f0, d62e98cd53b84c6693f6e2c2f21ef962, 66ab7357a2b0479292eb18857c9f7681, 4d914d7abf4f4cbcb31d98e32941533d, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000056.jpg, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000060.jpg, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000056.jpg, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000060.jpg |
| blarglike | cpu | unclear | inconclusive | 0.98 | unresolved | `c8b9dd9efe85467fb76c36b7e5d06e44` / `gga-1:blarglike:8` | The pair paths were supplied but the files were unavailable for inspection; the action trial’s expected control effect is not enough to judge state-specific appropriateness. | c8b9dd9efe85467fb76c36b7e5d06e44, 901507b6c97f412b9fbea0b5c9e35799, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000012.jpg |
| blarglike | cpu | unclear | inconclusive | 0.98 | unresolved | `621689ebbdb445978cc9f387a7206de8` / `gga-1:blarglike:160` | The supplied paths identify a pair, but the image files were unavailable for inspection; the strategic error classification and distinct ArrowLeft dispatch do not establish CPU action quality at observation 160. | 621689ebbdb445978cc9f3699b7ed83da28, ae1dc8239baa4b2db880452e17b4b69b, f00ed79da9b0421ba95c31627d4a4ba7, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, episodes/blarg_opt_i1_baseline60_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg |

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Covered | F1-01 | FAIL |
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

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 1, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 1, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `84.284s`; investigation duration this resume: `368.668s`; cumulative investigation duration: `368.667s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1262.569s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-01 | incomplete | incomplete | 69.344 | 200.0 |  |
| V887-01 | failed | failed | 152.303 | 200.0 | ValueError: updated_classification.target_version 'V10.2.17' is absent from the authoritative roadmap and current benchmark version |
| V887-04 | incomplete | incomplete | 89.237 | 200.0 |  |
| V10-02 | incomplete | incomplete | 57.783 | 200.0 |  |

Codex reported 4 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


