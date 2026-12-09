# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.41", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 97.61111892294139, "source_observations_complete": true, "updates": 294}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e4c4e35ee8a64f5faf430cd20d860f2f` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b87306155d5541febdc4ca8ce06f3631` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8d9bdd7f5f9541a98a28b117d8cf6856` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ca923c5a3dcd4e42ab760f373882b236` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cf910fd7a03c476db52eb5d13c12c305` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f45c75da29a347c7b49625183f388c5c` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `169f28e146e24926970fe7ccfa761037` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7c79a6dbc4934bd982b7f0c0c9a348f9` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8a327843199b4eaebc2297af09e2ba1f` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `868c33b923824f278f2e27d248a5d956` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1413c60327554bd198f631dbfcd21d08` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `af2809aab07b4a118e5a034e091b9344` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 19, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 66, "motion_identity_observations": 58, "physical_input_events": 269, "semantic_identity_observations": 54, "spatial_updates": 294}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dd075cb05975403ba0376fd13e60f081` at `18.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a7a4a2dd3eba47a2bcc0e2db69aa43db` at `18.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ef21cb449f8a43bda642abcec7468f84` at `18.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `883355bc44a64a9fba17a2a22eb15517` at `18.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `002ebbd830ae4c7a8775fc51c8b5d51c` at `19.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `aa6d7916e1a74cb58ef82ac0c60ea749` at `19.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ee99cba9387146aa99e35605da361545` at `19.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a0afe7e5f7ca42edbfb11677a0fd363c` at `19.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `21ef3da3a04a4b168696b5caf2d69e5e` at `19.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b24cb304931e49998f8cc7df4de14397` at `20.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bf1dfdd853b24a098a0977099ddc3791` at `20.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c8233ba9874b485ba5d5fa82f68813b9` at `20.4s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0559_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.40"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6842, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [9.954199873027392, 27.120330912992358, 8.326360402978025, 27.758866908960044]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 5, "rejection_reasons": {"expired": 2, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3136, "prompt_tokens": 106586, "total_tokens": 109722}}, "bytes_written": 22959407, "dropped": 0, "dropped_essential": 0, "events": 6780, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0001365969656035304, "instrumentation_overhead_s": 1.2357245968887582, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 24, "saturation": 0, "serialization_s": 0.23197905125562102, "total_instrumentation_overhead_s": 1.2357245968887582, "trace_bytes": 22959407, "trace_writer": {"bytes_written": 22959407, "dropped": 0, "dropped_essential": 0, "events": 6780, "flush_complete": true, "flush_duration_s": 0.0001365969656035304, "instrumentation_overhead_s": 1.2357245968887582, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 24, "saturation": 0, "serialization_s": 0.23197905125562102, "total_instrumentation_overhead_s": 1.2357245968887582, "trace_bytes": 22959407, "write_errors": 0, "writer_busy_s": 1.342567165964283, "writer_terminated": true, "written": 6780}, "write_errors": 0, "writer_busy_s": 1.342567165964283, "writer_terminated": true, "written": 6780}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.0759, "p95_s": 0.0868, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 295, "mean_s": 0.015414518771408979, "p95_s": 0.018077980959787965, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.113187, "p95_s": 0.1309, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b8b916170543455cae8987c2945f501a` at `81.49520578503143s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.32334411900956184 s; successful requests 293/293; stage samples 1167.
Value: `{"recommendation_age_s": {"count": 288, "mean": 0.2948980600303912, "p95": 0.32334411900956184}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 288, "mean": 0.2948980600303912, "p95": 0.32334411900956184}, "inference_s": {"count": 293, "mean": 0.08710885916895364, "p95": 0.14119541295804083}, "preprocessing_s": {"count": 293, "mean": 0.03626209470195499, "p95": 0.08576006803195924}, "queue_s": {"count": 293, "mean": 0.04083707338793413, "p95": 0.0916248350404203}}, "submitted": 293, "successful": 293}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 1, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 288, "selected": 1, "visual_view_counts": {}}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 268, "completed_programs": 1, "completed_without_physical_dispatch": 0, "cpu_opportunities": 295, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 268, "effective_actions": 269, "physical_inputs": 269, "selected_action_decisions": 269, "selected_decisions": 295}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 1, "started": 1}, "terminal_executions": 1}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 18.5372655, "p95_s": 27.758867}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 10.340082685928792}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.27272727272727265, "lifecycle_s": 59.4, "observed_s": 16.199999999999996}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 2, "cues": 14, "unattributed": 2, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 10.340082685928792}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0559_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 10.072300869971514, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.014020044007338583, "provisional_before_first_decision": true, "request_id": "688f10294e7e4834bf1aebeee7e1736b", "stage_timings_s": {"commit_s": 0.10202580806799233, "eligible_wait_s": 0.0008838319918140769, "inference_s": 9.9542, "request_preparation_s": 0.0002491789637133479, "route_to_request_created_s": 0.000646785949356854, "scheduling_s": 0.012502850033342838, "validation_s": 0.0004474809393286705}, "validated_objective_delay_s": 10.070340463076718}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 153, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0559_r01_01_blarglike_blarglike", "guidance_event_id": "a2e21a1846a04701a9a719448200b58e", "guidance_request_id": "688f10294e7e4834bf1aebeee7e1736b", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0559_r01_01_blarglike_blarglike", "guidance_event_id": "eea53acf9f9a41f1ae6dcc8e5ec47266", "guidance_request_id": "688f10294e7e4834bf1aebeee7e1736b", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0559_r01_01_blarglike_blarglike", "guidance_event_id": "70bc76f04e864a1fb5a1b37148f0642b", "guidance_request_id": "688f10294e7e4834bf1aebeee7e1736b", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0559_r01_01_blarglike_blarglike", "guidance_event_id": "499644c563ae4035915f39d5f8a1ecea", "guidance_request_id": "688f10294e7e4834bf1aebeee7e1736b", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0559_r01_01_blarglike_blarglike", "guidance_event_id": "7b0584cd70974b0a9629e872f86428d3", "guidance_request_id": "688f10294e7e4834bf1aebeee7e1736b", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a2e21a1846a04701a9a719448200b58e` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `eea53acf9f9a41f1ae6dcc8e5ec47266` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `70bc76f04e864a1fb5a1b37148f0642b` at `8.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `499644c563ae4035915f39d5f8a1ecea` at `8.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7b0584cd70974b0a9629e872f86428d3` at `8.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3a3b09afc89f4bc5a902d306f0288520` at `9.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4dd8463b2e66441080a8a19aa7701d3a` at `9.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e1ef55769ebc49e98dedede8861acd36` at `9.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2771c1f22d824d02a56c0841c5e5f88f` at `9.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c525c37fdd4f4253bfd468bfb06b6c6f` at `9.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6d600e9484494d529eb6a28f7f7596b0` at `10.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bffe9f833dd1402199bd09ed82e9cbed` at `10.2s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 2/2.
Value: `{"discovery_events": 2, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 334}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 180}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 180, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 516}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 180, "pairs": 0, "reward_events": 71, "score_samples": 61, "uncertain_measurements": 109}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 355, "malformed": 0, "scene_transitions": 0, "trial_events": 355}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 295 | 217.19 | 0.009434051677916135 / 0.012023184914141893 | 295 / 0 | 265 / 30 | 0 | 0 | 265 / 0 | 267 | 0.23953858069501718 / 0.2657700270647183 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 295 (100.0%) |
| Tactical LLM | 293 | 215.717 | 0.12449578992917548 / 0.21083493100013584 | 293 / 0 | 1 / 287 | 4 | 0 | 0 / 0 | 1 | 0.2669636440696195 / 0.2669636440696195 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 288 (100.0%) |
| Strategic LLM | 5 | 3.681 | 18.2899395 / 27.758867 | 4 / 0 | 2 / 0 | 0 | 0 | 1 / 1 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 5 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 267}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 295 | 0.009434051677916135 / 0.012023184914141893 | 295 / 0 | 265 / 30 | 265 / 0 | 267 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 295 (100.0%) |
| Tactical LLM | 293 | 0.12449578992917548 / 0.21083493100013584 | 293 / 0 | 1 / 287 | 0 / 0 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 288 (100.0%) |
| Strategic LLM | 5 | 18.2899395 / 27.758867 | 4 / 0 | 2 / 0 | 1 / 1 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 5 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/295 | 0.0% | no attributable action-effect or objective-progress evidence (295) |
| Tactical LLM | 0/288 | 0.0% | no attributable action-effect or objective-progress evidence (284); recommendation rejected without an execution outcome (4) |
| Strategic LLM | 0/5 | 0.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 146 | 144 / 1 | 131 | 131 | 0.0 | 0 |
| 30.0–60.0 | 149 | 149 / 2 | 138 | 136 | 1.0 | 0 |
| 60.0–81.49553844996262 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `ca60c05386ac42be8bef5de5bef1b7d8` |
| 1.2 | 0 | 0 | 0.0 | 0 | `993b119a997a4aabac555e53a61685ac` |
| 2.2 | 1 | 1 | 0.0 | 1 | `08f0b93e27824220a535c18874c78aea` |
| 3.4 | 1 | 1 | 0.0 | 0 | `07413965b9cb414fbb841d3db1a23c09` |
| 4.4 | 1 | 1 | 0.0 | 0 | `476795618df942cfb34cd88e507dae26` |
| 5.4 | 1 | 1 | 0.0 | 0 | `c4d93339a4d24cc7bc38ca01ffda9d2a` |
| 6.4 | 1 | 1 | 0.0 | 0 | `0896adf3bb7747c5bc2f5f6c6afc6698` |
| 7.4 | 1 | 1 | 0.0 | 0 | `f2b6fefb54794b51a799997f55a76356` |
| 8.4 | 1 | 1 | 0.0 | 0 | `254e159035b141fda198ecfbe5892072` |
| 9.4 | 2 | 2 | 0.0011098779134295228 | 1 | `5de090e540aa40e3891b5d8bd662d28f` |
| 10.4 | 2 | 2 | 0.0011098779134295228 | 0 | `d955621fb4e9440d96ec935bdb4fc8e9` |
| 11.4 | 2 | 2 | 0.0011098779134295228 | 0 | `cfbcecbdf24f4e5c841e38d14dff2618` |
| 12.4 | 2 | 2 | 0.0011098779134295228 | 0 | `efdc02c1ba134e7e940da994751dd8e3` |
| 13.4 | 2 | 2 | 0.0011098779134295228 | 0 | `f479caee1db249edbffc4ccdc97c9503` |
| 14.4 | 2 | 2 | 0.0011098779134295228 | 0 | `e86312b6afbc48fba44c89382c92f8e7` |
| 15.4 | 2 | 2 | 0.0011098779134295228 | 0 | `e31992c07ac34eebb74f4cc4f8ccbb38` |
| 16.4 | 0 | 2 | 0.0011098779134295228 | -2 | `532a020d217e4965b9acab5ff6e06822` |
| 17.4 | 1 | 2 | 0.0011098779134295228 | 1 | `4d456720d1e9417eae11006dd486cf32` |
| 18.4 | 1 | 2 | 0.0011098779134295228 | 0 | `91a1b017d9c945c08187260406f6d00b` |
| 19.4 | 1 | 2 | 0.0011098779134295228 | 0 | `6d7abd9dfc0b4fb7b8392ffffbacfae9` |
| 20.4 | 1 | 2 | 0.0011098779134295228 | 0 | `15b09f12d2bd4adeb31dfb9bab92f1e9` |
| 21.4 | 1 | 2 | 0.0011098779134295228 | 0 | `79fe3e28ab3a4e09847453b10dc9597b` |
| 22.4 | 1 | 2 | 0.0011098779134295228 | 0 | `e08aa81c130d497fa8f755fd6f4c1fba` |
| 23.4 | 1 | 2 | 0.0011098779134295228 | 0 | `9da9b489ffcb40a0ab8d08d8cf465495` |
| 24.4 | 1 | 2 | 0.0011098779134295228 | 0 | `4f7bd483eddb43b78509f88095f394ee` |
| 25.4 | 1 | 2 | 0.0011098779134295228 | 0 | `d8f2863fdefa45d3841ea5ab9bdaf4b1` |
| 26.4 | 1 | 2 | 0.0011098779134295228 | 0 | `bde92a1f1c9f456e8a16bf73e684c56b` |
| 27.4 | 1 | 2 | 0.0011098779134295228 | 0 | `dc9d7b9330b649d4aba1b6a09aab9d37` |
| 28.4 | 1 | 2 | 0.0011098779134295228 | 0 | `c38821b8387d40089cf3b5211400cf60` |
| 29.6 | 0 | 2 | 0.0011098779134295228 | -1 | `6fec00620db0441ea9bd4c2d1452b030` |
| 30.6 | 1 | 2 | 0.0011098779134295228 | 1 | `f5777f0f78f54954a980aa3df0085a7e` |
| 31.6 | 1 | 2 | 0.0011098779134295228 | 0 | `292930d58a0943e5b10c234db55e5ffe` |
| 32.6 | 1 | 2 | 0.0011098779134295228 | 0 | `e50272c22f484f33a8033247fedcf9e9` |
| 33.6 | 1 | 2 | 0.0011098779134295228 | 0 | `18c989d4480d43ad960974890f124109` |
| 34.6 | 2 | 2 | 0.0011098779134295228 | 1 | `a6be9a23db5240f2b960ac4a4505de64` |
| 35.6 | 2 | 2 | 0.0011098779134295228 | 0 | `e95c8ff58ee54f22b0fcabfcf0d612b9` |
| 36.6 | 2 | 2 | 0.0011098779134295228 | 0 | `c40ed3576bf841cc946834f3ce2f8afa` |
| 37.6 | 2 | 2 | 0.0011098779134295228 | 0 | `a59f012dbc424b1fb395d76eedaed0c4` |
| 38.6 | 2 | 2 | 0.0011098779134295228 | 0 | `30cab9611d5541ce8de8d25a5d5c9232` |
| 39.6 | 2 | 2 | 0.0011098779134295228 | 0 | `ff06a5114de24aa59ff123e34a1cd1d2` |
| 40.6 | 2 | 2 | 0.0011098779134295228 | 0 | `8ce7d85e68644115b3afa2ef44b61ad3` |
| 41.6 | 2 | 2 | 0.0011098779134295228 | 0 | `0f381c3a60fd4e59ac27bcd9ce2f278c` |
| 42.6 | 2 | 2 | 0.0011098779134295228 | 0 | `6efab59e18c8423b90dc3249afb43dbc` |
| 43.6 | 2 | 2 | 0.0011098779134295228 | 0 | `59ce3a7168d24bbaa2da68347fa37bcc` |
| 44.6 | 0 | 2 | 0.0011098779134295228 | -2 | `c2977b85ad01483da5705b8bf65ce845` |
| 45.6 | 1 | 2 | 0.0011098779134295228 | 1 | `929acffdbddf40ab83d3ea2e0abe2605` |
| 46.6 | 1 | 2 | 0.0011098779134295228 | 0 | `0d005fb404464eff8c15de3ce504b6aa` |
| 47.6 | 1 | 2 | 0.0011098779134295228 | 0 | `53586ebcf8eb41c6b26dbaf9e4b5fdba` |
| 48.6 | 1 | 2 | 0.0011098779134295228 | 0 | `7f76593450b04f9385d9f947b4944845` |
| 49.6 | 1 | 2 | 0.0011098779134295228 | 0 | `683ebd186ffc4ad59e8360cdb0981cde` |
| 50.6 | 1 | 2 | 0.0011098779134295228 | 0 | `48873cc1483b4772a753d968efe816e7` |
| 51.6 | 1 | 2 | 0.0011098779134295228 | 0 | `53b25499bc2e4f0f8007a4e703d0d3ae` |
| 52.6 | 1 | 2 | 0.0011098779134295228 | 0 | `a6992d031ae14b298d61c8498a3c3f09` |
| 53.6 | 1 | 2 | 0.0011098779134295228 | 0 | `af105adf10974a1c84cc4d1a3feb9ef0` |
| 54.6 | 1 | 2 | 0.0011098779134295228 | 0 | `8c8e665e203d4b489cc403e0f30eef16` |
| 55.6 | 1 | 2 | 0.0011098779134295228 | 0 | `1c3772f590ff4519bd59e6acde164885` |
| 56.8 | 0 | 2 | 0.0011098779134295228 | -1 | `999130bd64bc42b09734e876c4af9ea6` |
| 57.8 | 0 | 2 | 0.0011098779134295228 | 0 | `6d29f1a5979549d9b0c7486d11b68340` |
| 58.8 | 1 | 2 | 0.0011098779134295228 | 1 | `13d26f258f004eabb71ca214faae976b` |
| 59.8 | 1 | 2 | 0.0011098779134295228 | 0 | `8940b0ee7b064f48b41c964a5bd71b6c` |
| 60.0 | 1 | 2 | 0.0011098779134295228 | 0 | `c92bf9b17c234613ac3aa6ac8eb09634` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 6daaf48599fb4d11a6b7e521a2ab37d1, e119d948b78b433c9c73d586eb6aee33, 021639e2a8fd4d31950ce59451330aa2, 791d30553510417ea5b283de6735cd58 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | ff329a252c8648219109b6d23b16b026, edeef8d01971490e9db273ddec0c45c6, f04dae6d229440cc8aadce7b84212d0a, a99e44e592a94629810f1a66cc7ce5b6, 7fe96bae53934d469311ed89b993fd6b, 477c9e0fd93b4369b706a13aaab0e5f9, 27e780cf660d4a53bdbfbbecc15bf15c, 861246adaed149e6b69f411fa0ff18a0, 6f855bec216d4522b02a4f151c1f445e |
| repeated_stagnation | ineffective | 0.9 | cb33b796c8dd4b0685cb718b952e6f09, 8f765ddd3def4810b912ec5c471ffb8a, 3f97aa6cfd564c6fbe8d3367554a9158, 980412e9f6574508ba5930178f8e92ac, cdcb4c0dd5334501a0d40ecba0abc443 / action:88dec47c43791522 | b780a553352d497ab0bf19b605d6ef33, f12f30a80b3a425c98bd3353837daad5, 0608b3507d4e449a98bf573c4c594e09, a0b3ba04d32b4930a6f889c1c117d9da, e5e336d6296f423b9ec2de523c2b9972, 67aa11e94dc646f681727be54cacaa8e, 3f305bcdb8c84f2796a8a61ad12e4ccc, 936e3c41daf04c4d977b0b220c85b636, c6a5e557a27c4c7b87c66d62acb50216 |
| repeated_stagnation | ineffective | 0.9 | cb33b796c8dd4b0685cb718b952e6f09, 8f765ddd3def4810b912ec5c471ffb8a, 3f97aa6cfd564c6fbe8d3367554a9158, 980412e9f6574508ba5930178f8e92ac, cdcb4c0dd5334501a0d40ecba0abc443 / action:88dec47c43791522 | 3ac92e32e9d441daa1c707f7ff2f182c, f12f30a80b3a425c98bd3353837daad5, 0608b3507d4e449a98bf573c4c594e09, a0b3ba04d32b4930a6f889c1c117d9da, e5e336d6296f423b9ec2de523c2b9972, 67aa11e94dc646f681727be54cacaa8e, 3f305bcdb8c84f2796a8a61ad12e4ccc, 936e3c41daf04c4d977b0b220c85b636, c6a5e557a27c4c7b87c66d62acb50216 |
| repeated_stagnation | ineffective | 0.9 | cdcb4c0dd5334501a0d40ecba0abc443, 99127b781b254247b5d01a39956376d9, f0bedf4081e7416ea8f7688fcaa1258a, b41e9640532b4eb699b02474f35b5f00, d7497b384bf049c28df04fc17d80debc / action:88dec47c43791522, action:79f5e0b637a7b713 | 7867399885b84922975c8e34b152d0b5, a07cbfbd5fc64a5d84701a1de6f940fe, a42dd7ca62e34e8ca1b04bb873f5f2f6, 57fc71813f9e4c79aae2a6884452b377, 3df2a6b58e75414eb497ace344282c45, 75596c10ec074a2f9559ae40e82a0341, 0299c12efd8744319bbb6991ac2e78ba, 5666e96b40784818b98adce5d6b5c0e9, 139370a770a2481c8f2070add6170cb6 |
| repeated_stagnation | ineffective | 0.9 | cdcb4c0dd5334501a0d40ecba0abc443, 99127b781b254247b5d01a39956376d9, f0bedf4081e7416ea8f7688fcaa1258a, b41e9640532b4eb699b02474f35b5f00, d7497b384bf049c28df04fc17d80debc / action:88dec47c43791522, action:79f5e0b637a7b713 | 96668574bcfb494ab3cb73bc7377d6f1, a07cbfbd5fc64a5d84701a1de6f940fe, a42dd7ca62e34e8ca1b04bb873f5f2f6, 57fc71813f9e4c79aae2a6884452b377, 3df2a6b58e75414eb497ace344282c45, 75596c10ec074a2f9559ae40e82a0341, 0299c12efd8744319bbb6991ac2e78ba, 5666e96b40784818b98adce5d6b5c0e9, 139370a770a2481c8f2070add6170cb6 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `3e01ebae5b294f76808eaf75b0bf2175` / `gga-1:blarglike:372` | 2f758d0a3b45474ab3bda115b96843e8, dc162f62ca2a45149f5c691843bcaaee |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `bfb34aa893714b7d9753fb133d298851` / `gga-1:blarglike:392` | c16b86f1ed474e0e9c084aa97fd10401, 2dfa8d4df10d44c190cf2c2d314ced8c |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `40270e88f42e4258b81112b0af7761cc` / `gga-1:blarglike:412` | 34464a47f0454f94a3384efd687ffc85, 6fe97728f3dd407292adc49b92939ea3 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `a47b90f5d10d454a9fe78939451817da` / `gga-1:blarglike:456` | a4a6502545a84c3fac3e54db3d80b1cc, e3dd9436b0b74326a90b2838f997636c |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| learning_failures | 180 | trace_explicit_signal | 70210007a6f349e6920f8fef1bac19a1, fae6a6c065ae40eeb1a0dcf69ea0377b, 35bb27278bba4b12a3d387891e7031b6, b3fb04321d2e47acaa8a285657da3c5f, f18126ff538248df94dcb4a636ed9052, eb004d01063f45c09b5ae21a62b62f8f, 44d7f7364eb940f4aa2309575968f4a0, b0d218f4c62d4095b6d899f5aa44411a |
| stale_guidance | 1 | trace_explicit_signal | b8b916170543455cae8987c2945f501a |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=295
- **Tactical LLM:** insufficient_outcome_evidence=288
- **Strategic LLM:** insufficient_outcome_evidence=5

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 8 | 8 | 6 | objective_model_unavailable=1, another_strategic_request_selected=2, registered_indicators_healthy=1 | 225 / 334 | 137 | 71 / 0 | 14 | 42 | 0 / 180 | 0 | action_trial_or_execution_attribution | no_compatible_confirmed_baseline=17, lifecycle_epoch_or_applicability_changed=28, lifecycle_state_not_applicable:success=98, lifecycle_epoch_changed=14, lifecycle_state_not_applicable:uncertain=226, extraction unavailable or outside expected range=218, change_met_confidence_or_repeat_threshold=71, unchanged_within_tolerance=137, reward_has_no_action_execution_or_trial_link=1 | cfa19a852c0546dfac7efe72df23a335, 623e81b3980d4ceca658bb5e28523766, 13acbb9ce4fb46bf9cd204cab036a4e0, 05a1149695fa45d7a84229951edc7090, 6643a20d4a1c4fe7bdf785533951d5c9, 0cf184ae7e1043ce83aa37d75be4eaf2, 33155255f1d342b1bb7ccd2e2decede2, e88daceab8cc4d39a8a8dbe7a8a9a8ee |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 185 | 6 | 80 | available (115) | no_positive_active_gameplay_evidence=110, two_frame_activity_or_title_transition_confirmation_not_reached=110, no_confirmed_post_dispatch_gameplay_input_interval=107, feature_frame_not_fresh_valid_or_same_episode_scene=85, current_terminal_loading_or_overlay_evidence_blocks_active=17 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 10 | 2 | 2 | 2 | 0 | 3 / 44 | 18 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=13; assessment_returned_unclear=2; confirmed_execution_not_linked_to_decision=4; not_sampled_within_assessment_budget=26.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0559_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 83c44ea5652a4330a2ec949ed2242d60
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 30fdc7668e3b4a93bef63807d54a31f7, de10805cc99a46e19821f4e08b51662e, e471ecd40d784d74b4501a45a63d3f64, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: af7444b8ba9e4c93861d17011a068f08
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 56.0s; refs: cfa19a852c0546dfac7efe72df23a335, 13acbb9ce4fb46bf9cd204cab036a4e0, 33155255f1d342b1bb7ccd2e2decede2, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 58d943f70855444699f54129c9a4b882
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: e4c4e35ee8a64f5faf430cd20d860f2f
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: a3b32748b82c41a18629bb7cb6685d83
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ec4329aa031b4caaa58a33df39034788
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 4c9bc9d913b045b1b0807709ee58d4a4, 024448bd93ef45f9acefcce5ba880e49, 7c65fc7df67447fe9383e52a1905793a, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 127c8ff333d0433eb3d0346e6a72e12f, 7fdc09ea12e148c7abcd05f315ce537a, 732666a970294d6a810137c25e66a84e, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b87306155d5541febdc4ca8ce06f3631
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8d9bdd7f5f9541a98a28b117d8cf6856
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: d12a51053cfc465ea929aa6527c23d06
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 9752f238ac22498581fae9aa3d9c2028
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: ca923c5a3dcd4e42ab760f373882b236
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: eaf7f4ff969c42d99be88d9a72bceb45
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: dee4c8ed06f94a1d9282799c67b5b019
- **1.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:24; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: cf910fd7a03c476db52eb5d13c12c305
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: a69582a2205f4031bba5cfbea745cd50
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: d130a7d1e2614c1ebd96084cf15803ff
- **1.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: f45c75da29a347c7b49625183f388c5c
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 861650f6279e489aae95a70841039cdf
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 92dbc29472d24f3ab7cf5575d6238d95, a87016602fb94c15a00aec945ba874ba
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 226f6991b5c54a7894e80301dd587156
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f35590ebcabd46d4b039ac26d7aa10ad
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 4e80e4df95ef4c49aba4aacd0fd11569
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 6d1dd6a6155d46cbbed0a9a894595140
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.16, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.16; entities=[]; refs: 7c79a6dbc4934bd982b7f0c0c9a348f9
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: b584a8379b9c412ab9ecf5bd744168c1, 73ee581a1b7f49caaf2f42343f031e15
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: f04dae6d229440cc8aadce7b84212d0a
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 12 times through 4.4s; refs: 58709f363f954ded9462e23de15c2d6d, 84871cbb14df46a983fbbf9adcb2ffc9, 1533f29a34d94fde9a29c92dad8073d8, +9 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: aad789887a1f4b22beda2b22ead21531, 9d1be631403f4a5b8e30c50d8ada7fa4
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 4fb0608611664e498f078c45b493a0c4
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.16, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.16; entities=[]; refs: 8a327843199b4eaebc2297af09e2ba1f
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: cd9f95b071de4035b79c04f8f97c474f
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 0b94349277704d279542d03729597a10
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.16, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.16; entities=[]; refs: 868c33b923824f278f2e27d248a5d956
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: f5d9fd2bc5b54048845aa920eff2e029, 8a8feeb393584385904b6905430332b2
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 4a3fad6c4be940d2bb1d7c7f2107b16b
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: c1df99a7e6044ace911c613e6f1a4887, 6e58b8a536014489a2e025b3fdd4b921
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 9aa82c5a2c6c4534a3c7cb5b7785bbb3
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: 1413c60327554bd198f631dbfcd21d08
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: f145e90ee88447b3b11ab8d82b93146f
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: bc4c1319995a4ef2a6ba1d932e09395e
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: af2809aab07b4a118e5a034e091b9344
- **3.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:60; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.2s; refs: 66a2a2bd740e415d9965c7aee459dc3f, 12618b84637744e198651f27d3511328
- **3.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:60; expected_effect="produce the documented effect of ArrowRight"; refs: dcdfef58ce8046b9b957929b7a224e8b
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 8.2s; refs: 9728eb5035b544cab8e39dddf08eee34, d3663bba7fe14a35addcc2a35a260dc4, 9ac55ecbc57546ea9669687fe9e70da1, +24 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: b321afa96f824f7585225c31b8259b2a
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: a2331dd1773f46c1bcdd29f907d322ec
- **3.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 157e922edd124106b40fd52e6cecfd88
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 66f8b5286a0e419593f3580cb8dd4b64
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.37, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.37; entities=[]; refs: 783d62d60aa54e69984c61d1114c0675
- **3.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:68; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 25 times through 8.2s; refs: 5bf41b5cd2e843e199ce3e25b2a11b16, 8514bd20aedf46d6931ff59de54baeff, ce106fe6324940c8a45c16e3a0e338e4, +22 trace refs
- **3.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:68; expected_effect="produce the documented effect of ArrowUp"; repeated 12 times through 7.8s; refs: 472085cec74e46b2b94a59a357c2b3b9, 8d954f0a3b9c4bcc80ded5e9c731cd1b, cd0445ae6b7a4865b8c8553e0b21ae36, +9 trace refs
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 34e905fa52e84fd58fc08c5eb05993d5
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.37, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.37; entities=[]; refs: 085986c60ba841c29dc202a15f98543a
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: ef38e3fc8b5944e9a4d7755d2a26863b
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.52; entities=[]; refs: 37a36a85f128476e978a94e5efbf88d2
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 67b3adb83beb4ed389ddbb672f264b52
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.52, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.52; entities=[]; refs: 40ead3d2c62841a2ba4183a79e90b17d
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: e2df5a84de534cd0a5889ab159d1ccba
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.52; entities=[]; refs: 27cb8285a04645ac84e6467a7f89679b
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: c69a1a3ee55c45aabf52adeb512cea5e
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.52; entities=[]; refs: 896a6bb1993543f8a9c0df148934cad8
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: ec14b80c35c64c96acfa2f464ad1e8b9
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.52; entities=[]; refs: fdd1c8299c2941a186155a34ab007d0e
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 3527d72ad9354d18b7a01e7548b2e4e5
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 5a6265d1832246be8db7cf0c96bf5412
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.52; entities=[]; refs: 175b04a80c244babbc19926e43b9a7cb
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 0a5a80d77197434c933d0ad049377ac5
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.52; entities=[]; refs: 1befb8cf507540629b4fe02a79d9c051
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 1df54e6092494ad9ac28507602b1bd50
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.52; entities=[]; refs: 84e12f74eb6043bdb67207299c2eb1fa
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 4c3265cda0d44e9988300351e5c9ca09
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.52; entities=[]; refs: 6633f6848305452ca8c58c9ba34717d9
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: edbbd4920e8a4787be107f13274f83d4
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 761f465ab22947819f3d479fac955353
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 99352a055114495888629da3b68af84a
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 49d8656c4d894159a80c74a9d044c4d6
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 992218d5f77743dd927685a396ffc6f9
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 52bf3e2a7caa459c8c9e8102979a9801
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 9becfcb7f1074c6b8bbb9b07ce2db395
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 478411607e98438e9b046df1f7be40df
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 965ecf6bd4f94e54aad640f1953761b6
- **6.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e03f8253803b4009b1b744948b4a4842
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 7eea522615734805a0b120c14784c443
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: db357409ec7e4dac86406c0a06f28696
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 90670fdb79e541b5a59827a16d0a3957
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 16e65537d4bf459eb20cae99f3e6f4a5
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f99e7674fbf1414e81da0c9ec8ba310d
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 6ce6b86bf9cd4d4289269611a5a727ea
- **7.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:152; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3e86e2b04b6b4565bc8217c552ac38d5
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: ddefc3a5c47a447bb9637ff48d01ebb5
- **8.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:160; expected_effect="produce the documented effect of ArrowUp"; refs: e1ea6eaa345f4224a77e0f00ea49b874
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: d5cdd2e3dbd54c0bbdbad6a21b9b91fd
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ea0276ba34a44ac5b494eb9d9a1964dc
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.0s; refs: de3631bced4a40b49432892060689a66, 586b75ced61a4342aa30f3c3462ef157
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 1574360dfa5b4650b6840a2abd010024
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9c567f5885984a3ab2e9ef5ea0706c19
- **8.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 36 times through 15.4s; refs: 0dd9a4a550144db192ab6be80a79e5a1, 3d88525cd539470aaad5a20e50dce16f, 047dc98dae58454fbd6695729eb36963, +33 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: 3ee2c79fd7a3496f9af4bd9262068d89
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 36 times through 15.4s; refs: 6734bc50de494ca786c566763bed041f, d7b20e18ed06404c9904ead86476277e, 679efaa0512a4f398a2917bfaab78820, +33 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 0cde9f75b3324dac9c614ccc119a2998
- **8.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: a46afd88f13a4e4f814d389b2e9b6111
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: b5f66c084c8a497baec2f2e4ea4b4c3d
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a61ef6929ec646148939bc5ef4b5fa7a
- **8.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:176; expected_effect="produce the documented effect of ArrowDown"; repeated 17 times through 15.2s; refs: 4e8cc81beac94f73970f53162b95bc00, 582ce9f4521f434e85b9288e148d2dff, 6add66006d93487e8cf600737b3f5719, +14 trace refs
- **8.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:176; refs: 020a16c4fc8e4c6e86ef5d7095dfb4c5
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c96ece97dc164e09b65557ac7f4728ac
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: ae1e026b8d8845538c6f256d07d77e16
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 730c11d6651f4b83b77703dfcbdf551a
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: d13f2f8b190641abab1e908b0cf3c527
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 557ade754994484c9e2e6e502898016f
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: c390ac1a45194b52a97835529c3efb85
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e0ed874865f54ce0a6f207f53b2cc24b
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 6c2a58989357408b8464c5afa1054eb2
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: ce6373a198f84088aa8d07c28ddc34af
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: e5077657c7c0496ab77e13587b07d069
- **10.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:204; refs: a8b6c30fc2484a6bbbb9ecaf256e8161
- **10.34s | G1/G3** Objective refined: {'primary': {'text': 'Gather nutrients from flowers and batteries while traversing the dungeon, then descend the stairs before battery runs out; score is floor number multiplied by; obs=gga-1:blarglike:8; reason="The documented dungeon objective remains the primary goal; the current screenshot shows the run has not begun, making s; refs: 99f17bb665a3481fabff50dc90691d0d
- **10.34s | G1** Objective validated: Gather nutrients from flowers and batteries while traversing the dungeon, then descend the stairs before battery runs out; score is floor number multiplied by nutrients gathered.; obs=gga-1:blarglike:8; refs: 7575fbcd2bc24548989a8ced51334436
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: de20c74fe9104991a1fac3cc08386dc9
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 0279e49a5e3c47c4af1a906c5499afa1
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fe317861e2a243889824d9a8ce9003c1
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 641ab6ddb9d449de8bd50e81db777f46
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 72a14b6c0ce440c68d4d9dbce372249d
- **10.87s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 256 times through 80.67075982003007s; refs: 6f16c52b5079433aa8e13aca40c5f119, d413ddaa1bd54c4f8a3ef3d62aca1b59, 68715ce6dbae4bae9f32745e6183d2fe, +253 trace refs
- **11.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:220; refs: 9d43f91dcefe47048dfb041729983c85
- **11.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f6b890bd877a4929a9eaf7f66715a005
- **11.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:224; refs: 9232bf4e94474b47a35d69c1bc4ba732
- **11.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c5e820fef04c42019463c6132c41d9f0
- **11.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:228; refs: f9a6f36978db4f368723470c9411d37c
- **11.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:232; refs: 29d95c36967748a38ef290d8b69ffd85
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2d34f96443134d38872c8685d313b761
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 5047e510fbb04278bb795e8c9d042bc4
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: c61b3ed5e68947b6bba4b43051bc67d4
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a125b2ba31814cc5ba17e0c2e1076148
- **12.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:244; refs: 236f7c62b8344593828e12b011de057c
- **12.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:248; refs: c9d0830fc98d46bb8c77f8ebfacb8aa9
- **12.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:252; refs: 167015008d174694b9d2676340dcb9c7
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: e691b0dd8a304a228d3e93b76f868bdc
- **13.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:260; refs: 15cd17ba490c44e1b65a11227ae7cf78
- **13.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 728c936542c14604b41a31990d134b47
- **13.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:264; refs: 47bc7588cca44eb0bae844f872501a82
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 1fcffe38666e4cc2a251fd56481b744e
- **13.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:272; refs: f7e81e4295ee4d56bd057061c48d7d91
- **13.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1872922b5f474434b17e02b74176ccd1
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 2c04ea8225d8443ca11971671fec1eb4
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 500bbc3fc2d44f83b692d9b0297af446
- **14.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:280; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d0e74b484f1248719d003b41fb27e2e3
- **14.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:284; refs: 4cff23ddb3164db0ba971122f240dbb5
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 457d1acadc334e76a01baa2f4ac0ca49
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: 7e9b7068af5f4b8b88e4da404c5612ab
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 76296772634a416fb674ebfa9ffef8b5
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: ff6c77d107314c55a4609f4781a18a7c
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: faf3e658eb114d62bdb036ff0141546b
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 2040eb07ea304af88e3a8217d7d2fff0
- **15.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:300; refs: dbdb923c8e9049caa88da9a6c2072e9c
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9d60da8977f849e095b6c6655e39aa35
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 593a10278d4a47c291b3221c2eed8801
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9b607f788c404218942699ca5cf5da07
- **15.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:308; refs: 20786af4d32e42399036d7f15cf2922c
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 1fc7a71de47e4beba8ef2a6d7ee3208e
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a4314f3f9f6f4c0daf12e8605c6c7e8b
- **15.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:312; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 15 times through 18.4s; refs: 1c5c8ed634f544a0afbdf148ab929702, ae0262227b0e427b8c0c9c6073f082a8, 87c6e1e25f0d4ba38d8ec62069876e90, +12 trace refs
- **15.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:312; expected_effect="produce the documented effect of ArrowDown"; refs: efee171a0a3a40a9b90a99a467bb0417
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:312; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: e999e7e5e393472d90fe5c14697aff0c
- **15.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:312; refs: dab4ed8eedd84017bccfaa22bff568e5
- **15.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 8040c150af974f70a4e1497fd4f39c74
- **15.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:316; state="success"; refs: cdb974d714294aaaba3d68a82e80208b
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 8a458265114e451dbced212629ce1c60
- **15.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:316; refs: 5c924b9b0c7a439294dccf5f7154840d
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 675c03a7f17f478eaac07666c7cbc7a0
- **16.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: dd760f4f3fd143248311c35bd72e98e9
- **16.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:320; expected_effect="produce the documented effect of ArrowRight"; refs: 3a70d693c03c4e1dafb84209b8d6e312
- **16.00s | G2** Lifecycle success; obs=gga-1:blarglike:320; state="success"; refs: d7f54467e7f94985bb769d18b6d08d1f
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:320; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 16.8s; refs: e5d9c8679689476596d46a88a3716b0b, fe142f0c8df4485cb25aa44119c0249b, 36e98e2e7dbe41008d1ad3016fa827cb, +2 trace refs
- **16.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:320; refs: 906b86550ed84bc2a2b7389f1f994075
- **16.20s | G2** Lifecycle success; obs=gga-1:blarglike:324; state="success"; refs: 8e35130600ff4403aeab9efe4efa951b
- **16.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:324; refs: 58127781cb5c482bab21de8e458b631b
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d898d73e5bff4b2b85315fc808ebd679
- **16.40s | G2** Lifecycle success; obs=gga-1:blarglike:328; state="success"; refs: b7562f23dc9c417090ab746f11e2e0a8
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 5b6eb8156651420ba6451770d239550c
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c0bfd18ff36d466d9c0722aa306c1d06
- **16.60s | G2** Lifecycle success; obs=gga-1:blarglike:332; state="success"; repeated 2 times through 16.8s; refs: 5db1c47666e24aaebd3c4fbffae499bd, 7b2c974a1da647fdb8848fe89db66d15
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 4fd1d75b1ce54a9c9b13f4e9516b7178
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: faa665e60fb64ef8a447d7d3e6d14dda
- **16.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:336; expected_effect="produce the documented effect of ArrowRight"; refs: 1096aa3384b240019a0caf50fc308a9d
- **16.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:336; refs: 23bfb974f3d24f6e9b525040936e822c
- **16.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b41d53102ab943eaac7442dad5b4bca3
- **17.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:340; state="uncertain"; refs: 18164ef5d1ba487b90b43fd4d7a45a71
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:340; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 22.4s; refs: 3d58c5296b3f499caa978c44f57c2238, f44321b780ae45cba4c0dd9b0db72f29, 1a8ff4bb1ee942b3a0ba81e0221b251d, +25 trace refs
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 69cd022a3be74af6b5951811573a955d
- **17.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5a2f25732651490884006618f349b2e0
- **17.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 7d2f46cd5c8740138d70fc671384e8d1
- **17.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:344; state="uncertain"; refs: 1c471a4b78d448e8a11257fc4fed32ed
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 5374dce4c1dd45f8bae484dfc42d8daa
- **17.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 57bb355af3454f419da460f9022f502b
- **17.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:348; expected_effect="produce the documented effect of ArrowRight"; repeated 13 times through 22.2s; refs: 7fe96bae53934d469311ed89b993fd6b, 27e780cf660d4a53bdbfbbecc15bf15c, 6f855bec216d4522b02a4f151c1f445e, +10 trace refs
- **17.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:348; state="uncertain"; refs: ec98e1ca87e2470bb793bed6753a54c8
- **17.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:348; refs: 02978525d8c247ddafd487cf029c6dad
- **17.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:348; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cf25ca508b1d4ead8e0abdcf05e4c9a8
- **17.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:352; state="uncertain"; refs: 82da60e70d804e27b9920092af6b8df8
- **17.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:352; refs: 258ca49ec41242bfb2af2e4247fd4777
- **17.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:352; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 6366efdb55d6452dbed353f8cf4e4c1e
- **17.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:356; state="uncertain"; refs: 980b759c588e4d6a9682d4b4fc54b4ee
- **17.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:356; refs: 13f6bb931dea48cfa53624cb154256b5
- **17.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:356; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: e6e4c755538540e2a712244113205177
- **18.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:360; state="uncertain"; refs: 49207940874a4c0f92be485403c91aec
- **18.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:360; refs: 66b63ea045ed4f8fa4b75b6dc469f409
- **18.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3489eb04857d4a39b76d12f21bc73ee1
- **18.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:364; state="uncertain"; repeated 11 times through 20.2s; refs: 8bcb137df9e2424aaa463fa597e4df04, 400769a2cd654108af7a76196d34eafd, 05ae3d05c76a458e9342d59735c45086, +8 trace refs
- **18.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:364; refs: 43da2ce61cb8482b8a42426a78b1f0f5
- **18.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4923, identity=0.69, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:364; player_track_id="cpu-provisional:gga-1:blarglike:4923"; player_identity_confidence=0.69; entities=[]; refs: dd075cb05975403ba0376fd13e60f081
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 407c46d5cbf7447ea4e09789661071b4
- **18.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4923, identity=0.69, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:368; player_track_id="cpu-provisional:gga-1:blarglike:4923"; player_identity_confidence=0.69; entities=[]; refs: a7a4a2dd3eba47a2bcc0e2db69aa43db
- **18.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:372; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 18.8s; refs: e0266f2de49446129232fa47c8d7c6cb, afd50bb84cae4aa1ac731b0474b5f8db
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: b1e2e3c413f54ff0b40bc5feb8fdb94a
- **18.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4923, identity=0.69, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_track_id="cpu-provisional:gga-1:blarglike:4923"; player_identity_confidence=0.69; entities=[]; refs: ef21cb449f8a43bda642abcec7468f84
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 196fb550b9ca46178edb201f595a812b
- **18.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4923, identity=0.69, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_track_id="cpu-provisional:gga-1:blarglike:4923"; player_identity_confidence=0.69; entities=[]; refs: 883355bc44a64a9fba17a2a22eb15517
- **19.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:380; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 20.4s; refs: f4e9a95e5ddf494b8a30aeabe0644f20, a492337136ce4d398a3b9ae016fdee1d, 4385b68b64fb4232a035593d5d0b111b, +5 trace refs
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 9fb5d6e2d61a465587586d97f0791d94
- **19.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4923, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_track_id="cpu-provisional:gga-1:blarglike:4923"; player_identity_confidence=0.67; entities=[]; refs: 002ebbd830ae4c7a8775fc51c8b5d51c
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: aa5fb88ea2f94d9da7fe1e6182a3b943
- **19.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4923, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:384; player_track_id="cpu-provisional:gga-1:blarglike:4923"; player_identity_confidence=0.67; entities=[]; refs: aa6d7916e1a74cb58ef82ac0c60ea749
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: f3396140c4024f19a2bcfdb415f5737f
- **19.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4923, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_track_id="cpu-provisional:gga-1:blarglike:4923"; player_identity_confidence=0.67; entities=[]; refs: ee99cba9387146aa99e35605da361545
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: df2694ecd25a4fed8b01c6f89a5090fa
- **19.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4923, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:392; player_track_id="cpu-provisional:gga-1:blarglike:4923"; player_identity_confidence=0.67; entities=[]; refs: a0afe7e5f7ca42edbfb11677a0fd363c
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 350edf47b1f94718abf8457e786ae9c0
- **19.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4923, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:396; player_track_id="cpu-provisional:gga-1:blarglike:4923"; player_identity_confidence=0.67; entities=[]; refs: 21ef3da3a04a4b168696b5caf2d69e5e
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 3a726c31948f4075940b78188eba489d
- **20.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4923, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:400; player_track_id="cpu-provisional:gga-1:blarglike:4923"; player_identity_confidence=0.67; entities=[]; refs: b24cb304931e49998f8cc7df4de14397
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: 6a8140a6e1194a20a69cc7dfc56befac
- **20.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:408; state="active"; refs: 67a3b4803da049e9b9f91e0858e8ac98
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 13428662cc064f7494f93c48006d7aab
- **20.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:412; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 20.8s; refs: fe8d078d333c429db9856c1e3c55429c, e826ca48841a4456bbc52faf808ed5ab
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 27982a98bd96423696d4e0eca183fcb8
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9a5db1b0960342fab2e2df36519e16dd
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 7feb6d53ae2145bb94d8747407eb88ea
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aac68a33e322464884e349184b7a3f19
- **21.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:420; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 22.4s; refs: 11c27185dea3423e9bf5270cd997da76, bc5ee10f686c40ec8cc7baa5ac05c69e, 0e0f28449f9841db8e7bf7cde8f2d823, +5 trace refs
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: e5369e63b97c47d794b8b766dc11b71d
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8b558a22f8ae473e952adf4847ff6cca
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: a3c9c000061042629b36ee960516967f
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 79627ec778164836994bdb46d18d536c
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 001884d242c547c9946eaaad4af0c284
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 6812adc86b2948b38504356c1c908d6a
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0f0bb826f7d04c10b9ea15d1d7bff362
- **21.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:436; refs: c74b681b4bd6428eba79a45eade09a4a
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: d58a88c6b8164e3a94bbbcb31a3ca621
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: b7ff287928d84ebebd00737dafeefbd7
- **22.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:448; repeated 2 times through 24.2s; refs: ae4cebed5f624e99822df660c4ec3741, 1eeb6511b1db4b6ab23ee5925a761b85
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: a120cdb9c2ca40f7bda0c7d53d36e1f6
- **22.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:452; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 50 times through 32.6s; refs: f84c2545460841fda278079a804f8dd7, b08dea58906e482180628ada9f579be1, aafa3d0892dc4439bf0e117015223d99, +47 trace refs
- **22.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:452; expected_effect="produce the documented effect of ArrowRight"; refs: c6aa5ee9e1c64b45a3a10fbaea2a8f51
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:452; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 30 times through 28.4s; refs: 1d99831393894599b0f59dd55682cf55, 8d5f4064773e4c11bd3ac59593a7f99b, 2e41391510654212972c06400a385a0c, +27 trace refs
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: 13c857de3f7745abb01c6132554a6de4
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 23ad03dcbb3f4ed1a37acdb69f145347
- **22.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 2ed3250b745a4b0a935c4327d2632f84
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: 2d7c532285ea4be9be610a541ebfed07
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a5abdec926d4433c93ae91465a615ed3
- **23.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:460; expected_effect="produce the documented effect of ArrowLeft"; refs: f018b703b9704372a0f570619e325842
- **23.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:460; refs: f18e06597a004af190e064e0cb494038
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5c5715704e424f189213dadea32e9fa8
- **23.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:464; refs: 3abbc81ee145418ca6f724ebc8bc3bd0
- **23.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:468; expected_effect="produce the documented effect of ArrowLeft"; repeated 13 times through 28.2s; refs: 2a469c1f69f746ceb2fff228095b3984, e0bf3d0192d84438bc1f30d4026fc80d, 288be68a412242f4a6bfda8f107cac20, +10 trace refs
- **23.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:468; refs: 2f5ea0eaa8e74bcb9a10983ec1173e26
- **23.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:472; refs: 318fed86dc4d440996500685a554cbd3
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1b8202c773be4c5088fba6e71133dc78
- **23.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:476; refs: dff1d8b7478d4308a3b1382104d7eef2
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d8e270a724cd4abb91d945cb1d96501d
- **24.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:480; refs: 99c8f92888d44ab09c6cd6e2d47aae9e
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0706b68ff4d44f17ac761a13d00d38a7
- **24.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:484; refs: d7e4496f6ec4407c9d3375505002c308
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d6200bfb8c274f66946073ed437fb5a2
- **24.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:488; refs: ab40f3a03fa249d8ac909347add0cfce
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e3c61dabe2754b2e9299ca36ccbf46af
- **24.46s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:372; repeated 54 times through 79.30271498602815s; refs: fb7b2b7ee3ca4611a00d622a046e63af, 0ded913333bb4f4da3771102be4eb557, 73a28f07dae94c838b3edb07c0f878b1, +51 trace refs
- **24.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:492; refs: 76c920c8032d4a4ba7bf258fcf819a5f
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1a5155816b9e40d9bca79a99a4e5a494
- **24.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:496; refs: 882ed0d4033a4e84b4965f2c9b04fbe2
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ea890e68da7d41e4a71bdc8cf8a4a3dc
- **25.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:500; refs: 79f10dc78c744034ae2b34d276ba8bf1
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0cd6f404ea134495a67a63c61111d00d
- **25.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:504; refs: 54c93b8451c1465d8d25b62d5f0fd391
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 65cd1d22947143a1b9d757c9efe07056
- **25.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:508; refs: 83115bd0477b4ee1afd8acd6b7b7ff50
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2ea505251ff84467ba7e776709c1105b
- **25.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:512; refs: 949a6733515349c9b20f552f9ae5d081
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7d21d28e1f8c4470bcfe8898f8aa0c29
- **25.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:516; refs: ea6eb22b789b436ca14950e6dc30b933
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9dd84427650144bea46b6203e333fcf2
- **26.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:520; refs: a37dfabdb7924f34b92fe54ded45d237
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1ca3a8115a4442479bf853dc85beaee0
- **26.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:524; refs: b5a516e8258b44559195405428ff2077
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cd26e9596c2d420b824f1c4ae487c735
- **26.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:528; refs: 2622ef31803e4018849d2f8014a95701
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c6a31c83ec3b4508be4e0289cd8f3000
- **26.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:532; refs: e13be433dcbc44cd9e58f9a6dd427a03
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7971e75afcb541f4a71be4ac3d1b1252
- **26.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:536; refs: 41dd5be35e0241698789bb4922fda047
- **27.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:540; refs: 151592ca20f443dabe47befdc30b181f
- **27.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:544; refs: 80a0b00bbe494908ab9dd193edf94476
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: a47b9b5f981e4b338f8ee2eeb4ad6fd0
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 79653a54605e47c197d825fd7a2e2d9a
- **27.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:552; refs: fbe8584974d146b3a2a751c43543fcbf
- **27.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:552; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b642defe4c7e47f49186f1549afebd35
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: 056d3fdca9194728b399530919003c40
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 10f012ce559b4e378a18d3c7a11e8292
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: 8ca6e922e7bf4315a509cffc8c6ab183
- **28.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bf827aef576a4545af64b1dfef64ea1a
- **28.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:564; repeated 2 times through 34.6s; refs: 35b4d4b8704e491c8ce777a0064cbda2, 97992771ce7c4b18ab9d8bcd59a31e44
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: 773e4e7d405a44479f69241c927b7e60
- **28.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:568; expected_effect="produce the documented effect of ArrowLeft"; repeated 22 times through 32.8s; refs: 92de8bfe92e34787979c2896711e5e55, 0da19f4cc9bc49b39a55755badb92d30, cb8d02d8ee42411c9394117e84ae1a10, +19 trace refs
- **28.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:568; refs: d619d8cf3937483ba9e95a5ebd1a5ee1
- **28.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:568; valid=true; value=0.0; refs: e88daceab8cc4d39a8a8dbe7a8a9a8ee
- **28.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:568; valid=true; value=1.0; refs: 009321506db14cb28ee080133dffa207
- **28.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:568; valid=true; value=1.0; refs: 90c9cec3d31d4a9992d496c54a6b1a83
- **28.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:568; valid=true; value=2.0; refs: 9e2c08aa1fe942969a3e350d47a6e797
- **28.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:576; state="success"; refs: db6554d53ab84804b8eb1f06c7f06470
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:576; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 9b6942d8f7434d348071987bc533ec51
- **28.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:576; refs: 0aa3e61a3d114ac283e0dab31d5e6be1
- **28.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:576; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 8bb6ff90adae423283df69d42bb37560
- **29.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 98c87f2d903641c6b525b3f6fe26bc8d
- **29.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:580; reason="lifecycle_epoch_or_applicability_changed"; refs: 7dd8bd16405e453bbcea09939b1fabea
- **29.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:580; reason="lifecycle_epoch_or_applicability_changed"; refs: c8783cd94eb0473a99eed38638bea405
- **29.00s | G5** reward.measurement_skipped: Floor; obs=gga-1:blarglike:580; reason="lifecycle_epoch_or_applicability_changed"; refs: 74626737a7cc4be1832ed16be6561739
- **29.00s | G5** reward.measurement_skipped: Score; obs=gga-1:blarglike:580; reason="lifecycle_epoch_or_applicability_changed"; refs: 2679bbd6ae6643e89647f7d037bed464
- **29.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:580; reason="lifecycle_state_not_applicable:success"; refs: 493b4257dd49469985b8f3595c3fc55d
- **29.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:580; reason="lifecycle_state_not_applicable:success"; refs: ad23e257f4014803941b6c150934ffb2
- **29.00s | G5** reward.measurement_skipped: Floor; obs=gga-1:blarglike:580; reason="lifecycle_state_not_applicable:success"; refs: d63e94ff3ca74b27a483ecdd863866c4
- **29.00s | G5** reward.measurement_skipped: Score; obs=gga-1:blarglike:580; reason="lifecycle_state_not_applicable:success"; refs: e64dbf6d4b4640679d762014005c0df0
- **29.00s | G2** Lifecycle success; obs=gga-1:blarglike:580; state="success"; refs: a16b911f6e684faf95c647c3f23e109c
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:580; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 29.8s; refs: 49d946fea72a4aa49ac4827761528c16, cbf73ddf49424119b10ed2129fe67ed3, b8f3f263c488415f9bdf78d77e05f081, +2 trace refs
- **29.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:580; refs: e6c0f852cc9a44f9a4ce520eacceac8e
- **29.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f84f1fe2fcbd4fa9bc7428747b41b0c1
- **29.20s | G2** Lifecycle success; obs=gga-1:blarglike:584; state="success"; refs: ca9fa5d62229457d9bb23bcdf829c2d7
- **29.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:584; refs: 9b478dd9dcd44256aeedfa11aa25da16
- **29.40s | G2** Lifecycle success; obs=gga-1:blarglike:588; state="success"; refs: 6c267997cf0e419abd468e2f82e7ce83
- **29.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:588; refs: e878d8af29d545309c158e12531686b4
- **29.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e76221a552a54ca29ea02ca48b288693
- **29.60s | G2** Lifecycle success; obs=gga-1:blarglike:592; state="success"; refs: 75bf54881dc5445890ca94215bc61ae0
- **29.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:592; refs: e4aab92f81e44f0a89228b59927de94b
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b7893135e0ba4f14874c93a33790247c
- **29.80s | G2** Lifecycle success; obs=gga-1:blarglike:596; state="success"; refs: 562498135f0a49679f6415d215dcb180
- **29.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:596; refs: ca553fbd34c44a08aa94cd6d4854edfc
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0369c7a2f6fa44fdbf63db27990c57f2
- **30.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:600; state="uncertain"; refs: de046566d30d4772aa37d82a55744a63
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:600; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 14 times through 32.6s; refs: ae1cbab0980d4fef9a5dceb34fa0de3f, 9625001744d94bd2ad7d4fd436e1199f, 7c81d1844c81491891113d4e0a7dd8c4, +11 trace refs
- **30.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:600; refs: 41a18013bf7841958e25dc31e0213cab
- **30.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 19183fedb32b43f890a4d0eac8030815
- **30.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 113993d1853b4fc09aa63277789216bd
- **30.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:604; reason="lifecycle_state_not_applicable:uncertain"; refs: 92ff4e800c704bbfadbc583a0089fba5
- **30.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:604; reason="lifecycle_state_not_applicable:uncertain"; refs: 8dcd37e6d9294cdb9d47fe275a2177e0
- **30.20s | G5** reward.measurement_skipped: Floor; obs=gga-1:blarglike:604; reason="lifecycle_state_not_applicable:uncertain"; refs: 4816b9e1b3b4418ba60e4d7bd9edc5e2
- **30.20s | G5** reward.measurement_skipped: Score; obs=gga-1:blarglike:604; reason="lifecycle_state_not_applicable:uncertain"; refs: d1e294fa84754e40af8f7efcfef17e89
- **30.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:604; state="uncertain"; refs: e251888ccea64befa585e1a59cbd997a
- **30.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:604; refs: 03fd2b3830b24fc4a92b180017a37421
- **30.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b256150445da43ef958f916838e727a1
- **30.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:608; state="uncertain"; refs: 026cbc8ebe6c4b349b1cdd7ed2d28b11
- **30.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:608; refs: 757748134b3342919462a1097edfb05a
- **30.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:608; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 31ad161a61cd470c9a75a2e0abc28484
- **30.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:612; state="uncertain"; refs: 80bb3846b9c347dfa52c2b87d8e038d3
- **30.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:612; refs: 218974ffa9c943a0b266f2ee86014eba
- **30.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:612; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: a5b48a7cb24e4667bb0b57b5111180eb
- **30.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:616; state="uncertain"; refs: 524e3be181ea435181e7ad71be1b6376
- **30.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:616; refs: f069e23bea8249e391470c55ccfc1eb3
- **30.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:616; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: c22c32493c4c46788099d0d7feded1cd
- **31.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:620; state="uncertain"; refs: e55fe9cf8e1f45c4a55328a5f5ece14d
- **31.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:620; refs: 3eae9620963b452da4e049cd85731624
- **31.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:620; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 385585de59cb451d8565d45dd5523c3b
- **31.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:624; state="uncertain"; repeated 17 times through 34.4s; refs: 4cae4b35db294c7c97a5ed1e28edb46d, 5ae388b9991246299cd243e42d6eac75, 60d1cffbd6f94c6ab4bb0d1af0696fbd, +14 trace refs
- **31.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:624; refs: 228dde9b41d74e03aeb19cab1ee927ac
- **31.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:624; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 98d97907af884986b6d4d392fea8628f
- **31.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:628; refs: 6a3396bed1e747618249b0cdd28a28c4
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e2218941f9204e13b7fafb3bef89d78c
- **31.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:632; refs: 0c9e53b869cf491db50a09a96ff4870e
- **31.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:632; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 408cd0ad2205456299c9e1413d6d60db
- **31.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:636; refs: b50c0764e3124fb0871834c9dcbc685e
- **32.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:640; refs: 2f0fcb3baae54483b8ba5f7daa3f460e
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b282fcabb0fe4d0ba2c5d4cb32693698
- **32.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:644; refs: 8ebe2a87deea4291b8f9a7bc04b18836
- **32.20s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: c488b8f00d1349f8a130a56f7fb05a2c
- **32.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:648; refs: ad1c782a5f5b48879d585a27468c0dd1
- **32.40s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 5b7c1396f0b24c4eb195ee7f20379890
- **32.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:652; refs: f411c49366964095898dfbba5acc1c9e
- **32.60s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:652; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 73be1613d43f4b759e2ba1ad28633da5
- **32.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:656; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 11 times through 34.8s; refs: 7a65465962354c3392239cf7c907b8ad, bfcd2172292b41e7b8c2c8fb09d14dee, 6e2890fd33ef45bf983f5b8f202f6e4c, +8 trace refs
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 36.4s; refs: 5944fa1a24ed4f9e80af0155a1511ad5, ee091c21cbc84c118a067a3063e83e41, 28a35d65f6184abbabf6d6f0d3666316, +16 trace refs
- **32.80s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:656; refs: cd1204ce02a9463cad8cd4e844d21ef8
- **32.80s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:656; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 2331e80fdb5b4ac59463f48e066bf8ce
- **33.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: ffd4f6e5ca9b4063adc3f286f7526f9a
- **33.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:660; refs: 9846762215f044d2b046cf5a95cd2ed9
- **33.00s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:660; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: f9c78d7e976343d89c91e77a5fe0b736
- **33.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:664; expected_effect="produce the documented effect of ArrowUp"; repeated 5 times through 34.8s; refs: 1d471892e64c471b9c3c478eb6ff8bb7, c12c29cc1d6949dea0c2630f2c8747b5, e0b9efa7bfe3436d87c78e6791f6516e, +2 trace refs
- **33.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:664; refs: ce7e58a337bf40ac9ad71df98b6b9017
- **33.20s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.91, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:664; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 9f3a1760db4f4cd0ac2bb3eb7d2e2ef4
- **33.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:668; refs: 51c23c1a8b6e483daf6fc245cd979c7d
- **33.40s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.91, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:668; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: eb534006ea6f431baee9773b377df7d5
- **33.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:672; refs: 5d46a938a68e4303aa0a190c2c91224a
- **33.60s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.91, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:672; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: f40c8a2127634b038bebb3c8f9a74bc7
- **33.64s | G6** Learning update: action_sequence; obs=gga-1:blarglike:508; outcome="repeated_stagnation"; repeated 5 times through 74.26881166198291s; refs: ff329a252c8648219109b6d23b16b026, b780a553352d497ab0bf19b605d6ef33, 3ac92e32e9d441daa1c707f7ff2f182c, +2 trace refs
- **33.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:676; refs: 6ffb88a760614b17978ff82941d8eeb8
- **33.80s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:676; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 93c846db9d7f48949a763690ae0980d1
- **34.00s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:680; refs: e3b237a0168c4db0bf3beddf030eb556
- **34.00s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.93, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:680; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.93; entities=[]; refs: 6c14bc336d7c46518f6f2ac62ee9578f
- **34.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:684; refs: 242fe807bd194f89aa3687fd45b55900
- **34.20s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:684; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: b638d43a9ddf4332b8fea9b731b649f0
- **34.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:688; refs: 4c7e71060e2547b4881cb04f71557022
- **34.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:692; state="active"; refs: 0dd2171f226844ef8260ee98127ea19c
- **34.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:692; refs: 77bce11c13fe4eea963f68afe1839339
- **34.60s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:692; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 1fad035b8ac64831b5e07a67857f191a
- **34.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:696; refs: cfa1088f30d14559b71d81da48277037
- **34.80s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:696; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 0a8b654f81734a1aaf4d9fcee4fcd389
- **35.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:696; valid=true; value=39.0; refs: d2156e903d1d4dbc909ba91c41a78659
- **35.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:696; valid=true; value=2.0; refs: ab1da4556d1243e099bc63af5f2db74b
- **35.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:696; reason="extraction unavailable or outside expected range"; valid=false; refs: 7e38b12f920f47e5a992eafc5166091e
- **35.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:696; reason="extraction unavailable or outside expected range"; valid=false; refs: 57a0448cfa85403f84820fd2af02feb3
- **35.00s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:696; reward=0.0; refs: 70210007a6f349e6920f8fef1bac19a1
- **35.00s | G5** reward.objective_event: Score; obs=gga-1:blarglike:696; reward=0.0; refs: fae6a6c065ae40eeb1a0dcf69ea0377b
- **35.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:700; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 8 times through 36.4s; refs: 99a8ee441b5c4df58df3d3549443b4a4, 33c57afc0e9942e8803c33b826b06bf4, 31ba06aaeded4f73a64354a782c61a81, +5 trace refs
- **35.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:700; expected_effect="produce the documented effect of ArrowUp"; refs: fab98e3d86a74fca8f84760a90aacd7a
- **35.00s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:700; refs: bec5841b3d174a2d82516a89ab8db30a
- **35.00s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:700; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 2a62c28a4fc54a6b8d05dcfee5c62e13
- **35.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:700; valid=true; value=38.0; refs: 5c91dd822bf14a8990c563bea09d3c88
- **35.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:700; valid=true; value=2.0; refs: 2dfe1782f8ec4dd5800f00aefd33d4cc
- **35.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:700; reason="extraction unavailable or outside expected range"; valid=false; refs: a695fd91d31045f9a9c659bef21c4a14
- **35.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:700; reason="extraction unavailable or outside expected range"; valid=false; refs: daedd0c520b74ea9bb3042cb15404ffe
- **35.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:700; reward=-0.09743589743589742; refs: 35bb27278bba4b12a3d387891e7031b6
- **35.20s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:700; reward=0.0; refs: b3fb04321d2e47acaa8a285657da3c5f
- **35.20s | G5** reward.objective_event: Score; obs=gga-1:blarglike:700; reward=0.0; refs: f18126ff538248df94dcb4a636ed9052
- **35.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:704; refs: 6d6d5367394f42e78d93d6177dbc2e70
- **35.20s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:704; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 904ed5bae24d48a5ac3d997a1226e56d
- **35.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:704; valid=true; value=37.0; refs: 273a1d6b43714c85bdfa2df321c04d8c
- **35.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:704; valid=true; value=2.0; refs: 9410ba03e1e14232b129de340aa07a38
- **35.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:704; reason="extraction unavailable or outside expected range"; valid=false; refs: ccac295b75744a1395e4dc1431964536
- **35.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:704; reason="extraction unavailable or outside expected range"; valid=false; refs: 86e821aace9c4ccea3f43226185c2600
- **35.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:704; reward=-0.09999999999999999; refs: eb004d01063f45c09b5ae21a62b62f8f
- **35.40s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:704; reward=0.0; refs: 44d7f7364eb940f4aa2309575968f4a0
- **35.40s | G5** reward.objective_event: Score; obs=gga-1:blarglike:704; reward=0.0; refs: b0d218f4c62d4095b6d899f5aa44411a
- **35.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:708; expected_effect="produce the documented effect of ArrowUp"; repeated 4 times through 36.6s; refs: b2f5e77d7458422f9d9da82187532978, 6289a7167bc54995a64431f8787a1ee2, 9a55150bf66740f893cc04b55d24b204, +1 trace refs
- **35.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:708; refs: 9d7432ba30364cb3b2ed3d38ea892e03
- **35.40s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:708; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 4131476301d241b29b242d480f02bd62
- **35.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:708; valid=true; value=36.0; refs: 1a95583369af40b78a10ed0867a64983
- **35.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:708; valid=true; value=2.0; refs: 1d5523bc0a2c4e28b7f66556f8dfc8c1
- **35.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:708; reason="extraction unavailable or outside expected range"; valid=false; refs: f152df831b164a908116e5db9a89b0df
- **35.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:708; reason="extraction unavailable or outside expected range"; valid=false; refs: 6827a90090ea4ef1a078cf2e09db0d15
- **35.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:708; reward=-0.10270270270270271; refs: 7bfcbe8997da4bb3a346b79367bcb165
- **35.60s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:708; reward=0.0; refs: 1f5b5fc904e941a989f9a72587aa5ab2
- **35.60s | G5** reward.objective_event: Score; obs=gga-1:blarglike:708; reward=0.0; refs: af9efc3d0de34bd68f0d36e28a0f6a7b
- **35.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:712; refs: 1d47b135a4f94a3aa14d97bcd260f381
- **35.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:712; valid=true; value=35.0; refs: 2242b69fc05347e085228e218a9cac5c
- **35.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:712; valid=true; value=2.0; refs: f0ec7558834a4446b8d2029b7e26dbba
- **35.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:712; reason="extraction unavailable or outside expected range"; valid=false; refs: 2cbbc81e04f34fbda8b1ca6ea071c1af
- **35.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:712; reason="extraction unavailable or outside expected range"; valid=false; refs: 99a04c81e6cf43a5a9180794f3415a88
- **35.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:712; reward=-0.10555555555555554; refs: 03a63baeeef64b51a30560087ee75bf4
- **35.80s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:712; reward=0.0; refs: 8045a4e20df849f38c4c2d4a331df6b4
- **35.80s | G5** reward.objective_event: Score; obs=gga-1:blarglike:712; reward=0.0; refs: 8b5ad305015e45af9c3bd6bdbcd55cf0
- **35.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:716; refs: aa13591c575847008cf37965e9f08828
- **36.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:716; valid=true; value=34.0; refs: d8c8de146522429c86e428dbe0d14143
- **36.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:716; valid=true; value=2.0; refs: 9ba194990399487d9ca1b7bbdec6c9ac
- **36.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:716; reason="extraction unavailable or outside expected range"; valid=false; refs: 52e45d25aa9c45eaaf289adf83180383
- **36.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:716; reason="extraction unavailable or outside expected range"; valid=false; refs: 2d16255c5b61428f9e4bc940c6bdd0f7
- **36.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:716; reward=-0.10857142857142857; refs: 5383e24bc6a44732bf20742bdd4a4e75
- **36.00s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:716; reward=0.0; refs: da00bf5b75e142f78cb07a8157158d00
- **36.00s | G5** reward.objective_event: Score; obs=gga-1:blarglike:716; reward=0.0; refs: 60cfa32e46ba43f0b5ff24f871092673
- **36.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:720; refs: 0748d12f74e14582a4702d3f21f6439e
- **36.00s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:720; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 8a813fd0011247a8a6d866382c93041d
- **36.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:720; valid=true; value=33.0; refs: 2bef987ef53c4aa3a13206229aba5356
- **36.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:720; valid=true; value=2.0; refs: 49de9fcb8e04464f9f02fe9ae1fd4768
- **36.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:720; reward=-0.11176470588235293; refs: bc17a95be85f4a959a6fb0aa033f131e
- **36.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:724; refs: b6a27811fd844f97b5d0e84d4f09dce8
- **36.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:720; reason="extraction unavailable or outside expected range"; valid=false; refs: f1d3ed038f594468bc52a829d00fd714
- **36.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:720; reason="extraction unavailable or outside expected range"; valid=false; refs: 2cf02aaa8f8343e1b6e278cff4433d6c
- **36.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:724; valid=true; value=32.0; refs: 1b855374a04048d5b9660ec98b78d1cc
- **36.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:724; valid=true; value=2.0; refs: d8cd13f09d4845d18093b72bc06dd706
- **36.40s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:720; reward=0.0; refs: 6f676e7aa55940dca28f9d3a9c1358a2
- **36.40s | G5** reward.objective_event: Score; obs=gga-1:blarglike:720; reward=0.0; refs: 4ae37760f20c4bceb3a46af0cd72d72a
- **36.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:724; reward=-0.11515151515151514; refs: b69bece112ab45d3b884f93d9f7f245a
- **36.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:728; refs: d68cca095def4c55b93760715afeab3e
- **36.40s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.97, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:728; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 218699087d6e478c954307dfc8b0c9fc
- **36.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:728; valid=true; value=31.0; refs: 7afeea1f0478414f83cdd1de68cdc08c
- **36.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:728; valid=true; value=2.0; refs: b15af52f0afe403da7bdad1b06a71519
- **36.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:728; reason="extraction unavailable or outside expected range"; valid=false; refs: 5a07e8d890b44fefbec742af425f19d4
- **36.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:728; reason="extraction unavailable or outside expected range"; valid=false; refs: 4497dcf0f7c84fe2a4ed83487601b9bf
- **36.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:728; reward=-0.11875; refs: 2700b765f3f54737b3febf18050c6eb5
- **36.60s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:728; reward=0.0; refs: 20d42bf2498542d0804d2ea9acd9d323
- **36.60s | G5** reward.objective_event: Score; obs=gga-1:blarglike:728; reward=0.0; refs: 80c9326fe2ba4abf8438dc83ac5f58d7
- **36.60s | G3** CPU selected press_keys; obs=gga-1:blarglike:732; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its start screen; begin by pressing any key.", "_behavior_objecti; expected_effect="advance the active objective"; visual=inappropriate; refs: 10a3fba4d0494234996a9b0225e91877
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowDown"]}, {"buttons": [], "duratio; visual=inappropriate; refs: ad02f51460ee4df7b5e57c1a3bc75271
- **36.60s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:732; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 056ce366fa7a40f79fdb7b33830032f9
- **36.80s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete The game is at its start screen; begin by pressing any key.", "_behavior_objecti; refs: 18c4a802f7194956b493769b789edea5
- **36.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bfdcc5ee378d426c91de285b25753e3e
- **36.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:732; valid=true; value=30.0; refs: d6177c2baf7242c6b180fca583cbe419
- **36.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:732; valid=true; value=2.0; refs: ce2cf16c55bb47f697a385f58a66d2f4
- **36.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:732; reason="extraction unavailable or outside expected range"; valid=false; refs: 6b801186525f4c588c91b33692bfac85
- **36.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:732; reason="extraction unavailable or outside expected range"; valid=false; refs: c5ec8c33044b4d83a8de69e8a2156d76
- **36.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:732; reward=-0.12258064516129032; refs: a346be9c1d714434a04298ea92579f72
- **36.80s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:732; reward=0.0; refs: 54932aa8dfd041f2beec02283648f2bc
- **36.80s | G5** reward.objective_event: Score; obs=gga-1:blarglike:732; reward=0.0; refs: c49ccc8391f445c1b7f0324d28eafb42
- **36.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:736; behavior="follow path:region:begin run:general"; action={"_behavior_expected_effect": "complete The game is at its start screen; begin by pressing any key.", "_behavior_objecti; expected_effect="advance the active objective"; visual=unclear; refs: a698c88287a34c7da4928f8c5ca84fed
- **36.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:732; refs: 5bcad0ce59ac4461a4cb3dc535a4d818
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc275d4fe46140b5a3868ed7057b147c
- **36.80s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:736; refs: ec358ff7d57142a7a0c925559a7a450e
- **36.80s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:736; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 0db28dc0b9b24d538f58e6b802d21b22
- **37.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5a70f32e359489bb343ed894c402cb6
- **37.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:736; valid=true; value=29.0; refs: b9b1b5f1c6864b09a748d3e4130cd80e
- **37.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:736; valid=true; value=2.0; refs: e33fbca3bf864d0a970f0f10efd74853
- **37.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:736; reason="extraction unavailable or outside expected range"; valid=false; refs: 8d4587de198a4533bd1bb614c2eaa011
- **37.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:736; reason="extraction unavailable or outside expected range"; valid=false; refs: c320635d0f614bc29815045bb9b4f36e
- **37.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:736; reward=-0.12666666666666665; refs: 68af2f5cde24456db9630d6d82874225
- **37.00s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:736; reward=0.0; refs: 51b911aeacb745098f93f1030d5daa23
- **37.00s | G5** reward.objective_event: Score; obs=gga-1:blarglike:736; reward=0.0; refs: 8b6f5c9cc31e4ab09a11efcccc986728
- **37.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:740; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 7 times through 38.2s; refs: 232ec83b8d394b089b34bd31e0805594, 1833972e5f3a4af495795552b83571aa, 9d88418186d24602b9abc5f6d7b44a45, +4 trace refs
- **37.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:740; expected_effect="follow path:region:begin run:general"; refs: 733c5564d7d24c288fe6412f7f5ac1ad
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:740; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 38.2s; refs: 3f84ca3388ce4633b110a902f831fac2, b4d8104b030a4d4bb313282721081b93, dc5c35873ed84c0fbd14dc863142ba7b, +4 trace refs
- **37.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:740; refs: 5b6ecddc132049fcb467a98d5957d107
- **37.00s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:740; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 842565ec220d43f5b0f984bf77bacb0c
- **37.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 504d816917134442ad7e5005e6435335
- **37.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 931a5aef489f46a685ff320428b04e47
- **37.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:740; valid=true; value=27.0; refs: cd318be1193c4ca788af60ae3c45815a
- **37.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:740; valid=true; value=2.0; refs: 646d00f14a7b4765a60f151b0e0dfa3b
- **37.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:740; reason="extraction unavailable or outside expected range"; valid=false; refs: f2cb50982fed4bf7b4dfe36a872ff6a3
- **37.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:740; reason="extraction unavailable or outside expected range"; valid=false; refs: 55b837537e5e48cfbeed8d79a664952b
- **37.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:740; reward=-0.26206896551724135; refs: 69866ad82a2c4b0b8d87ab33b3d2641f
- **37.20s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:740; reward=0.0; refs: 57341374bc284c0d8d087ee25dc44d7b
- **37.20s | G5** reward.objective_event: Score; obs=gga-1:blarglike:740; reward=0.0; refs: 35e20d120ca24610a1bd334a9d429560
- **37.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:744; refs: 4b96d0b0818a45e5966c655d04b9fb9a
- **37.20s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:744; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: fe03c30890234d7ca54c589b0eb1cf8b
- **37.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:744; valid=true; value=27.0; refs: 51ab02ab666c4241a05d77a37927c975
- **37.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:744; valid=true; value=2.0; refs: 43d95b3651a245f384347dd91514f1ac
- **37.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:744; reason="extraction unavailable or outside expected range"; valid=false; refs: 37fbbdaf77e7487a911a0a373ff08ce8
- **37.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:744; reason="extraction unavailable or outside expected range"; valid=false; refs: ad61e6fcb1304b39b71dd0426be548cb
- **37.40s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:744; reward=0.0; refs: d2041b62830748079d8c5ae73f2b7106
- **37.40s | G5** reward.objective_event: Score; obs=gga-1:blarglike:744; reward=0.0; refs: 5bdf4b57e6a541e78ebc873c4c138f57
- **37.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:748; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 38.2s; refs: c82b70b0456e476484d6c166576eb7fb, 5a333bcc31a84e16a6d54e13003c7cc1, def851dd9455402aa7e35951ced5bf01
- **37.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:748; refs: 5d3bb903456f4bcf8ebc6dc6f3ae44e7
- **37.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:748; valid=true; value=26.0; refs: 2d58f0bf2d4c4c0d9c2e0114951a1488
- **37.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:748; valid=true; value=2.0; refs: 07dc059f38514892a64524a2dfd32474
- **37.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:748; reason="extraction unavailable or outside expected range"; valid=false; refs: 159aa22ee8d34f898edaa35d4bc610cc
- **37.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:748; reason="extraction unavailable or outside expected range"; valid=false; refs: a5989461708543798189f7abcc260676
- **37.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:748; reward=-0.14074074074074072; refs: b46f520a49bc42068a218fce6b0d95c8
- **37.60s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:748; reward=0.0; refs: ceafba2e86c448c1bc36150f079ce203
- **37.60s | G5** reward.objective_event: Score; obs=gga-1:blarglike:748; reward=0.0; refs: fb2b74119e954b008c0a2c820bd3f56a
- **37.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:752; refs: ac74721b5a014dfaa76aa708e41c7f43
- **37.60s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:752; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 0c40262972a94437995afedd9501cd17
- **37.69s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4e3be38e1adc448c85c8577071fbcd0c
- **37.69s | G2** Entity state changed: resource appeared; state="appeared"; refs: e98f2a39c1a64865a33f96ed149d1dc5
- **37.69s | G2** Entity state changed: resource appeared; state="appeared"; refs: 29569abbcc7449fc80b3e3c7744c8e6e
- **37.69s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8b48621b0f63443e925f8a0ce0feba0c
- **37.69s | G2** Entity state changed: resource appeared; state="appeared"; refs: f1379d84dd634f72be6da6d298118654
- **37.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:752; valid=true; value=25.0; refs: 548eca3f480b4f5b821c8d681ddc4a28
- **37.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:752; valid=true; value=2.0; refs: 4de3e84d6e224d9f93cda77471b422d9
- **37.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:752; reason="extraction unavailable or outside expected range"; valid=false; refs: 54f2391de6324f94b9b4b630f7daf476
- **37.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:752; reason="extraction unavailable or outside expected range"; valid=false; refs: 388d09b2d8414dc5b522a69f57d7f1b4
- **37.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:752; reward=-0.14615384615384616; refs: ebd5ff763f2b4dc8b304605c6f6a6f2a
- **37.80s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:752; reward=0.0; refs: 1f2ab2dce64a4036bc46b07bd3c45281
- **37.80s | G5** reward.objective_event: Score; obs=gga-1:blarglike:752; reward=0.0; refs: 8d2d20acac1c499f9e588b28f703baa3
- **37.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:756; refs: 638d1b2d1f774723a5333f3dad39b812
- **37.80s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:756; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: d3818a1185db4e0ca2e2e3f5358a2e6d
- **38.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:756; valid=true; value=24.0; refs: d83f6f91382041f89c7b2ada4226daf1
- **38.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:756; valid=true; value=2.0; refs: bdd98d9908db44ddabb589b1c08c8ddf
- **38.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:756; reason="extraction unavailable or outside expected range"; valid=false; refs: 68d3226c467a4d5a9b10395a0776ffed
- **38.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:756; reason="extraction unavailable or outside expected range"; valid=false; refs: e61c12255c1048a4b661e2189f6ae940
- **38.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:756; reward=-0.152; refs: c7e145b33c264f2d9c654708f0747e64
- **38.00s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:756; reward=0.0; refs: a927ac84b6cb4f6c9620a8e1b8b59f38
- **38.00s | G5** reward.objective_event: Score; obs=gga-1:blarglike:756; reward=0.0; refs: fef329f754e7444d9e8fac23ad27bc02
- **38.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:760; refs: 3133bab72f704de4833215add047dfa0
- **38.00s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:760; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: d7482532f2cf44118983bd3bdcca7e38
- **38.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:760; valid=true; value=23.0; refs: 1b2c1a29e0f140cd8df46a73519e1cf4
- **38.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:760; valid=true; value=2.0; refs: c427d5a5ccf7466fbbcb70d9e9851b54
- **38.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:760; reason="extraction unavailable or outside expected range"; valid=false; refs: a5dda85e9a114001abc9ff35b38b73d9
- **38.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:760; reason="extraction unavailable or outside expected range"; valid=false; refs: 2a027cf567674c238125b563b37e7179
- **38.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:760; reward=-0.15833333333333333; refs: 5976acf7a67c46759530e2a4d634c9ec
- **38.20s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:760; reward=0.0; refs: 9f6498069f5749e5b7bfe18b16d115d6
- **38.20s | G5** reward.objective_event: Score; obs=gga-1:blarglike:760; reward=0.0; refs: d918f47bc27b4ef6a658e92e544bc68e
- **38.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:764; refs: 1e57b05f9e454ea2b3f3a57c1fc2bee4
- **38.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:764; refs: a5473d297e4a4fa19c688d77fb459425
- **38.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:764; valid=true; value=22.0; refs: 71a315dc373a414496be7d9788a75777
- **38.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:764; valid=true; value=2.0; refs: 934aeb52f75b406aabc1253a33100dca
- **38.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:764; reason="extraction unavailable or outside expected range"; valid=false; refs: e4549270fbb24f768d04f0e7e92e1213
- **38.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:764; reason="extraction unavailable or outside expected range"; valid=false; refs: d3f3c14f6fa348db9c907a88d2fda874
- **38.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:764; reward=-0.16521739130434782; refs: 5c9045d9c8da452da657cadbd6a9b5bf
- **38.40s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:764; reward=0.0; refs: c1060962c276405cbb1153f89948d477
- **38.40s | G5** reward.objective_event: Score; obs=gga-1:blarglike:764; reward=0.0; refs: 2cc86074608d4d36bdc515d1306315ab
- **38.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:768; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 27 times through 43.6s; refs: 0f7c847e66bd43e8aaa264352012b435, 8bde10350dff4acfba5fa5d9e1ba939d, d54f6834081548c68ec4aff3b5db64e1, +24 trace refs
- **38.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:768; expected_effect="produce the documented effect of ArrowUp"; refs: 6561b9844a5545e0b0a14395e3d0d630
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 43.6s; refs: 676bb3a11a904106b460e0a6a8fd5125, 18c54f092fa64e77a79a0c95fdca74a3, dfb81c30d6274c0a9700eb3e66e21960, +24 trace refs
- **38.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:768; refs: 43c8ca8962d143a5a7a81708df718501
- **38.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f234fc47a50b45faa6aa755f54bc138d
- **38.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:768; valid=true; value=21.0; refs: 81b88022a83d457b814a71c62dd5e76f
- **38.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:768; valid=true; value=2.0; refs: c5d68279a75146a79e9455663b31020b
- **38.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:768; reason="extraction unavailable or outside expected range"; valid=false; refs: 2aeebb6724984f1e9f10f461dbc513d7
- **38.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:768; reason="extraction unavailable or outside expected range"; valid=false; refs: f5f394232c3c4d1eb6f6c357e25ad9a3
- **38.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:768; reward=-0.17272727272727273; refs: ab13ceb141e94004af659ca32fa90111
- **38.60s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:768; reward=0.0; refs: a38595a4716441dcab2c31bc6b804ecd
- **38.60s | G5** reward.objective_event: Score; obs=gga-1:blarglike:768; reward=0.0; refs: ad0b110c7a264f829419a87cb366dd39
- **38.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:772; refs: e66a971f6c2d4edea4841f0eca8868e9
- **38.60s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:772; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: c29835d46e7141459466c329f5261f63
- **38.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:772; valid=true; value=20.0; refs: ad974d3619184e67ac217e6c08f091de
- **38.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:772; valid=true; value=2.0; refs: 125ca9e1f2a045209112609aac0cd1dd
- **38.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:772; reason="extraction unavailable or outside expected range"; valid=false; refs: 652bd91ada6e4ecfa6e1a148fca6169e
- **38.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:772; reason="extraction unavailable or outside expected range"; valid=false; refs: 74a7451ae5cc44fbbeadea42edc5cad5
- **38.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:772; reward=-0.18095238095238092; refs: 990ed994f2604881aeab5ad22fcde223
- **38.80s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:772; reward=0.0; refs: 7f56aa35fca04532b12cac519619287b
- **38.80s | G5** reward.objective_event: Score; obs=gga-1:blarglike:772; reward=0.0; refs: c238a6ecc31c4221a1f1603c3f31c5fe
- **38.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:776; expected_effect="produce the documented effect of ArrowDown"; repeated 13 times through 43.6s; refs: 8b00d8af6fb94e8a8440bcc14ddc6d29, a9c4a50dd84748fb99e8e8aa9df79138, daaf5e3fa3f447fbb63e24be0ab5d0ad, +10 trace refs
- **38.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:776; refs: abe373097a4a4acfa3b54248c801da91
- **38.80s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:776; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 95d50fd05d9a47eba6e1e7c106f46ecd
- **39.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:776; valid=true; value=19.0; refs: d09958481464426687b47357a5b93e1f
- **39.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:776; valid=true; value=2.0; refs: ce5284c5eb1742e0bb609cee9e0a97c3
- **39.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:776; reason="extraction unavailable or outside expected range"; valid=false; refs: 79456df20960404dbc73d4f899475327
- **39.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:776; reason="extraction unavailable or outside expected range"; valid=false; refs: 7e809eebab6348848e3bc907d11c2859
- **39.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:776; reward=-0.19; refs: ad412fec8e6b45a68ac5a259b64ae6a9
- **39.00s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:776; reward=0.0; refs: c3d93ff02ce34700b9898fadd40f6b22
- **39.00s | G5** reward.objective_event: Score; obs=gga-1:blarglike:776; reward=0.0; refs: d23e6e6504054609b0f4f3cc30f510ed
- **39.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:780; refs: 213be59d54b04f2298e6dc2e51f1a3a2
- **39.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:780; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 46dda552d6474f76bd8adfafa5192d0e
- **39.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:780; valid=true; value=18.0; refs: d7039a893e6e45b686ccb9e3c5ac35ef
- **39.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:780; valid=true; value=2.0; refs: d0cf9c1e4bf44de7b5f7781c615291a2
- **39.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:780; reason="extraction unavailable or outside expected range"; valid=false; refs: a597927110274cf49a6d3327d23ae2bf
- **39.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:780; reason="extraction unavailable or outside expected range"; valid=false; refs: 56a730ed461241d8abd9a0a6c4d94051
- **39.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:780; reward=-0.19999999999999998; refs: e8c97fea7fb04af8aa6fe5d54f902f90
- **39.20s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:780; reward=0.0; refs: 07c8752c23f3493da1fe59c3437e47c0
- **39.20s | G5** reward.objective_event: Score; obs=gga-1:blarglike:780; reward=0.0; refs: 7ca54dcdfd5c4c7e9e98c594bd88ea84
- **39.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:784; refs: b1b58b9683d34c578a96ea0e8a461ff1
- **39.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:784; valid=true; value=17.0; refs: e8f51ef27924417498ea146fea74d975
- **39.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:784; valid=true; value=2.0; refs: 2fd76efbb3f44a18aaae54f0d188f373
- **39.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:784; reason="extraction unavailable or outside expected range"; valid=false; refs: 773832199bda49acb016f297adc29915
- **39.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:784; reason="extraction unavailable or outside expected range"; valid=false; refs: 3edbbf34b8a74307a79c1a9ae238e898
- **39.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:784; reward=-0.21111111111111108; refs: 1f0991bee54d426186197768ec1c3f90
- **39.40s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:784; reward=0.0; refs: 87585d2db7af4aaf9382a95840d4bd0a
- **39.40s | G5** reward.objective_event: Score; obs=gga-1:blarglike:784; reward=0.0; refs: 314f8fe859424ae8a52c571701b45c9f
- **39.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:788; refs: 74bf5334173b4cf8b12a1a3a158043ef
- **39.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:788; valid=true; value=16.0; refs: 4a6d7c7026f8414c9a3cb43c4e9f73a9
- **39.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:788; valid=true; value=2.0; refs: 7d26644715aa47d1ba5741bad89e5dfe
- **39.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:788; reason="extraction unavailable or outside expected range"; valid=false; refs: 6e2d946bcfe444c3920476701eac6f6f
- **39.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:788; reason="extraction unavailable or outside expected range"; valid=false; refs: b4002f13aeb84c36b11f834c0de07db2
- **39.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:788; reward=-0.22352941176470587; refs: 90230879794b4cf1adb114c6c57a7232
- **39.60s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:788; reward=0.0; refs: 0312be15fea94e5cb1df2f07df8cc6a2
- **39.60s | G5** reward.objective_event: Score; obs=gga-1:blarglike:788; reward=0.0; refs: 9d417e7a03514ab0ab79f0552b7d9d2c
- **39.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:792; refs: a42ca98933e1474c8e01709ebe03962d
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: fcf538bac9464b24ace358ec25705dd8
- **39.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:792; valid=true; value=15.0; refs: 6ad11ab1b9054741b0a12b2890a5394e
- **39.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:792; valid=true; value=2.0; refs: fe48aed18fe5413d893c51da35453a11
- **39.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:792; reason="extraction unavailable or outside expected range"; valid=false; refs: 8ca6580bc83c40afb6df2012ea2ece16
- **39.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:792; reason="extraction unavailable or outside expected range"; valid=false; refs: a8270f86b1e647f5a05bccfea22ced8e
- **39.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:792; reward=-0.2375; refs: 2157f70a751248b297a58c300257807a
- **39.80s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:792; reward=0.0; refs: ab9dfb54088e4d6694075259d087d560
- **39.80s | G5** reward.objective_event: Score; obs=gga-1:blarglike:792; reward=0.0; refs: 2ca80bea5a2f4b02b3d636032a848377
- **39.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:796; refs: e4563cdd51fe4849908826e6ba8e64f8
- **40.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:796; valid=true; value=14.0; refs: c3f3ca50a2d5480488782c24a7efbdad
- **40.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:796; valid=true; value=2.0; refs: 42d7ea1da07a40c0bdc13ac690e6f4b5
- **40.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:796; reason="extraction unavailable or outside expected range"; valid=false; refs: f639ba8fb09744648c26939c826dfc39
- **40.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:796; reason="extraction unavailable or outside expected range"; valid=false; refs: 6f60cd19ede1455f99fbc5bf5f268447
- **40.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:796; reward=-0.2533333333333333; refs: 0060e1abf35c48c8b1189147c0f0fec4
- **40.00s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:796; reward=0.0; refs: d6b4213754ee4ac69c67eb3ebdc0ee35
- **40.00s | G5** reward.objective_event: Score; obs=gga-1:blarglike:796; reward=0.0; refs: a4b1c8057a6047e3b2a340907c03be11
- **40.00s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:800; repeated 3 times through 52.4s; refs: 6d2610ecd91549e38155a2adcd0008d6, e4098e8fa39c480293cc176e4cb83eed, e2ad88484f79473985a0398a7827278d
- **40.00s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:800; refs: 769b8ce58b824d3fbfcdc6b4c98ec6f1
- **40.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:800; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 1d25b9f1a4cd4eddb9416dc164c09921
- **40.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:800; valid=true; value=13.0; refs: 60cd29234cf8435b9e5db1630cf8592e
- **40.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:800; valid=true; value=2.0; refs: 0875b30e641b4728bbb099d28463dff5
- **40.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:800; reason="extraction unavailable or outside expected range"; valid=false; refs: d444a2175ff8413da847bd5407aad7c2
- **40.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:800; reason="extraction unavailable or outside expected range"; valid=false; refs: dc26ef2b62674012acbff65bc6b53b90
- **40.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:800; reward=-0.2714285714285714; refs: 84a41ca6498b406b9480c642bab574d7
- **40.20s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:800; reward=0.0; refs: 44c4fe208d164218b10f101b15206468
- **40.20s | G5** reward.objective_event: Score; obs=gga-1:blarglike:800; reward=0.0; refs: b4f0a08851244bb080347282df0abbda
- **40.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:804; refs: fe87cb6c80e54202a87c1ffc1fb1eba7
- **40.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:804; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 07b2fef89d514ccca8f12ddec9902deb
- **40.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:804; valid=true; value=12.0; refs: 40b498bd235149e5b515f0b18cdf1c53
- **40.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:804; valid=true; value=2.0; refs: 282fa92349814fde9cad9f490d0a6b93
- **40.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:804; reason="extraction unavailable or outside expected range"; valid=false; refs: deed7d6a7b134a6b91ebfa7e26876a5d
- **40.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:804; reason="extraction unavailable or outside expected range"; valid=false; refs: 608dfafc3c1c44eabd6cc9d0699ec95b
- **40.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:804; reward=-0.2923076923076923; refs: 1b2b1261e946465a8c96666e04d56793
- **40.40s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:804; reward=0.0; refs: 40d3d26d68a540b78a1a2047aa3146fa
- **40.40s | G5** reward.objective_event: Score; obs=gga-1:blarglike:804; reward=0.0; refs: e354f5b36ca24331b5d940e7c6ca7bd5
- **40.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:808; refs: 65f5c5edcfb64297bdc55b2cea46dafb
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e8717497ebe940c792c1d95cb3f213c8
- **40.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:808; valid=true; value=11.0; refs: e7cda2bb9336416faf0c7a6dde2b2843
- **40.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:808; valid=true; value=2.0; refs: 2ac79c3eb22e4c429373eb65c250e1cc
- **40.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:808; reason="extraction unavailable or outside expected range"; valid=false; refs: 37cf442eaa9a4a4f93d732194a7d74e4
- **40.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:808; reason="extraction unavailable or outside expected range"; valid=false; refs: b7202a2c18ba4739b1de1103e7379ca8
- **40.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:808; reward=-0.31666666666666665; refs: 494858a2dbac499b9e369a41b0b3b267
- **40.60s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:808; reward=0.0; refs: 7764247635c74a88956712d7edbe91ab
- **40.60s | G5** reward.objective_event: Score; obs=gga-1:blarglike:808; reward=0.0; refs: 55de7c21205249f99bcba6901bc204cb
- **40.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:812; refs: afc1cf3913a342bdb0c6eecd553d7608
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ee74597c62594ab781f588cb08ed7258
- **40.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:812; valid=true; value=10.0; refs: 3d535319515a4066a278d6fa94b4ceca
- **40.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:812; valid=true; value=2.0; refs: ca4643059a954a65bfe42f2e6ba32e3e
- **40.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:812; reward=-0.34545454545454546; refs: 12986937c6ac471ea1cd5c06a1dbb905
- **40.80s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:816; refs: dd3e861a5bf542e5858ae6d3a52c0070
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 635f11f861bc4f71b21b4bdbe39835ca
- **41.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:812; reason="extraction unavailable or outside expected range"; valid=false; refs: 54cd9507cab744c991b9421b590b81f7
- **41.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:812; reason="extraction unavailable or outside expected range"; valid=false; refs: 3e3b8a20e033410bb13268c41bba576d
- **41.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:816; valid=true; value=9.0; refs: 93409751559f43fdb7f83d5d5f38a64a
- **41.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:816; valid=true; value=2.0; refs: a51c2dc4d77c41ba85b1ef10cd9901e1
- **41.00s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:812; reward=0.0; refs: e6d65e9a9db848a8b4c78f8e4ba0a937
- **41.00s | G5** reward.objective_event: Score; obs=gga-1:blarglike:812; reward=0.0; refs: 8dfc1911375b42f09909660486931cb1
- **41.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:816; reward=-0.38; refs: e79300ba569b4003b8acfa71faf9e711
- **41.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:820; refs: 8f023f00f68a4c3fb0d56f4d60461f43
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 516699399e73461db6b1d64087480b5d
- **41.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:820; valid=true; value=8.0; refs: a77fec2fa41c40999a150afc8124d177
- **41.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:820; valid=true; value=2.0; refs: 6e758e2ef8274b36b268e26765f41fa5
- **41.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:820; valid=true; value=2.0; refs: d75f6261c2a144e9867ac35b6b06447c
- **41.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:820; valid=true; value=2.0; refs: 4de0e5236c8f4e9cb9ee1e14318a023c
- **41.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:820; reward=-0.42222222222222217; refs: 40ee1da81e434734bfc8da13757171ae
- **41.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:824; refs: 1c977d6d33c744699d207b52ceac5674
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 02624e144b304336ba92d2f1593869b1
- **41.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:824; valid=true; value=7.0; refs: ac3f01cf8a2e4d96bb5a2a5a10b4a90e
- **41.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:824; valid=true; value=2.0; refs: b933409fa84b48ffa535fde94916ce8e
- **41.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:824; valid=true; value=2.0; refs: 3770164ee2a9437da26be016532705ae
- **41.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:824; valid=true; value=2.0; refs: fd7954cada3d4bb6a4170952d9d8099a
- **41.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:824; reward=-0.475; refs: 4bb066d872bb4cc9af41eecae8e96445
- **41.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:828; refs: 29b03317e9ac4a92858e4134973f509b
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: d40d987cfb104e4499afde9bf87e63cf
- **41.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:828; valid=true; value=6.0; refs: 5b3ada3849244dc5baf37cc437696b86
- **41.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:828; valid=true; value=2.0; refs: 318166ea5b604a04936ad389dd236e03
- **41.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:828; valid=true; value=2.0; refs: 5baaa333b5784723851f37a27a2a434d
- **41.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:828; valid=true; value=2.0; refs: 968557f18cce4ee2814245d38f9857bf
- **41.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:828; reward=-0.5428571428571428; refs: 3541ce72d5a64f88a3c5f7c91b08662e
- **41.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:832; refs: 6bfbf9be2a7743988effbb20480d2e5f
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 4ae414f13ce04a0e824b843c74e2ce80
- **41.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:832; valid=true; value=5.0; refs: 5d355fdf75654b689409eb7623fa707e
- **41.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:832; valid=true; value=2.0; refs: f482df70d28d42d685076a1733e00dc1
- **41.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:832; valid=true; value=2.0; refs: d9898fbfbe5f41e09331d985c84bb377
- **41.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:832; valid=true; value=2.0; refs: 6d7bc81ba65941d798466d59912beb47
- **41.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:832; reward=-0.6333333333333333; refs: 4391d23ddd4749bbb3182f86d4ca6e53
- **41.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:836; refs: 2fb75d5d22df4114ba9a35476782a16d
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: e0eac624d496418da66adf63c2752a19
- **42.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:836; valid=true; value=4.0; refs: 54a1f1d4279b4d09bd026599e674f62b
- **42.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:836; valid=true; value=2.0; refs: 0c274eb7cd0a4109be3c80888856cba4
- **42.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:836; valid=true; value=2.0; refs: bd414367d74b4e7d839c80a108b35e7b
- **42.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:836; valid=true; value=2.0; refs: bc3c757ae36c47d48249831bfaa970ff
- **42.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:836; reward=-0.76; refs: a2484bfc5abd489cadca12d3ffa7164d
- **42.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:840; refs: ca1e81049c214559a7b8de22c0aa3161
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 9b920f2a3ee14ae4950ef96a00fefe31
- **42.19s | G2** Entity state changed: player appeared; state="appeared"; refs: 3cc514ab8ec143a89d6bf26642367da5
- **42.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:840; valid=true; value=3.0; refs: ca13620bf5ee488793eb7cb0b3f21b06
- **42.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:840; valid=true; value=2.0; refs: 9a60b095397b4a18bb35b12fb6cb2174
- **42.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:840; valid=true; value=2.0; refs: 2c729f91e91b467c8b767a02f706f9f0
- **42.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:840; valid=true; value=2.0; refs: 7cc255043e4443708b55ae9f3f1dd118
- **42.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:840; reward=-0.95; repeated 4 times through 42.8s; refs: 66a28f27af17408ab51c84db2301864b, 46a6a5d35b194476942f7df5e489bb11, a6524db6985645c19fa5bbdf01317c86, +1 trace refs
- **42.20s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:844; refs: 8f20094db2bd4378824055b41392e2d4
- **42.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:844; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: f6ba1dd215c3469284f103a80cca1fcf
- **42.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:844; valid=true; value=2.0; refs: 0014ea77b3be42ca9408d04564b357b2
- **42.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:844; valid=true; value=2.0; refs: afc014b1efef494ba97aaadb9fefdfd0
- **42.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:844; valid=true; value=2.0; refs: 3728c5e506e44fa99bcb0ca57ed5ef13
- **42.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:844; valid=true; value=2.0; refs: 1bf0444060b14686bb90e5c19ff7e2de
- **42.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:848; refs: 5706afd568f44b01a2736d8e9eacd72e
- **42.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:848; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dff8919028b34f1abde6187050cec5e9
- **42.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:848; valid=true; value=1.0; refs: fce2780be4ee496e9052d194e5ae3784
- **42.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:848; valid=true; value=2.0; refs: 84eaa082190e4edc8c3f4db6042a140c
- **42.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:848; valid=true; value=2.0; refs: 9ee1da8058a44fb3b47d03155119c218
- **42.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:848; valid=true; value=2.0; refs: c2cbb740e4ef41e5970ccdc0d9bae1c5
- **42.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:852; refs: f436404e12cf40b4b84199a3db1dde4a
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 418b9b8a80c5414eb1bae3018ea459ff
- **42.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:852; valid=true; value=0.0; refs: c06fd518b875485b89a35ccabe6185a9
- **42.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:852; valid=true; value=2.0; refs: 2a7c945a846140a5a123aa7a70cfd13c
- **42.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:852; valid=true; value=2.0; refs: c55005270b154ec09c410cdb842d631e
- **42.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:852; valid=true; value=2.0; refs: c5e6ced8058a415eb11060415998e359
- **42.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:856; refs: 8a17b0a544204f0992f9e08627280f30
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 87e7499f955d442abc8a2a512f229c40
- **43.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:856; valid=true; value=0.0; refs: 69b8364db47e45ca834a667d2e14775b
- **43.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:856; valid=true; value=2.0; refs: 3f2c4b8358044c088d3dea3a02816aca
- **43.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:856; valid=true; value=2.0; refs: 9191c92d9abc42c39370fd1d0181634f
- **43.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:856; valid=true; value=2.0; refs: ba7cc394f191448fa7b51e790378bcb2
- **43.00s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:860; refs: 76d6829d6b2b448fbf7611837a663a8f
- **43.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:860; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 54aeeee3b21f4190913830f85b84c920
- **43.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:860; valid=true; value=0.0; refs: 06555b70428b4356b0a7b8f1f70ced24
- **43.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:860; valid=true; value=2.0; refs: 3f348fc356974141a1e08e8c59396bcd
- **43.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:860; valid=true; value=2.0; refs: 01882a17806a4ad1a84fa566faad8b87
- **43.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:860; valid=true; value=2.0; refs: b95815554efd4bc8a6ee5bd516f18723
- **43.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:864; refs: ff4230a2257a4bcfb402163a998f9eb8
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: a816f472aefc4657ab6e5c38035bb693
- **43.28s | G2** Entity state changed: player missing; state="missing"; refs: e94aea1d39ff4d66a009978856f85ac1
- **43.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:864; valid=true; value=0.0; refs: 711fdf86abd5463b9b3f2f4caab952cc
- **43.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:864; valid=true; value=2.0; refs: 60ab7a26f773437986ebd56a6a6e9da3
- **43.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:864; valid=true; value=2.0; refs: f077b362b8734dfeadff796f99a171b6
- **43.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:864; valid=true; value=2.0; refs: 6a903babe19d4199b724154c4c016d68
- **43.40s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:868; refs: e42e4d2dfb2d49b8b7af8d29e0b437cf
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 044b3b5c4c74458cb712ce729e836245
- **43.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:868; valid=true; value=0.0; refs: b74e767964e0419c865371f1868389e6
- **43.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:868; valid=true; value=2.0; refs: c4f19ad4687f4ec99bf97e3bdc2087f8
- **43.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:868; valid=true; value=2.0; refs: b10edf3b48fa4d04bcf7b443d76db990
- **43.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:868; valid=true; value=2.0; refs: 3a707b42259e4c5ebccbff0929aa999a
- **43.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:872; refs: ef577f240c2c46e08844d12a06a332ce
- **43.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:872; refs: 56e120a41dec49c0a51d0ff8bfb6f53d
- **43.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:872; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 3f45074b5a2047458cd343e014159e5c
- **43.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:872; valid=true; value=0.0; refs: 4e09c10854754ae7b608b513cdea2f29
- **43.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:872; valid=true; value=2.0; refs: b43bcb5305ef4dcfa560e019eed3e767
- **43.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:872; valid=true; value=2.0; refs: 854df7d7b37049168a28533129248de2
- **43.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:872; valid=true; value=2.0; refs: f2b249201cc34be791f6009cb09c1b18
- **43.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:876; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 10 times through 45.6s; refs: 30489eaa247243e4b359459ef001d144, fc8f7407457a4ffaa77b924b82acd69e, 1b51e8eeab8743519d16a4151764030c, +7 trace refs
- **43.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:876; expected_effect="produce the documented effect of ArrowDown"; refs: 1fd6e6aab8c74de7aeae26d03b7a0c70
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:876; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 1cfe85812b39434298c8a5a8db688df9
- **43.80s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:876; refs: c0f40af9706249f0b1d75341df1b491e
- **43.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:876; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 77d9408fce804b02ad1832a1fc770eeb
- **44.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: cf8e440fd1f049aaa7eac1ecc4f1dc81
- **44.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:876; valid=true; value=0.0; refs: b17ac1badb8e42ecb363bea9b760cf6d
- **44.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:876; valid=true; value=2.0; refs: d0439a58284549bf8339b49b5f6d3876
- **44.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:876; valid=true; value=2.0; refs: 0e467ca779314c0aab51571524055d91
- **44.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:876; valid=true; value=2.0; refs: 3ea7a6ca1449402aa725c193b965867e
- **44.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:880; expected_effect="produce the documented effect of ArrowUp"; repeated 14 times through 46.6s; refs: 06bc60018981497c85d1404c7505ba44, 132ffed2115b4568afb4a62d27d70238, ead854d4864a4db0bf9b8cf0c8cc8c9b, +11 trace refs
- **44.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:880; state="success"; refs: 31bc4c68137a4568952860364001bfba
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:880; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 710cbd102c2d434b97393b60dd420716
- **44.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:880; refs: 0a472a839a0243879d817846ae7a0905
- **44.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:880; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: d61c5bbfda8641f9a336704fb4de74f4
- **44.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 9e4f1fbe679f4f25b5f6819402ee0a72
- **44.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:884; reason="lifecycle_epoch_or_applicability_changed"; refs: 31d5b308f2a641f4b8cfb250c00c36a7
- **44.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:884; reason="lifecycle_epoch_or_applicability_changed"; refs: c2499021ab7a4e058543b1931c3bd76b
- **44.20s | G5** reward.measurement_skipped: Floor; obs=gga-1:blarglike:884; reason="lifecycle_epoch_or_applicability_changed"; refs: 31874b2b36304363acb098e4063a7c1d
- **44.20s | G5** reward.measurement_skipped: Score; obs=gga-1:blarglike:884; reason="lifecycle_epoch_or_applicability_changed"; refs: 29f9349aabbd47ff865e0dafc0755074
- **44.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:884; reason="lifecycle_state_not_applicable:success"; refs: 44087bf030ed435aba3e0faebe36af5b
- **44.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:884; reason="lifecycle_state_not_applicable:success"; refs: 146d4ca7b46a45de9024d50d8dd5d08c
- **44.20s | G5** reward.measurement_skipped: Floor; obs=gga-1:blarglike:884; reason="lifecycle_state_not_applicable:success"; refs: f2e993483d984260af5fc17ec7399b14
- **44.20s | G5** reward.measurement_skipped: Score; obs=gga-1:blarglike:884; reason="lifecycle_state_not_applicable:success"; refs: 211a71ffc4e54bc684b29424492dd988
- **44.20s | G2** Lifecycle success; obs=gga-1:blarglike:884; state="success"; refs: 7efaaffccc6840709dd8a60511687c08
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:884; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 45.0s; refs: bd8b6656cde64bccaad99619a85d2d3a, 4bdd428ff3804fd9827e576463a95a96, 06b6e6410e1f48c68d13447203cbf7ee, +2 trace refs
- **44.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:884; refs: 30e71ceedd104428955f2601a8830438
- **44.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:884; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b13d319e019c4f6097ff9d560d298e04
- **44.38s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 13c620e6ed5d483bb602692c55edf519
- **44.40s | G2** Lifecycle success; obs=gga-1:blarglike:888; state="success"; refs: 19f3a8337a264dadb17321b71c3e7634
- **44.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:888; refs: ef8c8f70953d467a88071bd821c693e9
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 84e863852f9140b0af55402533315fa0
- **44.60s | G2** Lifecycle success; obs=gga-1:blarglike:892; state="success"; refs: 27bfc979f8104c3093c9b56746ff0f1e
- **44.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:892; refs: 891826aa6257487ca9900224c1a3a7a9
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 24742801a0e845e194720b815961224c
- **44.64s | G2** Entity state changed: player moved; state="moved"; refs: 26fd589bc9d243499443b39b978f079a
- **44.80s | G2** Lifecycle success; obs=gga-1:blarglike:896; state="success"; repeated 2 times through 45.0s; refs: e79957c5aa7846ae84bd44d819f3283e, db5639b2a1b4443692cb5dfeef7968a1
- **44.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:896; refs: 663f0ed1c9b049cfbd03a5983dfe2cbb
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b28c3526fb36495391284efabd8379f4
- **44.92s | G2** Entity state changed: player moved; state="moved"; refs: 33464fdc7daf4d2d920b1c3ad9d5fa90
- **45.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:900; refs: 59582416c6ae446bb0271e676b3805cb
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 69b84f90a80d4d9eb06b892eb52873f3
- **45.19s | G2** Entity state changed: player missing; state="missing"; refs: 89ebb75905b246efa7ff6b432eaf01b4
- **45.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:904; state="uncertain"; refs: c56b0294dccb4b18805ee9ecabaa00c7
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:904; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 46.4s; refs: f276ab57dff04ba0b5467200fd3aae04, 427e971d12fb45eebfcc45a7f5a59fed, 4954a3696ba54613b1dd6fea5a6035c7, +4 trace refs
- **45.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:904; refs: 1cc577bc05374bb8a44aa4ec4dcd78b3
- **45.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:904; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 37acb85de4be48ac91300700361bb349
- **45.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 5a04b63f924149c38bedfe6c7c2d5dd8
- **45.40s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:908; reason="lifecycle_state_not_applicable:uncertain"; refs: a6f71e25f81c4397b40a6d5377535cee
- **45.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:908; reason="lifecycle_state_not_applicable:uncertain"; refs: d6bca540894648c58a9a13c37814e3db
- **45.40s | G5** reward.measurement_skipped: Floor; obs=gga-1:blarglike:908; reason="lifecycle_state_not_applicable:uncertain"; refs: fbf3be2da11e4297ae1559c9ba41d9c9
- **45.40s | G5** reward.measurement_skipped: Score; obs=gga-1:blarglike:908; reason="lifecycle_state_not_applicable:uncertain"; refs: 1e9781f81dff4eb8940856d20a9f979b
- **45.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:908; state="uncertain"; refs: 9c7b31c1a2a24c47b908c22dbb1be3be
- **45.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:908; refs: 92560fec814f4135963c5946db9e1c66
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 28b02211b1c9434c8977fbaaa5db67fc
- **45.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:912; state="uncertain"; refs: 8140552c20324deeaa55c388057cae94
- **45.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:912; refs: cf2f6ab146644666aa45e90ea6d363d4
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8db84d6575724a79a05c454f975a1d5c
- **45.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:916; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 46.2s; refs: 032741614b544a10824183898f5a7f5e, ef0e872b49f14f19af513c477f3875fe, 51bb3aa06d7c4389a4a03b08236c5f98
- **45.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:916; state="uncertain"; refs: d2ae0031d9c14e3da0a0811fdb858bd0
- **45.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:916; refs: 78dd6c74bebf4ad482a08cd580626739
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: d873130e3f2742aaa0ed04899ab31378
- **46.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:920; state="uncertain"; refs: f7ac55e193f240e2992ce20e9c8eb443
- **46.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:920; refs: 7ee03bfdb74d402b8ebf73be45932d81
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 39e866c3c5a541b38c12d17adfb92128
- **46.03s | G2** Entity state changed: resource appeared; state="appeared"; refs: e297a61da0b44edcbecad342ec67decb
- **46.03s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8c542cf5d1ae4b7e8cf66e86bbc7859d
- **46.03s | G2** Entity state changed: resource missing; state="missing"; refs: 26645cfb2ffa44df8470fdd2e6b3534d
- **46.03s | G2** Entity state changed: resource missing; state="missing"; refs: 36f8b2d26c6a451c914ba8233c6829a2
- **46.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:924; state="uncertain"; refs: 1bc1cbce9b5247e38ac77f25e2a01226
- **46.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:924; refs: 587d822d9e1d4a3d9125ccb102af7e66
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b0a1b31183b2481d859238082f07d711
- **46.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:928; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: c08f7cba85e249a688328e40b2fbdda5
- **46.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:928; state="uncertain"; repeated 12 times through 48.6s; refs: 33099c7b0dd9484685fcf640c506d5f1, bd5cc6e2effd48efa5a1cc3eac9a78bf, 8332c6bf00a2440985296f52a425fc2e, +9 trace refs
- **46.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:928; refs: 812c53030811413d9f41920e4f41b3be
- **46.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:932; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 14 times through 49.2s; refs: 8c043df347c0498cab4117b17171b98b, d3ca8d49449c489398b4b59b3fb6a7d0, 86f2862ab20a49cd962736610ec69542, +11 trace refs
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:932; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 14 times through 49.2s; refs: 9f2a7fb423b8428b89340dcc2cb89ffb, 43f18d735bec458bb6a2147c1a5b51d1, 02a019282c254fd0b96c9d67e84ef7bc, +11 trace refs
- **46.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:932; refs: 0247ae0e17114ba59fab7cb75e37b2e8
- **46.60s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 29ce210ed554411ea6aaed60b89d5b6b
- **46.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 7657a2e3ab7546bea40aecaa5fd94bca
- **46.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:936; refs: 0ce261576ab24d36818a7c8e3f6c278b
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4b19dddba99b4326abdea1d78ea4085f
- **46.89s | G2** Entity state changed: resource moved; state="moved"; refs: bbd23f23a01741229e5f77e79f147375
- **46.89s | G2** Entity state changed: resource moved; state="moved"; refs: 3972e8d119724af7a9c9dc4a25b38cad
- **47.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:940; expected_effect="produce the documented effect of ArrowRight"; repeated 7 times through 49.4s; refs: 9671da40fab045879c970f95784ffe64, ffa6b35f1e114f969d09446f99a0e4d5, f09fab5dd03b41b792246bab2c8ba1fa, +4 trace refs
- **47.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:940; refs: 28fe1bdb00114226ae9ea348edf5066a
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c9a1326cba864f02b279d888574e9d9e
- **47.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:944; refs: b4f3995c13464af8866fce7c7c67b229
- **47.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:948; refs: cdbef7fa946d451f93ada7f79416d863
- **47.40s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:948; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 024ee0f8e25e4b4691f911083de4c549
- **47.46s | G2** Entity state changed: resource moved; state="moved"; refs: db9d6e54e19c47738c8ca1e08e297fcc
- **47.46s | G2** Entity state changed: resource moved; state="moved"; refs: aaef208390fb4ac59330011247ee8930
- **47.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:952; refs: bcc5aa9c1e8946899c3196f78abeabc0
- **47.60s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:952; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 634675c89d7544b3a5a09b5a688f1dd2
- **47.75s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 289b241b8da942c9a8f52f5903387a7e
- **47.75s | G2** Entity state changed: resource moved; state="moved"; repeated 3 times through 49.16613826202229s; refs: 264fd7a4c62540eba72458b10c7f23f8, cf0df4806bd54a0780d27233eb56fbe1, 6987bdfbfdf24c489546e23f91995b4e
- **47.75s | G2** Entity state changed: resource missing; state="missing"; refs: b4fc882a90aa47e093fb269410302517
- **47.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:956; refs: 44a2434a98284959a465b76ce0c6c9c4
- **47.80s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:956; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: c6a162e7ea954e6fa280699c286b0f18
- **48.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:960; refs: 63c5940026d94371961059eb2b43edba
- **48.00s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:960; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 5869436968e149e68d8b0b5a9d5c0708
- **48.03s | G2** Entity state changed: player moved; state="moved"; refs: 8d352a581b7c494cba15497129613eae
- **48.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:964; refs: 9f86c7133a51438680289cd604bdd844
- **48.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:968; refs: e6ebf2377a9d4502a8cb539d8b93adf8
- **48.40s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:968; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: ad493be6746347bd81da2baf94a525a5
- **48.59s | G2** Entity state changed: resource moved; state="moved"; refs: 8c6075a3807b45b1ac3875f89abf7cc6
- **48.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:972; refs: 4bb87450a17c4c60a19a0327dc76a2ef
- **48.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:976; state="active"; refs: b55f82949140470390b761a7cbb58130
- **48.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:976; refs: b596283e51b24c77a35acf53f8269466
- **49.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:980; refs: bdea7278fafd44588ca6d2c3c648dfd6
- **49.17s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a133d20ee10f478ab4927dbc569e32cc
- **49.17s | G2** Entity state changed: resource missing; state="missing"; refs: 8e115183746b4dcd9191c5b2c59b5e11
- **49.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:980; valid=true; value=33.0; refs: a284c0a7e9044f3aba7c967fd1cc534c
- **49.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: 0fb4e7e9f2e14fb1ac08959c54225901
- **49.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: 841bb29d786347629bab80a58f7db20c
- **49.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: 4c9cc7e788a944d1bd2a61e6367d25cf
- **49.20s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:980; reward=0.0; refs: ccd1ccf81cd5446da90a7ad34f39ea7b
- **49.20s | G5** reward.objective_event: Score; obs=gga-1:blarglike:980; reward=0.0; refs: 102f1f843e53477caf6b9b0043f0d140
- **49.20s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.98, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:984; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 33578b17425f4bafb73c0684feea5580
- **49.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:984; valid=true; value=32.0; refs: 9d0c7b0ff11b4d4b80043332671efed5
- **49.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: 4f87db77fcb3478bbc896d754a361357
- **49.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: ff999464fdda465db3bf9585d852ad3f
- **49.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: d7d006b52ec34454a19ebc6e636d5629
- **49.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:984; reward=-0.11515151515151514; refs: 5a51ba7de5744517ada2971df5985932
- **49.40s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:984; reward=0.0; refs: 1c0b17586367495496b7daf9ceecc168
- **49.40s | G5** reward.objective_event: Score; obs=gga-1:blarglike:984; reward=0.0; refs: e6d2d4c5cad34fa19763049521c56e70
- **49.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:988; behavior="navigate left"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 9e90f58536cb4106b485dfd0d0f2176e
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:988; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 208dcacd25aa431487c8e86617857143
- **49.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:984; refs: 84a7a5005dce42338b4dab0f93001d1c
- **49.40s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:988; refs: b99cad15782747928210e4bc78a6803b
- **49.40s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.98, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:988; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 35c04a851faa4d9e824105b6553d8a68
- **49.44s | G2** Entity state changed: resource moved; state="moved"; refs: 343c730ac53f4023bba73157a1458b7a
- **49.60s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowLeft"}; refs: 8e0e03430f254e24a62c0dd97ac02dd4
- **49.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:988; valid=true; value=31.0; refs: 8b8fb81dd4794cb6bc9e81ed09ca7a05
- **49.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: 51101f191d3043bc8760cbc069f1ff2f
- **49.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: 72b00ba721e2497aab71ed848649d4d0
- **49.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: 988b5d09d0e54e008ef44cede554ae3a
- **49.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:988; reward=-0.11875; refs: e6bb0c1b102f47c784e44fbaa329eaf4
- **49.60s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:988; reward=0.0; refs: 38c15e124c9b471f8cc97cf482300cca
- **49.60s | G5** reward.objective_event: Score; obs=gga-1:blarglike:988; reward=0.0; refs: 34b5e41e981844df9f9a1fc6f6e83afe
- **49.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:992; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 5 times through 50.4s; refs: 295b796aa796439bb88c78c804b75c2e, 5ebbd504da50420ba96461159c4e4a8e, 7a084cf4bff84f8b8ef5da318456cd25, +2 trace refs
- **49.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:992; expected_effect="produce the documented effect of ArrowLeft"; refs: 8db50a7faf4148e289bb4ab1c81f10d8
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:992; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 50.6s; refs: 3c7bb3e2bee04b64a9b95be8cf9676d0, ecbb77b6bed043e5a5ed08741be266c7, c82961fb9a0743ee858355de8c41454f, +3 trace refs
- **49.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:992; refs: 6863f7482ce940d0a04d8dfbbfc4724b
- **49.60s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.98, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:992; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 1dcc6836e71c4f7e8105388b46cf4fe5
- **49.72s | G2** Entity state changed: resource moved; state="moved"; refs: a7791f571e544ee1b5eb1992702fc529
- **49.72s | G2** Entity state changed: resource moved; state="moved"; refs: 7522fbcf3ca74e1abe25593ea24ed2d1
- **49.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 882ec73b7c294ba2b2126c0a5e325e65
- **49.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:992; valid=true; value=30.0; refs: fdb85db597a14797bbc2540a7576a4ff
- **49.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:992; valid=true; value=1.0; refs: 35dd3135c21a4edf99c58adadaa6b9f6
- **49.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: 779a9357283c419ba9e51c81d96250e1
- **49.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: 5b728835f9ea4ac896d38fb850b0086e
- **49.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:992; reward=-0.12258064516129032; refs: e69ed1fd673a4aa497929e305738a353
- **49.80s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:992; reward=0.0; refs: 982b63f727c64b43b728c21a2378fe87
- **49.80s | G5** reward.objective_event: Score; obs=gga-1:blarglike:992; reward=0.0; refs: b9de7c8fc44a42df9163b36205ef6770
- **49.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:996; refs: 0bc34f003fac40c78e47df24c287995b
- **49.80s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.98, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:996; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: f59f288a27804b5a80adb89bba94ee61
- **50.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:996; valid=true; value=29.0; refs: fd47d96a75e645d38594fe2e60e6b195
- **50.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: cd28d2958e8949cf8385bf20fb958133
- **50.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: 48c429842e0847febc225c36a61d58f0
- **50.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: 25742fbdc63546b7a4a235a33a233430
- **50.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:996; reward=-0.12666666666666665; refs: e33f980701bd4cf199ea5da3688980cb
- **50.00s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:996; reward=0.0; refs: 3114d0d45b004649b08ec4fa386618ba
- **50.00s | G5** reward.objective_event: Score; obs=gga-1:blarglike:996; reward=0.0; refs: a3ba157f9c4f44659b208584998250a0
- **50.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1000; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 50.4s; refs: 9655b24fff544209a3b34f92eeee96de, 08181ab4a3c64a5ab74ca68669b0a396
- **50.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1000; refs: 1101c8de7b5d4fc99d3fc8228432752a
- **50.01s | G2** Entity state changed: resource moved; state="moved"; refs: 772f429f655a4f59ada928dab6fea0b0
- **50.01s | G2** Entity state changed: resource moved; state="moved"; refs: 90c46b8de510451fa177749084c6e970
- **50.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1000; valid=true; value=28.0; refs: 2b041a3bf2944f2ba6b838afc2f57db6
- **50.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: 34e637b4000f47148661ee3cfd59c5d2
- **50.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: 7fafe83b43ff4d3ca6c619b7c03e0aef
- **50.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: 340523a7de5d40a6ae144dd9095fa0a4
- **50.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1000; reward=-0.13103448275862067; refs: 6e321950f497432189d8ad9a70e2e1b4
- **50.20s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1000; reward=0.0; refs: e4520d8e38ec4cabafe10b0c40561838
- **50.20s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1000; reward=0.0; refs: 2bebbfaf351f4a3997328978ad0fa0a6
- **50.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1004; refs: 527839a9a0f341839078ab8a7dfb5301
- **50.29s | G2** Entity state changed: resource moved; state="moved"; refs: 0d07b5e3faf74d0482ebaf42eaa5b6cd
- **50.29s | G2** Entity state changed: resource moved; state="moved"; refs: 212dd1e0c6eb4f7690c6070ff1af38fd
- **50.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1004; valid=true; value=27.0; refs: c82ada0fb6e5488a92d38ee0ef4a32f7
- **50.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1004; valid=true; value=1.0; refs: c0dc7ca1e40540fa8219ce3a28c9c00e
- **50.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: 6c86e44e791c4ac2afebfe22b3fe8ef7
- **50.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: 975c7aed453e4eb8b851b60c405129ea
- **50.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1004; reward=-0.1357142857142857; refs: 26dc6b675bd7442ab17ff67e3f9fa25a
- **50.40s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1004; reward=0.0; refs: d4b00ccae8c54a2394402f8c91453911
- **50.40s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1004; reward=0.0; refs: 6ed77d0fe4d34b05a5a618ef863a0b3b
- **50.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1008; refs: d96db17dcfa646caae6eb5090289645a
- **50.40s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.98, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1008; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 411a93b6e5e54189b06127c0d5cd948e
- **50.58s | G2** Entity state changed: resource moved; state="moved"; refs: fb50ee5c42204b5dbc2fd4adba5c8829
- **50.58s | G2** Entity state changed: resource moved; state="moved"; refs: fb25f0709ced446caff0da42132c8754
- **50.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1008; valid=true; value=26.0; refs: 7c1b8e79363f4aeaa2602b2f3af9af89
- **50.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: d080bd5ce4b54518bddd9d4e48d76462
- **50.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: 814132d8ef6e4bf0ab6124800cbb7e92
- **50.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: 16c4059ec807444a849e7bda71c3db12
- **50.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1008; reward=-0.14074074074074072; refs: 13e1061748854cf49cd5ddea3ea65617
- **50.60s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1008; reward=0.0; refs: a780c0c39077425db89191f616d60698
- **50.60s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1008; reward=0.0; refs: 6ad457542aae448c86dffeb6c299c31e
- **50.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1012; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 1f1c54cbc4e94c849708e844ec3dffe4
- **50.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1012; expected_effect="produce the documented effect of ArrowRight"; refs: 5e4d62d80c2d4eb39eae66d8e9e3150d
- **50.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1012; refs: 321387e649f14376b654ed5b6551b87e
- **50.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1012; refs: b6b7c5bb58b6469a863e88a0edc5894b
- **50.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1012; valid=true; value=25.0; refs: 0881e349a0424795a49a827109225a62
- **50.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: 98e45e50235d4f3a8a3bcb9a58a6918f
- **50.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: 8e2f3e9c935a460385ff43a7350f1d63
- **50.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: eecdf1dd6d0e485d89c3ee6f7c5d3e25
- **50.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1012; reward=-0.14615384615384616; refs: 87740d5fd36a4585a341cdc363256f52
- **50.80s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1012; reward=0.0; refs: e7bc516804f2466c89b17738875992a4
- **50.80s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1012; reward=0.0; refs: 3b45da96460740e3ab97a4e68a2152ca
- **50.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1016; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 242713a3820f4410930a1fcc811310a7
- **50.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1016; expected_effect="produce the documented effect of ArrowRight"; refs: 2b74679730fd49f99c4b3e5dae12cdd5
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1016; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 56.0s; refs: 2d2775d154b94e9982c3965e647ffd9c, 04aaba99620842529cb4ca4c490da659, dc60c70838b943c2ad404124aa952246, +24 trace refs
- **50.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1016; refs: 9c8e47a09bd84899bcc9d4047966031c
- **50.80s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.98, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1016; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: ce479e0cb8324c19b86e00d4228d9621
- **51.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 2a199c7d9eef4258a7afbd85d3350080
- **51.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1016; valid=true; value=24.0; refs: 6d4a9644bf91439f838db122a072c148
- **51.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1016; valid=true; value=1.0; refs: 29da5fb2e4a343c5bebd98a7f0498231
- **51.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1016; reason="extraction unavailable or outside expected range"; valid=false; refs: 02d12cdd83cd44b391a135068d13ba4c
- **51.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1016; reason="extraction unavailable or outside expected range"; valid=false; refs: 1779d844d444481b91cd790312783cd4
- **51.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1016; reward=-0.152; refs: 00946a2d7a474a98aae358e392fae3ae
- **51.00s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1016; reward=0.0; refs: 7526d1e5eaf74b87872b247d76cb614b
- **51.00s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1016; reward=0.0; refs: aa3b00199f8b4cbb8cb81b2eaca1c157
- **51.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1020; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=appropriate; repeated 26 times through 56.0s; refs: 4047453ae53d452b8260e7f2ede7e6b5, c347f9d1cd5c4de88e5aace52478aebb, eec07d9111cd499c8d5d22e78af97c81, +23 trace refs
- **51.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1020; expected_effect="produce the documented effect of ArrowDown"; repeated 27 times through 56.4s; refs: 0769497c269e4d23a124a001fe1f3599, c72a9946b6b24e5fa5b485c3e8e8aa91, 3c8bc82983e64bdc8a4260d033493703, +24 trace refs
- **51.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1020; refs: 557b743958f64703a500f0aa182c1814
- **51.00s | G2** Spatial snapshot changed: player=entity:2d727ea8e6:yellow_robot:1, identity=0.98, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1020; player_track_id="entity:2d727ea8e6:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: d8fd90c2149d4721aeb8b3edda494906
- **51.14s | G2** Entity state changed: resource moved; state="moved"; refs: f6dfe5f4d774465da7a2919829b27047
- **51.14s | G2** Entity state changed: resource moved; state="moved"; refs: dd50a83b152348bc9ba8909965e7311c
- **51.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1020; valid=true; value=23.0; refs: 911e7e15e65f4d80b68c08f2df63f84b
- **51.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: d46f259c5b2c4fe292116738f88a9b54
- **51.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: de2ed73248664389ab124bcda0c68b0f
- **51.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: a8374348795044bd8d24299cff682376
- **51.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1020; reward=-0.15833333333333333; refs: 40014759188f46e7a82659ef6b12d3cb
- **51.20s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1020; reward=0.0; refs: d8c263e3622f4b31a232f0ef05e7d2c0
- **51.20s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1020; reward=0.0; refs: ac170a6ee84f4d2cab544da8042d0d3a
- **51.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1024; refs: a03dd8eaf52146308124e654a5c807f7
- **51.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1024; valid=true; value=22.0; refs: c3fed161372b47fba5f9bbb9d9003c2b
- **51.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: dc34af7552ec4c9dbe0edabf0f783f27
- **51.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: 273734d36ee44908b69eb829577f79d7
- **51.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: ce238ddf56124267861b2c6ae6adc93e
- **51.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1024; reward=-0.16521739130434782; refs: 69a63e1e29794c119c80c8bc360aa370
- **51.40s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1024; reward=0.0; refs: 87ba67518e5a4eaf8103ebb17c8658d1
- **51.40s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1024; reward=0.0; refs: 568e04c9c8cd42edbc73bdb9cfc7fa8d
- **51.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1028; refs: af2b71d3e29d43e09f7f6b405c37fef4
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: a3cdd712547f4bf9b2b73a65f7bbf8ec
- **51.44s | G2** Entity state changed: resource moved; state="moved"; refs: 308996286fb6482f81e8f1fac2867c86
- **51.44s | G2** Entity state changed: resource moved; state="moved"; refs: 52da107171da446d8e7d95032b3c8720
- **51.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1028; valid=true; value=21.0; refs: 2eb7ae7ac26a4794a24f16a97ee71109
- **51.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1028; valid=true; value=1.0; refs: 1896b81a5c044943a4650d56d94df3ee
- **51.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: 6296b295a0bb42128ff1b5a09c73da96
- **51.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: 74137960dee04199a06bcf0ebc058509
- **51.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1028; reward=-0.17272727272727273; refs: a967f61bb81c4c6fa752bc2532c363fe
- **51.60s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1028; reward=0.0; refs: 8a81e4a2a86b4760b509804a8cb2881d
- **51.60s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1028; reward=0.0; refs: bc4a22f6ee44442691051ed7125197e3
- **51.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1032; refs: 83c73793cf4f4c14bb17675bbd87b56b
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: be9e584def0644f2bc87d5276d3caee3
- **51.73s | G2** Entity state changed: resource moved; state="moved"; refs: 1a71167bb3dc4e0488579fade1233505
- **51.73s | G2** Entity state changed: resource moved; state="moved"; refs: e609dd16f6164c728ae037eb76583f32
- **51.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1032; valid=true; value=20.0; refs: 4707d74ad0b64934a49db7e514a9e817
- **51.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1032; valid=true; value=1.0; refs: 2f2682d09f0e494d845b2dc6313654fa
- **51.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: 29b32c4dd4f945bcbac38a89923a8d45
- **51.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: 7d38096ac03542059ae84ced60d4889a
- **51.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1032; reward=-0.18095238095238092; refs: a98fcb83d7f94842b94430377664205d
- **51.80s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1032; reward=0.0; refs: b5b4a3b5575d4aa4b528ce6350e7d2db
- **51.80s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1032; reward=0.0; refs: 39e137ead9254866bafc793158639f28
- **51.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1036; refs: 3cd26070dd174a9eb26511ab22ad351d
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 9ead0d78c4d64d1b892d11170d0d8487
- **52.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1036; valid=true; value=19.0; refs: cbabfb1671a248838749ff87162f2d56
- **52.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1036; valid=true; value=1.0; refs: f0afa1db44234ebb811d687a97576eb3
- **52.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1036; reason="extraction unavailable or outside expected range"; valid=false; refs: 086f764425ae45eeb5a59add7b5ed550
- **52.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1036; reason="extraction unavailable or outside expected range"; valid=false; refs: b39ae8e19e8042348f0bf5057779155a
- **52.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1036; reward=-0.19; refs: 3aa4da331b4b475e9f53ad8257ebe726
- **52.00s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1036; reward=0.0; refs: 95b444e87f164f338268f8354c3e5fe7
- **52.00s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1036; reward=0.0; refs: 7df6f9d5bd974399aaa39517f9b9eb75
- **52.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1040; refs: f2ed2ef953424f55ac61dac4e14a2aab
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4367d21a58834c1fb529f2598339d226
- **52.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1040; valid=true; value=18.0; refs: e64417bdec214c628e3b0569657b7c06
- **52.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1040; valid=true; value=1.0; refs: e2cdb786563d417ca390a131a3730d6a
- **52.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1040; reason="extraction unavailable or outside expected range"; valid=false; refs: 333922d616c44e2fa007e3ea57a74283
- **52.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1040; reason="extraction unavailable or outside expected range"; valid=false; refs: 27788de1eb8f4e67929e39f9b8858e55
- **52.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1040; reward=-0.19999999999999998; refs: 104abbc794034fc59e5a86366b9847c8
- **52.20s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1040; reward=0.0; refs: a3aeb629684342adb6462eda7e0cd9ee
- **52.20s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1040; reward=0.0; refs: 541f3357d08a47308848602e88985535
- **52.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1044; refs: 83e1e2a8035941739f0e9e1d78f8c8a5
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a606004d2c3d48f4890a675103a9375b
- **52.29s | G2** Entity state changed: resource moved; state="moved"; refs: 8835383af2b346ff8e7a20861eccd601
- **52.29s | G2** Entity state changed: resource moved; state="moved"; refs: 988b697747634d77a52d4ad17d55d0bb
- **52.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1044; valid=true; value=17.0; refs: 3a72e779a30045daba3bd2810fba737d
- **52.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1044; valid=true; value=1.0; refs: b91a36a17bb24341ae7e65017d3e9863
- **52.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1044; reason="extraction unavailable or outside expected range"; valid=false; refs: 6f54b374e700482b9445ace538b7c93c
- **52.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1044; reason="extraction unavailable or outside expected range"; valid=false; refs: c72a1ce16dea42d5acfa03de3c24e0ec
- **52.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1044; reward=-0.21111111111111108; refs: 15cbe6b57cd2407891190b573d4ec36e
- **52.40s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1044; reward=0.0; refs: 9cd68ed9fdf6463fadd8b8d852b86bf9
- **52.40s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1044; reward=0.0; refs: 936be559b2ef41b59141269b03e9e10c
- **52.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1048; refs: cfee1ad3f8c2482fad7e343acd8f542a
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: a91343b75f2b438ca259b9ab7ae5508c
- **52.55s | G2** Entity state changed: resource moved; state="moved"; refs: 2369fbfca876423b846a11db34088759
- **52.55s | G2** Entity state changed: resource moved; state="moved"; refs: 79b30bb66e154adbb89f03f15a2e0b57
- **52.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1048; valid=true; value=16.0; refs: 85f19209b04d48e59d7164c5cfe0b7e4
- **52.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1048; valid=true; value=1.0; refs: b5ca9f4194534ae29b032783116856fa
- **52.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1048; reason="extraction unavailable or outside expected range"; valid=false; refs: cf7b31fb536f405aa7e7756ee080ef44
- **52.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1048; reason="extraction unavailable or outside expected range"; valid=false; refs: b5dd6011019e48ddacc14878fdc7d339
- **52.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1048; reward=-0.22352941176470587; refs: fb7095a841134c6ca5adb83e43f9840a
- **52.60s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1048; reward=0.0; refs: d656b0b012324a799820f6da5f2d0812
- **52.60s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1048; reward=0.0; refs: 0cb72c45ab054ae2baab9721d252cc1c
- **52.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1052; refs: ee334d06eb044a71815cd98766794661
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: acee89dbb8c345368a7517d9a4c08d42
- **52.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1052; valid=true; value=15.0; refs: 423ea99e73064e4c964244fbd3d1938c
- **52.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1052; valid=true; value=1.0; refs: 299ee80dec1c499cb092254c378fb31a
- **52.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1052; reason="extraction unavailable or outside expected range"; valid=false; refs: ee99b066585542c19eafb50e4a12d4a3
- **52.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1052; reason="extraction unavailable or outside expected range"; valid=false; refs: 1894cd1fb6ee40d1bfa2c2f1ede66b76
- **52.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1052; reward=-0.2375; refs: 0218105015524ba8a6ca74048b945ad6
- **52.80s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1052; reward=0.0; refs: 7b81fc42e51a492aa74ec26e4600d0c2
- **52.80s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1052; reward=0.0; refs: 6c67623f4dc3469daea01ad44965b4d5
- **52.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1056; refs: 6d810c3d71134e8e8beb8e7d67699dfc
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: bac1609708284d03be0f1083d4f038bc
- **52.84s | G2** Entity state changed: resource moved; state="moved"; refs: b7ddc91171524a85b4187c83489b6b0a
- **52.84s | G2** Entity state changed: resource moved; state="moved"; refs: c89509f46c054f81adb993b2e9377876
- **53.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1056; valid=true; value=14.0; refs: 13dc9d51e5934831a0770f5886586f0a
- **53.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1056; valid=true; value=1.0; refs: d6047aad13704c3082de7edf70c289b9
- **53.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1056; reason="extraction unavailable or outside expected range"; valid=false; refs: 29d733f11017457f8eac912c7de061fc
- **53.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1056; reason="extraction unavailable or outside expected range"; valid=false; refs: e5648dc79be14d3c96464df15e3872de
- **53.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1056; reward=-0.2533333333333333; refs: 6dc15ab090334f10849b21f336d588f0
- **53.00s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1056; reward=0.0; refs: e3746307dd67427dbab4acc32e6f15b6
- **53.00s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1056; reward=0.0; refs: 644751113c244755918879e74e6e40c5
- **53.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1060; refs: d306eba391f74587b1d1a0514184c40c
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 23017f33f6de40e9a25b6f73be2e08a5
- **53.12s | G2** Entity state changed: player moved; state="moved"; refs: 45106ea9ecce4aeb92345638782cec27
- **53.13s | G2** Entity state changed: resource moved; state="moved"; refs: dc25d10f7aee4af7abb0517663233e4c
- **53.13s | G2** Entity state changed: resource moved; state="moved"; refs: 0e96272a9f4a45deb302d705cd3b43b8
- **53.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1060; valid=true; value=13.0; refs: 19a99f27496d41d68bc2f86a67b8aa3e
- **53.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1060; valid=true; value=1.0; refs: 62e61ba09a164498835baac53e9fa786
- **53.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1060; reason="extraction unavailable or outside expected range"; valid=false; refs: a98b53cee2d6460296c6cf3605e03d6b
- **53.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1060; reason="extraction unavailable or outside expected range"; valid=false; refs: efa2597121b94b7a8ae5b373e4aca476
- **53.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1060; reward=-0.2714285714285714; refs: f3ed860be9e9434d91c65e2a27974c6b
- **53.20s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1060; reward=0.0; refs: ae6d70e2515c42c19dede746d60196c0
- **53.20s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1060; reward=0.0; refs: 563d6384bcc44c02bdfde7ddd5bd3ec2
- **53.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1064; refs: da8a4072127c4b9ea48831317386fb0b
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1edda37832b143db8e0637f382b2d292
- **53.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1064; valid=true; value=12.0; refs: 32b8d8d0e9c74735b8238224d15915b4
- **53.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1064; valid=true; value=1.0; refs: 1313044f055c4b59afa80d242c36712c
- **53.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1064; reason="extraction unavailable or outside expected range"; valid=false; refs: 57d66ff65a464e319e150da00b5fe003
- **53.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1064; reason="extraction unavailable or outside expected range"; valid=false; refs: e694f85e8c7149b48d117c803e67be3b
- **53.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1064; reward=-0.2923076923076923; refs: 0a3b973c471d45ee9bf96318579d6ecd
- **53.40s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1064; reward=0.0; refs: 36dc6c0cccea49b8b493a27d0378d497
- **53.40s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1064; reward=0.0; refs: 22b9d800bcbb45c68c828e2b7ddfd5b1
- **53.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1068; refs: 537979fa6e654d98bcdaceb5e67cdd9e
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f7ea22e676c24abc9924a83c7e53b063
- **53.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1068; valid=true; value=11.0; refs: b204d4092eeb44c0b5e5afbdf24cd72e
- **53.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1068; valid=true; value=1.0; refs: 206438b0b6a64225bad45ef59ac8cda8
- **53.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1068; reason="extraction unavailable or outside expected range"; valid=false; refs: 53a9adebafde4742b8f75b18349dedcf
- **53.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1068; reason="extraction unavailable or outside expected range"; valid=false; refs: 9de6768d7f894e2e826264be9af95a85
- **53.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1068; reward=-0.31666666666666665; refs: 8b875521b5cb4810bb2a820b4dd8ba29
- **53.60s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1068; reward=0.0; refs: 86f60ad0c5804e5b9f28385d2d3762fa
- **53.60s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1068; reward=0.0; refs: 7e335179108b405497db921ad06a8a6c
- **53.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1072; refs: e49007778b98480c9bf26016d47deb77
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: c718d62423354bd0beec073d385c6422
- **53.71s | G2** Entity state changed: resource moved; state="moved"; refs: cbb3f7e53a2149dda5bc9bdd4b7a8ed8
- **53.71s | G2** Entity state changed: resource moved; state="moved"; refs: 231d42a85540420c8a2dfc001b8b805e
- **53.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1072; valid=true; value=10.0; refs: dadab41d03104624a32567552b35dc71
- **53.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1072; valid=true; value=1.0; refs: 75600dd9ad1a4fb7a955aa758477eb92
- **53.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1072; reason="extraction unavailable or outside expected range"; valid=false; refs: d0cf850844274e22a604bb01e28a06a4
- **53.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1072; reason="extraction unavailable or outside expected range"; valid=false; refs: 2e48c4a0010c4420a35bccc7e95cacc3
- **53.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1072; reward=-0.34545454545454546; refs: c4e4a8a657974755ad4511b88164ca3c
- **53.80s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1072; reward=0.0; refs: 893947a639dc4891afc37ea30398f5e4
- **53.80s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1072; reward=0.0; refs: 4204b2675fb54913b567ecf53ae4466e
- **53.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1076; refs: e675097ffb2742d39ededa190df187b2
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: dc5c7fac8637488cbab608bbc23fb948
- **54.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1076; valid=true; value=9.0; refs: 5bc3e12872bb4a5dbc33a5d061f3c905
- **54.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1076; valid=true; value=1.0; refs: 76c3d0e3c808461a8c16f8aff24de037
- **54.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1076; valid=true; value=1.0; refs: 751f5c4aa4f34761a3c20d9926d9ded6
- **54.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1076; valid=true; value=2.0; refs: 651440593da54a38a137f9a8b4669884
- **54.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1076; reward=-0.38; refs: a7ff60cc1f0e472b9613497e0179ec87
- **54.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1080; refs: 43f88335c3064c41b8ef9e0845aa6782
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 9ddf7d90cf974805b7f99d8a6b9101e3
- **54.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1080; valid=true; value=8.0; refs: b9cbc227b0cb47cfb6551ed17360bd17
- **54.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1080; valid=true; value=1.0; refs: 40c2892db37e4e68bb999da3556e1328
- **54.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1080; valid=true; value=1.0; refs: 8fa41b7a5df84c42a0db6a53822ccc1e
- **54.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1080; valid=true; value=2.0; refs: 08badd6e7a4549bba138acd55bc482eb
- **54.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1080; reward=-0.42222222222222217; refs: a02f7bf3a89745ce896d8e64a700eabb
- **54.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1084; refs: 3a671aff64ee47839a7800984e6369e1
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 15f778cfc57d4ff8bac474caa3140fcb
- **54.33s | G2** Entity state changed: resource moved; state="moved"; refs: 52c77cbf30364d03b50185aad04f28ec
- **54.33s | G2** Entity state changed: resource moved; state="moved"; refs: 07f40daffbff485187eef6f52317e3dc
- **54.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1084; valid=true; value=7.0; refs: 14b8d0655ce44d338ad06a7788b49832
- **54.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1084; valid=true; value=1.0; refs: 1970245d32724c04a6eba080af02057d
- **54.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1084; valid=true; value=1.0; refs: b07c2647a5e34f0eac63c1251e54362a
- **54.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1084; valid=true; value=2.0; refs: 3a003885c17445d2979862931ce36061
- **54.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1084; reward=-0.475; refs: a3fb90b5a1d04a89a05e003e8ea5f465
- **54.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1088; refs: 1fafe90ad6fa479aac42a4b0eb6dea9e
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: afb2019b9be742c5aaa0ec3c2544f2fb
- **54.57s | G2** Entity state changed: resource moved; state="moved"; refs: 5cf7e329d0d748989a748dfb2e822c0c
- **54.57s | G2** Entity state changed: resource moved; state="moved"; refs: 4762387d5c294dd3804dd74d142e7674
- **54.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1088; valid=true; value=6.0; refs: 3701c08abd144a83bf1a331816402fb7
- **54.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1088; valid=true; value=1.0; refs: aa8f3e2c23ad49f594f1e7f9c222138e
- **54.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1088; valid=true; value=1.0; refs: c60703f0655c4d86a2295dc353b837cf
- **54.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1088; valid=true; value=2.0; refs: c48672a143554544893c69421117c10d
- **54.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1088; reward=-0.5428571428571428; refs: ed55ec55c77c462cb99fbdc01128ecc5
- **54.60s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1092; refs: 68f26dc70ae346f9be1714aee836f669
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 79ef6806fea84c6a81c629ca9def1749
- **54.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1092; valid=true; value=5.0; refs: 7dafc572da094ed98eaf66c61c2623c4
- **54.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1092; valid=true; value=1.0; refs: 4dc887bcba7c4969bc0d52d099d93c03
- **54.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1092; valid=true; value=1.0; refs: cda9c3cff1904541a6fb93cabb28417a
- **54.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1092; valid=true; value=2.0; refs: 91e2e03200b647ca90d9a2d0bdf7ffef
- **54.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1092; reward=-0.6333333333333333; refs: e96e1449625b4fefb71e266f26b3117b
- **54.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1096; refs: 75bfdd4eecf8401ab4a258686d41f5f7
- **54.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1096; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 66f54112b9cc4226beb33c43022d701c
- **54.84s | G2** Entity state changed: resource moved; state="moved"; refs: f8631c4f8b4d473a9772e7fd46d45dcd
- **54.84s | G2** Entity state changed: resource moved; state="moved"; refs: ed1ac83a52cd44a3b471324d75ab8abd
- **55.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1096; valid=true; value=4.0; refs: 79be3362ada047fdbf1f56d717ee7109
- **55.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1096; valid=true; value=1.0; refs: c3f76f11157a40948236a8b20a605399
- **55.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1096; valid=true; value=1.0; refs: d4da8c063a434217b4299f343b8bcd03
- **55.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1096; valid=true; value=2.0; refs: 7b1d122ad9f74651bef766093ac5095a
- **55.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1096; reward=-0.76; refs: 0cd5f8bb6fe54b60bfcc1288b1128a8f
- **55.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1100; refs: 4038eb02bf67457dbfb6478ad05e3c9b
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 80bc446da04c42089d856cb8e692c3ce
- **55.13s | G2** Entity state changed: resource moved; state="moved"; refs: 824c65446b484cdf96e837a33367f511
- **55.13s | G2** Entity state changed: resource moved; state="moved"; refs: 038fcd492b7b4a55a19a52466128447f
- **55.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1100; valid=true; value=3.0; refs: 7d02788864d84d4fa2f04608a412c41f
- **55.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1100; valid=true; value=1.0; refs: c8c41c30b4d94fcb8ffc4c654ee1674c
- **55.20s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1100; valid=true; value=1.0; refs: b0eeaddc40914c5ba998a1771d203388
- **55.20s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1100; valid=true; value=2.0; refs: ad47c34cb4ba4223b25a6a0e61ab6265
- **55.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1100; reward=-0.95; repeated 4 times through 55.8s; refs: 4d4752a93f564cf5a5a272189af87788, cffd95a406fc432d892fbe5b465f2602, 660222e07bea4aa89c8be4a10f8f728e, +1 trace refs
- **55.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1104; refs: 9f16a6f1016a4ace890bf73593fcf829
- **55.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1104; valid=true; value=2.0; refs: 31d160eed95844ba899a2e8ccf13540b
- **55.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1104; valid=true; value=1.0; refs: 85117892f4cf437a9d2a2e7f4213710e
- **55.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1104; valid=true; value=1.0; refs: 1af40cce871d42ef8036419a531b8a17
- **55.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1104; valid=true; value=2.0; refs: 6bbda4bd5ce2490f83abb54b82a40632
- **55.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1108; refs: 1d64ca6b37d341e19fe92919fd7eca8d
- **55.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: 777db4b4ed99468d9611dd01f79d6e81
- **55.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: fe560483398143e0a1ae4194ac746876
- **55.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: e3694cb9abb94b0f91a7e5834835f116
- **55.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1108; valid=true; value=2.0; refs: f8cd91d257124997971b28e2bc0f5771
- **55.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1112; refs: 0ae7470111bb4c4fb0cde5b557f9238a
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 626b6ab5c7d040d397e6234f9204af19
- **55.69s | G2** Entity state changed: player moved; state="moved"; refs: 2e5188d6ef884cd88545644e42bc9218
- **55.69s | G2** Entity state changed: resource moved; state="moved"; refs: 0f52d172b4754f6abe3bc987439cd5d2
- **55.69s | G2** Entity state changed: resource moved; state="moved"; refs: 44fd903e277c41f3b4cb40d52a8645a1
- **55.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1112; valid=true; value=0.0; refs: fb3d589e8ae4464ab273ae31778e3643
- **55.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1112; valid=true; value=1.0; refs: 83740841301a4657aa6273936e871fce
- **55.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1116; refs: 10b27343323e4dc7a115c44c165041d1
- **55.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1116; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 50e5abb9faca4a9296de430f076225aa
- **56.00s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1112; valid=true; value=1.0; refs: 5dcd94e171bd484d859ad01611ddb4dd
- **56.00s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1112; valid=true; value=2.0; refs: 8797a3ea09ed40b48180523a1030e1c6
- **56.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1120; refs: e927dbf3c89747a2aa705ed430352cc5
- **56.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1120; refs: c6e8785b10c54e33a9a891d05889a9c9
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 080f32e8d33a472cbb20a1148fbbedc7
- **56.25s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1c37fffb2046460194f2582411947b2d
- **56.25s | G2** Entity state changed: resource appeared; state="appeared"; refs: fbd9fa2f982b4646af7a00e2ca96721a
- **56.25s | G2** Entity state changed: resource missing; state="missing"; refs: 2b58fb57e40840b3b3a643e961f086ee
- **56.25s | G2** Entity state changed: resource missing; state="missing"; refs: 9bcf0362d82047d39fd56ba7c17610b1
- **56.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1120; valid=true; value=0.0; refs: 5d2a104702f84b2aa881166c62a18a45
- **56.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1120; valid=true; value=1.0; refs: ba9489ccb0bf4afe98198db2d194239d
- **56.40s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1120; valid=true; value=1.0; refs: 787766cc05d242dcbf90ae8c363cec63
- **56.40s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1120; valid=true; value=2.0; refs: 5da3934f5daf4fddb8e4186d8b4416b6
- **56.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1120; valid=true; value=1.0; refs: 53b6a089e7194f49b48894c9a4f45b79
- **56.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1120; valid=true; value=2.0; refs: 103b1757c613432aa0ca06790a3cd651
- **56.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1128; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=inappropriate; repeated 9 times through 58.0s; refs: 65960fe4504e43f28fdd52ac17410c23, 8e7fd380deac4adc9cd40176b5b95d73, 1f0e05faf7b0428f950b0b337c3b2f4d, +6 trace refs
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1128; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=inappropriate; refs: b4fc9339cafb4d4eb1f226ad8d29a865
- **56.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1128; refs: 6a32e54a18af49c59e512f4d41ada073
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 2eb5f92da0dc4a79a40c8223038527e0
- **56.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 077bee9041434e8fac841e8b7f224eda
- **56.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1128; valid=true; value=0.0; refs: dcfe83be79f6446b87d30c5fd26102ac
- **56.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1128; valid=true; value=1.0; refs: 66d7dd648894456cbec3017a58f3ddd8
- **56.60s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1128; valid=true; value=1.0; refs: ab58263ebbfd43f9a689685387d2bf7b
- **56.60s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1128; valid=true; value=2.0; refs: 693d9f9f8fda4c6c84d730787dbcd02f
- **56.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:1132; state="success"; refs: 611f41213afa4f70b233cec4b6ce0486
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1132; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: ec0f563a49034332a28995a53efb5e2e
- **56.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1132; refs: beff4f1558664f459c8744862eecbecb
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9d90605530af450aacae1297fb829ed9
- **56.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 273864fe31ff4078ad9a0bdab63627c6
- **56.80s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1136; reason="lifecycle_epoch_or_applicability_changed"; refs: 3d59173fb6644a62a5566879556f7e0e
- **56.80s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1136; reason="lifecycle_epoch_or_applicability_changed"; refs: 66484526903c43fea8f472265517a124
- **56.80s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1136; reason="lifecycle_epoch_or_applicability_changed"; refs: c04a425f64284aa595dccdf58334367a
- **56.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1136; reason="lifecycle_epoch_or_applicability_changed"; refs: 5d5c09b9d81b49efb6b1808d37253a3f
- **56.80s | G5** reward.measurement_skipped: Floor; obs=gga-1:blarglike:1136; reason="lifecycle_epoch_or_applicability_changed"; refs: bb3b0d4d00a84fd78ad8a1f21a69e874
- **56.80s | G5** reward.measurement_skipped: Score; obs=gga-1:blarglike:1136; reason="lifecycle_epoch_or_applicability_changed"; refs: 13a819b07847412badcc98399fc51e61
- **56.80s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1136; reason="lifecycle_state_not_applicable:success"; refs: 1fb16fa0513247459278dd1dce3b21fb
- **56.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1136; reason="lifecycle_state_not_applicable:success"; refs: a369e0c18c7c460e906e5f0edc7bcccc
- **56.80s | G5** reward.measurement_skipped: Floor; obs=gga-1:blarglike:1136; reason="lifecycle_state_not_applicable:success"; refs: e9baba3b877e486f9291619e74786c24
- **56.80s | G5** reward.measurement_skipped: Score; obs=gga-1:blarglike:1136; reason="lifecycle_state_not_applicable:success"; refs: e20e0a54598e4130bae57722e59c5a1f
- **56.80s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1136; reason="lifecycle_state_not_applicable:success"; refs: 88dbaf206dd748d58f7f92f70076ad6f
- **56.80s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1136; reason="lifecycle_state_not_applicable:success"; refs: 6579681ebe884c6c9449a2b01a28052f
- **56.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1136; expected_effect="produce the documented effect of ArrowLeft"; refs: 877f61205fcb4e1f82537de89c2725cc
- **56.80s | G2** Lifecycle success; obs=gga-1:blarglike:1136; state="success"; refs: fdb63b55fb814b3aac5c481cc91793d2
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1136; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 57.6s; refs: 192029bf3039407bad5760ec9c051da4, 0484979c874e49489ae14dce848475bc, baa03bde611842ac9ee89d66d68f59e3, +2 trace refs
- **56.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1136; refs: 72f27ae4eacb4104b8145719d4ffd482
- **57.00s | G2** Lifecycle success; obs=gga-1:blarglike:1140; state="success"; refs: 1e611239284d4f43ab3182b0f699441f
- **57.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1140; refs: f511727bab474b0d93a487e659576fd9
- **57.12s | G2** Entity state changed: resource moved; state="moved"; refs: bb7196d2b79e43069dd1e39d745a2963
- **57.12s | G2** Entity state changed: resource moved; state="moved"; refs: dd5d94580e224680b4637ccc1e981f97
- **57.20s | G2** Lifecycle success; obs=gga-1:blarglike:1144; state="success"; refs: 7f2120494278400ab9d53a94c5fe1892
- **57.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1144; refs: b465f61327504ee78d212020b6d70164
- **57.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7e56722af65d4819bb8e4d89de706f84
- **57.40s | G2** Lifecycle success; obs=gga-1:blarglike:1148; state="success"; repeated 2 times through 57.6s; refs: fb9edc37f8a64ee29443b7bea0199ec2, a6bcb87531274983aa0bdebec21aadcf
- **57.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1148; refs: a7a438adfe93487488f855320ae48fab
- **57.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 49f117201df4463c8bbc65d605c8aae2
- **57.41s | G2** Entity state changed: resource missing; state="missing"; refs: 902b7efbd3d6410c94298d992a81369e
- **57.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1152; expected_effect="produce the documented effect of ArrowLeft"; refs: 41d49bf4d4654adb8ac80646d537a4d6
- **57.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1152; refs: 8ef4e8c6b0154cb582caae469b693893
- **57.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1152; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 30d7bd210ca045a981571bd044a8d689
- **57.69s | G2** Entity state changed: resource moved; state="moved"; refs: caefe5e1a92d4102897f7e26be6ddf31
- **57.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1156; state="uncertain"; refs: a463a849d3744709baf47b2ff122729e
- **57.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1156; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 59.8s; refs: fd756c2216e5494e84d0a30d19381adb, b02bc74d3c95451883607bf30be84315, 59bddac440b04b1c868a83c4d567dc9f, +8 trace refs
- **57.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1156; refs: addac73978c04f898cd39a204f203454
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f1dda003d2a549e193508a764be3960f
- **58.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a459fe3a8ceb449e8d4c2b26d61aee6d
- **58.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1160; reason="lifecycle_state_not_applicable:uncertain"; refs: f508e654005b470ba2cba8d08d7e8681
- **58.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1160; reason="lifecycle_state_not_applicable:uncertain"; refs: 1c910587081349a7a67184290f86946b
- **58.00s | G5** reward.measurement_skipped: Floor; obs=gga-1:blarglike:1160; reason="lifecycle_state_not_applicable:uncertain"; refs: ec3f6d4b5f2a4c20942909a7b43322d2
- **58.00s | G5** reward.measurement_skipped: Score; obs=gga-1:blarglike:1160; reason="lifecycle_state_not_applicable:uncertain"; refs: 45a982386fe443b7817538c9a486323b
- **58.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1160; reason="lifecycle_state_not_applicable:uncertain"; refs: 5960e254891549b6a12d68f15cfa058c
- **58.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1160; reason="lifecycle_state_not_applicable:uncertain"; refs: 2f22fc7129a44415b6cc1fd3773d0212
- **58.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1160; state="uncertain"; refs: 2a0e447192b84abfb38c7529e68b1186
- **58.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1160; refs: 3b8f82ffe4e14e2ba0ccc27853304b9d
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 096cc73c3fc54424889cb92c5f56aa15
- **58.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1164; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 58.8s; refs: d8d3e9742860462184801ede9167af2b, 603711b0859246018aa3ab9c30f4b8ef, d31f223b93ac4ede91ef29576bb98fa9, +1 trace refs
- **58.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1164; expected_effect="produce the documented effect of ArrowLeft"; repeated 5 times through 59.8s; refs: 4341385cc53d4e0abbed17f42927e49b, 40a6c0170bb64e699d1fe3549c48d8e8, 506c24f50e0548599df456e906ab55b5, +2 trace refs
- **58.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1164; state="uncertain"; refs: 5eb8ddc854af44b595ef1891f3c26408
- **58.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1164; refs: 6484b930074445d0b7f8f10f11c0b55a
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: f40277c463cd4b3388352f46605fe24e
- **58.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1168; state="uncertain"; refs: ded10a63ac554daa878bab6df0e60416
- **58.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1168; refs: 112c1d2a3b08431fbb09bcde423bf904
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 83dde197a5cf40078feb40defcbd57d4
- **58.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1172; state="uncertain"; refs: 6e57c8b205d24a67b086ab4b105b3111
- **58.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1172; refs: 80dbf6fe50de4285b1da40573fed09e0
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 0181e2811618462aac409ff97e9ff797
- **58.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1176; state="uncertain"; refs: 8843263d64554691809ecad4f512f5fb
- **58.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1176; refs: 81e184cc087b41efb0ac76f1d546050d
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 48377ef2a3834f95a119859a86089688
- **59.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1180; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 5 times through 59.8s; refs: d91165d9552745bb86ecf49faacd7545, 3563b704594b4dc6b098665f2a563d5b, c89ee7efe0fa4076b1b94b0afdddf4f6, +2 trace refs
- **59.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1180; state="uncertain"; repeated 2 times through 59.2s; refs: ab087d64589e4c71b874a90a429d3aa3, 82b08cd34359456a9cd0acac55d3850c
- **59.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1180; refs: 137c31e42fbc4c4199d592e4872f435d
- **59.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 53ffcc8b316c4d839e3285f7019eee88
- **59.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1184; refs: 82930ae01412479f9231b498f360dd41
- **59.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1188; state="active"; refs: a62492b4322346169de18db633676381
- **59.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1188; refs: f6d61fa9232047cfb9d34ab3ecc37c44
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3a095517f0394e1285ee59813240689e
- **59.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1192; refs: c8ea8a598ff441a2bfb4b4831457d8f8
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 31f74043f48c498190a0a969a2a13480
- **59.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: aafb5c73d4dd44068071822ab6ee35d6
- **59.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 02ec590e96244405b91e35d22a2d9676
- **59.80s | G5** reward.indicator_measurement: Floor; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: 13e3c2e10b164eae89d34d1db7039738
- **59.80s | G5** reward.indicator_measurement: Score; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: 560d90c0c16249f8b474c502e39aa6e7
- **59.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1192; reward=0.0; refs: 9fc2474b7ae04d6289b8af850fd31ab4
- **59.80s | G5** reward.objective_event: Floor; obs=gga-1:blarglike:1192; reward=0.0; refs: 423acc0b9ea44aa0845dd121125112cb
- **59.80s | G5** reward.objective_event: Score; obs=gga-1:blarglike:1192; reward=0.0; refs: ae34029820f4429b8f9f38074c8e451b
- **59.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1196; refs: 5f1c23b572674c45966ba22a63d8c607
- **60.91s | G2** Entity state changed: player missing; state="missing"; refs: 4aa4c37f58244608aeb55ff4dabab752
- **62.82s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 00685c17ba134660bc7229adc83d23e1
- **63.08s | G2** Entity state changed: player moved; state="moved"; refs: eed5170dccca44fea00209616328c470
- **63.36s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 63.621944856015034s; refs: 3f3ad035e91542708767dd4261792b24, a9deb313674846bab64aa851e9e06559
- **63.90s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 64.18563019495923s; refs: 5c8eafdf7c1141bfaf0ff34b48727327, c1a9d6a72da0488692db9351742a77dd
- **65.58s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4244dd2cab8e4d19b0c96e32be191670
- **65.58s | G2** Entity state changed: resource moved; state="moved"; refs: ecd8806e752649b690c977e18a15b649
- **65.58s | G2** Entity state changed: resource moved; state="moved"; refs: 9ca1287e68d34ff6895474da653f0556
- **66.16s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: d45456b70c7644359074b989bc750400
- **66.16s | G2** Entity state changed: resource moved; state="moved"; refs: 1e2d37375c994c08837e72ada2c2c793
- **66.16s | G2** Entity state changed: resource moved; state="moved"; refs: 1b947a908e004122a58ec3de42b63e36
- **66.16s | G2** Entity state changed: resource moved; state="moved"; refs: 9a56072edb6740bc96462eb1245b5349
- **66.44s | G2** Entity state changed: resource moved; state="moved"; refs: 0c20fe22daf84231955f05ae8d9e2400
- **66.44s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1c243a2d3ba8486cac99d29ae8180028
- **66.44s | G2** Entity state changed: resource moved; state="moved"; refs: 0609415db5c24b668a266701080cd4c0
- **66.44s | G2** Entity state changed: resource missing; state="missing"; refs: 0c561e8d64664c66b0eaa6b529b64ba7
- **66.73s | G2** Entity state changed: resource moved; state="moved"; refs: d1ad968a217f4fe2806b6d45208571dc
- **66.73s | G2** Entity state changed: resource moved; state="moved"; refs: 52789637f64e4a4d8fbd961b61811750
- **66.73s | G2** Entity state changed: resource moved; state="moved"; refs: b43fca65dddc47a9aea57413954c57e9
- **67.29s | G2** Entity state changed: resource moved; state="moved"; refs: f2335ab3d1594700947109bfe5100f30
- **67.29s | G2** Entity state changed: resource moved; state="moved"; refs: c46c49dd2d464bb9a5e526a505683c13
- **67.29s | G2** Entity state changed: resource moved; state="moved"; refs: 2261e559f3a04a059bb043f22424f279
- **67.91s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: abdb807d2c4c4cd29dadbdfc3304e3c6
- **67.91s | G2** Entity state changed: resource moved; state="moved"; refs: 761c1c9bb0ef486fa110d4af2705cfe5
- **67.91s | G2** Entity state changed: resource missing; state="missing"; refs: 2b6d6701a0144da1998a061ce7a98fcd
- **68.16s | G3** Tactical recommendation selected; obs=gga-1:blarglike:1016; changed_cpu_decision=false; visual=unclear; refs: bed1355d33f94409af1e6f1a53b32e26
- **68.46s | G2** Entity state changed: resource moved; state="moved"; refs: f08614f5453941dd8db80f7a8d4a8352
- **68.46s | G2** Entity state changed: resource moved; state="moved"; refs: 489e16a3a9b94ecc8206f378d2585332
- **68.76s | G2** Entity state changed: resource moved; state="moved"; refs: b0d8a7c69c7b440980d4d0c0cd90490f
- **68.76s | G2** Entity state changed: resource moved; state="moved"; refs: 407b467a044c4dd0a2cf9f3b67ae1e51
- **69.05s | G2** Entity state changed: resource moved; state="moved"; refs: a6b4f6fa5a564a4fbe88b41119cb1f1c
- **69.05s | G2** Entity state changed: resource moved; state="moved"; refs: 48db2f26c2b144f7ae839c1038f88891
- **69.05s | G2** Entity state changed: resource moved; state="moved"; refs: f47b574bdbdb4d0999be1b726f84abf0
- **69.34s | G2** Entity state changed: resource moved; state="moved"; refs: 4abacb0ed8274e3e94b1438b3166e108
- **69.34s | G2** Entity state changed: resource moved; state="moved"; refs: 0835895bd8cd4cb0b6904fe59734188d
- **69.34s | G2** Entity state changed: resource moved; state="moved"; refs: a43e164be148407596601d59f418c077
- **69.93s | G2** Entity state changed: resource moved; state="moved"; refs: 9c0ce5b4e3a046e3aa4e73729ea9d713
- **69.93s | G2** Entity state changed: resource moved; state="moved"; refs: 5acf24b1fcf2438f83ba76fc641ae6e4
- **69.93s | G2** Entity state changed: resource moved; state="moved"; refs: 8ff8f428e77d4686a65d2692e7480ae2
- **70.21s | G2** Entity state changed: resource moved; state="moved"; refs: 75504bb7f0aa4b54a1e5af0fb59c3e0e
- **70.21s | G2** Entity state changed: resource moved; state="moved"; refs: c938f8ea92f546e3928bb3d2cb2fcecb
- **70.77s | G2** Entity state changed: resource moved; state="moved"; refs: a9498b3761704ceaacfd70d62530ca48
- **70.77s | G2** Entity state changed: resource moved; state="moved"; refs: 7830d9d68bf941b7a3eed207f67ed739
- **70.77s | G2** Entity state changed: resource moved; state="moved"; refs: c92ac97c180f42398d7cd003a40bbd43
- **71.36s | G2** Entity state changed: resource appeared; state="appeared"; refs: df159f199e414a488566da9acd469b06
- **71.36s | G2** Entity state changed: resource moved; state="moved"; refs: 5dd30dfb89a8415e9262c1f611944464
- **71.36s | G2** Entity state changed: resource moved; state="moved"; refs: b53cdc168b914c79830b8a569b272cc8
- **71.36s | G2** Entity state changed: resource missing; state="missing"; refs: 727d2fb1920a4713b26e4f0630e24d09
- **71.66s | G2** Entity state changed: resource moved; state="moved"; refs: 038b646055a046dcb44721699ec4527d
- **71.66s | G2** Entity state changed: resource moved; state="moved"; refs: a143d2f179d9434aa12118ad8f8eaf9c
- **71.93s | G2** Entity state changed: resource moved; state="moved"; refs: 4863ebcfd5364c09bbd4f35d87edac89
- **71.93s | G2** Entity state changed: resource moved; state="moved"; refs: ffe1d184401341caae4b8a6da5b734d8
- **71.93s | G2** Entity state changed: resource moved; state="moved"; refs: a8ac382c877848458180f43d08fa962b
- **72.22s | G2** Entity state changed: resource moved; state="moved"; refs: 368d82bc047e4cf79376eda5078cf112
- **72.22s | G2** Entity state changed: resource moved; state="moved"; refs: 642bc423e5a5436db32fe8b900b11148
- **72.22s | G2** Entity state changed: resource moved; state="moved"; refs: 643e8ddace614829bc6b9eafd5742999
- **72.52s | G2** Entity state changed: resource moved; state="moved"; refs: 7d9e7e4f26f14c248c335d74f549b226
- **72.52s | G2** Entity state changed: resource moved; state="moved"; refs: 6b1fbe5e359242d5ab1888d850d1f23b
- **72.52s | G2** Entity state changed: resource moved; state="moved"; refs: 8310db8752a34f8fb7d43e797f084566
- **73.12s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c0875d9f9e1642e291b47b8911142276
- **73.12s | G2** Entity state changed: resource moved; state="moved"; refs: 9df88bb8ca5c40d282079be8879a66fd
- **73.12s | G2** Entity state changed: resource moved; state="moved"; refs: 6cdeecce8b7e4763b6bd66e0082c8085
- **73.12s | G2** Entity state changed: resource missing; state="missing"; refs: d0ab294d3ffc4baea7792f2e4d17713a
- **73.99s | G2** Entity state changed: resource moved; state="moved"; refs: 974b71efface4bf4a1f30837e8f38305
- **73.99s | G2** Entity state changed: resource moved; state="moved"; refs: de487abc34434e2a9b195befe525c547
- **74.56s | G2** Entity state changed: resource moved; state="moved"; refs: 91ac58a20fbc42629acb5531c26d282b
- **74.56s | G2** Entity state changed: resource moved; state="moved"; refs: 8f08340c4450421abd0a417748df12fe
- **74.56s | G2** Entity state changed: resource moved; state="moved"; refs: 01dccba1092a49aabf0847d37fa99388
- **74.84s | G2** Entity state changed: resource moved; state="moved"; refs: 9333e37902924dc8bf0ceb7f7e8973d3
- **74.84s | G2** Entity state changed: resource moved; state="moved"; refs: 453e86a5ffe346afab90ce3094bb86eb
- **75.44s | G2** Entity state changed: resource moved; state="moved"; refs: d5af3664fad144bfb5f311406f9d9d55
- **75.45s | G2** Entity state changed: resource moved; state="moved"; refs: 082e7fb56fb6433480484aded97feaff
- **75.45s | G2** Entity state changed: resource moved; state="moved"; refs: 462f544029b641bcb14b52623e7970ca
- **78.44s | G2** Entity state changed: player appeared; state="appeared"; refs: f860a86b495e419ab07525f66c3ab5d4
- **78.44s | G2** Entity state changed: player missing; state="missing"; refs: 3bfdebe70b8e401886e101012f65ddba
- **78.65s | G2** Entity state changed: player missing; state="missing"; refs: fc32bc45be504231a452172497461260
- **80.68s | G2** Entity state changed: resource moved; state="moved"; refs: 787d81ced5164e958150c3c8b578d4b0
- **80.68s | G2** Entity state changed: resource moved; state="moved"; refs: d533ea90f6224d07826390cbfa13d607
- **80.68s | G2** Entity state changed: resource moved; state="moved"; refs: e515fc224f36495d9904c3b9f17b744b
- **81.50s | G4** Inputs released during interruption; refs: 641011c717c4436aa53aa9d31d25bdef

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 5 | 1 | 0 | 2 | 2 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | inappropriate | erroneous | 0.98 | associated | `10a3fba4d0494234996a9b0225e91877` / `gga-1:blarglike:732` | The pre-action frame visibly shows the active playfield, player, resources, and status HUD rather than a start screen. In the post-action frame the player position appears unchanged and battery is lower. | behavior candidate event 2a336351d6b541eca5c6642c35506a0a, CPU selection event 10a3fba4d0494234996a9b0225e91877, dispatch execution 8a963e8996654325a35c5ef73c123a06, observations gga-1:blarglike:732 and gga-1:blarglike:736, data/experiments/V10.2.41/20261209_0559/episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000732.jpg, data/experiments/V10.2.41/20261209_0559/episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000736.jpg, episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000732.jpg, episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000736.jpg |
| blarglike | cpu | appropriate | effective | 0.7 | associated | `4047453ae53d452b8260e7f2ede7e6b5` / `gga-1:blarglike:1020` | The player moves downward through an open corridor; the paired images show no immediate collision or blocked movement. | CPU selection event 4047453ae53d452b8260e7f2ede7e6b5, observations gga-1:blarglike:1020 and gga-1:blarglike:1024, dispatch execution 4f04561d21ce4aaab8e05b4cbb574603, data/experiments/V10.2.41/20261209_0559/episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000001020.jpg, data/experiments/V10.2.41/20261209_0559/episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000001024.jpg, episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000001020.jpg, episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000001024.jpg |
| blarglike | cpu | inappropriate | erroneous | 0.99 | associated | `65960fe4504e43f28fdd52ac17410c23` / `gga-1:blarglike:1128` | The pre-action frame explicitly displays mission success and battery depletion; the post-action frame remains on the same terminal screen. | CPU selection event 65960fe4504e43f28fdd52ac17410c23, observations gga-1:blarglike:1128 and gga-1:blarglike:1132, dispatch execution 98987783e4834364811fa8fa9ae47f7a, data/experiments/V10.2.41/20261209_0559/episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000001128.jpg, data/experiments/V10.2.41/20261209_0559/episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000001132.jpg, episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000001128.jpg, episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000001132.jpg |
| blarglike | cpu | unclear | inconclusive | 0.62 | unresolved | `0dd9a4a550144db192ab6be80a79e5a1` / `gga-1:blarglike:168` | The supplied pre/post images are almost entirely black and do not expose a readable game state or player position. | CPU selection event 0dd9a4a550144db192ab6be80a79e5a1, observations gga-1:blarglike:168 and gga-1:blarglike:172, dispatch execution bd83cd09ea5e41509d7a6ecf8b062c05, data/experiments/V10.2.41/20261209_0559/episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000168.jpg, data/experiments/V10.2.41/20261209_0559/episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000172.jpg, episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000168.jpg, episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000172.jpg |
| blarglike | cpu | unclear | inconclusive | 0.65 | unresolved | `1c5c8ed634f544a0afbdf148ab929702` / `gga-1:blarglike:312` | The player appears near the right-side area in both frames, but the images do not show enough displacement or action context to determine whether moving right was blocked or sensible. | CPU selection event 1c5c8ed634f544a0afbdf148ab929702, observations gga-1:blarglike:312 and gga-1:blarglike:316, dispatch execution 7e6f718dbd284b8e99d8c645365eb4d1, data/experiments/V10.2.41/20261209_0559/episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000312.jpg, data/experiments/V10.2.41/20261209_0559/episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000316.jpg, episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000312.jpg, episodes/20261209_0559_r01_01_blarglike_blarglike/screenshots/frame-000000316.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 2, "timed_out": 1}

Classification freshness: `current`; classification duration: `90.056s`; investigation duration this resume: `351.971s`; cumulative investigation duration: `351.972s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1208.982s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V887-01 | incomplete | incomplete | 76.427 | 200.0 |  |
| V10.2.41-BL-01 | incomplete | incomplete | 75.419 | 200.0 |  |
| V10.2.41-BL-02 | timed_out | timed_out | 200.126 | 200.0 | TimeoutError: investigation exceeded 200.0s wall-clock budget |

Codex reported 3 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


