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
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 96.9931751023978, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `49bd98511d0f43d3919bca1820face82` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3c557c29ef41417fb7a4e470db80f8df` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `55bdd905fb074ce5a03cb1833eabed83` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8e34dd04546f4780b760630d1e448156` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d9e9d6454b6c4b718240ec3a51b52e46` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ee01afd31a5d41e681edfc4f8c361506` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5fc4a0e27f514dc3b6410fa7437b8c39` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e242e76619fb47f8971272a584859768` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fb465fbb0eb34da7abfdd5929609d1fe` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d5815a86fc13436d841067cca9846271` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `03ad4813f0654282951702cf4532eb5f` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2bfe71ec077b4de89118c8b989324a53` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 32, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 92, "motion_identity_observations": 0, "physical_input_events": 272, "semantic_identity_observations": 92, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7c5e1b5ae1964b1296754891c7457716` at `20.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `37e1b621657d4151acbf59551025a790` at `20.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `550a0525351341cfb6900426f74b1298` at `20.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b2f4593dc1bd4a2596d95ec0112f09f4` at `20.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d69db1d1fef34773a801999e2e4f2387` at `20.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4fbab1eae29a40cd932bb84f8600f55c` at `21.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `af0b82fd8f6b4b7bb4ce77ae76f9dea4` at `21.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6522f4c2a05844dba9d8b8c236db4d13` at `21.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `20306d838cac417eb570410155807a33` at `21.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f0c1ed008a1642a98336a53e607400ff` at `21.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b023f9026411476483ab909bc7409d8f` at `22.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3734f96b0dd843e3b90d0919a913ef61` at `22.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1952_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: INSUFFICIENT_EVIDENCE
Expected: Comparisons identify protocol-compatible references.
Observed: No historical reference was selected.
Value: `{"count": 0, "samples": []}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6633, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 5, "samples": [6.453541270922869, 13.850031740032136, 32.42702472500969, 5.746567439986393, 6.292590522905812]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 6, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1, "response_parse_error:invalid situation": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2815, "prompt_tokens": 123879, "total_tokens": 126694}}, "bytes_written": 22767367, "dropped": 0, "dropped_essential": 0, "events": 6571, "finalized": true, "flush_complete": true, "flush_duration_s": 6.918900180608034e-05, "instrumentation_overhead_s": 1.2313356418162584, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 22, "saturation": 0, "serialization_s": 0.22900639660656452, "total_instrumentation_overhead_s": 1.2313356418162584, "trace_bytes": 22767367, "trace_writer": {"bytes_written": 22767367, "dropped": 0, "dropped_essential": 0, "events": 6571, "flush_complete": true, "flush_duration_s": 6.918900180608034e-05, "instrumentation_overhead_s": 1.2313356418162584, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 22, "saturation": 0, "serialization_s": 0.22900639660656452, "total_instrumentation_overhead_s": 1.2313356418162584, "trace_bytes": 22767367, "write_errors": 0, "writer_busy_s": 1.268316405476071, "writer_terminated": true, "written": 6571}, "write_errors": 0, "writer_busy_s": 1.268316405476071, "writer_terminated": true, "written": 6571}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.075444, "p95_s": 0.086, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.014926190005580976, "p95_s": 0.017395364004187286, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.111296, "p95_s": 0.1261, "threshold_s": 2.0}`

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
Value: `{"completed_requests": 5, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 6}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0f7a99b54cc44eeeb7e65603ebddc39d` at `80.97444530797657s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.31912343204021454 s; successful requests 296/296; stage samples 1180.
Value: `{"recommendation_age_s": {"count": 292, "mean": 0.2901695185609653, "p95": 0.31912343204021454}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 292, "mean": 0.2901695185609653, "p95": 0.31912343204021454}, "inference_s": {"count": 296, "mean": 0.09328735003568786, "p95": 0.1519216150045395}, "preprocessing_s": {"count": 296, "mean": 0.0416260708490783, "p95": 0.08567383699119091}, "queue_s": {"count": 296, "mean": 0.046489796880868614, "p95": 0.09090964298229665}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 1, "cpu_agreement": 0, "dispatched": 6, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 292, "selected": 3, "visual_view_counts": {}}`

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
Value: `{"deadline_comparisons": 5, "games": {"blarglike": {"count": 5, "median_s": 6.453541, "p95_s": 32.427025}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 6.766829989035614}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.2895622895622895, "lifecycle_s": 59.4, "observed_s": 17.199999999999996}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 13, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 6.766829989035614}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1952_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 6.514012691099197, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.014255050104111433, "provisional_before_first_decision": true, "request_id": "8d321ca9ee2a434e8a5ea36e61c69c88", "stage_timings_s": {"commit_s": 0.04433706100098789, "eligible_wait_s": 0.00084000697825104, "inference_s": 6.453541, "request_preparation_s": 0.00023070303723216057, "route_to_request_created_s": 0.0006989518878981471, "scheduling_s": 0.012859920971095562, "validation_s": 0.0004906209651380777}, "validated_objective_delay_s": 6.5124442459782586}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 89, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_1952_r01_01_blarglike_blarglike", "guidance_event_id": "93fcd5b7f13f49758d2795c236f15b10", "guidance_request_id": "8d321ca9ee2a434e8a5ea36e61c69c88", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1952_r01_01_blarglike_blarglike", "guidance_event_id": "2d9f7bae9c8f43308325795be7b703bd", "guidance_request_id": "8d321ca9ee2a434e8a5ea36e61c69c88", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1952_r01_01_blarglike_blarglike", "guidance_event_id": "d31e3727a3834c63ad2c80d565c8150c", "guidance_request_id": "8d321ca9ee2a434e8a5ea36e61c69c88", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1952_r01_01_blarglike_blarglike", "guidance_event_id": "8aaa0a43a141431a8262af0a2bd5203b", "guidance_request_id": "8d321ca9ee2a434e8a5ea36e61c69c88", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1952_r01_01_blarglike_blarglike", "guidance_event_id": "212295c50ac441d9aaad97ac0053eaf4", "guidance_request_id": "8d321ca9ee2a434e8a5ea36e61c69c88", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `93fcd5b7f13f49758d2795c236f15b10` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2d9f7bae9c8f43308325795be7b703bd` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d31e3727a3834c63ad2c80d565c8150c` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8aaa0a43a141431a8262af0a2bd5203b` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `212295c50ac441d9aaad97ac0053eaf4` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `35de95ed110f4788b0414d6e41833c16` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c32577a016a94cca9d34653ac69a8863` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ede3050a4b474588b9d294f4ddf66efa` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5b0cb374774f4755816ba0d43a06d9a0` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `942432cd937449d9b0f6c3e3f945393a` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9503f927f14840ceb5254938a4b0f4dd` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1f4e39f98f5c4b94bb8c97c6df7edd30` at `7.6s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 238}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 56}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 56, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 295}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 56, "pairs": 0, "reward_events": 56, "score_samples": 61, "uncertain_measurements": 0}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 293, "malformed": 0, "scene_transitions": 0, "trial_events": 293}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 220.81 | 0.008939661966142988 / 0.011925548082217574 | 298 / 0 | 268 / 30 | 0 | 0 | 268 / 0 | 272 | 0.23738478892953616 / 0.2599354200065136 | 0 | 2 (0.67%) / 0 (0.0%) / 0 (0.0%) / 296 (99.33%) |
| Tactical LLM | 296 | 219.328 | 0.13604538410200384 / 0.2259551709285006 | 296 / 0 | 3 / 289 | 47 | 0 | 1 / 1 | 6 | 0.23980473348638043 / 0.25441147293895483 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 292 (100.0%) |
| Strategic LLM | 6 | 4.446 | 12.9539512 / 32.427025 | 5 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 6 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 272}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.008939661966142988 / 0.011925548082217574 | 298 / 0 | 268 / 30 | 268 / 0 | 272 | 2 (0.67%) | 0 (0.0%) | 0 (0.0%) | 296 (99.33%) |
| Tactical LLM | 296 | 0.13604538410200384 / 0.2259551709285006 | 296 / 0 | 3 / 289 | 1 / 1 | 6 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 292 (100.0%) |
| Strategic LLM | 6 | 12.9539512 / 32.427025 | 5 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 6 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 2/298 | 0.7% | no attributable action-effect or objective-progress evidence (296) |
| Tactical LLM | 0/292 | 0.0% | no attributable action-effect or objective-progress evidence (245); recommendation rejected without an execution outcome (47) |
| Strategic LLM | 0/6 | 0.0% | no accepted, applicable guidance influence record (5); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 2 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 1 | 140 | 140 | 0.0 | 0 |
| 60.0–80.97465576196555 | 0 | 0 / 2 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `b78be15e81744174ab07df8400745b30` |
| 1.2 | 0 | 0 | 0.0 | 0 | `dd6cd466e0024d2dacc889f3e8bdd808` |
| 2.2 | 1 | 1 | 0.0 | 1 | `b859d2427ef049afa8287c90d3d79b82` |
| 3.2 | 1 | 1 | 0.0 | 0 | `514ff1c37a4b45a794d46e652b04a0a4` |
| 4.2 | 1 | 1 | 0.0 | 0 | `a04f9ad46ce543daa98ba48902e0cd4b` |
| 5.2 | 1 | 1 | 0.0 | 0 | `eb20cf217830402eb9a9c0647e29981f` |
| 6.2 | 1 | 1 | 0.0 | 0 | `c279bac4ca8f4f06bb26ce0bebdd066e` |
| 7.2 | 1 | 1 | 0.0 | 0 | `28dcb2bc5b804c97bbda052f449dbed6` |
| 8.2 | 1 | 1 | 0.0 | 0 | `f41a3793cfc047939b7aa806f3c95918` |
| 9.2 | 1 | 1 | 0.0 | 0 | `21dd8948cc5045f8b595a84f1528b27e` |
| 10.2 | 1 | 1 | 0.0 | 0 | `eda87c28388649c1b02b20c2ecd8b109` |
| 11.2 | 1 | 1 | 0.0 | 0 | `e5a7ddcbe84a48d396285ddaf60be7b2` |
| 12.2 | 1 | 1 | 0.0 | 0 | `7596d8d6ab6d483ebe4a118b0f6be8e6` |
| 13.2 | 0 | 1 | 0.0 | -1 | `c73a888c6369472c8e83a070511a71c7` |
| 14.2 | 1 | 1 | 0.0 | 1 | `bd3df466ff714c56aebb7aef8b887a63` |
| 15.2 | 1 | 1 | 0.0 | 0 | `a7768be156524aedac2af1f7fc49e462` |
| 16.2 | 1 | 1 | 0.0 | 0 | `96217d89f8644780a4854f49490595ac` |
| 17.2 | 1 | 1 | 0.0 | 0 | `cb43bab6560d466d971b0ff54e2b351f` |
| 18.2 | 1 | 1 | 0.0 | 0 | `86fc9a2c4e1f4cc2a54f3fa33251674e` |
| 19.2 | 1 | 1 | 0.0 | 0 | `0ccd1bf7cef9412da7b7875d3e9d2588` |
| 20.2 | 1 | 1 | 0.0 | 0 | `178bca8014cf407194e9671249dc24a6` |
| 21.2 | 1 | 1 | 0.0 | 0 | `fab6218c93594ebfb78709415e81c128` |
| 22.2 | 1 | 1 | 0.0 | 0 | `ae78b9e0695146ccac805d39b3d7363c` |
| 23.2 | 1 | 1 | 0.0 | 0 | `fbc3b43eda55482e825c4595da590d9d` |
| 24.2 | 1 | 1 | 0.0 | 0 | `9bf37f7b6b5f4381b9c042953709d06e` |
| 25.2 | 1 | 1 | 0.0 | 0 | `50590a0dd3034b64b2ac522cc9ddc1ee` |
| 26.2 | 0 | 1 | 0.0 | -1 | `91ebe811966c440092e6efe521acb1c2` |
| 27.2 | 0 | 1 | 0.0 | 0 | `23872f86dc6f4552b60eeb0c43dcdd29` |
| 28.2 | 1 | 1 | 0.0 | 1 | `d5086a653eab4ad8b895311a59d605e6` |
| 29.2 | 1 | 1 | 0.0 | 0 | `bbacc07f6a4941818d0146a4cac2d761` |
| 30.2 | 1 | 1 | 0.0 | 0 | `3dc996c45ff2411ebf231dd3911e1b8e` |
| 31.2 | 1 | 1 | 0.0 | 0 | `4342715811694478a17da2df56dc1e24` |
| 32.2 | 1 | 1 | 0.0 | 0 | `34951e538ae7437a97868ae2d64a8229` |
| 33.2 | 1 | 1 | 0.0 | 0 | `78243837fdb04b99993c22a074aa9564` |
| 34.2 | 1 | 1 | 0.0 | 0 | `5febcb3d7d6240088e1577cd3583cd25` |
| 35.2 | 1 | 1 | 0.0 | 0 | `fe1efd24a7b742669f8939552f5e6b02` |
| 36.2 | 1 | 1 | 0.0 | 0 | `a58e41c016744f1fbfde131aa4ab2963` |
| 37.2 | 1 | 1 | 0.0 | 0 | `3f311d1f167c4c1b9ffa96207bf3c346` |
| 38.2 | 0 | 1 | 0.0 | -1 | `28f6d5565a6b4d71b8fa50cbedaff1d6` |
| 39.2 | 0 | 1 | 0.0 | 0 | `f6090517c30140da9dfdd9d39e88d0cd` |
| 40.2 | 1 | 1 | 0.0 | 1 | `876585a75f534932b22bbf722b284173` |
| 41.2 | 1 | 1 | 0.0 | 0 | `445a4d681d9f44a388b154bb2921a772` |
| 42.2 | 1 | 1 | 0.0 | 0 | `f1da9d760fc847dcbd44a4dc9ca47b98` |
| 43.2 | 1 | 1 | 0.0 | 0 | `3e89219599cd417d953ab618644f30a7` |
| 44.2 | 1 | 1 | 0.0 | 0 | `393a627bae3346b7be478ec8530362c1` |
| 45.2 | 1 | 1 | 0.0 | 0 | `2ac3a21e5e9545f199f69f25e3dcfae1` |
| 46.2 | 1 | 1 | 0.0 | 0 | `cfa98e859833491382324c4149c4b859` |
| 47.2 | 1 | 1 | 0.0 | 0 | `8eb72d12e3c24231931d73526abc3df8` |
| 48.2 | 1 | 1 | 0.0 | 0 | `52323b377528430592424d9fb0a57af2` |
| 49.2 | 1 | 1 | 0.0 | 0 | `4420072884ec4f34b20f92336799360f` |
| 50.2 | 1 | 1 | 0.0 | 0 | `773fa3d60a6546efb6ee15a1830421c0` |
| 51.2 | 0 | 1 | 0.0 | -1 | `6bb3debe691b49418a86d67f1778e04e` |
| 52.2 | 1 | 1 | 0.0 | 1 | `a6eb3dc2993a471381da6d6b0735a953` |
| 53.2 | 1 | 1 | 0.0 | 0 | `22a294b5f9f147d08686c4267a8a6aa2` |
| 54.2 | 1 | 1 | 0.0 | 0 | `50ff179e45524713815af8ff246e3605` |
| 55.2 | 1 | 1 | 0.0 | 0 | `d101eab442734f689699e5d0bdba3ccd` |
| 56.2 | 1 | 1 | 0.0 | 0 | `3c5a9a40f4284c479c4be2fdbde27959` |
| 57.2 | 1 | 1 | 0.0 | 0 | `cffbe91ac0804caab704a2b95384ddb0` |
| 58.2 | 1 | 1 | 0.0 | 0 | `e8bd3843fb624ae5941289463edb0adc` |
| 59.2 | 1 | 1 | 0.0 | 0 | `dbe0a87e7576451f9e884d822be7ce9e` |
| 60.0 | 1 | 1 | 0.0 | 0 | `4b567a0542514940906a4607a2853978` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 39df65d2bb774bda91323c6a73df9950, 1ee5ed236e9d434fa469696bfb8590ef, efab86e86ac640bf93f12d81940a1b77, 03a36df4101f4dc39aaff9b8a62052da, dc6bf176e17447f18617e8e417d9f3ed / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383, action:79f5e0b637a7b713 | c58044b4d84a4539b2faa0532329d4b6, 5c4ba6e33beb4af3aa1d9091908a5290, c6b59299af17487ea1ddb3e626778c5c, 6d24afd828084a49a3ac8b578dc00bd2, efb81a90f7454795b3950c1d178a35b1, 88f86f059f4e476d90bd0c2e19f7e059, aac609a528664bde9736f147f2839e6c, b18eab2bb4194e228759c35035ac3296, 9832339b815642d19edc866b4a2b142a |
| repeated_stagnation | ineffective | 0.9 | 03a36df4101f4dc39aaff9b8a62052da, dc6bf176e17447f18617e8e417d9f3ed, 5ca2cbbba469416bb3f88ebaa0e0735d, e4f7547222a94027a4b4f1d4eb03675e, 8df5ae5cc7064f63b34059c0d4534e0e / action:79f5e0b637a7b713, action:88dec47c43791522 | e75d4d7326b749e28e86bc473d546b48, b18eab2bb4194e228759c35035ac3296, 9832339b815642d19edc866b4a2b142a, 1f4283b8d08c4ce1bf5d04a70a432018, e75f82f9dc404c3a8b51d1fe10d9bf03, 34408fc1bf6a454695654873858e13b6, 598c0be6ddee4f6a8f76b8192458d459, 0e4484a2fb874fb5a7917eee331dc26a, dd64d735f4044647984d5d5c29e77a90 |
| repeated_stagnation | ineffective | 0.9 | 03a36df4101f4dc39aaff9b8a62052da, dc6bf176e17447f18617e8e417d9f3ed, 5ca2cbbba469416bb3f88ebaa0e0735d, e4f7547222a94027a4b4f1d4eb03675e, 8df5ae5cc7064f63b34059c0d4534e0e / action:79f5e0b637a7b713, action:88dec47c43791522 | 27c6f8962f364851b1c35021cd284b2d, b18eab2bb4194e228759c35035ac3296, 9832339b815642d19edc866b4a2b142a, 1f4283b8d08c4ce1bf5d04a70a432018, e75f82f9dc404c3a8b51d1fe10d9bf03, 34408fc1bf6a454695654873858e13b6, 598c0be6ddee4f6a8f76b8192458d459, 0e4484a2fb874fb5a7917eee331dc26a, dd64d735f4044647984d5d5c29e77a90 |
| repeated_stagnation | ineffective | 0.9 | e4f7547222a94027a4b4f1d4eb03675e, 8df5ae5cc7064f63b34059c0d4534e0e, c7bb1145aa6e4bd2a6b25c8b0a99144b, 22d00e6606b84576be385fcbd6bddd18, 8c1b3b7a644e403d9a1f491e329fb561 / action:88dec47c43791522, action:2ddac5e22c8f2383 | acff0ecffc124dd5905d1bf925267f91, 0e4484a2fb874fb5a7917eee331dc26a, dd64d735f4044647984d5d5c29e77a90, 97a8d27a226e406dafbad6b6af91f77d, 72da0f9af66a43cea8bf1f850c07306a, 374b0e8e62414797a2ce6604e2ec587b, e6b0816c4ff24cfb8e093a667cc32711, b83c5a79b70c4b0b9db930d7c077fefc, d5cb72d9cc6b4129a346530def3c84a9 |
| repeated_stagnation | ineffective | 0.9 | 22d00e6606b84576be385fcbd6bddd18, 8c1b3b7a644e403d9a1f491e329fb561, 15f748fd0d1e4e8297bfb24136f4556a, 91936c5970cf48c98d61695b4b2218af, bc0b08d678044230834f5eacbb70aee2 / action:2ddac5e22c8f2383 | 69e26321e8ec41de8f6195ff5fea9ff6, b83c5a79b70c4b0b9db930d7c077fefc, d5cb72d9cc6b4129a346530def3c84a9, 826d5e3efb7c46f695118bf55b8dcaab, f56f06cf098b4797b0a1357416e22839, 57f8557d92f5413b8d8800bba29aaa7a, 21bcc409a2f84397b2791aa4894152ca, e356c22883ba4b9da7c43aca4fe642ee, fbcbd69cc6f846498294e6bcc0249213 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `7ff00e8e997b4a6b90e43984e1443dff` / `gga-1:blarglike:80` | 7bf5defba68f4343841a7c752a05f44d, 379e8d45703b4c24838bd56db004a390 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `fd9a6c096dc84fb284b72544abcf431b` / `gga-1:blarglike:200` | 7b139788b8e64e0d8c4da88a94a8ac87, fc47966400194d4683d12f94f31eac91 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5506678cc5a441f69c35c593f318a0cf` / `gga-1:blarglike:204` | e8f49a54d1a941928b8fd17f8be4d253, 6788efc874804ed6a27637bfe6196121 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `54aad259d3254798929e794e256d3f23` / `gga-1:blarglike:208` | a106c532746c458fa3c6619d6a6c6e8d, cc21ea06fbd94088ba8059f342b63f13 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `801b6dded4984a78aae0f234a44983e9` / `gga-1:blarglike:212` | c221b83a25c84a67be077629f90d472c, 2867be01fb2b4eeeafecf2faea2cf735 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b2415eab73234f7fba1d47f99f94582a` / `gga-1:blarglike:216` | 5d44e6f787524819ad3587910573e8d8, fc41ec59fe9b43fbb8a522305aa4eea6 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0524bc32091b4b089bb00f2b430cf6ec` / `gga-1:blarglike:224` | 1e006f1feaed4c86bc97455b49c0ed55, 9f29e8824b6c4a0c9f2b23092bc4db30 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `65a44da8d4be4e81b8c654582f7dda88` / `gga-1:blarglike:228` | 842311f26b3347c6b3487ba89f1db975, beebec8ce2d0489ea6f73df385d29bc4 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `babe8eed83aa497592942635b3e9a375` / `gga-1:blarglike:232` | 7c75e195b31a48e197937aaa4832a7a4, f286774017634d9f8c209233bbf19567 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d484713216f7417290d63867264ef1d5` / `gga-1:blarglike:240` | b04a7d134b9748a6b465283d92f6bb19, a9bf1a73c21c4c71b8b28ae77eb4ac1a |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `a885d0dd4d054dd0b8682a61797e2d36` / `gga-1:blarglike:244` | 0a9c2831a8c34c14b3517570a6b34ff4, e88a0341cfdf41c3af9ef4e88deeab23 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `f999c1d4aae04f42884a66e359ece65c` / `gga-1:blarglike:252` | 693eb548b2824157912c4c8d6c42e477, 1c5055d444774b24ae81035c79bbb9ba |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| learning_failures | 56 | trace_explicit_signal | 4eb7f93491d44fb69577a0c6f41cdab7, afdf7dadf5a04078847575f34ca7a678, 9de4f77321c848cd91e4ea6d228619a7, 3cc166051568488eba618cc4926839a6, 0b193ed46fbd4ca4b9830c02fbe0ebbc, 32f70734433e409191e3f46218eb1484, 0160c4dd0bc84773b168b23e107e921e, 7aef9c3ac5f44c858244309e87d43430 |
| stale_guidance | 1 | trace_explicit_signal | 0f7a99b54cc44eeeb7e65603ebddc39d |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=296
- **Tactical LLM:** insufficient_outcome_evidence=292
- **Strategic LLM:** insufficient_outcome_evidence=6

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 6 / 1 | 4 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1, registered_indicators_healthy=2 | 238 / 238 | 174 | 56 / 0 | 4 | 12 | 0 / 56 | 0 | action_trial_or_execution_attribution | no_compatible_confirmed_baseline=8, change_met_confidence_or_repeat_threshold=56, unchanged_within_tolerance=174, lifecycle_epoch_or_applicability_changed=8, lifecycle_state_not_applicable:success=28, lifecycle_epoch_changed=4, lifecycle_state_not_applicable:uncertain=64, reward_has_no_action_execution_or_trial_link=1 | 17a1a6369c9441d5b9ec4e39e674c767, 32597e51769f41c6876c3b39c65e2d68, a1c7dffe22384ab0bae183f2bb469863, a428558395854cf89fe8a49799af882c, e20bf0b4cd5844f4b89c4560126f7d94, d3cf1f768bcb446abcca00f09889f85e, 266e0aa009b64cb7ad436aa078f51dd4, c7ceea2116fb4e3d8b55b846b585a790 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 182 | 6 | 86 | available (121) | no_positive_active_gameplay_evidence=116, two_frame_activity_or_title_transition_confirmation_not_reached=116, no_confirmed_post_dispatch_gameplay_input_interval=111, feature_frame_not_fresh_valid_or_same_episode_scene=85, current_terminal_loading_or_overlay_evidence_blocks_active=19 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 7 / 86 | 24 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=14; assessment_returned_unclear=1; not_sampled_within_assessment_budget=64.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1952_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 180cbbe5b061486ba36799a8ea4827ab
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 2f6c42e441d04cadb962f736d1dd1ab0, db089437622f4f269b79b96a55c52513, 3ebb8db843b240d4a5c85e41a4344154, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 46ecfb542d3843e5a0556aa0ca06fbfc
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 6 times through 58.0s; refs: 17a1a6369c9441d5b9ec4e39e674c767, a1c7dffe22384ab0bae183f2bb469863, a428558395854cf89fe8a49799af882c, +3 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: cec991f4d300480d9b2a7ba0e0598cdc
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 49bd98511d0f43d3919bca1820face82
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: aa8347d63a404528a3554ec7dd03b237
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 56a07041ec8e464db1bf6cc80f25def2
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: af0f68af679048c1b111b722515b99ec, 9c60c7fff1254fefaecb2334a5240652, 85eea75005664688a415d333be6b397a, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 5f56cde083424fdfa7fb08da522ecaca, 11b752661e4046fb9ed22f161c045c06, 6459903b62ee4f279ddae2e9530d3da9, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3c557c29ef41417fb7a4e470db80f8df
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 55bdd905fb074ce5a03cb1833eabed83
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: f0b5fc799af9404fbcd5a0a311c46086
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 9e531c002e18433f9067d593f4159c78
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8e34dd04546f4780b760630d1e448156
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 9275eeda4d0a42e0900c8d97f64cd2d8
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 125ee65b6c30424da5db4429f18478b8
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d9e9d6454b6c4b718240ec3a51b52e46
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 32e7f6beadcf423a9421d3e0a55ce29d
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 54d3dde7d0144ab3b1c201b5fa8ccb57
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ee01afd31a5d41e681edfc4f8c361506
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 7567047ec36648b5993e7485d19a95fd
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 97e41a074f5748f5917bb9b3651e50ef, 39bff941f69f454bb54446b0d3712373
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 49f1636f604949cd844cc74046c5adea
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: fbd3ed5eb39744c9b216481e60a244e1
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: ca9935071fb9413f9718ea01f8fca4b1
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: c11cc27e041f4221b11285c9f37ec917
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e242e76619fb47f8971272a584859768
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 2e6cb66691814cf58e35621258ba38c3, 25de19cd2b244600b90bc31d48a5be30
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: c6b59299af17487ea1ddb3e626778c5c
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 8d9ea04867424bbea6c81be40222a7da, 4d8e7fd205334ffc981ed4378eab9fbd, e5d14e7c8f5c4a6e8bcfe97b9ac6664f, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: c3ec5aed40cf4542ab0a92d5fed79154, 3ad8e3c007e84a379b2ef7fc4fe1f769
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 8ff8f45adb064b58ad4f8e6ea21f8c01
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: fb465fbb0eb34da7abfdd5929609d1fe
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: ec9c750873674bed8125af2b6968ad22
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: e32cc88a11dc48339786a716ea4e2526
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: d5815a86fc13436d841067cca9846271
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 2.8s; refs: 68f6c5ea131c4c94b03c643530a3a36a, 0f15bd95fc6e454488a3c80df2abeea8, 266c510dfc234369b4429c3d1769692c
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: e72cb63218154250b912aed310940e42
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 2.8s; refs: 75ef922bacde4dc1a1e6aee2ede18eea, cc18ffaaa8f84b27a2e9877fba4b1c74, 0c5c3c8ba70e4e22a540707929f9c7a4
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 8122c08dbcfa497286042cd06c78d781
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.48, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.48; entities=[]; refs: 03ad4813f0654282951702cf4532eb5f
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 7cf2b2dfaff74e699e3ccb6adbac4584
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: ebc1ca4ed687464dad81464e50a82048
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.45; entities=[]; refs: 2bfe71ec077b4de89118c8b989324a53
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: f9a2151f9499404392fd4a7ab45ebb7c
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 72716b49529149979bb531020387a0ac
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.45; entities=[]; refs: 27fbbba35b01473a9fed9e854002399c
- **3.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:60; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.2s; refs: a69eb554875448f792c4e50dca20c519, 5113a6efb4d64fec91188293e6db6e61
- **3.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:60; expected_effect="produce the documented effect of ArrowRight"; refs: efb81a90f7454795b3950c1d178a35b1
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: 2d88a93897d8429c9a8b60580404ee0f, ec168686709041b489d293f85725e62f, 399ccfc887ca4541937c529f5166ce3f, +5 trace refs
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 3.6s; refs: 2aace9ff7df742ed901f0cb1aa554025, 9a408c1aaf3d42f586b81d2a69c21a51, 536b4e27d71c494a9a9aac15b11e6a2b, +1 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 8f3f4a5daf5643e3b51027232032e61b
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: 146ac52bb0c64540af0cfb945384a9b6
- **3.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 7305d02151504d0eb9eab0efeee89c80
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 8049bc14291242c1906d7430ce8773f1
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.43; entities=[]; refs: dd34627d548043908bde7ff658a7be6f
- **3.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:68; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.6s; refs: 28f6f9b108f4411494f39e2070d5df71, c7d2aa254017424a987fcb21c8354c1e
- **3.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:68; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 3.8s; refs: e60f7188704e4da5b19e072dc41f8f88, 0838d887a8fd42a5bb998ffa4aae2f2f
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 8cf74699bf824a179f9fcf7619af5852
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.43; entities=[]; refs: ade6795b014a40439e1252493e5e9bee
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 3a22357428d141429eebcdee59aaa4ea
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.54; entities=[]; refs: 93d8bdbdaba74313be394ea2234d212d
- **3.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:76; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 3903d1d0476d4158b08e9eae33658a21
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:76; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 8.4s; refs: f54c8181d22d4060bed8f516b4b664b7, edff0101b2c9457f97391703d9e56d65, 4a6ea6cf0d3d4e1c8cff07be6e2c152e, +21 trace refs
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 8df5686e79b845e4b5439a238965f2cc
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.54; entities=[]; refs: 97efa36e097f42ae90bdc3e0df8f75e3
- **4.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: a6327929d09a4377a2d2dc460a6db6c2
- **4.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:80; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 33adc5ce35e54178a9376632baf36d7e
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 3315687224e742889aae58dc17da95b6
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.54; entities=[]; refs: 6de9c8bdc66445e78793f3fc2a99ad56
- **4.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:84; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 22 times through 8.4s; refs: 4dc42d44a82045b7af7d4b7945926705, 30b273e0c8b746e2a62fcd9d175294b5, 69f27e3c145a451d9815334c657addc7, +19 trace refs
- **4.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:84; expected_effect="produce the documented effect of ArrowDown"; repeated 3 times through 5.0s; refs: 50bc50bc03944230829ce7fec90c1fd3, faeda0c560b748d6817133782cd5783e, ac3e5de41ae0479fba11bea69566a285
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 2448cf6edcd74e868fba52da33957ecd
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 61e8f9a693d046348647d9bfde7755f6
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.54; entities=[]; refs: ef80eae3e86c4ceeb55cfc2e5f51125e
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: f86a727990f04093bbee00b2841cc376
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 52f9406da4ac478fbadfb7e672127850
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.54; entities=[]; refs: 36f0b2a72161404a851cf9df9d1ca4b6
- **4.61s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:76; changed_cpu_decision=true; visual=unclear; refs: 3f5dfc45e7ef45bcb0b179bc832eedc6
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 3beced90aacb4311805b2652cc0f826f
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 7e4137d7b84c4c668f8beb8340473961
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.54; entities=[]; refs: 18326509538845db9880b8b8dad9632e
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 62a6e3e87c2c4157adbcf30e785b7b17
- **5.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:108; expected_effect="produce the documented effect of ArrowDown"; refs: e71e253cf22b4c19b26f415549206046
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 92d436b7149a44f699257112b9b10deb
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 5f39cba64ca64bc286f8cb5899916f06
- **5.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:116; expected_effect="produce the documented effect of ArrowDown"; repeated 7 times through 8.2s; refs: 63f948a6225d47eaaf8da339b3e77e54, 592650639469454baa4f116ee87d0036, 34da2570107f4ef7bfcc0e3d34b5d2c0, +4 trace refs
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 3883fb2cb2224295a895ae450a3ab051
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.54; entities=[]; refs: 7754da7890e04dffb4c62948e50d4867
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: e3be3e072f104f1d9b770826232aecb4
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 50ddec46fc3d48858ebfa60b5aaa2289
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: aa4f109aed3140a4b6f8ec6f63651802
- **6.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:124; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4a418d964aa6460e8a50942ff07cd648
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 7b7c9480ce6941698170efd24ae72816
- **6.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:128; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ab9867062e6c4cd7b456e6f255de832b
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 82053076ce4848efafe5bbb2840924c2
- **6.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:132; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5f2f62e57fc440eda5637603ee4dcef5
- **6.77s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, collecting nutrients from flowers and batteries, and reach the stairs down before battery runs out; score is floor number mul; obs=gga-1:blarglike:8; reason="The instructions define the overall run objective; the observed start prompt makes beginning the run the immediate obje; refs: b11c5df7291142f8b4dc8650365b3888
- **6.77s | G1** Objective validated: Traverse the turn-based dungeon, collecting nutrients from flowers and batteries, and reach the stairs down before battery runs out; score is floor number multiplied by nutrients g; obs=gga-1:blarglike:8; refs: 2998343e95f24ee8b95c3396f29d240d
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 020af0ff0557467ba0ae60fea2857b55
- **6.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fd4d92087cc54ed584fb00b844390e62
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 8ff74d9bf01e425788d320eca055e271
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0aad7f797962456e878b823f39f82282
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 3b8944693b204f80b9a1609b5fd9fb3e
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 71657e30257543b392d7324a47cdee32
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 76a48b66220b433396ef84fc08c60b03
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0653ebb135ab4c88a6e810f1b95389c6
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: b95f14c5548c40cb836978857a21cf99
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: a578a8495017407680dac28830ec9fa1
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: fb27d157cb264dfe8d4c3813aab44fbf
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 11c264cb46e44b4489c803f1b0653a32
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2fbfcad7699b4ea2ab8e6dec305d5d59
- **8.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:168; repeated 2 times through 10.2s; refs: 10f1f70bc8ae45809599b3a5e3df2307, 13dfa7de0d0e457288398df039d07f07
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: cdb899965bc449358abeeb94a71b73ab
- **8.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:172; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 10.0s; refs: ffc57c074e3446b480c9049adc401420, ba89b0ea2fae44b38b4040b302800a19, 0d5b5b486e3a45b9a863b3246d5589ad, +5 trace refs
- **8.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:172; expected_effect="produce the documented effect of ArrowDown"; refs: 14c08f9b4e684415a19f266efeb3790f
- **8.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:172; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 12.2s; refs: caafbbcb5b1d487cb258567c751f3883, 0005e9f729f8402ab80b5d3aaca49040, a96a629f2c2e4c4eb480c5ed6961c000, +16 trace refs
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 56ca33d373b24447b75124586544c0dd
- **8.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 2764a4524998470992c852e22b5e03d9
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 1ebb459875064aaebc868cce3dcc54d4
- **9.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:180; expected_effect="produce the documented effect of ArrowRight"; repeated 10 times through 12.6s; refs: 971e52f3f4b24d2da70a6237c35f62a3, 4e0fd4268da24ea39363ee7248c761fe, 3776b773c9464ac48d5a9372b670a70f, +7 trace refs
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: aeaaf012f73f4532b1b91825a0985b3b
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4e00ddb5887c489e9d7d41ce6f3f4c7e
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 80e6a3d8bd07458f866833c6e739d920
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 8d25d351c4a94af48413c566d9736bee
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 24fffd5b51b84602925e169223dbbae5
- **9.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:192; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f54bfd5fa8eb473e88b733dd9da28af9
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 3f59536bf2414d4a921a72e7810a2bf5
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 1837add314c6464582de255e64838c5f
- **10.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:200; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eeaedae7ee37442fb8dce0ec9b847850
- **10.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:204; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 10.8s; refs: d5057d3f79fb4990b0020ef33df5b631, ce0ee96499cd46afb1265b8c725e1d45, 7f8de849f1f84a31b501822e841c5a16, +1 trace refs
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 9fb5761fe75a4e9eae00636c742220e8
- **10.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:204; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7b3273330b364bd48e070bf1b57f20da
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 5b1ccc47cb0849da9ed8194a9442793d
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: b7b452aa0b8d4ecbbc3cad9022126aae
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 65e96c1702404161844fba424053e84f
- **11.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:220; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 11.2s; refs: 04e5446ab7324db3ab0e3c91a2021a77, d1f7832c7f1a408db319ce457a139ee0
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: ca699de7b863496ba7e1b738e5ad8e04
- **11.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b062a33dedc843a3aae562b3b5958f8e
- **11.07s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:172; repeated 257 times through 80.31401781493332s; refs: 5dee4515e7854142ba0474da792f0d21, ac7868e1b5ae4db0ad12ce8a5addd719, de47c4abd2454de4ad7c0ee4d0402038, +254 trace refs
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: bcca6087d4d64a20b90b802671219858
- **11.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a4e0be39c7284653ba16a301b79384eb
- **11.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:228; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 11.6s; refs: 01c580a7cb004f5c947c4a782f63dba0, 403782c2938a492e8106e5ab8a3d77c6
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 0191d7baf330439d866db32db2c18873
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 5c5c69b009344621a480af4cee786724
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aee6125ae07644f3a08cc94295105e44
- **11.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:236; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 12.0s; refs: d65b7d5943974c2da8d2c0f6db7ed433, de9dff708af64208a73e0a4080be3978
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 58265f73c3ff46fbbbeb415335772ce7
- **12.00s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:240; repeated 2 times through 37.4s; refs: 9b990e00af6142c98a0906f9bb240634, 2a500da1b17e4fdcbe4745a57d92cfd9
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: 4039ea6b21984be0b53d428296a1dc1e
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 743f9ba72e9c438d9872ad094645981d
- **12.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:244; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 13.2s; refs: 4bc3fd482ce1499d9aea8c4d8e1d63da, 88f6599153024b66b32152435bc1355f, d2d3d89810804899b28cfa1f623abebb, +3 trace refs
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: c32317dca3884f0aac2516a336a71099
- **12.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:244; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b1b3b98c255a4c26b0e19a1546d161a4
- **12.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:248; state="success"; refs: 9addcece559e436a9c0cfc32a52c2b12
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:248; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 147779bf78284ee39a7a15255235f845
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 000be17b729c4083926befd568c24762
- **12.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: a530c75f5d954295a48759d902b190c5
- **12.60s | G2** Lifecycle success; obs=gga-1:blarglike:252; state="success"; refs: 78e4bc37b9fe4fc39c0a99c67867b481
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:252; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 13.4s; refs: dc98332384054389909dd137cc810f8e, 652de0132bfa4d04b9bd25798a675b9f, 7b60aa1b58f643a8b3dfeb5599ec785b, +2 trace refs
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: d28359e4c85c4ac2ab7d95fe9f6da551
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a4ba93f056ea45559711a97db9932196
- **12.80s | G2** Lifecycle success; obs=gga-1:blarglike:256; state="success"; refs: 0b3ee315849f463c8ad5ce6536a02e34
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 3c490679ce2e48c09614e24f6341502d
- **12.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 240fb786feae4221858b9f868d3bca83
- **13.00s | G2** Lifecycle success; obs=gga-1:blarglike:260; state="success"; refs: ffbbc1275b524eb08c31adc35ff1e13c
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 4a62ad968c004c8c900ee4a9e53bf045
- **13.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 581c1f4e9a6a49bd9a90a79841085774
- **13.20s | G2** Lifecycle success; obs=gga-1:blarglike:264; state="success"; refs: e0d42b69754c4b50b022fb0a49217f77
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 936b19c068b443ce8d88aa9d1e32b92a
- **13.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:264; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9f8e78c43fd04a5a8546d0e6f8bfda32
- **13.20s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:204; repeated 49 times through 75.70685744297225s; refs: 4bac35ba8cdc4bad90767fbfa70f4189, c316ea6624864a94a2f1e1931d2b2972, dceadad8312f4efa8d76859ff559293d, +46 trace refs
- **13.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:268; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 13.8s; refs: 16dc19b1c6ca46b2914775a61b3bb136, 0dafc29330b145ae86c537187227a8ad, 26bf6ecbe9b14e9f924d1aabd9a5d7a2
- **13.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:268; expected_effect="produce the documented effect of ArrowRight"; refs: 59725dbe22ef4b6faa80779b830a108b
- **13.40s | G2** Lifecycle success; obs=gga-1:blarglike:268; state="success"; refs: 8ec1b386a78f4eee967adf362728595a
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 7ae841e738a84d9fab1cc0fc0572ff66
- **13.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fb290aa58adb42d5b339c91739a0f4e0
- **13.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:272; state="uncertain"; refs: ba2c5fcf3ff0479eaff7ad6ffdbd854d
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 18.2s; refs: 530dd94ec55e4e9ca631657aaf292ceb, b0621383d22541fb89e5f6ee12e20ba5, 7f8c03f560de45279deaaabfcff8f2e1, +21 trace refs
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: a280e972a2944e1c9c71be62696c17d8
- **13.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c94c0177e88f4cee9aaed0602d1e4fe5
- **13.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 8c8251a117514d8dbc950488b934729c
- **13.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:276; state="uncertain"; refs: d03282521c2c48af9eb4aad3161e9da0
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: c4aee58b842f458eba346e43e7981b20
- **13.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:276; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e7c12294c628424882fab311d8714a72
- **14.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:280; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 14.6s; refs: f73bcbedc05c425087d5ce0efe8c83da, f26b7f32c1e14bcb8f26c2aaaedde02d, 5fedf5bb05f34ee2a31314edc51d8f37, +1 trace refs
- **14.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:280; expected_effect="produce the documented effect of ArrowUp"; repeated 11 times through 18.0s; refs: aac609a528664bde9736f147f2839e6c, 9832339b815642d19edc866b4a2b142a, e75f82f9dc404c3a8b51d1fe10d9bf03, +8 trace refs
- **14.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:280; state="uncertain"; refs: fbfa4298545246c181d5d4bb214d12b5
- **14.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:280; refs: 3d47c6e9ab2f422f86d6f7c4e89db2ae
- **14.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:280; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0c96b7a7c6144943a8a83e4590cd8c6c
- **14.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:284; state="uncertain"; refs: 04985ed7f15b4b5497c37135158fae6a
- **14.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:284; refs: 50dc5de6d7f448e5a01a0721ba3bd770
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 6a5b10a612364e958207eab973659a67
- **14.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:288; state="uncertain"; refs: 01f5112c693543a2ba3387740e065fbf
- **14.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:288; refs: 5ade7629481b4db296c451368f56b90a
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 06cd3c621655491393eb4ba687051199
- **14.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:292; state="uncertain"; refs: f6f54ad4fa2347e0bc78b86d7bff55d8
- **14.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:292; refs: 66edc2698cd54222802840766675340c
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8f916520bdfd4395b0f963f5d8e4f1fa
- **14.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:296; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 18 times through 18.2s; refs: 330f5a3bb1c44f52b0235e0984123283, 65bc07f7811743cf82c55a3e91515627, 21fa6173e7dc4d309a84c03918669e2f, +15 trace refs
- **14.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:296; state="uncertain"; repeated 17 times through 18.0s; refs: c0a601f2b637471694b16239affd7544, 104c3d69434b4c67adcee7fc1c7b6f7a, 16ad0a0cc0f148578677f7eca3056b6e, +14 trace refs
- **14.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:296; refs: b24f19e193c7492ab6c72825fba21bde
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 05df423f78e1400c8f00f01108cd8ca1
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 2e2a5869b06f43e095c52269245270d5
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 5b885a84b2b843af895c9281990c7efc
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d7c3dcf9a2924094850fc58e4b76eb83
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 72b69feb04a6477ea744f0c192b469c3
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a0de627e1da04e71b62ccf2c5e81d1d4
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 485a7d19d8be4324b2571e0aada78147
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 704cd925a3d34037a1f7ddd3eb046dc3
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b04cec00fc904573b39896b71c7bb447
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: c231ecd375cb4bd4bbc252c1f7736d22
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b0a5f5cb895d473d9da3433b9b78f994
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 12ce93c31c8d4b8eb12f223058d70797
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 907d06836b9d4213b3f4fc186fa5a84e
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3b465b44a5a14ae6a100f2a0231abadd
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 97a8b31911cd489cbf3ce673297296a0
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 44c48e0a4ce349be910bc8af820cdec3
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 7403f14b581e400283e81428702f21d2
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 8c9f16b84bfa4b968a63501d754aec89
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 6de1236258474eb9bc66dec24baed2b5
- **17.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5b9f15f82d754fd883f280ec7af4f7f1
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: b821a1000a68452a9be1ee78ed94e662
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 22dfaed628774cb080a27c76082c1489
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: e83ec843af5b440b93f1e6945f289b06
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 3dc18f4ca776480799cf7e0eb6c0171d
- **18.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 38641d09858b4141aadfd8955104ae94
- **18.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:364; state="active"; refs: 5641642e890745b38d3696b794db86c0
- **18.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:364; repeated 2 times through 20.0s; refs: f0e43b9f285a4e61a6222d77d9de4418, 126df5257156440e92113d4b51e64581
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: a609aa468337481185187545e0aeabaf
- **18.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:368; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=inappropriate; repeated 8 times through 19.8s; refs: 049fe2b730c849bc87e8039902522899, 47366510b3624a319355bd3b5e0d3c60, c79bcbc9d67a413a85855962da301eb2, +5 trace refs
- **18.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:368; expected_effect="produce the documented effect of ArrowUp"; refs: fa27cbed3b7045038549f574c4425aeb
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:368; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=inappropriate; repeated 8 times through 19.8s; refs: 738be73cab1b4700b46baf0eb4d15a09, f56b416b844e4175be92a1d9cd596e55, 1609224dc694473cad3bc120cfb559ca, +5 trace refs
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 00d172674d214d23987347bb0556b8a6
- **18.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 51f42066fa10406483e61d3c3a9aa5a4
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 590c21d93e574081a2af293b88be5a63
- **18.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:376; expected_effect="produce the documented effect of ArrowLeft"; repeated 4 times through 20.0s; refs: 22cb1f4092294588b644ffe0863c17fe, ab244c10c107485aa17aad43f13bb79e, 390ab85d57914d6388e2a611acb82555, +1 trace refs
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: e3762e3e7da847f1a08d55d2bc17e6e8
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1b542d2d5895433199c79dd41611190b
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: ffd8b5b0f6e2473693363a05f2fca8cc
- **19.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f36afbb90a26404b94066af3de3d43a4
- **19.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:384; refs: 07dec72bc2734e17addb9420ef0182ec
- **19.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:384; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 809058700b894c93a0507bdacab282ce
- **19.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:388; refs: c75a5b16207e455793ab23c9f1737562
- **19.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:388; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: e594fb76de84456e95df78d51c07059a
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 785abf31e20e4d8592634fd2d35c0c30
- **19.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:392; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 88aa7cda6f784458b262c8b889a19f25
- **19.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:396; refs: 2dd2e64b326a4cc9a10b656ddce5abb6
- **19.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:396; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: d94f4b82408e4cf492947b7dfc54be20
- **20.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:400; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 9f6d05627d6e458cb90d12adfb72fbce
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:400; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 9845618680fe4405b7d01bc2f0afc7df
- **20.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.90, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:400; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.9; entities=[]; refs: 7c5e1b5ae1964b1296754891c7457716
- **20.20s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: d6d812c79ecd4d11a7e95878390c1384
- **20.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:404; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=appropriate; refs: 0f90efa3a1074879bc231b68e8d0a9c1
- **20.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:404; expected_effect="produce the documented effect of ArrowDown"; refs: 251085454911458f9411ba2d7ca46fd1
- **20.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:400; refs: fa5da1243d5446f096b11b873aa72d03
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:404; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=appropriate; refs: 9c06fdf4a6984a6898af6f9b39f80467
- **20.20s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:404; refs: b3f7f89748ea41b68fa6d37aed91cd99
- **20.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.90, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:404; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.9; entities=[]; refs: 37e1b621657d4151acbf59551025a790
- **20.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:408; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 21.0s; refs: 6110185241ac4276809880cfa8bd5169, f229ac6f3b154d6ca1c026caf3edd87b, 86b248d9ab4d4ba0aee39294764ca788, +1 trace refs
- **20.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:408; expected_effect="produce the documented effect of ArrowDown"; refs: e87132a176ae434d8645010351ebc720
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:408; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 22.6s; refs: 99582af0d73348629c160c4e572363e4, 29188513d47e447c94621d2c90e4d1cd, 3db3189f148742b09fbfcffae0ab776e, +9 trace refs
- **20.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:408; refs: bb21f6efa8414e8890c7bcbc6175de3f
- **20.40s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.90, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:408; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.9; entities=[]; refs: 550a0525351341cfb6900426f74b1298
- **20.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: c98292f8d9bb442e8ad2d31c9114ec64
- **20.60s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:412; refs: 9979ad30f1cb482094b267874e35e4be
- **20.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.90, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:412; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.9; entities=[]; refs: b2f4593dc1bd4a2596d95ec0112f09f4
- **20.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:416; expected_effect="produce the documented effect of ArrowRight"; repeated 6 times through 22.8s; refs: c06b5f6df06249829c40918235a99b0a, dbacb2be4a424af999f9fab5a6e8488e, f72b8ec6b05d4e7aa4cc941a9d3df3ba, +3 trace refs
- **20.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:416; refs: ef6a5bce8bcb4c25bef16ae32728b8fb
- **20.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.90, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:416; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.9; entities=[]; refs: d69db1d1fef34773a801999e2e4f2387
- **21.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:420; refs: c04e047c76634128a35715ab136dc597
- **21.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.92, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:420; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.92; entities=[]; refs: 4fbab1eae29a40cd932bb84f8600f55c
- **21.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:424; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: d42cf6b8f21345e99a669478856ff358
- **21.20s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:424; refs: 0b8e9f527fc544359133d83bafd1ef66
- **21.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.92, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:424; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.92; entities=[]; refs: af0b82fd8f6b4b7bb4ce77ae76f9dea4
- **21.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:428; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 3b533d91b6e5463ab22224719c539a9c
- **21.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:428; refs: 809716d3450644b997ea1050599dd357
- **21.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:432; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 22.6s; refs: 90cbcf93a52441cd9c48d922cad70911, 7dc01c372aba4fdb844102cd349c1466, 67dbfc072a4045bda6f6ff7e258debe0, +3 trace refs
- **21.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:432; refs: d696752678a94f2c942f417b42581410
- **21.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.92, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:432; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.92; entities=[]; refs: 20306d838cac417eb570410155807a33
- **21.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:436; refs: 32c5a2cfc14e4956ab5542dedfc5b4f0
- **21.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.92, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:436; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.92; entities=[]; refs: f0c1ed008a1642a98336a53e607400ff
- **22.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:440; refs: b3d4a4cf544d4f0badbb5fff7ec16a74
- **22.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:444; refs: f2834391f9114662a4df414ddb7192e0
- **22.40s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:448; refs: 94102d52fc124587af4e1d0770a29b81
- **22.60s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:452; refs: cff4595070674782acc4ce4077054d2a
- **22.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.93, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:452; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.93; entities=[]; refs: 538a9d8db71b4b80b18948125c82211e
- **22.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:456; behavior="navigate left"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=appropriate; refs: 3336c33c68614285acfe5839dadeafa6
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:456; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=appropriate; refs: f5174267a77d439daac8d83361484416
- **22.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:456; refs: 39bebfd45447438998ea4cd1ac848e93
- **22.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.93, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:456; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.93; entities=[]; refs: f5ac214c36cf4404a76c7f67b5610968
- **23.00s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowLeft"}; refs: d89a546045314405966c1a5ba17cd58c
- **23.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:460; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: f11a0bd37fbf4ce2ae3901fe1a9ea7aa
- **23.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:460; expected_effect="produce the documented effect of ArrowLeft"; refs: 9711d6b5af8d4afeb483707216fa8f8f
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:460; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 8616620a505148adb3085d7c08715305
- **23.00s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:460; refs: ceaee29ac1724c6bb1f810cd66e0ac84
- **23.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:460; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 28e063a6e54d4697bd3bc99f6fac604a
- **23.20s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: 48bb8eb829114359b88c611076cdbdd7
- **23.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:464; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowLeft"; visual=appropriate; refs: 5d12f6f3bb6b4b3aa48af19d31a4806f
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowUp"; refs: 6a7cb9ed02294eebb8fa0d07775604a2
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:464; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=appropriate; repeated 2 times through 23.4s; refs: ef25554492ca4a4d994b54067f615258, f844a33724104cb0a1d8dc273c56c282
- **23.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:464; refs: 6abf7112c00b4ca5bd05644756516ef0
- **23.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:464; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 621195957cbd4c41afddb252a96a1018
- **23.40s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: f9e132485b534b75984c4b3b8ba7a25a
- **23.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:468; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: d65c2e1b0a4d456aa16638c80d1eb447
- **23.40s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:468; refs: 974d1350da6243a5b4f17104428bb7f8
- **23.40s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:468; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 3dd421b4411c430baa011e6a4320eade
- **23.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:472; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:ed85e65420:pink_flower:3", "_entity_type": "pink_flowe; target_id="entity:ed85e65420:pink_flower:3"; visual=unclear; refs: 55676624c79149d782e2ca9c61a127da
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowLeft"; refs: b4f277845327421faaf6bfacd8a3d747
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:472; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 23.8s; refs: d04d58a53b2044b9b12d9025f5727c94, b0b8ee6679424e96ad319bdb351d2e6b
- **23.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:472; refs: 6d0a4e3e5a384f87b9c96c72ab0edbf9
- **23.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:472; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: f7b4bc56c6a64a6f9eb80ef5527d56b1
- **23.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:476; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:5410f60748:orange_battery_pickup:2", "_entity_type": "; target_id="entity:5410f60748:orange_battery_pickup:2"; visual=appropriate; refs: a81d6df99b3349c586d9be57ca98ac7e
- **23.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:476; expected_effect="reduce distance to the tracked target"; refs: ee8aa688c2ad41e587358cc1a32e62a0
- **23.80s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:476; refs: f54e55dc2ec945d9a60720e13ca9b4c7
- **23.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:476; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 7a269c39c0c24430ae94d7bfa4458a2b
- **24.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:480; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:ed85e65420:pink_flower:2", "_entity_type": "pink_flowe; target_id="entity:ed85e65420:pink_flower:2"; visual=inappropriate; refs: 58cc53e799d54a598921be35fc868a8a
- **24.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:480; expected_effect="reduce distance to the tracked target"; refs: 01f42243c37047b9922338e092063277
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:480; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=inappropriate; refs: a52e3b4e393a4924ad0fa8e93827d3ce
- **24.00s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:480; refs: b0d3809ef9054dd79d52604016d36e4c
- **24.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:480; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 60d67f0df6dc40349ba4168b5527ba1f
- **24.20s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:ed85e65420:pink_flower:2", "_entity_type": "pink_flowe; refs: 9fb8d4ba043b4176adc1847ac5ed3363
- **24.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:484; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:5410f60748:orange_battery_pickup:2", "_entity_type": "; target_id="entity:5410f60748:orange_battery_pickup:2"; visual=unclear; refs: 19bf7d8033d5426a9a4e1633d11eb7a4
- **24.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:484; expected_effect="reduce distance to the tracked target"; refs: dcce495cfca646519575db7a59a7c502
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:484; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 36db84f47bc54572876b6e9ddf007aff
- **24.20s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:484; refs: 7380f0cc4acc40b691dd6aa1d3b75cf4
- **24.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:484; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 409f63dfd2e24f48806fc0a8f0e153d0
- **24.40s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:5410f60748:orange_battery_pickup:2", "_entity_type": "; refs: 0f6fc2814898424e97dc5989f466cc34
- **24.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:488; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:ed85e65420:pink_flower:1", "_entity_type": "pink_flowe; target_id="entity:ed85e65420:pink_flower:1"; visual=unclear; refs: d055a4b6ebfc43a28edb646d886f05d8
- **24.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:488; expected_effect="reduce distance to the tracked target"; refs: ecb153dfddb74ba2a6193e1e5abd7338
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:488; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: ab6afd2f16bb4f329bde640676d9ef27
- **24.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:488; refs: 1d2da63882dd445f9befc316748005b2
- **24.40s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:488; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: e8d3973572934582b01ca54882112d62
- **24.60s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:ed85e65420:pink_flower:1", "_entity_type": "pink_flowe; refs: 9d59d0215afc4940857ac43bf79ae90e
- **24.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:492; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 4da4f33579314fed815e920eed5604be
- **24.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:492; expected_effect="reduce distance to the tracked target"; refs: 25c9e45bbb824636be0b996285865dfd
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:492; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 25.6s; refs: 09340a03c8704df19499db9e2bad522d, 4d646a44520043af88daa71d893da5d0, ce4919c8d2e44209a9cbe7b5d87e4694, +3 trace refs
- **24.60s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:492; refs: 4e2626e70a814880ae33cd59395c91ab
- **24.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:492; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 92b7410f1bd9404e9f28a0cb35fb87d6
- **24.65s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2ed54ff582ba4c3bbed5848775c317fa
- **24.65s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3eab0849bec44bb293cbfefb642e9ba2
- **24.65s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0b9b7f4f3bb14bb2ad62d710e821409c
- **24.65s | G2** Entity state changed: resource appeared; state="appeared"; refs: 452802e15a184901916e7273ebe033c9
- **24.65s | G2** Entity state changed: resource appeared; state="appeared"; refs: 530505ee2aa1413bb2f3971f8d4707e8
- **24.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: b17ab17cdc1543d482b00ac1fe8977d1
- **24.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:496; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: e5c5f987d359436ea0321fe3e6d6b903
- **24.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:496; refs: 7edb0806c9b14bbf89abfee5fc99278a
- **24.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:496; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: ddd8c29b0ac14dc4970f76d075f971ea
- **25.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:500; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 0d85a088682a4f9796be0e714fcf910f
- **25.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:500; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 25.8s; refs: a8d6533707d44294bef033f049d3fb23, f2fde9ce917d4ca19405016fd7dbcd57, 47cb3b3831864634ab17c9de40b18cd4
- **25.00s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:500; refs: ddbb696c97434cbd942eef468aa7406e
- **25.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:500; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 1c4adf38937040369696e2a68a523b26
- **25.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:504; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 02db2d64255f416eb1cb8d9793c7ebf5
- **25.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:504; refs: a81b45cd1b9f45aa9fdd9efa67ca4d59
- **25.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:504; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 03238c0979db421dbda7e0dbd04f8242
- **25.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:508; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: d08df7f51dbe4bf49765f0ddb6a59be7
- **25.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:508; refs: b05c4cb8b38f4224a138545f63b30c31
- **25.48s | G2** Entity state changed: resource moved; state="moved"; refs: f9815d5e6d1a4a989a97159db6be1a2d
- **25.48s | G2** Entity state changed: resource moved; state="moved"; refs: 79155bbf5f2047ef9f72de339722a322
- **25.48s | G2** Entity state changed: resource moved; state="moved"; refs: b9854190ad0942f3b59bcc6559b1410a
- **25.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:512; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: db9549ac6f7843d589ad9bfdf8356807
- **25.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:512; refs: e62f76c43acb4e1eb140a1ba9cce667e
- **25.74s | G2** Entity state changed: player appeared; state="appeared"; refs: a087e1e9c26247ea8c7fe0680433c98c
- **25.74s | G2** Entity state changed: resource moved; state="moved"; refs: ca16310178754c8f8e239e76bff87e89
- **25.74s | G2** Entity state changed: resource moved; state="moved"; refs: ed908fcc36144086a3d36d0ea2fdc3be
- **25.74s | G2** Entity state changed: resource moved; state="moved"; refs: b87898a4c0aa46ba8d157eb635712191
- **25.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:516; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 26.4s; refs: a61fd51f04f64e33b9a04e4b3d48ff0f, 02368f4e46034c54b7612ff100dc6730, ff7ed0f0c1354f4d9421a16af829a690, +1 trace refs
- **25.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:516; state="success"; refs: 272a43e183434bfe8dc0088241258302
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:516; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 427d2380d9c945909cd2d01779a301d5
- **25.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:516; refs: 72d80732996c4814832ba886473b7125
- **26.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: ebec79ece96e43ae8e446fecf42d49f9
- **26.00s | G2** Lifecycle success; obs=gga-1:blarglike:520; state="success"; refs: a188f4c6c72646ef8ec17131a2f03e82
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 26.8s; refs: c045c2fa5e9744d79a4cb549daafe48e, b1a8662c53e94fd091db8e4d45cf874d, cc9eb5326723478f96305d7ce72e64d7, +2 trace refs
- **26.00s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:520; refs: c9e6cbdb9ef5425eabf7dbd5ba42a573
- **26.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 7f2ae243a94c4290a5c74d351ee017ed
- **26.03s | G2** Entity state changed: resource moved; state="moved"; refs: 214289669fdc42b5b81c4fa51389331f
- **26.03s | G2** Entity state changed: resource moved; state="moved"; refs: 79123c924c344fc299776101be2272c1
- **26.03s | G2** Entity state changed: resource moved; state="moved"; refs: f1e9c04958d74c91917ae044be69cb47
- **26.20s | G2** Lifecycle success; obs=gga-1:blarglike:524; state="success"; refs: 8f89010a3e8a405494223ea8dd362e79
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: c4813d1b259049f786c04f1a95572615
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: 3b5f6c36c5d847f8bc3ac28801a86b17
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: d43b7a0b9ce54a388d5ae65ad63638ce
- **26.40s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: f65b6e800ee244a59ad3261b4b9b89f8
- **26.58s | G2** Entity state changed: resource moved; state="moved"; refs: 2707fea11bce4d74a6f963468bb5138b
- **26.58s | G2** Entity state changed: resource moved; state="moved"; refs: c3336be4f772435088948c3baa4f4558
- **26.58s | G2** Entity state changed: resource moved; state="moved"; refs: 4ae00cfa2a8c4fdf8ff671e0edd1a5b0
- **26.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:532; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 27.2s; refs: adafca2c071242a284f7c65f3e9324bc, f83771a36ec14ce0ac7c6e734f51c4ef, 2d267d88fd8c45c1a5c2d126736bd7f2, +1 trace refs
- **26.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:532; expected_effect="produce the documented effect of ArrowRight"; refs: b83e8fb492dc443f8961ffe1c3918613
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; repeated 2 times through 26.8s; refs: 9afd3b18241843478df3a61f371b7bfe, 31b7df81e3d44a6e8dc5ebc2086b50db
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: 9e02efca8bc14bbfb1e6721443cd5927
- **26.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 32dd816a6afd4891afeeda66a8d11be7
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: 8249d9e0e4ca4d3eaa86a69d13e5bd26
- **26.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 27a0d378bb4d4492a1ac135a4615cbc6
- **26.89s | G2** Entity state changed: resource moved; state="moved"; refs: 022a924225ca424a80cf64d28a3c810b
- **27.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:540; state="uncertain"; refs: b02f6ffcaba84d63ad3e10df40c2a852
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 32.0s; refs: eff655b219704107ae79741c6a733b8c, 52e128362cb74adfb946d5deed8eb682, b31625908a794619806e77d90c3b174b, +23 trace refs
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: f590cecf5e064251b6d48ea336c18126
- **27.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 635b449d5cd540e0b0a2a9c5ba6c5b34
- **27.15s | G2** Entity state changed: resource moved; state="moved"; refs: 106df4bd7ec343b7900c30a71863dc78
- **27.15s | G2** Entity state changed: resource moved; state="moved"; refs: 35f0d35b4d274157a892f85cb3fe2082
- **27.15s | G2** Entity state changed: resource moved; state="moved"; refs: 4676ffef1f604c768ac5fe7486351940
- **27.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6179d97bd03a4653802749d93add6024
- **27.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:544; state="uncertain"; refs: 35a01a39e7494676be185dff6fa67000
- **27.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:544; refs: 1ab099a1f5224b0a808f93ead8fd1148
- **27.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:544; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 6283ba10ef58457a9030006781c663c6
- **27.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:548; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 27.6s; refs: 6ab06ef66ce647edb1d0d790ba9b5391, d8183e1c278443729a5da30a36595554
- **27.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:548; expected_effect="produce the documented effect of ArrowLeft"; repeated 12 times through 31.8s; refs: 598c0be6ddee4f6a8f76b8192458d459, dd64d735f4044647984d5d5c29e77a90, 72da0f9af66a43cea8bf1f850c07306a, +9 trace refs
- **27.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: f2b8cf9f95494c0a9a2fca3c87be3833
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: 2d8bc7df8c664496a58398b4060b91f9
- **27.40s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:548; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: a3401c58db214b629f5b2448bf5373d2
- **27.45s | G2** Entity state changed: resource moved; state="moved"; refs: eeca48352c904e68b1d82fc0221769e3
- **27.45s | G2** Entity state changed: resource moved; state="moved"; refs: e7c0e0dabb574af68f2eddce703a1cd7
- **27.45s | G2** Entity state changed: resource moved; state="moved"; refs: 0763c5af86e8483ba90beb98ce78ddc9
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: 26fdc10c5eb240249207c88dcd98def9
- **27.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:552; refs: 66f85b766c1b497b9e2de7ae13dfa776
- **27.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:552; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: d82c1b8ff1384513b49d4071d63a811d
- **27.72s | G2** Entity state changed: resource moved; state="moved"; refs: 4a03c22eb8e64f42992139fc6e8627e5
- **27.72s | G2** Entity state changed: resource moved; state="moved"; refs: 45525ee25ee64e659610e1fba86e8d4f
- **27.72s | G2** Entity state changed: resource moved; state="moved"; refs: eb2f466505504600b05158278ac82699
- **27.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:556; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 28.0s; refs: 96c7681bc77342af86c420f16e8ebae1, b4c1e76e8e154fed8ca38b179defd3a9
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: fa4af8d080aa4a18981118cea8cd4218
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: 9b5ca40e73394226824a7a8d8701386c
- **27.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:556; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 42f61733bf4549278886a0c2b6319336
- **27.98s | G2** Entity state changed: resource moved; state="moved"; refs: dadf5588873e41d49188ee836d471deb
- **27.98s | G2** Entity state changed: resource moved; state="moved"; refs: b8c4c7a9aa814c10a2c4995adbbc0e99
- **27.98s | G2** Entity state changed: resource moved; state="moved"; refs: 8bc859c46ccc49bcbec68168075417db
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: 800e3c7e364c4cb2af9b124698c9f4f9
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: 9b420d66a1e04ccb98bda25190f85cd6
- **28.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 5eb36338d7cd43619c89dfd4d28c254e
- **28.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:564; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 14 times through 30.8s; refs: 73625c9dcbc346dc9e8d12b19124aa06, 33261b5c4f1843629ad118457744c838, b40ee346e6874372abb98fea2b5426c7, +11 trace refs
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; repeated 10 times through 30.0s; refs: a8f9b5f4555848c0895def44009d51ff, 9f41915f9e8e4e1abf3b1d10ae1002d1, cd6254f6d8754b38a516b99c5490eb25, +7 trace refs
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: 534ea07b81df4ad78dfc212893368fd7
- **28.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 79effcf5be4d45459bcfc7c1604617d0
- **28.24s | G2** Entity state changed: resource moved; state="moved"; refs: bd6e1d8a271d4f12acb9799a22c3319b
- **28.24s | G2** Entity state changed: resource moved; state="moved"; refs: 2912cba3e29c48b9b7b58c61d2206004
- **28.24s | G2** Entity state changed: resource missing; state="missing"; refs: 75fb7c09055e4b87afea29b39ba9f3b1
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: 2dbb5aac18bd48d9ad95b63701cdf9cd
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a92cac57f4f84053bd640063313a6c7a
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: b6e173a8e2104d43ab62e7c6edcc9bf3
- **28.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1a32300fca9745daa58c6be4244a48ca
- **28.78s | G6** Learning update: action_sequence; obs=gga-1:blarglike:440; outcome="repeated_stagnation"; repeated 5 times through 79.47357682103757s; refs: c58044b4d84a4539b2faa0532329d4b6, e75d4d7326b749e28e86bc473d546b48, 27c6f8962f364851b1c35021cd284b2d, +2 trace refs
- **28.78s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 29.31233362504281s; refs: 5c98b041511a423aaa1f50b13f9f33e3, f1249f8111864c0cb54f0f4046320416
- **28.78s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 8ad44ddbadca47d4bf18632b9691c6c9
- **28.78s | G2** Entity state changed: resource missing; state="missing"; refs: 9b2c5c697ffb434784a0a579829c87d8
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: 20f755a76c1a4f17bbf3b391ec482a4f
- **28.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c59e77ed6e344ed29b751b48169873aa
- **29.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:580; refs: a5832f01f1a24c859528925b3b915b5a
- **29.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a70be57b50084ea9a82220a7194e66e4
- **29.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:584; refs: c07aef7bf7324a35bdf8e9c6555de284
- **29.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3205ee97911549e3a4d10f80dec7ff1c
- **29.31s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 1882033d6fc04675bc4a2518bb6500f4
- **29.31s | G2** Entity state changed: resource moved; state="moved"; refs: 20cd58a9fb124d92ba054e4716e80ee6
- **29.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:588; refs: eb98947fde3f4fe79867bde8d8f6369d
- **29.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dcd33f9858eb441a9f8f193870a39838
- **29.57s | G2** Entity state changed: resource moved; state="moved"; refs: 27feff6a8d844b3eb4dd3bd8868ab27a
- **29.57s | G2** Entity state changed: resource moved; state="moved"; refs: 80c74a1ebba04c87b59238a43a4433a5
- **29.57s | G2** Entity state changed: resource moved; state="moved"; refs: 64d15c4913e442b799a057bf8108677d
- **29.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:592; refs: 7a41bd3549504c12b4c9644381cc92d9
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7e4c4f71d8ab424384a2e130d779b1a2
- **29.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:596; refs: 10f23af36c2e4391a6025755454b2889
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f5bd08e50e074d0b911d24eff0f08aea
- **30.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:600; refs: 4129fd8291254d00865679c3ee029bb1
- **30.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6f6a00f2124646a78de00208a489e223
- **30.14s | G2** Entity state changed: resource moved; state="moved"; refs: 996a603618df4a76a1018568a508f95e
- **30.14s | G2** Entity state changed: resource moved; state="moved"; refs: e8305b85d8e34b568c8fc809c4cd8b61
- **30.14s | G2** Entity state changed: resource moved; state="moved"; refs: b097df4733da4909934c58ce52d1c6a0
- **30.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:604; state="active"; refs: ca5a3a6d73394d7890771b99bb577eb1
- **30.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:604; refs: 124f68898d014154b3edbf151a1d9c5c
- **30.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:608; refs: 15fe91881c244004b75ff0f21dd7715a
- **30.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:612; refs: 7309be4dff0b4790bb88761d1521931f
- **30.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:612; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 770a4d8854d14601bb1c9798d7ef5903
- **30.69s | G2** Entity state changed: resource moved; state="moved"; refs: 4db76b0d3939447b910945520f3b7e2a
- **30.69s | G2** Entity state changed: resource missing; state="missing"; refs: ff569c3ff4d44d118d56dc644e55a194
- **30.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:616; refs: 99c92823bbc34437af8d97dc133bef6c
- **30.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 95c89a29e7ea478c8b02541765db9c11
- **31.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:620; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 3201c3b500124256b010169b8f2ec507
- **31.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:620; refs: cc881690ffe345aaaf848c43277378cc
- **31.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 01421ca5c4ed4bfbb6955ad676be4c3d
- **31.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:624; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 673ed310a2e34e96883d334a63d8f402
- **31.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:624; refs: 88ad764222aa4cb18db6545380dffe38
- **31.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 48925cf6cf154e56a88daf069af7ca2b
- **31.25s | G2** Entity state changed: resource moved; state="moved"; refs: 45f6854e4b5f4247bf79e4ce91a65ac9
- **31.26s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 8f53675b1b9b45ceac0b1b439c1a5634
- **31.26s | G2** Entity state changed: resource moved; state="moved"; refs: c0a6716baf184e16ba46d30b16f88be3
- **31.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:628; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 32.0s; refs: ca60c71a00164bf182e0923c86147205, 4c57d7c9cddb48f58da6d151913b92fb, 821e0821f1634f82877282aa531b08ba, +1 trace refs
- **31.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:628; refs: 9f84dc97afb540de94331076692eaf66
- **31.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:632; refs: 7b211488c7dc478f84e445e8011e987b
- **31.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:636; refs: ad995f8f41f94f46966160dabbcdddd5
- **31.82s | G2** Entity state changed: resource moved; state="moved"; refs: d5a70ec7a6834daa938d9f6d86729edc
- **32.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:640; repeated 2 times through 33.8s; refs: 159ed1a5e81e44dfbb8e92c76850f894, d4dd33ada79e4ac2a0b9183a0ce107b5
- **32.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:640; refs: d8aef59f1bf94ab88645a05ef3104826
- **32.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:640; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: c9ca47d1ca9f480cb16e4050304aef6f
- **32.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:644; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 16 times through 35.2s; refs: 4b10e0cddd79464a9b0e2d865e7cc796, f6b8bbc495e6423a9a7d37e83e547bf3, 76aabda111364322893876811a3df3cf, +13 trace refs
- **32.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:644; expected_effect="produce the documented effect of ArrowLeft"; refs: 5fae67ea309b41e6a2481ad95d7b5837
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:644; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 35.2s; refs: 0a40dcedac3343fe8edc19e283b3eb9e, 35785d74667d459c9955c623a6de8e89, a2019406a80347788d9a31223c420e78, +13 trace refs
- **32.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:644; refs: f11a77d668fa487ea7816ccab8fe2138
- **32.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: ba77c979303c4596a010ad2bb9d46e22
- **32.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 1cbbb9356d2244f1b5b5d928d957caa7
- **32.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:648; refs: 8e81a0fc048f4f3fbe363da7d2a6493a
- **32.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:652; expected_effect="produce the documented effect of ArrowRight"; repeated 8 times through 35.4s; refs: fefbb7b6b70b4aa59ec6edf9cd9c807e, 67e9770a428249848f56c59a37f63b73, 59c1d1b42f224ec5a546ae8a067564ab, +5 trace refs
- **32.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:652; refs: 24d31f35008f45eda1b65f9746878302
- **32.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:652; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 52684cbfc4224a35a304d734ee91ca2a
- **32.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:656; refs: 0ebfbf6a59174147960c44854db144a5
- **32.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:656; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 8e8f33b875fd4e83ac0820874f8a25d6
- **33.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:660; refs: 96073cfa224049ab871d8989ec34337c
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2cd5ef7b8960435c88f153a1144531c9
- **33.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:664; refs: 8a4f1d51552942aaae851684930541ca
- **33.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:668; refs: f2495ebdee64425fac80136e80cb1b00
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 82486962912c4404aff97c4c41d895a1
- **33.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:672; refs: 49e9a8344ad74960a86ed4647c883dd1
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: fbd60044b0174f349683655adbf304bc
- **33.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:676; refs: 93cd476ca7b14c6abc446a7ce979e642
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 65160300e84f4ab7aa2edc05e11c8253
- **34.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:680; refs: 22ecade3fbf44838a6d25c9b4acd147a
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 684ebd0b73e2463eb41b53f558e439f3
- **34.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:684; refs: 2bfbec6fc303487d8920226eb43dc367
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 9fa011359d614f13aa427a7bcd62e89b
- **34.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:688; refs: 9a4457bec96841e698db38f536267e6e
- **34.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:692; refs: 6554fda4a3f042738004fef88a7c47bb
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 454f58a3aab64fb5b353f36f23180e96
- **34.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:696; refs: f545315556994732913687daa178c69a
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: f6f49c67bfb94defb3bbd4ea315140f1
- **35.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:700; refs: de5aabe2381e42e79f2e529f63440744
- **35.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:704; refs: 5b74c19407914fd3a63d153302234624
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 6344b2f44ae74f9e81426f36ea00f103
- **35.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:708; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:5410f60748:orange_battery_pickup:1", "_entity_type": "; target_id="entity:5410f60748:orange_battery_pickup:1"; visual=unclear; refs: 3df42f1a372d4f3b97ea01674a48f9e8
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:708; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 37854ee4d1024e1689a423dba89ddcb1
- **35.40s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:708; refs: 3b92817ac131495a9573b7cfaa975b39
- **35.40s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:708; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 0210089b88234630af35088c4da513d0
- **35.60s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:5410f60748:orange_battery_pickup:1", "_entity_type": "; refs: 0c5e9e667c3144c683e23142ed779efc
- **35.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:712; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 811b8e89421a4674ae4153aad1156aa7
- **35.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:712; expected_effect="reduce distance to the tracked target"; refs: 9e1ab4275a9b4385a64bb9eb90e44441
- **35.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:712; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 37.0s; refs: 42f52846ec0e4630a34a00527ca9544b, 1d7d20d8d0c248f1ab92898598da9bfd, b58f7fcdc8eb443aa69a2f58981f5ba2, +5 trace refs
- **35.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:712; refs: 126121f9bf56414fac1d62fe9f5d8cab
- **35.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:712; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 500c151f93a94b99884535e17e491b44
- **35.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 98dfd89c2153444d95107ba16d2bcc07
- **35.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:716; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: d7b24d52224a479b99bffdfadf7583f7
- **35.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:716; refs: acb99c2e7d9b4adaa1082e7a16212ea2
- **36.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:720; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 36.2s; refs: 1ef00bb9e797476db385001716282afa, 053e6201aa434ad583152f6c2a57edd1
- **36.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:720; expected_effect="produce the documented effect of ArrowDown"; repeated 4 times through 37.2s; refs: 58349cb6ef6e447bb672625f7d201273, c3a531d6c0694995954694f456156128, f97e7b053e754468913de4ac7bf9671d, +1 trace refs
- **36.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:720; refs: 8d5a4056259d46ea9e979d43ea90e61c
- **36.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:720; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: d7ee83cfa2fd4a8db48af3d34ad05649
- **36.20s | G3** G3 inference context validated at 22% utilization; obs=gga-1:blarglike:724; refs: a94569052284424fb32aefa6fc3f297f
- **36.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:724; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 7b584a05bc6d4a14a3d2d8288d0888c0
- **36.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:728; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 37.0s; refs: 853cace6ea6d4b47b365202181a0b9cc, 5ff4b0f04b3643d6a1e85f640968a75d, fb34e524422a4b6cad57a9efa00ff1b4, +1 trace refs
- **36.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:728; refs: 31491d1cb58d4f07b5b7ab71cf6304e2
- **36.40s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:728; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 134c661e907b47b29195361940efd928
- **36.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:732; refs: 8cb8493ab8a04ba58d455d28ec1e2947
- **36.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:736; refs: b0792e7102094b53b064ec0506cca790
- **36.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:736; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: de23b2d578f34d9f8bd235c57c198f52
- **37.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:740; refs: 7e669aeda10c428c9bd536ef918d72b7
- **37.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:740; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 88a955c2218947909fb152d236b26f9f
- **37.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:744; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:ed85e65420:pink_flower:4", "_entity_type": "pink_flowe; target_id="entity:ed85e65420:pink_flower:4"; visual=unclear; refs: 9a8e27e81cc944f9afaa3e658bbce2d0
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:744; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 654fc69ce4f64bf1aed841721c42c729
- **37.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:744; refs: b4be77ed29084db5b9b5e3c9b8dc9411
- **37.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:744; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: ca39027543384f1690a40e616527a7ad
- **37.40s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:ed85e65420:pink_flower:4", "_entity_type": "pink_flowe; refs: 0caf0f50b066491ab420681e3fb919ad
- **37.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:748; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: cc9b1b27e76f4e8d8f1daa9f0a1d2ab0
- **37.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:748; expected_effect="reduce distance to the tracked target"; refs: 3f34f816abbd4ed090dfa90949b5b356
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:748; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 37.6s; refs: 7f349d793c0c4a6d86a104fe30ba5422, 35a820f1d51b45b782cd78d08610759c
- **37.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:748; refs: 63e1e183ba7c4f28af5dcfe610a97937
- **37.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 59e699fe49d14122a097c35ae0ab739e
- **37.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:752; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: bfe79e8709864b3d9e5f5318dea5aee4
- **37.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:752; refs: 0f49a31b980f4d0eb7a0b07202ec6431
- **37.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:752; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 35ef0379eddd49c38f7b43768079c01b
- **37.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:756; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 8386d6bc89fe4bafba6f90ec2f6df8a2
- **37.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:756; expected_effect="produce the documented effect of ArrowRight"; refs: 2a71b79ba31749d5a7aeee7f2a79f6c1
- **37.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:756; state="success"; refs: 222e19510d3045b386973e907d369999
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:756; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 8bf86a416d024f66844ff6557d4e05b2
- **37.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:756; refs: bb9f2fd1178d41c19be99d5a32350f89
- **37.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:756; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 0b0a628e08194a049da35eeff99ffc60
- **38.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: b770ec382ced41cfa076cf33cd9b9da8
- **38.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:760; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 38.4s; refs: 6f06bbbd50ef44d08d189501f3475abc, e691463b7f594f928acc04864b77e090, c4de63089e454046b4d17e8894450bc6
- **38.00s | G2** Lifecycle success; obs=gga-1:blarglike:760; state="success"; refs: 5b56f1abab9743fc959286457f929405
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:760; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 38.8s; refs: ffa563d4a97347fe873c677deda19f66, 1768a58450a14d719f141b048f1c6e1d, 3503f969732f46d690787a6c7ca30422, +2 trace refs
- **38.00s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:760; refs: ac45eed8392f41848a6e9fcb6c14569f
- **38.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:760; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: f01be0b663a04565b06d7700a2298ccf
- **38.20s | G2** Lifecycle success; obs=gga-1:blarglike:764; state="success"; refs: 83dbe6b263c14708881da3a1b941a37d
- **38.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:764; refs: 475612a8593e451ca5640292bddb7636
- **38.40s | G2** Lifecycle success; obs=gga-1:blarglike:768; state="success"; refs: 60bbde18775343dd8af1566f9390073d
- **38.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:768; refs: bf2b6102ef51413688b5f02a86386a6a
- **38.40s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:768; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 05f3d8cf9cff4c1aacae32a564393f27
- **38.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:772; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 39.2s; refs: 1aa1153e55cb4cb0909e1d0e02e40783, 45626309c53346c3b9b113ce5fa3045b, 7fa11695cc424f50b4ccd41d1257c05c, +1 trace refs
- **38.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:772; expected_effect="produce the documented effect of ArrowRight"; refs: 3ee725908b6a4c978a27e784643f31a0
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; repeated 2 times through 38.8s; refs: 3313ba48823346caa8afd27b9684ae29, 1460abe579414a1f9444defd5ef89491
- **38.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:772; refs: 41b406b10d8a4dbe87058413f2f0ea59
- **38.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:772; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 2199107e95424629b664dea10b956688
- **38.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:776; refs: 77ee87d1333b40e8ab6a3abc96bc063d
- **38.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:776; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: c2c1c010e0f348618cd4d912cf7523cf
- **39.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:780; state="uncertain"; refs: c7f01368be3a466e83bfa9c9f5852ef8
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:780; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 40.0s; refs: c3efb29be7724d8d98bdbf61b4294639, 9fdefdf553c64bff856a28ba86e5d342, 475357bdd9444b35b356e79f4064b767, +3 trace refs
- **39.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:780; refs: 6158892be6c44f849662b6acc9f8e95e
- **39.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:780; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: d2b04813842e4015a525e81ea4ac7b36
- **39.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 7d0ec81341e44ecca56f1f4340ea52d8
- **39.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:784; state="uncertain"; refs: f20691c3f2914ecea2057ebc7a947c80
- **39.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:784; refs: 3969df58c9a7417c83f82ef8379f9273
- **39.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:784; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 65534cbf671145059e6fae2fede29a69
- **39.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:788; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 40.0s; refs: 760fe5800a814060831dd5bc256df4cd, 0c3146beb6ef401b8637bcb246902489, 978871ce53c84d3ebf5d45e90e428c54, +1 trace refs
- **39.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:788; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 40.2s; refs: e6b0816c4ff24cfb8e093a667cc32711, d5cb72d9cc6b4129a346530def3c84a9, f56f06cf098b4797b0a1357416e22839
- **39.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:788; state="uncertain"; refs: ff5ca9d9aeff4b079af428f308276856
- **39.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:788; refs: 4b88b0a508f3443992f729415a50d170
- **39.40s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:788; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 379ee5c7b109427b8d062abb7953f6a0
- **39.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:792; state="uncertain"; refs: a5b369c1a65240a19ee6000cfde8eee3
- **39.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:792; refs: d3bc8d382b5141eaa4f3a604088ff1ed
- **39.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:792; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 44e643e637b54875b9820a835d51fbf0
- **39.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:796; state="uncertain"; refs: 1c16ff74f1df47c7a41c2a31fa0eb85d
- **39.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:796; refs: a63cfebff98a4d08902ae6d1fbf69358
- **39.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:796; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 7fe2ebf0d2f34271b4b1252f5f164857
- **39.98s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7301a449773a494cb545d3038cf85804
- **39.98s | G2** Entity state changed: resource moved; state="moved"; refs: 231a4e1709a142fc983eae1e8630b068
- **39.98s | G2** Entity state changed: resource appeared; state="appeared"; refs: 94730f4c04fb47b7a928dfd81dc94f40
- **39.98s | G2** Entity state changed: resource missing; state="missing"; refs: c550a0838e554ccd98bcc5ac0a30833c
- **39.98s | G2** Entity state changed: resource missing; state="missing"; refs: 79c53ad6822f4e81abafae15d9da1660
- **40.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:800; state="uncertain"; refs: 051e252ad49240a38a8b76dfc2286f8e
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: 1c6d119183674e72830f5df23396fdc5
- **40.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:800; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: b44ef969e7604680b593b282440ef062
- **40.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:804; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 6a510e3e05534dd5a34820e62727fefa
- **40.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:804; state="uncertain"; refs: 0119f3e246494aeaae3fc280a88a1037
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:804; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 14 times through 42.8s; refs: 28093334985b4f42b2eec944903ca9c9, dc64622135264ecbab827c2ad9973993, ca8efd5e6f64481a82ef2d567e16146b, +11 trace refs
- **40.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:804; refs: 3bf4f99e33da4440bc85a145ef9bf539
- **40.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:804; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 59f110eb38714cf6a9f929ed3319b43d
- **40.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: ca7cd349b02d49778f48d33c79d9bead
- **40.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:808; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 8176cac6fb1f48299e157539b3ab6668
- **40.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:808; state="uncertain"; repeated 10 times through 42.2s; refs: 1b1ade6cd49c424b98e9b69816242b05, 940213c511b34ab7bae4aa27097572fd, a9459734783741349e719a40c0c742ef, +7 trace refs
- **40.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:808; refs: d382dd72381445b086cfd71caf6494e2
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 701293897a224ef7aaee316e39988984
- **40.50s | G2** Entity state changed: resource moved; state="moved"; refs: 84020bab83b942ae9fae594982981907
- **40.50s | G2** Entity state changed: resource moved; state="moved"; refs: 08378844d255484f9e80da71fd85be6b
- **40.50s | G2** Entity state changed: resource missing; state="missing"; refs: 8d11491778ff493c87128125ac47c280
- **40.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:812; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 40.8s; refs: 91e1841453364635b5db17768f6e9b34, 9c48cd12937846b08aae70215ebcc3a4
- **40.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:812; expected_effect="produce the documented effect of ArrowDown"; repeated 7 times through 43.0s; refs: c9fa702d24da4e2697d6a6631a592b14, cae7d73ac13447b6a255a9aa5da9b84e, 1f93c8b20c264591b909c915b749e4fa, +4 trace refs
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: 63c16344630e43da887eefbae3c9947d
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 00899194fe104d93b7dab653babb3f8f
- **40.79s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 30e2ea644ea94bdc810e5edf175f5326
- **40.79s | G2** Entity state changed: resource moved; state="moved"; refs: cd9302c15074459290bdebff4d657fd8
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: cffa72f386104bdd9b61d05a776086e6
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c21f9780debd415b8ed13c4266cf979a
- **41.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:820; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 10 times through 42.8s; refs: b68b070f051f4797a3d6960f4bcd751b, b36d10585b434d45abadb9d0cfd2232a, a7d02e0cbce74f008d0caa99e2885ffe, +7 trace refs
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: 25b9c323344144bd922fa0abc13b70d3
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8214ce7a8a7e4a81b2e57943d2abdb41
- **41.07s | G2** Entity state changed: resource moved; state="moved"; refs: 1ff0560346a74aa4b739800f7c825700
- **41.07s | G2** Entity state changed: resource moved; state="moved"; refs: bb8f2cac758146e399637be515484188
- **41.07s | G2** Entity state changed: resource moved; state="moved"; refs: 307a83f876bc4776bd9615280b9e70fb
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: 06e6565de18a45b485a44a4fcad82e32
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fa8fe51fca5644d5895440066bd417b3
- **41.34s | G2** Entity state changed: resource moved; state="moved"; refs: dfb20a4032784205a907f97ce7434273
- **41.34s | G2** Entity state changed: resource moved; state="moved"; refs: 293195aee05547028325cd50237835b1
- **41.34s | G2** Entity state changed: resource moved; state="moved"; refs: 44305f285537459dbb4efd09844c7d3b
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: 256f8a5174c54889b0c8ddeafd54608f
- **41.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:832; refs: f9b261383f924c269b58e8d85db3ac06
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d1d797d16ecc4c0785c297fb25777f3f
- **41.63s | G2** Entity state changed: resource moved; state="moved"; refs: 9090f4a0d92d4f48aac88c35f18ac22b
- **41.63s | G2** Entity state changed: resource moved; state="moved"; refs: cbd3509fa2814ca1a8af9158a505001e
- **41.63s | G2** Entity state changed: resource moved; state="moved"; refs: 79b854790edd4e94b02eee6a09912b19
- **41.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:836; refs: 697630bd459e4f73a564610d6f8334ff
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e79004f24b184d08a8f78c1b0f328b6c
- **41.91s | G2** Entity state changed: resource moved; state="moved"; refs: f84ef81dc466451b982027c7403bd6a9
- **41.91s | G2** Entity state changed: resource moved; state="moved"; refs: bb9b4545006442e4bbe2b627e8a08cf6
- **41.91s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6364820b5e98454bbbb86d80f6feadec
- **41.91s | G2** Entity state changed: resource missing; state="missing"; refs: 720a2d378feb4362a97ba69747c226ec
- **42.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:840; refs: 753177cfd5194ff7adbb8ad8104f0eb4
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 135818eeac00474da9abf05cb3c9651c
- **42.19s | G2** Entity state changed: resource moved; state="moved"; refs: 96bf0b42e2b1440abec00022a938aa3e
- **42.19s | G2** Entity state changed: resource moved; state="moved"; refs: c3c4fb026bc54a9b912d2df41d525bcf
- **42.19s | G2** Entity state changed: resource moved; state="moved"; refs: a53a439e04894c509b1c86e522b76b88
- **42.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:844; refs: 7238d35dfef345048b16d7d6af9961dc
- **42.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:848; state="active"; refs: 6bc6ace7204140b2ab5da47cf12d0aa4
- **42.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:848; refs: 48a359c8479248369e5303da70d79fe8
- **42.48s | G2** Entity state changed: resource moved; state="moved"; refs: 4593d9c205ba4e52b440882a6e42d1ac
- **42.48s | G2** Entity state changed: resource moved; state="moved"; refs: 666dc30f04a24fac865092b1d1faec83
- **42.48s | G2** Entity state changed: resource moved; state="moved"; refs: 34ad019c591d4bacb3f4b9eca4cd6970
- **42.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:852; refs: b6d71506feda4fa0901e242187f30899
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 67eaef88131a4b248a11f16514884064
- **42.76s | G2** Entity state changed: resource moved; state="moved"; refs: 495533d7be28484ba5d047e9e87ab5b8
- **42.76s | G2** Entity state changed: resource moved; state="moved"; refs: ffd05bc7de974c96895f5d56fab22004
- **42.76s | G2** Entity state changed: resource moved; state="moved"; refs: 32e84f2b79d14369816239a98533f916
- **42.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:856; refs: 4720e2f817134e22b782b222685a7e8f
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: d2c27979d7074e1b82f3fed1a70ac922
- **43.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:860; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: d239dcade6544c75b2d57807002a03c8
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:860; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 208cfacc56b14d80b70dee2c2f777da6
- **43.00s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:860; refs: 57ab10aba3d8487cb8489545c7e01109
- **43.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:860; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 9eade86042544c30800eccf7d951f8d5
- **43.05s | G2** Entity state changed: resource moved; state="moved"; refs: 93aebc07d8ee49d1ba5778de72443274
- **43.05s | G2** Entity state changed: resource moved; state="moved"; refs: 80607aff367646ff992cc15bb48e666c
- **43.05s | G2** Entity state changed: resource moved; state="moved"; refs: 32baef384a594299a5fbb82a547ef6e8
- **43.20s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 214981ac17c74324955b9dbff26341f6
- **43.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:864; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 55abc46be9d64b02b2e5ab78d432e4c4
- **43.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:864; expected_effect="produce the documented effect of ArrowRight"; refs: f5aaff668954475396d0374f1400a23f
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:864; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 068d1110a0ac43bcb7c37ebe4ac2cbe7
- **43.20s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:864; refs: 916b83732a4f49f9a83a61759a633df4
- **43.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:864; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: dd6fb936067c4ac1a4e94624f6c05029
- **43.40s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 209464549dd9471d91a57ad019a4f051
- **43.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:864; valid=true; value=31.0; refs: 62f8d7eb3408427fb474f2740b98fdaa
- **43.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:864; valid=true; value=1.0; refs: 3157c56eaa97462ea98776242cfb28e8
- **43.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:868; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 5eccbfac60d14956b6d763c0556269be
- **43.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:868; expected_effect="produce the documented effect of ArrowLeft"; refs: 0fb09dee2aba4842922607a3fdca0039
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:868; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: b717ea8e5fb04281a9924d6d0d7e0e3d
- **43.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:868; refs: 7a0c1ad92249483696cc7b335aa230f7
- **43.40s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:868; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 1122f54a90174fe0b5758642fc638c69
- **43.58s | G2** Entity state changed: resource moved; state="moved"; refs: 3d41943efa90496ba6b9a744669b0fcb
- **43.58s | G2** Entity state changed: resource moved; state="moved"; refs: 3de95d73615b462a9f18921488b0ef92
- **43.58s | G2** Entity state changed: resource moved; state="moved"; refs: e0115ea013d44a3b93946a0b96f02a6d
- **43.60s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 9f4d0be9da4c4847a229806d123b7f05
- **43.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:864; valid=true; value=1.0; refs: 14a8b988d87c446e941d26d01ed5ace8
- **43.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:864; valid=true; value=1.0; refs: a93e09e7e555420d82859c289cfcf43f
- **43.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:868; valid=true; value=30.0; refs: 45bf596f588c44118becbbd089b41e8e
- **43.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:868; valid=true; value=1.0; refs: 9ebd009b64174dfa94a8723b64fc0565
- **43.60s | G5** reward.objective_event: battery_remaining; obs=gga-1:blarglike:868; reward=-0.076; repeated 56 times through 59.8s; refs: 4eb7f93491d44fb69577a0c6f41cdab7, afdf7dadf5a04078847575f34ca7a678, 9de4f77321c848cd91e4ea6d228619a7, +53 trace refs
- **43.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:872; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 4b12ec3adf304a8d9b0c5e5aca5d0d76
- **43.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:872; expected_effect="produce the documented effect of ArrowRight"; refs: ff42024690df4703acf7bd01743fb043
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:872; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 48.0s; refs: b2e8772c19ab4083a444b62bbdc4a821, 42c630f593c14ecfaa94db753169a290, 3b83724ff10646109441fba7ed4f7b48, +20 trace refs
- **43.60s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:872; refs: a8a8a57a7477408c99c9f4236e204bed
- **43.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:872; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 180959476ebb456683dd7e27d489d9f4
- **43.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: f1645eba91344b33af3b81197ee3226c
- **43.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:872; valid=true; value=29.0; refs: f8ed743b2ae54204b639b18074aac15e
- **43.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:872; valid=true; value=1.0; refs: 76c86d76e64f441e9db97ef8b9afaebf
- **43.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:872; valid=true; value=1.0; refs: 62ca0ecd007848c2969212bba6d98794
- **43.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:872; valid=true; value=1.0; refs: 7647e100487e4b5da06778383c0c3868
- **43.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:876; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 6369919c65e949c596f112bbf527d88a
- **43.80s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:876; refs: 2833abcf9bda4f80bcb08b870fcd57de
- **43.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 0dbf1b2916da4b0898bbf1823a88eec3
- **44.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:876; valid=true; value=28.0; refs: c2e81e29f7a0477db2ce133f425bb161
- **44.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:876; valid=true; value=1.0; refs: 39e8da349fed4df3909c1fc23732773a
- **44.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:876; valid=true; value=1.0; refs: a8775dd6573d40978a95ba00c2160c79
- **44.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:876; valid=true; value=1.0; refs: 1eb8b71a32d04e71be97087f06a3d31c
- **44.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:880; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 21 times through 48.0s; refs: b747cd156e6744cca794f6e5b63ff72f, 7b7cebd8994f4f7785e39806aea42eea, a96e060d76894c40b72544857c804c81, +18 trace refs
- **44.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:880; expected_effect="produce the documented effect of ArrowUp"; repeated 11 times through 48.0s; refs: 79622bbd7430439199b14355e299d466, 3afc508383f849db8d304d7822db2261, 7de4b25a40d6431198c50f2a875c05d6, +8 trace refs
- **44.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:880; refs: 98b6ea62ee3c431e8b95280758b9ba7f
- **44.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:880; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: d8a92b1a65744cacb02fa2503127c964
- **44.13s | G2** Entity state changed: resource moved; state="moved"; refs: dc3c82b5c3a3492ea45019ca388bfafb
- **44.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:880; valid=true; value=27.0; refs: 49a083d1a45d48babb913dd4c1f47317
- **44.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:880; valid=true; value=1.0; refs: 313a4ea5580a419380225645b3b28b4a
- **44.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:880; valid=true; value=1.0; refs: 440fe8b7ad844a0cb4996e48067ccfc3
- **44.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:880; valid=true; value=1.0; refs: fe2a58bef4674f5dbc89a8c23fed9fd1
- **44.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:884; refs: 49f4661fe01945239ae329a2203c2494
- **44.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:884; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 689d7a2b20e04dd38090688ffdc5f27f
- **44.39s | G2** Entity state changed: resource moved; state="moved"; refs: 98a858c8894549b983da61243cfc51fd
- **44.39s | G2** Entity state changed: resource moved; state="moved"; refs: 748ab0a2a9524bee87e097e7511f6584
- **44.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:884; valid=true; value=26.0; refs: fdc604cbc8a345f89ddfe3017d17fec3
- **44.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:884; valid=true; value=1.0; refs: a62dc20ad7de4d0f825ed68fc2e24b5f
- **44.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:884; valid=true; value=1.0; refs: ff53c3707a674fe5b491e121c9de11c9
- **44.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:884; valid=true; value=1.0; refs: 5ef49b0dca144fa0ab68856abdb9cdfe
- **44.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:888; refs: 123828c163974110a567077afd78b887
- **44.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:888; refs: cdd9be4c993a45b1bc4da6437b191b1d
- **44.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:888; valid=true; value=25.0; refs: 1439aa929c4a4fb89cc061489fb05ffb
- **44.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: 1b0b257d3b1645f5b0536c64e7d635c8
- **44.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: 9ead47e2fa974b2eba29f4f2f8b58da4
- **44.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: b6bb620e71e4492dafc15bbfa6a8246e
- **44.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:892; refs: 17531d57ebab4cbdaba0d719c4126d4f
- **44.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:892; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 781e487a39d34537812f8de733bfdcd2
- **44.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:892; valid=true; value=24.0; refs: c040b0e99e9d49be9657219daf88a02a
- **44.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: 867af222190b4b7fbeeed092c24e222e
- **44.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: c68ee454101740cb9aae170488dbb91f
- **44.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: 54492f5f6b084355a9d42568216688c2
- **44.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:896; refs: 68c9f0825c8b43a38555fd7779b212d7
- **44.80s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:896; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 172ce01c31de4727a9722a8dfae7a2c1
- **44.97s | G2** Entity state changed: resource moved; state="moved"; refs: 3191d3d0d118425f851a308df86e3dff
- **44.97s | G2** Entity state changed: resource moved; state="moved"; refs: 26fea200e4d540b29c0dc0833389bf85
- **44.97s | G2** Entity state changed: resource moved; state="moved"; refs: 7f3993044897413da6040ca3c67fff70
- **45.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:896; valid=true; value=23.0; refs: 0254e1754939470c9653d1bb82f55b35
- **45.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: 4c4ddc2eb0b043b8ac866cbe5e81fa75
- **45.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: 6ba1a635f61149369b3be989409dc3e6
- **45.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: 1c5d3cf66d3145269c0e8d48bf46feb1
- **45.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:900; refs: e925894b4e8145349ef905d18098ff6d
- **45.00s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:900; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 3be65200737d4a8bb1394f9c55c103c0
- **45.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:900; valid=true; value=22.0; refs: 61859b25f6e044b6ba96951039669e98
- **45.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: 1d46df7380c2424da11b7c86e6e885aa
- **45.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: 4af8a5ccb39248b789785aa6465b5d6e
- **45.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: db7faae3d880477c9349c26ec8a18c06
- **45.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:904; refs: d81cd24260fe47bbb08bb12993db13fd
- **45.20s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:904; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: a588e9c95a254107bf94f784483c74be
- **45.25s | G2** Entity state changed: resource moved; state="moved"; refs: 3f9a505598b740c99279ba7da44f7d77
- **45.25s | G2** Entity state changed: resource moved; state="moved"; refs: 3f344398a42d4714b6fab0fb82e108de
- **45.25s | G2** Entity state changed: resource moved; state="moved"; refs: 158056ef9c914e408f65b5b8c80bd4f2
- **45.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:904; valid=true; value=21.0; refs: e77fbb235a674f3cb54719f5577a383b
- **45.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: 4cee7412aab746eeb9a6fd7509cfc7ef
- **45.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: 294da5c86dbd4bc1a56ab5dcf66d0100
- **45.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: 2aed89c49194424f8c04cdca703f295f
- **45.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:908; refs: 88e6183fbd6e49f2be0008cea7d7c6c3
- **45.40s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:908; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 73fa4597c14b476e8864fbe2c4ba2bd6
- **45.53s | G2** Entity state changed: resource moved; state="moved"; refs: f6893230ec544ce7851e51b2ffe5827b
- **45.53s | G2** Entity state changed: resource moved; state="moved"; refs: 7728a81ada1648eb9cb32b6421a9dd2b
- **45.53s | G2** Entity state changed: resource moved; state="moved"; refs: 9dabd106205746d88872e6729d47ee59
- **45.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:908; valid=true; value=20.0; refs: 2ebafa6fac9a48a6ae2e8b1fa04cfb62
- **45.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: afd8363521f64e1f9bc327ed3cdbb2f8
- **45.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: a56855df4e40401cafa36114be8f33da
- **45.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: d48df41986d64279b65623085a19cfa1
- **45.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:912; refs: cea7f85c22f94878ba5cf8bcfd3954d8
- **45.60s | G2** Spatial snapshot changed: player=entity:8963e194fa:player_entity:1, identity=0.94, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:912; player_track_id="entity:8963e194fa:player_entity:1"; player_identity_confidence=0.94; entities=[]; refs: 6d9ef3f59d3c4b6d82b467026318bf51
- **45.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:912; valid=true; value=19.0; refs: 08252a11631e450d8ba9299c97d51a40
- **45.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:912; valid=true; value=1.0; refs: 363b7abad19f4d0887927ad1225755ec
- **45.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:912; valid=true; value=1.0; refs: fb83cbcc90f449f1b38ec83b48841cd3
- **45.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:912; valid=true; value=1.0; refs: d5cf9d92f984469f8a02f3e1f91f6497
- **45.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:916; refs: 1ed057a1914d4c0c9fe73eae82c2a12d
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 039e6fab4b174bd7b0ae74ba7649aa8e
- **46.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:916; valid=true; value=18.0; refs: 1e274b9fff0c48bf883bac8604c53782
- **46.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:916; valid=true; value=1.0; refs: 084407b2705e4a8da70dc5053175c33d
- **46.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:916; valid=true; value=1.0; refs: 0be0cf9cfc5e4375a24a6c2228a5cd0e
- **46.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:916; valid=true; value=1.0; refs: 007500f09fc54a5d95d2bbfcec0b7cd5
- **46.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:920; refs: dc170065a5354046bea92970f85574e4
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 36fc7483575147729a1bc0f540a67577
- **46.07s | G2** Entity state changed: resource moved; state="moved"; refs: 7bf2afe8954e40c29144261dabce380a
- **46.07s | G2** Entity state changed: resource moved; state="moved"; refs: 91896fd9e77840328e8fe1b7d7997563
- **46.07s | G2** Entity state changed: resource moved; state="moved"; refs: a810c9d1c5bd4dbfbf41405df7e8b543
- **46.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:920; valid=true; value=17.0; refs: 54e61f13712a45b8b5768163fa6e571d
- **46.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:920; valid=true; value=1.0; refs: ccf8174db296461c8d48963121f8039c
- **46.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:920; valid=true; value=1.0; refs: 60d72f57595642ac8927407a440899f2
- **46.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:920; valid=true; value=1.0; refs: 4ed2c4c8b7b54c88b5654e109a3e6d1b
- **46.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:924; refs: 633d443bb22244b2a187261af8a766f9
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 407452e4b6d84b999aa575d4ae1828d2
- **46.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:924; valid=true; value=16.0; refs: 780c2abc96554ef5ae2ae91b689d486f
- **46.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: 67c1fb08e4b947dc824b83ec97648a8d
- **46.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: 4e4b001aa75d4310a414187e4c31716e
- **46.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: b74927abd14349f1ad3bc56557adbaf1
- **46.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:928; refs: 7c480fd3820f40f2830f959d7296c6c0
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 8b0214a55fd44909a9f68641610580ab
- **46.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:928; valid=true; value=15.0; refs: f1a100e62cd043669ee9c3cc66aec2d7
- **46.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: 3b41d933443648579e4e1ecab7bb7d32
- **46.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: e27d35edadc6430891b3fd9ad037ada7
- **46.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: 81d66553531f4acca3e10d296b37b66c
- **46.60s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:932; refs: 3cdd9f654aa243c9a9d4eb34451575e4
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: fabdaf6975b145f1b27eb72e5e740296
- **46.62s | G2** Entity state changed: resource moved; state="moved"; refs: 04895d00a4104aaf83a850f3649b4ac1
- **46.62s | G2** Entity state changed: resource missing; state="missing"; refs: 7de3958b14d1433ebee64342f47c5f16
- **46.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:932; valid=true; value=14.0; refs: 57d38c9de8ac45ccb673b9f6cd269ebb
- **46.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: edb8af0351ae40dcb92a74b35221a64f
- **46.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: 28ed45c4861b4cdd8107f1482d98bbf2
- **46.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: 818d0d70fc534b4485bcc2013b13b9d7
- **46.80s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:936; refs: e954bbad741c485985f37c0880481363
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 2695d191713944be80cfce5d1a2c2553
- **46.89s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 47.42307353799697s; refs: 43d6abec6f28491698b66d8ae3ab8520, c4967322d7fa46caa17f155272669545
- **46.89s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 8ee6e34d14624dffb431d120dacfc193
- **46.89s | G2** Entity state changed: resource missing; state="missing"; refs: 8007eb52b24845a6b34bfb02cf170874
- **47.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:936; valid=true; value=13.0; refs: a79bbb682c3c450abdd6f960ea2cb3ac
- **47.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: b2fbee3edb40436f988bce1e462597fd
- **47.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: 82c252be87a444e6ae850298b777302d
- **47.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: 72f16abbc2e34b31b246f4fbcb80c22e
- **47.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:940; refs: 3eacfe4453f04111ae51fd1b4f0900ee
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: a8422817862d4c53b89c81a4fed2de8f
- **47.17s | G3** Tactical recommendation selected; obs=gga-1:blarglike:712; changed_cpu_decision=false; visual=unclear; repeated 2 times through 53.131869066972286s; refs: c102b7df5d1e4e5d8f01a3ed7b77a079, 77e072789fcf445299063283fae6bfa5
- **47.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:940; valid=true; value=12.0; refs: bf8902cd47354ccf8ed5972a37c1772b
- **47.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: 23824733017847a192841bb2d9e5f2d4
- **47.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: 9de00728402b40ebb8b0b42a81bfbb74
- **47.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: 1a317cb80c5441369f4f904d0ef6c1ed
- **47.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:944; refs: 17113ede174c4a8dac94f2b17a9b64ca
- **47.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:944; valid=true; value=11.0; refs: bf90fb7a832d43eaab2c3ec6fb22216d
- **47.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: 2a4308d3a9cb498bbf48229998d0bb68
- **47.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: e3458c4fbb524a538b42084c97800590
- **47.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: f7f37eb7184e4161afb3d0934c388767
- **47.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:948; refs: 77881f77c1294bd2b99656653afb2d54
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: b1fc41c2bd574d30ae188987e0bbedb8
- **47.42s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: cb8753135aca4b7da14174fdfff7f8c3
- **47.42s | G2** Entity state changed: resource moved; state="moved"; refs: b5ef2a28c5d04ff7a729824b46d513d3
- **47.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:948; valid=true; value=10.0; refs: c38d3723cee748d383e33c9535845558
- **47.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: 075566d8d3db4ec0be0fdbb84830f485
- **47.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: 205dde561522426ca78c6af9a175c83b
- **47.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: 0cbeca4fdf21417d8ae0bd2ee9abce37
- **47.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:952; refs: a41b809bd76d43669fa1af5e12dd3cec
- **47.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:952; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: d26608d11f0441dd9ca428b9b59d08ee
- **47.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:952; valid=true; value=9.0; refs: b329517e39ca4545bde951d915769ae8
- **47.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: 8b3f1f11bb2a4a89850b619b4da33d03
- **47.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: b5b65a486006434fbff6106c0773673a
- **47.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: 6711318257074249ae600556074ab766
- **47.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:956; refs: 997f4e19151c4cdd8be126fb12ee932d
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: f4f65e3629b74b078accefb0fdbbfc6b
- **48.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:956; valid=true; value=8.0; refs: b406736beec940b6a268fde8391b8733
- **48.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:956; valid=true; value=1.0; refs: 1f430962fdd346249290e6af76ca2d54
- **48.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:956; valid=true; value=1.0; refs: 5afac52470ed4aeeb3c0a8c7e667751f
- **48.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:956; valid=true; value=1.0; refs: 3f6adfe7f34d41258ca831d4279a9db1
- **48.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:960; repeated 2 times through 49.8s; refs: d81ac063e41f47e8a081d118b7a432d4, 00a108c144b449ac9671fa5c5b6e47c3
- **48.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:960; refs: 14ae821941764ada998a9928647fe848
- **48.00s | G2** Entity state changed: resource moved; state="moved"; refs: eb266478c30347409e54e0a38b0f76aa
- **48.00s | G2** Entity state changed: resource moved; state="moved"; refs: ff58bfca46b444848703b36af701894f
- **48.00s | G2** Entity state changed: resource moved; state="moved"; refs: fee19c61a1de415fb12ee4cb8ec73ddd
- **48.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:960; valid=true; value=7.0; refs: 3d215a720e2644bfa1ffe2e9fd434a03
- **48.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:960; valid=true; value=1.0; refs: 5d755a4f11514446ac0adbb59e848b76
- **48.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:960; valid=true; value=1.0; refs: 028d3bed804943b9b6d72f02fdbdbbee
- **48.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:960; valid=true; value=1.0; refs: 930f68fbfeb3498281078c21f12cb0c0
- **48.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:964; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 49.2s; refs: 300518cded51419cbaaa99540c4f8953, 9c7b2f065586423a99fea543c09277df, d3f530167e58471785bb2458135616e2, +3 trace refs
- **48.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:964; expected_effect="produce the documented effect of ArrowUp"; refs: 78da09e5501649a485bf004da209b614
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:964; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 50.0s; refs: d99adb7a52eb44b3b8e625c5852b5058, 13d906e1a3f942c7a9ce56b554658fe1, c8fe414e12d84ccba72bf592228c0213, +7 trace refs
- **48.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:964; refs: b77fc736d9694240ad48259ef44cd2d3
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 25cb68d971e34b3fbfc0665b26a366ae
- **48.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 4afeeb2ab9f04651b17818ef67df1d76
- **48.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:964; valid=true; value=6.0; refs: bee7451a0f4e4f509266ec7db1df573f
- **48.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:964; valid=true; value=1.0; refs: 490320c3e2ef4f70bf34245c1c95828f
- **48.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:964; valid=true; value=1.0; refs: 0542ccac5074435a90c1d087479a9f84
- **48.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:964; valid=true; value=1.0; refs: 1dc9d508c7884cdebbd4ec6b20d6a718
- **48.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:968; refs: d54c24c866bd43cc856ca60cd6c5bf35
- **48.58s | G2** Entity state changed: resource moved; state="moved"; refs: f722e8a25f9d41b996f947111736a1d5
- **48.58s | G2** Entity state changed: resource moved; state="moved"; refs: 3be51494713847e3b0852439074a18af
- **48.58s | G2** Entity state changed: resource missing; state="missing"; refs: c7b9f0d3e43141cebab0e4cc4409279d
- **48.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:968; valid=true; value=5.0; refs: b469df5ba3084747919662055db5ecb1
- **48.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:968; valid=true; value=1.0; refs: 6623c5ccbd904e06a785bf9c4f1bc475
- **48.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:968; valid=true; value=1.0; refs: 02b44daaf5ce402aa78e85d3fd3a8d3a
- **48.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:968; valid=true; value=1.0; refs: 711a1727a48d4193abd1d5537b1ed854
- **48.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:972; expected_effect="produce the documented effect of ArrowRight"; repeated 5 times through 50.2s; refs: 885d8c9180b74f03a73b88da1bbee9b4, 5c8eb1199e5b40f88e0388e9786385c4, d724a70d599341a19ac2edd64f5970d6, +2 trace refs
- **48.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:972; refs: 452627b40c7442339f03e44e77c3478e
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: b17d4001b25d47e4a0ed3666f8a902f0
- **48.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:972; valid=true; value=4.0; refs: 65308a114fe549de8056ae49f6bab114
- **48.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:972; valid=true; value=1.0; refs: 174df014ef354de798d6df56c432d96f
- **48.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:972; valid=true; value=1.0; refs: 0a98ef48a32e44f1bfc9bdc5c2b5d87c
- **48.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:972; valid=true; value=1.0; refs: ae91a80c60364c70b8b78cd6c1cbcdce
- **48.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:976; refs: e43b5b441eb14a999c1bff40016203b2
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: a95914d769e5492b8d23b53d10ab3190
- **48.86s | G2** Entity state changed: resource moved; state="moved"; refs: 5895b68f4e554b1993fd5918a10c6bca
- **48.86s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: bd8914158e6a41269333690bc7460372
- **48.86s | G2** Entity state changed: resource moved; state="moved"; refs: fb935cd9def048e1aabd927ef852b86f
- **49.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:976; valid=true; value=3.0; refs: 222aa500bfc442ba98f53dc6315fb6d2
- **49.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:976; valid=true; value=1.0; refs: 7da794ac35c34ebbb6af06d920869c16
- **49.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:976; valid=true; value=1.0; refs: d06e634d6d50407b8caf44172e492ba3
- **49.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:976; valid=true; value=1.0; refs: 4b32b134fa244291903cecf12db3bf54
- **49.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:980; refs: a7644d2c5e0d4a7594757f0898d9dff6
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2d5d88cac5d94ff6878a48fe2d257094
- **49.14s | G2** Entity state changed: resource moved; state="moved"; refs: 3ca33cc716894e358935096700040b84
- **49.14s | G2** Entity state changed: resource moved; state="moved"; refs: b4fcd3580bb44cf2bdc74140231d68dd
- **49.14s | G2** Entity state changed: resource moved; state="moved"; refs: 42fae3ce693441cb9a922efad1b7120e
- **49.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:980; valid=true; value=2.0; refs: 8cce8032574a4c98ab5fea916609613e
- **49.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: a664186bfab04afd8bbec58005bc4f47
- **49.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: 6f3fc177fe7f4dbe9e4ff87261721b8d
- **49.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: 7510c17c255140c8b3b3d5bbdf66137b
- **49.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:984; refs: 32c63fc5ec734703ada98fd20453ab70
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 915c65226dc74192be102e719f7ffeda
- **49.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: a228a2c606fe4f2ea6bb9b1dbf4cda65
- **49.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: 9a5dc888a69d4c978f44111fa6255896
- **49.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: b7e064ff0d594669b8e1f3873d4f8e05
- **49.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: 4ff7f883a63043e19d2cab611ba0e340
- **49.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:988; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 49.6s; refs: b2ff408e5c61449abc54df61314eb352, 4235aee09a6e484882ef48b313d75a0b
- **49.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:988; refs: cd7e3521b6264c73b91c1f1d55ab6670
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 193d9161e9e34bfba0929f8a4c29bcbd
- **49.43s | G2** Entity state changed: resource moved; state="moved"; refs: 3820245a983a477d874f3bbf8c90e659
- **49.43s | G2** Entity state changed: resource moved; state="moved"; refs: 333e9ffe954a45179f81c749da77a36f
- **49.43s | G2** Entity state changed: resource moved; state="moved"; refs: 1a5ccc5971fb456b80d9291a1deb50d6
- **49.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:988; valid=true; value=0.0; refs: 6083274d723e403b975c3a7b7e40c640
- **49.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: 2dba1e18b79640acad7b5a03bd5efb22
- **49.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: 8d9b0fdfae6c450097443edcf9137d20
- **49.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: 72d216d8f73b48eba5d3252095579f24
- **49.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:992; refs: 1f4b2dc0cce241db8f40294c6cadc16c
- **49.72s | G2** Entity state changed: resource moved; state="moved"; refs: dd826af07c4648278cf032c9584513c0
- **49.72s | G2** Entity state changed: resource moved; state="moved"; refs: 78833a0e6750454e96891f03683654ce
- **49.72s | G2** Entity state changed: resource moved; state="moved"; refs: e6edea1dfdf8494fbd63b0f8d9747b0f
- **49.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:992; valid=true; value=0.0; refs: 3b8782f2d7674d5685107c2f311cdeba
- **49.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:992; valid=true; value=1.0; refs: 79a3ad8bc0e44523b313c32379509832
- **49.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:992; valid=true; value=1.0; refs: 335286fb3dcf49eea10f187f4c484f67
- **49.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:992; valid=true; value=1.0; refs: 6b12a5503c484a5eb749de8a1e1855e6
- **49.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:996; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 10 times through 51.6s; refs: 3e9dd9fbedf7439680f3b574802ccd7c, d9fc242aaf2f4c5e94e397c49926da85, c5d1af15c85340cb934ca83fa1a41372, +7 trace refs
- **49.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:996; refs: f8148ef85c974b06a81d6f85e58da88b
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2db724a4a341492db7daa5487280ce66
- **50.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:996; valid=true; value=0.0; refs: b0178937367641568e53fc6f7b0eeab6
- **50.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: a64401734502460f9ad775bcc6bbebe8
- **50.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: d7271c94bea54341b2b4aaf5a13868fe
- **50.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: 8c49389a41b9432baedb36364ed0682c
- **50.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1000; refs: c5338626622c44f89313f21c7cf1a38c
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 6cae57a84ed642d0b824c49460d4a2f6
- **50.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1000; valid=true; value=0.0; refs: 190f73a76f074283a56503ccc04b034b
- **50.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: b94daeb4b41043cbb37c32703180b487
- **50.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: 0281e32f089d467cbb1d0d929730cff4
- **50.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: c8b346c522984725adaba0fc7a1988a2
- **50.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:1004; state="success"; refs: 34cd08bfce7e4520b74d799e53d4d331
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1004; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 3e3cdeb367164672b6e29ed20d9ae108
- **50.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1004; refs: 2855dd3775fe41f4be47633dce84bd00
- **50.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 064ff6c37f754876b5342f8b8e69f7c2
- **50.40s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:1008; reason="lifecycle_epoch_or_applicability_changed"; refs: 7b4fb63dcda447f2a22eab7728b08a14
- **50.40s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1008; reason="lifecycle_epoch_or_applicability_changed"; refs: 56ec8c78392641618fe24e48b6a19fe7
- **50.40s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1008; reason="lifecycle_epoch_or_applicability_changed"; refs: e0ff38e237b54ae38970f570cc408ee7
- **50.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1008; reason="lifecycle_epoch_or_applicability_changed"; refs: a52bb634540746e0847a190f5b256333
- **50.40s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:1008; reason="lifecycle_state_not_applicable:success"; refs: f3ef8c040b9e49ea8a9afc2ae90613c1
- **50.40s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1008; reason="lifecycle_state_not_applicable:success"; refs: 6a3b4d60e39b4317a3aaa38f5c0cb865
- **50.40s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1008; reason="lifecycle_state_not_applicable:success"; refs: 3d582bdcade146278103e78089eae598
- **50.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1008; reason="lifecycle_state_not_applicable:success"; refs: 6fb81329e1d74e93881fdab1f01537dd
- **50.40s | G2** Lifecycle success; obs=gga-1:blarglike:1008; state="success"; refs: 47cfd5350f3941c39a6d76c1bcc562c3
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 51.2s; refs: b0f65f5c77254322a5a46736c52886dd, 08d87be6d9bd49b4a7bbb6f1b8d4657d, b15b7908a3964cc0988b040548b7edfa, +2 trace refs
- **50.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1008; refs: ce0b879924964e77a9fd71d4f2a49c88
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f0f21754488e48ab90deceb651fb49f4
- **50.60s | G2** Lifecycle success; obs=gga-1:blarglike:1012; state="success"; refs: 8af4f3e9f9f64cbebdcfafc34d53813b
- **50.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1012; refs: c12ecc454e114a8eb4817dae309a4b8a
- **50.80s | G2** Lifecycle success; obs=gga-1:blarglike:1016; state="success"; refs: 245716364ea647828b385ad7f12a042a
- **50.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1016; refs: 8178e5fef26f4bdbb50be06f98d1c75d
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 830a71538e2b488e9e6e26dfe6c975ad
- **51.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1020; expected_effect="produce the documented effect of ArrowRight"; refs: 46038355d421441a8ed8b4b5b5654547
- **51.00s | G2** Lifecycle success; obs=gga-1:blarglike:1020; state="success"; refs: 73df0052ed1d4a6fa1c81a87b2c4bcfe
- **51.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1020; refs: 30b8d7d8ac23407995519b8b163bb71a
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c455204525c64bfc975f0dd0357763fa
- **51.20s | G2** Lifecycle success; obs=gga-1:blarglike:1024; state="success"; refs: 76681a355c8347e9b3a5f6899ba0ead8
- **51.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1024; refs: 10a9c9abd519417c99834fbc1c2f59d0
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7b2c75949b014661b492ac285fbf7da2
- **51.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1028; state="uncertain"; refs: acb128218f234f0bb10598d41d4e2c79
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1028; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 56.2s; refs: 4f5ece4a027143c58cddbe278e31c298, 5807811760834434beb573e5e65b2982, 329b7105fd644335807904fcc47b7f16, +22 trace refs
- **51.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1028; refs: 3c521532d220468d99eb3dc488cd2bcc
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 32e3301250484e62ba280fdaadca89ac
- **51.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 268b905aefb9447bb15dadb43a7e97d9
- **51.60s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:1032; reason="lifecycle_state_not_applicable:uncertain"; refs: 360ffaa0f780403e835412f2ff1b0122
- **51.60s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1032; reason="lifecycle_state_not_applicable:uncertain"; refs: d551a667fb45477c84006a0f833028d5
- **51.60s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1032; reason="lifecycle_state_not_applicable:uncertain"; refs: 73f3bf287f87484a80c1f6dae39669b3
- **51.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1032; reason="lifecycle_state_not_applicable:uncertain"; refs: c5410006b5404ba1be6766a7388428c3
- **51.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1032; state="uncertain"; refs: 9bd94947051944739a752ea647938be5
- **51.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1032; refs: 6818c79e6b714c2f84b8ceb8d6b81e27
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ae79dd1534d34193ab051e50584ef5ac
- **51.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1036; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 52.8s; refs: 366883f683c14aa6b262731436170837, 2cb02bf606604bd397a9f0dddaf434ae, 62bdd8cb14d444849d6cc64b80794d98, +3 trace refs
- **51.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1036; expected_effect="produce the documented effect of ArrowRight"; repeated 12 times through 56.2s; refs: 21bcc409a2f84397b2791aa4894152ca, fbcbd69cc6f846498294e6bcc0249213, 41716f42af8448b9af8006fb8bf65949, +9 trace refs
- **51.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1036; state="uncertain"; refs: dda41ff8a6dd4a67a8dfdd0cc24061f5
- **51.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1036; refs: 263526d4fa044330a1cd7efd3855cbfb
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f4a022cfa0ce4617a7166b68fcb919c7
- **52.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1040; state="uncertain"; refs: 14d837e985bc469d9f7ee6498c8f0a63
- **52.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1040; refs: 8a97c1779ab84d899d323ec311072e48
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 126b50e108c14047a791d72e6d36e9db
- **52.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1044; state="uncertain"; refs: 465281e981614dc39a111ee71c11019c
- **52.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1044; refs: f8a468b9658243bda918f3bce343eee9
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: e57f5f0ef6784e899d3b30035304bbdc
- **52.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1048; state="uncertain"; refs: b07bd920f65a47d58b7268681e6206ab
- **52.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1048; refs: ab6d047bbbe64687ade4bfc1a752c232
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b058759f275e4c4eb52dedecbab067fa
- **52.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1052; state="uncertain"; refs: c1ab9fa163df492384b57fd5d19f9b0e
- **52.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1052; refs: 92360446898e4588b517b83786bed773
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dece54ed7d134f0881917e21f00c8486
- **52.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1056; state="uncertain"; repeated 8 times through 54.2s; refs: deb95385cb3a48199b4aea770a244520, 8bf4f14bb5aa4257accd8722ac7fe3eb, 8c952688e1804a06a18173e225423072, +5 trace refs
- **52.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1056; refs: 746ffe8992124da0af001e27ee30c306
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3eeb36abedb543cbb2fe397fa1313a49
- **53.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1060; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 17 times through 56.2s; refs: 662dd42409ca48aa896afd7cbbd7da9a, 9b32a30007f34154a9fea519f570ed69, 95873b3310cb4519a7b86ba7ce063f50, +14 trace refs
- **53.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1060; refs: 05ec5e6c6cec4533a3e955d70c311a55
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9337f4f3c7b94da3bdc76c7cca47d9ee
- **53.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1064; refs: eb338d083a254e83b6a229591dbfb2e6
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c61ff6dac9764505aa87669cad85fb51
- **53.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1068; refs: 3b578f0e21bf44eeb839c9cf28da9b92
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3161833d754e4916ace51016a77ed46d
- **53.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1072; refs: fea1331847434a6c9ad29fc52d7b349b
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0b21d9276007494b839cf862608603aa
- **53.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1076; refs: 6376e1d4cb624656a55670c67fc55b8c
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4017a65d08e2442582f5af6a8697d1d6
- **54.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1080; refs: 1c122a718df8438fa7b979428fc74a08
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a59e082000774ced95b14ea3084795e5
- **54.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1084; refs: 95efd4fb0c884faba1e9e590643c6234
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fbdfd4d3d8db4f96a82be9aa4c405a33
- **54.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1088; state="active"; refs: 5a2a15c86b984876b7b8b9fa9b940bba
- **54.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1088; refs: ba59decc24654d65a651377a77411d2d
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5eadcbe5d7a14d6583281f94e31c233c
- **54.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1092; refs: f0e4edc95f984733aae3f0f080c1616e
- **54.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1092; valid=true; value=36.0; refs: f3d3ad0b696b4a1eb7b2f697658d56d9
- **54.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1092; valid=true; value=1.0; refs: 777e2f360f7243b0aad0c1b1b3cdc6e8
- **54.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1092; valid=true; value=1.0; refs: 00f2528a7b5d477c96610a36bac3b33b
- **54.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1092; valid=true; value=1.0; refs: 07bd506ce4044975a6009d0d7fd0a884
- **54.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1096; refs: 62bf83f2947f4059a822704f742aa48b
- **54.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1096; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: a1c19432fca741809059a5e4c3a69581
- **55.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1096; valid=true; value=35.0; refs: 14b607a462e049edbabb0fa019c61e8c
- **55.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1096; valid=true; value=1.0; refs: 5c94a02277ff4f0984d03dd8781b664f
- **55.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1096; valid=true; value=1.0; refs: 4f2f4c601bbf40db996bc2e1ba1755b0
- **55.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1096; valid=true; value=1.0; refs: d832fe0e1f674e74acb28d570b5b53e7
- **55.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1100; refs: 6ebafea1f17c4331b718fb313531da3c
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 88c5058f90f148739c1a6c7ea4fd8a0c
- **55.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1100; valid=true; value=34.0; refs: 4814864680cb4a7da0aa3860969a1fe5
- **55.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1100; valid=true; value=1.0; refs: d673266ed441405bbc4f87cd79da8d04
- **55.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1100; valid=true; value=1.0; refs: 5aec68e856f1422d8b16beeb8d211971
- **55.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1100; valid=true; value=1.0; refs: 9961d49985d34dfa9f1e5e9322c2ed64
- **55.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1104; refs: 649db70c65a145388df18965f76c91b4
- **55.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1104; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 76060a95939942c899eae685e70f90bb
- **55.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1104; valid=true; value=33.0; refs: 01c35b9d52f74b3395668bd7cc97e04a
- **55.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1104; valid=true; value=1.0; refs: 36d1643e5bb944c9a603f28d73c3a34c
- **55.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1104; valid=true; value=1.0; refs: ae84d1f46eca45108c711e90f798f63e
- **55.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1104; valid=true; value=1.0; refs: 8ff1b24c87484ae1920c9995be0a0b4a
- **55.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1108; refs: c86b9de21d874b45ac2e8e0dbb4cdfd9
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dfc02f6f00534ee99e2ab155dd3f47f2
- **55.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1108; valid=true; value=32.0; refs: 68777ce475e84794b0471606a00d10bb
- **55.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: 3a758a0928964c06a8bd583694d003c1
- **55.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: 2d9e186ed4d84eeb9a1a9e2576b0243b
- **55.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: 3e7e6e32f8a344989df301b66759266f
- **55.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1112; refs: 3c0ac5dca92f4fc28af58396cf1f97c0
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d0076ed87abc4b8f9fc4ca9209de2f17
- **55.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1112; valid=true; value=31.0; refs: 2113180e1f0b427684df6551cbc69e86
- **55.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1112; valid=true; value=1.0; refs: 81610f6f045247a684fd14912b964833
- **55.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1116; refs: cedb63777fe54d188cef5dfae7206d87
- **56.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1112; valid=true; value=1.0; refs: 53faf240e5164bafbf31efdc0b1082b4
- **56.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1112; valid=true; value=1.0; refs: 46dbc4c6e87742b296c16e663b12907c
- **56.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1116; valid=true; value=30.0; refs: 35d41a62302948378b025632a7775149
- **56.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1116; valid=true; value=1.0; refs: 920b131ad81b48579b77df844a3944d2
- **56.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1120; refs: 6c472c5f63c74a38969073376e233fe7
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: fe0d9cd2364a4637806336c51b65b1fa
- **56.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1120; valid=true; value=29.0; refs: 8e304882fa6e4e46ae5ece0e8f3f3e09
- **56.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1120; valid=true; value=1.0; refs: 92694120eede446f88ec6b9240d2aa97
- **56.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1120; valid=true; value=1.0; refs: bb99eb7e507344c0bca36580b5f2dbbd
- **56.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1120; valid=true; value=1.0; refs: 102a5b4ea27d4ffe80718182ba88a393
- **56.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1124; repeated 2 times through 58.0s; refs: b25216d56a1f4a61aa97455ef9b98b6f, b227e259d41b4491bcb0daf857374ff8
- **56.20s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1124; refs: 62b56c9a808744ee8b914dd93eabe2a1
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 693aa8632b5b464a86dc8911a4e00239
- **56.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1124; valid=true; value=28.0; refs: b36f94ce1dc345038d70d1548ea66c4c
- **56.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: f823252986ae49e78a1160c75fc7dd09
- **56.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: 7a248baff3ed40b9abc1b846defa4315
- **56.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: 1e2b4f79a81a4ad29d9ec722770b2985
- **56.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1128; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=appropriate; repeated 2 times through 56.6s; refs: 31c419bacc8040e4ad3f804c6ad4c14f, 2001f1ecbc944badb84030e8bbd3ffa8
- **56.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1128; expected_effect="produce the documented effect of ArrowRight"; refs: 78c71bc900354d989d0d509a6ddcbdd8
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1128; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=appropriate; repeated 18 times through 59.8s; refs: 630a3eb3c028466ca7fcde3ed4856dbc, 8d16555a29a649f999edf58662f2da5e, 85c61ceaad7c49f387b932d84cb47bc4, +15 trace refs
- **56.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1128; refs: f3f36c17d4f24d2fba1bb0ea9f9f3972
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: aa9f5a78b8a44b0f8926ba408fb15abc
- **56.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 2a7108fdf54c4bd9abce90577d7fb79d
- **56.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1128; valid=true; value=27.0; refs: 9c295f96f2434d3bb5e7fb901d5c60eb
- **56.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1128; valid=true; value=1.0; refs: d2b5060157e14801888952caf4daecc5
- **56.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1128; valid=true; value=1.0; refs: 58b50fe89c9a4eecaf2a2566cbb5d18e
- **56.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1128; valid=true; value=1.0; refs: 7254cd724d58459cb692e54fb09e70c4
- **56.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1132; refs: 1747dfdee05246d893087141c6a31ba6
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 5540c9f774c646aeb1220a82886918a3
- **56.72s | G2** Entity state changed: resource moved; state="moved"; refs: c8e1857c002444d4afdfd39b0f3950d8
- **56.72s | G2** Entity state changed: resource moved; state="moved"; refs: 8fba5ae68f66418f915aa2954ac5540b
- **56.72s | G2** Entity state changed: resource missing; state="missing"; refs: fe06e78a9d23499a82299b3ea76cd4c7
- **56.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1132; valid=true; value=26.0; refs: ab459266aa3b4c44b27052a8b20d1e2c
- **56.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: 9f6b603d998e407e8fb584d5052120db
- **56.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: dd5062c6860b4f9cb4c9b3fc41c8cebc
- **56.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: e25b65aa596042ed836f8d879990ff81
- **56.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1136; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 16 times through 59.8s; refs: 6af52202999445c6998d0cd8edb83960, 5a48e28f95624196a4842b08b9e96a58, d0e7019efcb8458482eb12de07bde88b, +13 trace refs
- **56.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1136; expected_effect="produce the documented effect of ArrowLeft"; repeated 8 times through 59.6s; refs: 5ae7f718f29d4f7ebe7b2b4be0dbdfb8, 4e64d3a3cd3c4524bec5720644519045, c8adb74e314c4cc186466ec2c43c6160, +5 trace refs
- **56.80s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1136; refs: 9ba343eb8da143d09e4405fa1f13a64e
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 27eeaac47c7f40bb851c9e4b75fc3365
- **57.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1136; valid=true; value=25.0; refs: c08955ecce1e456195504d730ab547a1
- **57.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: ab5c2dea73f34615b84604d33e2f5fd0
- **57.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: a51a841c57cf4f11aa17b97b4819dd89
- **57.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: e528aea12da645919be0902956b80f16
- **57.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1140; refs: 0bc131823e0a4c2ba6a600b27b3483ba
- **57.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1140; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 32d90b5d594d468ebacdb14cb03d5a8d
- **57.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1140; valid=true; value=24.0; refs: 4490143510b64a059f3842e8d636a0cb
- **57.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: c8b37407526a406ba75f030bfa525cf9
- **57.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: cea080cd626c4af5976ebdca5a648fbe
- **57.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: e6352b09c4174745b29dae1589cc7b78
- **57.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1144; refs: f43af528d6174650b689c2ed65649602
- **57.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 07dc92d2b6b04c68bc621d96e172b305
- **57.25s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 8149b8e66a41419a915ae83df34c9301
- **57.25s | G2** Entity state changed: resource moved; state="moved"; refs: 544aa3760145408e966f43c1ae032d7f
- **57.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1144; valid=true; value=23.0; refs: c0dfca6ee9c9458ebb6b922cc6a2700a
- **57.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: af401cfc91ab4797a669ee312135ba70
- **57.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: fd74d2a2e4194401a12ba39a5b143547
- **57.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: 3cd620fea27141788e24cb85c0ca0d7e
- **57.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1148; refs: a820928fb2524381a29c73e2a74a52fc
- **57.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2aafb772b47f4de59e891cc427971fd6
- **57.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1148; valid=true; value=22.0; refs: 46973ef244124899b91a7612bf1b2887
- **57.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: 846a20d198574d5a90878743736ac83a
- **57.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: 0295d76468d84df4ba2986225accc232
- **57.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: a1d77c5b16a6442bb1c5da2867e3ca0f
- **57.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1152; refs: b40aff0d4b064430bcf7bba13a80ec40
- **57.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1152; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0ed258991b5e496295f8e9098d48a387
- **57.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1152; valid=true; value=21.0; refs: 116e172b8bc944089c2b13344f7925b0
- **57.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: 229dd611a9db4ff9958bbac9de8f4092
- **57.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: 459346917d8d4b7ea603ea83dda7aeb4
- **57.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: bf8f898744964ffc9de3145816cb1652
- **57.80s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1156; refs: 75d714dd8abb44ad938f9aba9071fad4
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 8ad876d46da9480fb3f6fed4bcf9f610
- **57.81s | G2** Entity state changed: resource moved; state="moved"; refs: 4e2e1b718a214183ad08f445dcd22888
- **57.81s | G2** Entity state changed: resource moved; state="moved"; refs: 656fb9595e8748bf8b53211530d6b517
- **57.81s | G2** Entity state changed: resource moved; state="moved"; refs: 2672edaa5025444d943c5d6876018f8b
- **58.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1156; valid=true; value=20.0; refs: 85f96cad76a0413d9e9632e1354003d0
- **58.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: 345042177a474fd8b0d8add57f3c7cf3
- **58.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: b50e3b0835a6410cb2b3d513be37e68d
- **58.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: ed2714b45f9e44aca310474dcd07b0a8
- **58.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1160; refs: fc7dd6ee9c4548c4853f45aa32ba7b4c
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2c61329d009940e0bb4d0f1635d97517
- **58.11s | G2** Entity state changed: resource appeared; state="appeared"; refs: bda2f805e7bb4a10a92cb7322561d5a7
- **58.11s | G2** Entity state changed: resource missing; state="missing"; refs: 2af3c96f866647fc87237e09a25c467e
- **58.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1160; valid=true; value=19.0; refs: 8ce76899f0da4bfeb7239796222300f6
- **58.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1160; valid=true; value=1.0; refs: b1355bc465d94e3f91aacf09c4ae8d3b
- **58.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1164; refs: 5bc0fd8da3a2423e8c7aa070aa387152
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 617ec3bf1219436e8584cc5d8dfefb55
- **58.40s | G2** Entity state changed: resource moved; state="moved"; refs: 5599a6d7f92a41b1a704ffc2f0c73e6c
- **58.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1160; valid=true; value=1.0; refs: 9976c21ab1fb4686809e62e2325ab889
- **58.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1160; valid=true; value=1.0; refs: 2ecd012d00cf4d46ac46b540514ff287
- **58.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1164; valid=true; value=18.0; refs: e178886534dd41828a659276152a0962
- **58.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1164; valid=true; value=1.0; refs: 9b48c9d0478440eca27b6a56282d9a5c
- **58.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1168; refs: c52c744a87884559a46394b44d776423
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 56577ee29f7b459f8cb9f365e9ca1be4
- **58.40s | G2** Entity state changed: resource moved; state="moved"; refs: e87e8558340b4ea5866ba3091cf2fb96
- **58.40s | G2** Entity state changed: resource moved; state="moved"; refs: 644bc5dcf36a42d29ed0808bde4d4dc5
- **58.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1168; valid=true; value=17.0; refs: 6e624ab51fa8423ab15dac197e857bae
- **58.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: a72100da7ea0491c9f9a94e9d51cf167
- **58.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 829ee67c988f4f63baae8f348727f5af
- **58.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 80c966ec81874f42bc7b44d213499167
- **58.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1172; refs: f4a7ab24dbe84582a49f9d93d466b411
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 4bb6c3206e894b04a3a7b93e065e36d7
- **58.68s | G2** Entity state changed: resource moved; state="moved"; refs: 9cb84769a360428ab3c994fecd952061
- **58.68s | G2** Entity state changed: resource moved; state="moved"; refs: f1aaf64fa44e4c5e9f71b0103676a266
- **58.68s | G2** Entity state changed: resource moved; state="moved"; refs: 2d04935fee914c01b01286441f8b88c1
- **58.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1172; valid=true; value=16.0; refs: e9ee3a6c165b465897e4af0a06b85c0e
- **58.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: fd8cd64f510b455f9d47df59d7daedfb
- **58.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: 48225807cb254361a38cb25fbe8be42f
- **58.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: a64814d04ae1426aa4a0198bb75ec603
- **58.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1176; refs: a206c677d5b6439187f2e8e9fc7d0648
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 0e30b36e251a47ee9adc0b006e48ebda
- **59.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1176; valid=true; value=15.0; refs: dc5fc06cc5b6445a94ffcd0343bd6668
- **59.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 13b8185f43b8413283ca33ec9592aeed
- **59.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 602d3a2bfe964293b04ac746733a8e8f
- **59.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 812e80060fe7426e9fc3a5e5eac50fe0
- **59.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1180; refs: 37465471bab74eb6b355a0000b96bb33
- **59.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1180; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 885a3d96901b4b23b67b06c819e8f262
- **59.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1180; valid=true; value=14.0; refs: 3e2d3d4e245744eab4b6eb7e4e49c1e0
- **59.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: cd95a3207faa44079863f3aba351beac
- **59.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 720dfbd12ded4ca2b6cf519d6846d087
- **59.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 79ca35f3492e4ec4978b5857be885bc1
- **59.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1184; refs: 7c22ecb8fb364db6ada4da33b8797309
- **59.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1184; valid=true; value=13.0; refs: 9c79dd8e005b448e9e0cada4b2c53fe4
- **59.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: d26e7b7ad4f24f968ef993f5ddd9d637
- **59.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 1226dd4011784d47b9446f03b4cdf6b7
- **59.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 0a95edd3757c4ac39c2d2449a301f83d
- **59.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1188; refs: c7b6cc4f722648fa830e2a8c33ee71c4
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6eca1364fb4e4c39a2cd2279a427d31b
- **59.53s | G2** Entity state changed: resource moved; state="moved"; refs: 79209b7544d74045ad352a90612b3e9f
- **59.53s | G2** Entity state changed: resource moved; state="moved"; refs: d5f7873b21c74baf9b2fa17f1b689d0e
- **59.53s | G2** Entity state changed: resource moved; state="moved"; refs: 31d74e180b0b4ffd9fce90f3aecad2db
- **59.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1188; valid=true; value=12.0; refs: f332f314e55848b4ae0312239636f85c
- **59.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: 3a60315b379344dc99e56c5dc3a02b7f
- **59.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: 74bea5ca418147b1b8904297c469ead3
- **59.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: 0ff6c5bfc56947699e6f590aba144dd3
- **59.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1192; refs: 17e1ea0f9daf481c96ebac863710b885
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2a87b59e6bbd48a8b56896bc97f64834
- **59.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1192; valid=true; value=11.0; refs: d9e5575d4fa84957b1791289c94a96c3
- **59.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 4bea9a4dc12d4e6690ca77da9fb74b49
- **59.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 17110f65d1ba42e48216672115f476fb
- **59.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 8f88b0cf40e649e28bcd47b3f221ef1e
- **59.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1196; refs: 5c66be1e4df84b1fa3a281fbc96e128f
- **59.83s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5a42a49fd54244dd835c586db359ffd5
- **59.83s | G2** Entity state changed: resource moved; state="moved"; refs: aed68a66d5c84bf99cb85e9b43cddd23
- **59.83s | G2** Entity state changed: resource moved; state="moved"; refs: a038569e175e40edb0574c5848d145b6
- **59.83s | G2** Entity state changed: resource missing; state="missing"; refs: 1c9eb4111bf94124b5ebcad5886435f6
- **60.11s | G2** Entity state changed: resource moved; state="moved"; refs: 29913035dae24f4dafddc469cf0a6a89
- **60.11s | G2** Entity state changed: resource moved; state="moved"; refs: 72c7c3ee62e7484b814a0a9262ee31df
- **60.11s | G2** Entity state changed: resource moved; state="moved"; refs: 8efe808bb0ee417881266046c6e1d4b0
- **60.39s | G2** Entity state changed: resource moved; state="moved"; refs: 5416bedbc8654211b55c20ba9c04d960
- **60.39s | G2** Entity state changed: resource moved; state="moved"; refs: 1bcd8542d7504214b8c2544a3fc27012
- **60.39s | G2** Entity state changed: resource moved; state="moved"; refs: b046211c19064162b7807d547076e0ad
- **60.95s | G2** Entity state changed: resource moved; state="moved"; refs: e97b15b95e324a9f9adef164943da26b
- **60.95s | G2** Entity state changed: resource moved; state="moved"; refs: 3872e83a1b9c4072a441b2667b9abad0
- **60.95s | G2** Entity state changed: resource moved; state="moved"; refs: e5f728a2a3214c279d5b78e4660ddc67
- **61.23s | G2** Entity state changed: resource moved; state="moved"; refs: f7539b074a7a49638e78f3d046efdc79
- **61.23s | G2** Entity state changed: resource moved; state="moved"; refs: 789a1dd949fd475c929538d2b256e0dd
- **61.23s | G2** Entity state changed: resource moved; state="moved"; refs: 7cd4e4986c024f5a83d6a44964ab148f
- **61.51s | G2** Entity state changed: resource moved; state="moved"; refs: aa2c9b87eb7c4d87a78c6c75d545cca6
- **61.51s | G2** Entity state changed: resource moved; state="moved"; refs: 1365133e36134799b6bce4bb684c4fca
- **61.51s | G2** Entity state changed: resource missing; state="missing"; refs: 1b3d20e7578d4b27bb624ad59bf86e21
- **62.10s | G2** Entity state changed: resource moved; state="moved"; refs: a961efaf3e224d589a867f36f1485e1a
- **62.10s | G2** Entity state changed: resource moved; state="moved"; refs: 9041cebac5e4406ea9cdd0088ba83a69
- **62.10s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7e6b887418ab483ab9a254e90ce128ec
- **62.38s | G2** Entity state changed: resource appeared; state="appeared"; refs: 199f379bbeda475c856ddc52d53c5e37
- **62.38s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 62.94545559294056s; refs: 22023c46c1dd406a819e2d3895925fd8, 94b9d3dfd331494abc2bb52465733c64
- **62.38s | G2** Entity state changed: resource moved; state="moved"; refs: 37fe6f41d90541d98bc594ce7a629bd9
- **62.38s | G2** Entity state changed: resource missing; state="missing"; refs: 9f5c78c1d2794552bb964d1d559c6e0f
- **62.95s | G2** Entity state changed: resource moved; state="moved"; refs: 4bf18a88502a4aa6995a95062ba4973f
- **62.95s | G2** Entity state changed: resource moved; state="moved"; refs: 04dea3729aae440a8c73c47923d3e8b5
- **63.23s | G2** Entity state changed: resource moved; state="moved"; refs: c156065d43c24ae9af7c946d6a380c4b
- **63.23s | G2** Entity state changed: resource appeared; state="appeared"; refs: d65b2514a5dd40f69763254c7c170281
- **63.23s | G2** Entity state changed: resource moved; state="moved"; refs: dca7e69d53a14a8b9d59c3fb5cc993b4
- **63.23s | G2** Entity state changed: resource missing; state="missing"; refs: 910b0974df3544c0b376e33c7622f995
- **63.52s | G2** Entity state changed: resource moved; state="moved"; refs: edae356f0b8a4893a59acbbd1b240f1c
- **63.52s | G2** Entity state changed: resource moved; state="moved"; refs: e09a384c0cbf4b65a63b5f5dcdeef9db
- **63.52s | G2** Entity state changed: resource moved; state="moved"; refs: e952df967c1b46c2b7d70ff6796a5e4d
- **64.08s | G2** Entity state changed: resource moved; state="moved"; refs: e86d770d27a64aecb00d3671245fd364
- **64.08s | G2** Entity state changed: resource moved; state="moved"; refs: fe6db9b3dfe945f5b0bd9db6f2e212b5
- **64.08s | G2** Entity state changed: resource moved; state="moved"; refs: 761a4150274f4e2294f7bfcff58b0d75
- **64.64s | G2** Entity state changed: resource moved; state="moved"; refs: 3f1632bed9744c24873e3c8d23d3a161
- **64.64s | G2** Entity state changed: resource moved; state="moved"; refs: dc029a2ff2ec467ba9c2ea0af0d6e964
- **64.64s | G2** Entity state changed: resource moved; state="moved"; refs: 3045ff6ec10d4fdc9ae8974fa98492f8
- **64.94s | G2** Entity state changed: resource moved; state="moved"; refs: 0d8cce77c4a94bbf95905d5fba9cf094
- **64.94s | G2** Entity state changed: resource moved; state="moved"; refs: 3cb9bc127a834d60ad1ddeb034ff233b
- **65.22s | G2** Entity state changed: resource moved; state="moved"; refs: f7d7ab279cd440f7a9760734f338128a
- **65.22s | G2** Entity state changed: resource moved; state="moved"; refs: 04c1b86e096946ca9df1a864e5b74d72
- **65.22s | G2** Entity state changed: resource moved; state="moved"; refs: ea5b3c924757438b8740ef946d32943d
- **65.51s | G2** Entity state changed: resource moved; state="moved"; refs: 5498620a63bf4334872b191b44812dcb
- **65.51s | G2** Entity state changed: resource moved; state="moved"; refs: 6da004aa00494f5daef1cd751171ddeb
- **65.51s | G2** Entity state changed: resource moved; state="moved"; refs: c1cad1ce12264bd58d116ebf75b1fd39
- **65.80s | G2** Entity state changed: resource moved; state="moved"; refs: df5ec77913c14ec69212a2cfed2f4f2d
- **65.80s | G2** Entity state changed: resource moved; state="moved"; refs: f43da61194bd4dd4a051f415fa2ae633
- **65.80s | G2** Entity state changed: resource moved; state="moved"; refs: 34f1a16a578d4923a49a580cb519f219
- **66.08s | G2** Entity state changed: resource moved; state="moved"; refs: c9294f875f6842f989af13d2e85dff55
- **66.08s | G2** Entity state changed: resource moved; state="moved"; refs: 75783ce6c0c041a2ad146356fa44b084
- **66.08s | G2** Entity state changed: resource moved; state="moved"; refs: 05d7d677a919486780edcd6018edf235
- **72.88s | G2** Entity state changed: resource moved; state="moved"; refs: d6e82a919a5e47e6bc723c33838dac22
- **72.88s | G2** Entity state changed: resource moved; state="moved"; refs: 73936fdccb9d4612988b7e2940925d3b
- **72.88s | G2** Entity state changed: resource appeared; state="appeared"; refs: 530937ac1a214831ae9356663b5dbf25
- **72.88s | G2** Entity state changed: resource missing; state="missing"; refs: b743373d6125417f9c9e90f15b508e89
- **73.47s | G2** Entity state changed: resource moved; state="moved"; refs: f9fe2493e2c54cbcb974a1e8651e07d8
- **73.47s | G2** Entity state changed: resource moved; state="moved"; refs: 021e1ff7fddc481094f6828c20d40063
- **73.47s | G2** Entity state changed: resource moved; state="moved"; refs: 4038eaaefc9943e8a133710ca13171e2
- **74.03s | G2** Entity state changed: resource moved; state="moved"; refs: 716ccd2729184bd9a2b8cc37b3daddc7
- **74.03s | G2** Entity state changed: resource moved; state="moved"; refs: 4c45f1fd47824b268b45f63477ea0cca
- **74.03s | G2** Entity state changed: resource moved; state="moved"; refs: b3226e4140434cceb33f96ac90d6619e
- **74.59s | G2** Entity state changed: resource moved; state="moved"; refs: 3777463764dd46709d1a116074f0c1c8
- **75.14s | G2** Entity state changed: resource moved; state="moved"; refs: ff2797b0d3cc4c4d8d24be4983e2053a
- **75.72s | G2** Entity state changed: resource moved; state="moved"; refs: c636425fe29f45a08c78cda1498440b2
- **75.72s | G2** Entity state changed: resource moved; state="moved"; refs: 7b5d913b600c48268ce6b22475401e06
- **76.02s | G2** Entity state changed: resource moved; state="moved"; refs: 256be86ecb8c4cd98d194232009b2899
- **76.59s | G2** Entity state changed: resource moved; state="moved"; refs: 43d5cedf0b534e6a8664ff56a6814a74
- **76.59s | G2** Entity state changed: resource moved; state="moved"; refs: a652a0b927964e2c92ee59f3316e6f85
- **76.59s | G2** Entity state changed: resource moved; state="moved"; refs: 41f425f7c6ae4763bdafa48bff8deb31
- **77.44s | G2** Entity state changed: resource moved; state="moved"; refs: 970342c85f0b4afb840e77e87b6b706d
- **77.44s | G2** Entity state changed: resource moved; state="moved"; refs: d574c02e6d7343c5972a2903e26a2be6
- **77.44s | G2** Entity state changed: resource moved; state="moved"; refs: f087844ef24b4ff0887291a6e3eebef0
- **77.75s | G2** Entity state changed: resource moved; state="moved"; refs: 4e713493248040399044e28d7fd9b730
- **77.75s | G2** Entity state changed: resource moved; state="moved"; refs: 1d1868c3c8dc4c358ec37bb9d7784adb
- **78.35s | G2** Entity state changed: resource moved; state="moved"; refs: b0f86b96e5634fa0ac350f190fe5aa09
- **78.63s | G2** Entity state changed: resource moved; state="moved"; refs: 1132224636c74444b0b81402f12d2fe4
- **78.63s | G2** Entity state changed: resource moved; state="moved"; refs: b5ade28c97ba4e85b3f536071abd926d
- **78.63s | G2** Entity state changed: resource moved; state="moved"; refs: 6913db356ec34f9b8d7cce3f2968697f
- **78.91s | G2** Entity state changed: resource moved; state="moved"; refs: 8dde2e5c15054add9046caf1fd8119dd
- **78.91s | G2** Entity state changed: resource moved; state="moved"; refs: 184895bf1e9d41de92623cbb61ca424e
- **78.91s | G2** Entity state changed: resource moved; state="moved"; refs: e0afbd36b0d44e19991b738d4934d313
- **79.19s | G2** Entity state changed: resource moved; state="moved"; refs: 3e85a9b72f4942598039f08671681e58
- **79.19s | G2** Entity state changed: resource moved; state="moved"; refs: 32f9d7d06a884933ae8117a58b70ec5c
- **79.19s | G2** Entity state changed: resource moved; state="moved"; refs: ddee81dfddee4255891f72712326c195
- **79.78s | G2** Entity state changed: resource moved; state="moved"; refs: 6ef871904193436e9f214f8eb58b5005
- **79.78s | G2** Entity state changed: resource moved; state="moved"; refs: 0b98fc9e33f947538475eda5af934a55
- **79.78s | G2** Entity state changed: resource moved; state="moved"; refs: e3b57a4ca78441099c3bf84a7014fb21
- **80.33s | G2** Entity state changed: resource moved; state="moved"; refs: 0bd83f46481841e899b12782f26331f1
- **80.33s | G2** Entity state changed: resource moved; state="moved"; refs: 543e85d4274146a0a5e7fbfdb3165ab9
- **80.97s | G4** Inputs released during interruption; refs: aeae264692044ebeb96d9ef47eece975

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 8 | 0 | 5 | 0 | 3 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | ineffective | 0.72 | associated | `31c419bacc8040e4ad3f804c6ad4c14f` / `gga-1:blarglike:1128` | The yellow player is in an open corridor, and moving left appears unobstructed in the pre-action image. The paired post-action image shows no clear movement; this bears on outcome, not whether the intended direction was reasonable. | 31c419bacc8040e4ad3f804c6ad4c14f, 2ca8403879c94f79a09fe99f6ed689eb, gga-1:blarglike:1128, gga-1:blarglike:1132, execution f5b4742fa0e8462a80fcc3202e9775e7, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000001128.jpg, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000001132.jpg |
| blarglike | cpu | unclear | inconclusive | 0.94 | unresolved | `16dc19b1c6ca46b2914775a61b3bb136` / `gga-1:blarglike:268` | The paired images do not reveal enough of the game state or player location to judge the action. | 16dc19b1c6ca46b2914775a61b3bb136, af3d9018a6a940db967c903c934ce961, gga-1:blarglike:268, gga-1:blarglike:272, gga-1:blarglike:276, execution 2c505b7e986044529d60e86feb7338f3, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000272.jpg, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000276.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.65 | associated | `049fe2b730c849bc87e8039902522899` / `gga-1:blarglike:368` | The player appears near the upper edge of an open area. The selected leftward action points toward the nearby left wall, and the paired frame shows no clear displacement. This supports a poor local direction choice, without proving the action caused the overall score. | 049fe2b730c849bc87e8039902522899, cced82a4ec054cbda93a2b4fea473152, gga-1:blarglike:368, gga-1:blarglike:372, execution 810c010ffb0543a48a3d3b88c9807c59, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000368.jpg, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000372.jpg |
| blarglike | cpu | appropriate | inconclusive | 0.76 | unresolved | `0f90efa3a1074879bc231b68e8d0a9c1` / `gga-1:blarglike:404` | The selected down direction appears to lead into open corridor from the visible player location; the evidence does not confirm that this selection was physically dispatched. | 0f90efa3a1074879bc231b68e8d0a9c1, 01edb30f9c95412c811e28e107043726, gga-1:blarglike:404, gga-1:blarglike:408, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000404.jpg, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000408.jpg |
| blarglike | cpu | appropriate | ineffective | 0.8 | associated | `3336c33c68614285acfe5839dadeafa6` / `gga-1:blarglike:456` | The left direction leads into open space from the player's apparent location. The images show no obvious displacement or objective gain during the pair. | 3336c33c68614285acfe5839dadeafa6, fb90e63b773e4fdb9c0a993d4c8ccee8, gga-1:blarglike:456, gga-1:blarglike:460, execution e29d59ff9ad44cdc8072744ad863a0cc, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000456.jpg, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000460.jpg |
| blarglike | cpu | appropriate | ineffective | 0.83 | associated | `5d12f6f3bb6b4b3aa48af19d31a4806f` / `gga-1:blarglike:464` | Left is an open direction from the apparent player location, but the selected path shows no visible progress in the paired frames. The missing physical-dispatch evidence limits outcome attribution. | 5d12f6f3bb6b4b3aa48af19d31a4806f, ef25554492ca4a4d994b54067f615258, 9c7bc2048e284ce2b65ef9315e0e351c, ff8148e89770467bab01fe4c7487e01d, gga-1:blarglike:464, gga-1:blarglike:468, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000464.jpg, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000468.jpg |
| blarglike | cpu | appropriate | inconclusive | 0.78 | unresolved | `a81d6df99b3349c586d9be57ca98ac7e` / `gga-1:blarglike:476` | The battery target is below-left of the player in the pre-action image, so left is a plausible approach direction. The frame pair does not establish that this choice was dispatched. | a81d6df99b3349c586d9be57ca98ac7e, 3b0ccb7c4a3045c09d9ac77fcac63ccc, 01f42243c37047b9922338e092063277, gga-1:blarglike:476, gga-1:blarglike:480, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000476.jpg, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000480.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.86 | associated | `58cc53e799d54a598921be35fc868a8a` / `gga-1:blarglike:480` | The visible player is at the bottom of the map and the selected up action does not visibly move it toward the referenced flower; the frame pair shows no progress. The evidence does not confirm that this selection was physically executed. | 58cc53e799d54a598921be35fc868a8a, 97c31c10c78a45c2b09addc9917f8fec, 01f42243c37047b9922338e092063277, gga-1:blarglike:480, gga-1:blarglike:484, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000480.jpg, data/experiments/V10.2.31/20261208_1952/episodes/20261208_1952_r01_01_blarglike_blarglike/screenshots/frame-000000484.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 3; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `89.87s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `390.124s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V887-01 | deferred | None | N/A | N/A |  |
| V887-03 | deferred | None | N/A | N/A |  |

Codex reported 2 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


