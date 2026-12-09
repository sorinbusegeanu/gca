# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.34", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 91.70809108763933, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `db3dc8eca375424e93e4c356e3c941fa` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f411e268beaf4c61a80f974ce1a40d9a` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c35392d5bf074b6f8dbf8266308f15e7` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a67d0f94e30b4f6aaf7e270c7e73caa5` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `df9b8d0efda54abea7e98e0cd41574dd` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1efa6c88e6e2430bb6bea5232a398925` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2547dd85bb6a467b9e617c049059801b` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cead9aaac2f24ce2a884378818df4efd` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `141fbfad066e433ba6ebeebda313747d` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fd31bd1cd3e4431b940690c05970517f` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `213a784a60d3430d82af96902389bab6` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a5c7e42e0406407caa6e38cbe2f0a2de` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 7, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 41, "motion_identity_observations": 32, "physical_input_events": 169, "semantic_identity_observations": 31, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `67dfd54c25844c6e9ef72e3ad1bf61b4` at `14.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `501d481353ba46539ec789099b70c9bc` at `14.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ee847a61ceaf4eafa3398fd7b4efafca` at `15.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a9933f2653b04db49ab10b34c3d6b6a7` at `15.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a06ab3008d504a0bb09d620f62e0e08f` at `15.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e57a164e302d485e90cd7268078f894d` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `38856d0104be4843b4f09b2cca350996` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9004563dcbc6424aba7ff53377b14b41` at `16.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `43512ab4f9dc4e3983c350492446c7da` at `16.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3dad753e43514996879d23c31ec14ba0` at `16.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ba21bd0281ab4b4ca0bd139506c74c86` at `26.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `32801fa639634bf590145fd3f68ac4c1` at `26.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_2058_r01"}]}}`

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
Value: `{"event_count": 5923, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [6.478326527052559, 22.430068720015697, 37.20317364006769, 5.765850750962272]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 5, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3371, "prompt_tokens": 92101, "total_tokens": 95472}}, "bytes_written": 21104771, "dropped": 0, "dropped_essential": 0, "events": 5861, "finalized": true, "flush_complete": true, "flush_duration_s": 9.283400140702724e-05, "instrumentation_overhead_s": 1.1021624109707773, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 119, "saturation": 0, "serialization_s": 0.21004569728393108, "total_instrumentation_overhead_s": 1.1021624109707773, "trace_bytes": 21104771, "trace_writer": {"bytes_written": 21104771, "dropped": 0, "dropped_essential": 0, "events": 5861, "flush_complete": true, "flush_duration_s": 9.283400140702724e-05, "instrumentation_overhead_s": 1.1021624109707773, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 119, "saturation": 0, "serialization_s": 0.21004569728393108, "total_instrumentation_overhead_s": 1.1021624109707773, "trace_bytes": 21104771, "write_errors": 0, "writer_busy_s": 1.031049444922246, "writer_terminated": true, "written": 5861}, "write_errors": 0, "writer_busy_s": 1.031049444922246, "writer_terminated": true, "written": 5861}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.077456, "p95_s": 0.0885, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.015150934740389864, "p95_s": 0.02007191104348749, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.113003, "p95_s": 0.1397, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b9d498f79d524ca386300f0af740c3c6` at `81.51639615395106s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.33029622700996697 s; successful requests 296/296; stage samples 1177.
Value: `{"recommendation_age_s": {"count": 289, "mean": 0.2969125965682654, "p95": 0.33029622700996697}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 289, "mean": 0.2969125965682654, "p95": 0.33029622700996697}, "inference_s": {"count": 296, "mean": 0.06931980180977278, "p95": 0.10967188398353755}, "preprocessing_s": {"count": 296, "mean": 0.02493042301353558, "p95": 0.07178604998625815}, "queue_s": {"count": 296, "mean": 0.030913149104988505, "p95": 0.08507585700135678}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 1, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 289, "selected": 1, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 5, "responses": 5, "unmatched": 0}`

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "official_executor_teardown": {"count": 0, "samples": []}, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `{"count": 1, "samples": [{"duration_s": 22.2, "end_s": 59.8, "first_observation_id": "gga-1:blarglike:752", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1196", "lifecycle_owned": true, "preceding_execution_id": "06b7d1b8d9644ce7be77d17d8ed9af49", "start_s": 37.6}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `442aa00ea7cb4f199beb3febe134042f` at `37.6s`.

### R-10 — Lifecycle ownership: FAIL
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: Prolonged gaps with valid action proposals.
Value: `{"count": 1, "samples": [{"duration_s": 22.2, "end_s": 59.8, "first_observation_id": "gga-1:blarglike:752", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1196", "lifecycle_owned": true, "preceding_execution_id": "06b7d1b8d9644ce7be77d17d8ed9af49", "start_s": 37.6}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `442aa00ea7cb4f199beb3febe134042f` at `37.6s`.

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"blarglike": {"decision_count": 297, "lifecycle_samples": 297, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 169, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 297, "cpu_suppressed_by_lifecycle": 131, "dispatched_actions": 169, "effective_actions": 170, "physical_inputs": 169, "selected_action_decisions": 170, "selected_decisions": 297}}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 14.454198, "p95_s": 37.203174}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 6.842138184001669}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.17171717171717174, "lifecycle_s": 59.4, "observed_s": 10.200000000000001}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 8, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 6.842138184001669}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_2058_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 6.5831201990367845, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.01477398001588881, "provisional_before_first_decision": true, "request_id": "a1b4cca2270f46c68ce98ce169f1f10c", "stage_timings_s": {"commit_s": 0.0882294219918549, "eligible_wait_s": 0.0007496969774365425, "inference_s": 6.478327, "request_preparation_s": 0.00022116501349955797, "route_to_request_created_s": 0.0005838359938934445, "scheduling_s": 0.013353544985875487, "validation_s": 0.0003981370246037841}, "validated_objective_delay_s": 6.581401153001934}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 85, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_2058_r01_01_blarglike_blarglike", "guidance_event_id": "5dc79c44f4c7401ca88776e0149752bd", "guidance_request_id": "a1b4cca2270f46c68ce98ce169f1f10c", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2058_r01_01_blarglike_blarglike", "guidance_event_id": "6d6f35a7d2874350ae1a56552eca8c5d", "guidance_request_id": "a1b4cca2270f46c68ce98ce169f1f10c", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2058_r01_01_blarglike_blarglike", "guidance_event_id": "ab94a4477c9244feba99ed43c136e22e", "guidance_request_id": "a1b4cca2270f46c68ce98ce169f1f10c", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2058_r01_01_blarglike_blarglike", "guidance_event_id": "edb82639a8bd4ba6b067762650d5ceeb", "guidance_request_id": "a1b4cca2270f46c68ce98ce169f1f10c", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2058_r01_01_blarglike_blarglike", "guidance_event_id": "691cac6405d74558bc423ece957a4870", "guidance_request_id": "a1b4cca2270f46c68ce98ce169f1f10c", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5dc79c44f4c7401ca88776e0149752bd` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6d6f35a7d2874350ae1a56552eca8c5d` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ab94a4477c9244feba99ed43c136e22e` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `edb82639a8bd4ba6b067762650d5ceeb` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `691cac6405d74558bc423ece957a4870` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `250fb886847146f1bddd99d53e31ca05` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `aa69229e5af2408e902638b02b92d24d` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d8fe00fe0c3a4a709e425c4789b2b2b6` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8293ba69c66d4f478b453da9f65e51a0` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `53955a8bc6e74b40a8f91fac32fd97f7` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `980a31b0a9fd42e7964918065bb5b467` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d80ddb3588654907b34f6378ecc376c2` at `7.6s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 148}`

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
Value: `{"leaks": 0, "reward_records": 149}`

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
Value: `{"context_reuses": 0, "events": 247, "malformed": 0, "scene_transitions": 0, "trial_events": 247}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 219.342 | 0.00918386017844306 / 0.01213530998211354 | 298 / 0 | 166 / 131 | 0 | 0 | 166 / 0 | 169 | 0.23794846583196352 / 0.27353369700722396 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 296 | 217.87 | 0.09494514536699343 / 0.17845268792007118 | 296 / 0 | 1 / 288 | 15 | 0 | 1 / 1 | 2 | 0.24252124899066985 / 0.24795421806629747 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 289 (100.0%) |
| Strategic LLM | 5 | 3.68 | 17.96935525 / 37.203174 | 3 / 1 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (20.0%) / 4 (80.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 169}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.00918386017844306 / 0.01213530998211354 | 298 / 0 | 166 / 131 | 166 / 0 | 169 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 296 | 0.09494514536699343 / 0.17845268792007118 | 296 / 0 | 1 / 288 | 1 / 1 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 289 (100.0%) |
| Strategic LLM | 5 | 17.96935525 / 37.203174 | 3 / 1 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (20.0%) | 4 (80.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/289 | 0.0% | no attributable action-effect or objective-progress evidence (274); recommendation rejected without an execution outcome (15) |
| Strategic LLM | 1/5 | 20.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 147 / 1 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 149 | 149 / 1 | 37 | 37 | 1.0 | 0 |
| 60.0–81.51662946201395 | 0 | 0 / 2 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `66befd53389f4f7f98add6b2f0cab1d0` |
| 1.2 | 0 | 0 | 0.0 | 0 | `b49b1890388f4b0e8987b322df770df0` |
| 2.2 | 1 | 1 | 0.0 | 1 | `1ce4b4ea822a441d8b507900f0f530b0` |
| 3.2 | 1 | 1 | 0.0 | 0 | `8b84004fbd3447fdad20bac35d9b458d` |
| 4.2 | 1 | 1 | 0.0 | 0 | `168af0c424e74124a11b3020632d71d4` |
| 5.2 | 1 | 1 | 0.0 | 0 | `df96622dbc734148a32e6100569a69de` |
| 6.2 | 1 | 1 | 0.0 | 0 | `2118c827ba094a60ac0701752d91f416` |
| 7.2 | 1 | 1 | 0.0 | 0 | `8594ac7677cb4049a16ef4ba386f1d5a` |
| 8.2 | 1 | 1 | 0.0 | 0 | `cd13a9b58b93498796f26b9168bb0e8d` |
| 9.2 | 1 | 1 | 0.0 | 0 | `11c5209516474fd29f521cd1229784ad` |
| 10.2 | 1 | 1 | 0.0 | 0 | `26d19f2d4aa648f4bf44fcc0635b9f03` |
| 11.2 | 1 | 1 | 0.0 | 0 | `9aae92e2d9724c34892ec4877669ecb9` |
| 12.2 | 1 | 1 | 0.0 | 0 | `4edc30c32be94631a9b991453128c932` |
| 13.2 | 0 | 1 | 0.0 | -1 | `faf4a8fda2904f82998ceef286a700c4` |
| 14.2 | 1 | 1 | 0.0 | 1 | `93ca21fe76ea4190bdb81b1e84edaa15` |
| 15.2 | 1 | 1 | 0.0 | 0 | `41097605a7b546b4921e07888b03301e` |
| 16.2 | 1 | 1 | 0.0 | 0 | `84b517b896ca420fa9de69aec4d0a89d` |
| 17.2 | 1 | 1 | 0.0 | 0 | `adb9ef048f514aedbd95756d8512df7f` |
| 18.2 | 1 | 1 | 0.0 | 0 | `2c21cec83ac64095b3329cc4103c4ad4` |
| 19.2 | 1 | 1 | 0.0 | 0 | `4f9fc6689158433f988e672ed2c145e0` |
| 20.2 | 1 | 1 | 0.0 | 0 | `ea34654c24824c63aaae978ffbf9bb7e` |
| 21.2 | 1 | 1 | 0.0 | 0 | `02233786192a41ff84790648a87418f8` |
| 22.2 | 1 | 1 | 0.0 | 0 | `f4118d48d1b04a31a944b4845b2aace3` |
| 23.2 | 1 | 1 | 0.0 | 0 | `914db67010164bf08d0a13506d85e493` |
| 24.2 | 1 | 1 | 0.0 | 0 | `54dc9a57d9bb4323b8e8670a6eb01c77` |
| 25.2 | 0 | 1 | 0.0 | -1 | `e8032d203abb4c0ca99c93ffad20c890` |
| 26.2 | 0 | 1 | 0.0 | 0 | `6b57b2d601934979896275436c85d24a` |
| 27.2 | 1 | 1 | 0.0 | 1 | `cb6371446b5347a5a861fbd06c9da7e4` |
| 28.2 | 1 | 1 | 0.0 | 0 | `535d8afbaa4549d09b216211acd2177c` |
| 29.2 | 1 | 1 | 0.0 | 0 | `9cff7e05ec754e4e99f17d018e899a84` |
| 30.2 | 1 | 1 | 0.0 | 0 | `0ff3e59eb4fc4def84a56fa561326616` |
| 31.2 | 1 | 1 | 0.0 | 0 | `20f4620121fc4158a825eb0412e82271` |
| 32.2 | 1 | 1 | 0.0 | 0 | `f6bd337b896744d69b9b6d327f3521b0` |
| 33.2 | 1 | 1 | 0.0 | 0 | `20c0d55232cd4fd4b2dc0500ae0cad1c` |
| 34.2 | 1 | 1 | 0.0 | 0 | `d642f74b408d4c88b330c40899c45502` |
| 35.2 | 1 | 1 | 0.0 | 0 | `29d45ad6bced435a902a37943d2e462a` |
| 36.2 | 2 | 2 | 0.0011098779134295228 | 1 | `d44f5767ef4d495881c87924082bd831` |
| 37.2 | 2 | 2 | 0.0011098779134295228 | 0 | `84d2db569e8e43d29dd64e0ef68bd3e2` |
| 38.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f8da7ef3613b4244aa853b6953aff25c` |
| 39.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c5ba5b2a87ca4c279dd8e8c6cc9f6d45` |
| 40.2 | 2 | 2 | 0.0011098779134295228 | 0 | `af606e6b428c4f2d82153dd16c8df739` |
| 41.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9f990e2baca94e6fa9bfada51f8d9ce5` |
| 42.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9e95be1266434b60ba26b7bfa82c9ee1` |
| 43.2 | 2 | 2 | 0.0011098779134295228 | 0 | `15c6040d2e624a46bab97ff2451f26c0` |
| 44.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8193ba73379b4f7db7fa332c31fb2ce4` |
| 45.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ba25b1c3a4b34ad091ad13da4c39e751` |
| 46.2 | 2 | 2 | 0.0011098779134295228 | 0 | `610385beab584398a17163c4aa137e2b` |
| 47.2 | 2 | 2 | 0.0011098779134295228 | 0 | `cef86357a43e43b8ac59253d658dddbf` |
| 48.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7f1c89729c7847c99c81206d79c4fc66` |
| 49.2 | 2 | 2 | 0.0011098779134295228 | 0 | `44d19511955c4fef8be929067333f02d` |
| 50.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f651e60f01b94de29fedf2d562499f00` |
| 51.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d68e53e2a71448959343ff58f012deb6` |
| 52.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c31baf8201bf4b94a37952d6ac641019` |
| 53.2 | 2 | 2 | 0.0011098779134295228 | 0 | `326a4b9ad44347ea94915908ad35f846` |
| 54.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9cdaa37d46cd495d9eedd55961d967ba` |
| 55.2 | 2 | 2 | 0.0011098779134295228 | 0 | `21dd930866324ee185f0ed25b466f510` |
| 56.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d7e9ea4449ee402f8e6ec2a99c85c106` |
| 57.2 | 2 | 2 | 0.0011098779134295228 | 0 | `b79ec754115541c59f0f39dbada5250c` |
| 58.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1a0c5976143e48819901b6ccd85c658f` |
| 59.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9920c565228a410a9b38c759c007cc3c` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 0 | `2815e382e5554978951ec0aef840705a` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `04e4b653ee6e4b6c88f7fd8f3f23ca85` / `gga-1:blarglike:300` | af68b1ae384645c882a02de6ce18afbb, 89e21b7c920b4668af795bd3655f1321 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `254f4659339f41abaf39223ec6ff7097` / `gga-1:blarglike:304` | 5dca0906714b4f9188f7738e5278fc56, a18aa84f7bc24def94e7c109f6c50212 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `101810700c25426e929807fbd6818196` / `gga-1:blarglike:312` | cf1c674cd5274d6788b48965e47efc4e, d95a4f63a471450198391f24953c85d1 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `3c777b8872164c0e80e225c4c7528e46` / `gga-1:blarglike:336` | 480a26cfbbfc4292a9a9ce6525eeab26, fda12d3a67714d5a8fc33d812d46757c |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `33e2c66f8e4a41989131f1d1fc32176e` / `gga-1:blarglike:344` | f8e499b0711a417ab4e7d0879dfed898, e3fc9cf2735d4431be5165cae0fe9a95 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `cfbcd908968746239610c2a024c0ee6d` / `gga-1:blarglike:352` | 069d6a2b07f944bd88f802399da3d4c8, 635e9f8a576a4384bd0a8996a1136292 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b236a3e075af4762a4dd3b3b7aebd31b` / `gga-1:blarglike:360` | 9de1f5c916f54f5e8753b4b6ba8fa1d5, 3f7530ba17b04244ad9239f27b8a8359 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `36266a15ffed47f7a4076903278e15ce` / `gga-1:blarglike:364` | 90fe0f7d25a3482f8607b09ade406f0c, 7287a4d7be9348a5957ddf5fdd4437cb |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d84f963932b44b228adc5638f66bc604` / `gga-1:blarglike:376` | 9fbd14da313e49cc95b1bff702e2b104, 220637a1069d45e1a54cbed26eb3f7e4 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c33f6e2e451141e9b73b6f2c9457544b` / `gga-1:blarglike:384` | 4ca0793b66984f19abfb2d72bf8aef7d, 5b4f3b162e314238954e00dfb51c2886 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e6d6f260d2314f3a8bc7fd3a86c02d81` / `gga-1:blarglike:388` | 5bbd90ada50d4b588722e8eaeb25338d, 0cb7a2b5405f4493bc543273da5fe687 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `dfda97d24a334dff91c18aa20f51c34d` / `gga-1:blarglike:392` | 90946fa6187748a6a1d067f0e416f556, e38d0a38b060484a813c767a73499d1a |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 1 | trace_explicit_signal | 4870a539826740e69fa522b8e86d86e3 |
| objective_misalignment | 1 | trace_explicit_signal | 4870a539826740e69fa522b8e86d86e3 |
| stale_guidance | 1 | trace_explicit_signal | b9d498f79d524ca386300f0af740c3c6 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=289
- **Strategic LLM:** insufficient_outcome_evidence=4, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 5 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1, registered_indicators_healthy=1 | 148 / 148 | 144 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | no_objective_change_observed | no_compatible_confirmed_baseline=4, unchanged_within_tolerance=144, valid_measurements_unchanged=1 | c627f56ea0b947f5a20d5021d2784131, 33131766bde347a8b266b168b5e4d1c6, cca377c2fef049ba8293bf4acfa9378a, 5e9cb9a792d74146b2e616fc9723b8fc, f5316fc5c7c04e1197f91e57802a941c, ffdc5083ab4e41abb52e78af7eb68e16, d6ac1144f9134209bbd9ae55f6e3e2ef, 5f3abc03b86f483ba6328b16f4b66706 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 115 | 6 | 51 | available (185) | no_positive_active_gameplay_evidence=182, two_frame_activity_or_title_transition_confirmation_not_reached=182, no_confirmed_post_dispatch_gameplay_input_interval=178, feature_frame_not_fresh_valid_or_same_episode_scene=166, current_terminal_loading_or_overlay_evidence_blocks_active=122 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 2 | 1 | 0 | 0 | 0 | 3 / 51 | 9 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=17; assessment_returned_unclear=4; confirmed_execution_not_linked_to_decision=30; not_sampled_within_assessment_budget=27.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_2058_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 9c1e6efd5bce4a06b2fe923b1e952c51
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 724aaf9de9e749a49f6cc590c6f81a95, 0bf6a7aac0e34f95bb7a0b4de9f02931, abbf2a620de3420ba2ad46940b4b248e, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 9d6975485a8a46438b44aee5047fc5f3
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 59.8s; refs: c627f56ea0b947f5a20d5021d2784131, cca377c2fef049ba8293bf4acfa9378a, 5e9cb9a792d74146b2e616fc9723b8fc, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: bf2aa543bd8747789eabcd57c60a5954
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: db3dc8eca375424e93e4c356e3c941fa
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 776cd29a5a3947c29b2292517ce92d64
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8b9968da4d644750a6408b15877cc4e4
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 464fa04b5f0347b0a903542dccb7ebf6, 2d12e9fb88654ea9b1a6e9dd1be82150, b1a35dabba0549edb9b2adb026987a79, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 8acda2ac81314b6683aa327258c6988a, fb773dab69ed419a8c7bb98e43045aac, a3e016951ac7471398d338c0356fc4a5, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f411e268beaf4c61a80f974ce1a40d9a
- **0.80s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: e8e74130ad774d6c820071b0665ddc26
- **0.80s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:16; refs: 809c0821b5304f1bb491c5c0798ba9e7
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c35392d5bf074b6f8dbf8266308f15e7
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 75a4ebd133ea4e98a4f8869589582175
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: a67d0f94e30b4f6aaf7e270c7e73caa5
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: a96be28ddb764dbe84964a927286d79e
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 01ecfd39060843939d9bee703e7013fa
- **1.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: df9b8d0efda54abea7e98e0cd41574dd
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: b2aec0986a6b4cd3a8787d660c0f33b0
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: d4387db59d9446a6afcd02de7570086c
- **1.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: 1efa6c88e6e2430bb6bea5232a398925
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 96bae9aa6c3242b4a7a3952317b86600
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 4be8d285a3784d9cb74986fcd01fcb3a, c9ee88e7a8b8483197a7ca74dcc1d028
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 016684dd52aa4d1ca3a87421752966cd
- **1.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: 2547dd85bb6a467b9e617c049059801b
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 33d57cbfc85b4755ab4eb67735adbd85
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 466352007a27409ea1e26d7d1f7f6af4
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: a44c37462442498e94939a7b068c425c
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.16, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.16; entities=[]; refs: cead9aaac2f24ce2a884378818df4efd
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 4cec1b51220e46e197cced97595eb0dc, 5312bb141da04418bd69fb4cfb111f39
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 218558666b6f4954ac29e2cc0b9be019
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: a9275ecb849c4cddbfe78322cbc7631c, ca304583c7ba4cdca477155420db276b, 51787b22a6da4a15aefde21d419276a0, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 82a1bb34a3a7494fb1bd9612473c644b, a00b48368c114584bea3eeb0a989ee56
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: d49354513c354d2980e5b62053684162
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.16, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.16; entities=[]; refs: 141fbfad066e433ba6ebeebda313747d
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 01ae5436ef904cc2a7ff835163730a32
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 04d1a9f557944462a1e8e78c111f4703
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.16, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.16; entities=[]; refs: fd31bd1cd3e4431b940690c05970517f
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=appropriate; repeated 2 times through 2.6s; refs: f91b275b2c7043e0bc59b4a078188a8a, fe315b6b025742198823ba880dfbef7d
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: cb9fcbce42554ae8a4ad713bf979ede2
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=appropriate; repeated 2 times through 2.6s; refs: 6a7dd30de4c443c7938d9863422b6f4e, ed7cabc228f84df5843e16ee54ccc440
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 31cb5e78b3e64a979d9a6589b7ab03d2
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: 213a784a60d3430d82af96902389bab6
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: a58a47c758184e59a77d830593583e13
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 6d02919f1c8642739f0344344ef0890d
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: a5c7e42e0406407caa6e38cbe2f0a2de
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 7e8c85ef1a984c35a674d7b397a63052, 879eaf23788e4026bf218b7d3e052480
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: b98f6edcc504420bb28c274e53a2b7b4
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 8070c69e716f4048bd6f89aef3505592
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 3.4s; refs: 61c4feaeabb7459cab9cd1367fcdd699, a21bc53072144c96868bf78e9a540bbc, be334e5f7e9c48e38a934ce80097fbca, +1 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: d28a16f567b644a1ad1b2e5af33cf086
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: 9c0eca8df99942eab454fd5d6200250b
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: d5eab6c87730411fa0c358afb573c4cf
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: 6958c582eb6f421c91cc35d34d1a433c, 639edfcf9b804c7fbde830515247768a, 7dc6ef129bb547d0a1fe8c005d2cc331, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: e7715380e3814875a50d758b66e3c33b
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: e61bd00da4d94a1aa160681f8a7099b0
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.4s; refs: 18359615f56b48908a6e6600b2dfd9ba, 00b8d9de5d6e465fafee247fa220e641
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 3.6s; refs: 27776d9ca28c4b1993804f272781b981, 0460fb4419134a4e9056dbb3ffc165c2
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 6aa11bdfd3b945ed96bec41cf4547133
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: e1271511b75d4bcf9ed58554d4d2b5f8
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 3980e29252804e5f9db5602d3f8a5db1
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.4; entities=[]; refs: 73f5f4779d87473e9f96dbea9782dc26
- **3.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:72; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 517f8827b26f4bf89a8572e79a1658d7
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:72; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 8.2s; refs: 1fccceb5b8e44f4a9ab3c0bb19d4b4ae, e31d2fa0faac4fd0a24cb8fb608da016, db12d05e7bd141a48e5ff74ec7643d38, +21 trace refs
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: c03bc578095e4b9fa2f2e9af885f97ca
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.46; entities=[]; refs: cae44896593241b2877bf522ac8c6cf9
- **3.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 96b08be0cad44f2d8d356a27b2fcb07b
- **3.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:76; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 683fdc8500b94012a0d891cffeef6cba
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 30ed923208ff49c1a5b6ac0f2b8ba7b2
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.46; entities=[]; refs: c1db8c6ecf864cb4927e8718789d18b7
- **4.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:80; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 22 times through 8.2s; refs: 59fbbd5a2b284bfbbcd0a3fde82926d5, 0162c889d04445239a0f9567cfc925fb, 6b7f48b414e8418db758c3228cb06a70, +19 trace refs
- **4.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:80; expected_effect="produce the documented effect of ArrowDown"; repeated 4 times through 5.2s; refs: 44a691b1988844fa92835420d83cab0d, b73175c69eaa4c178b59a9d6b5608f41, 77d98159fd5d4941b7d83d0f9c21a5a2, +1 trace refs
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 86143e53d17d4e62ba101ab3b6029b62
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.46; entities=[]; refs: cf4d4a1d7216465cbd1981b11085ace9
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 7a827346ace04252a8358c54c7741c58
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.46; entities=[]; refs: d21f077647ce403e9986803ed2d622b3
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 76adf638a89444c2bd285faf1709863d
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.46; entities=[]; refs: e58035163e48434a86baa207b084cfe2
- **4.43s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:72; changed_cpu_decision=true; visual=unclear; refs: 38de79d611a7415ea28923914e1dbb39
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 911712a4f5d544248ea58378fe961332
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 9b0368c7b0744e069e9f02c2ed74cd4a
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.46; entities=[]; refs: 2984ef53d5db4527b6ca865b93c7b858
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 52d40d5c21e74a33bb783ecedaecd349
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.46; entities=[]; refs: 62b3604dab0e4b3eb938414823e063a7
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: ce85b7c354c84a2fb9c6a43a9cceb01f
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: eb489ec3f9cf4f98ab11620983ad0786
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.46; entities=[]; refs: 8bc77fadcde14c4e932f441086ef3d94
- **5.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:108; expected_effect="produce the documented effect of ArrowDown"; refs: e9169cfda1ec4bfcb075b494af0c5b5e
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 8ce30959138c4625adeac9da5416bfc6
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 8ae4d33da8b446c7ba0d31d7bcfa7975
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.46; entities=[]; refs: 5242cede3870472a941dcbe3d3afd075
- **5.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:116; expected_effect="produce the documented effect of ArrowDown"; repeated 7 times through 8.2s; refs: 0cdd39a8e46a48bba6c155fb984816e5, c38b52e27505406084d8e57f9b90df70, 6e4d85a82411433fbb42a76081a1cad7, +4 trace refs
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: bd7c4b6665c941c1abf70dcd5e0dba3b
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.46; entities=[]; refs: 4f54ed1913f642d281b55ad7eb49058a
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 66579461a3894bb4959d443ae921e691
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c96d722fa0a742bcb325a9351fa53687
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: c259c8744b1d466fb75f99a87df7837d
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 7d423cfbc81d4cc7b00ecde9bbbf37d1
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: e6abf54f9ed74a41a54ca0a147a999ef
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 83d6a89f0c4c4fc6a3c551c12877a565
- **6.84s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number mul; obs=gga-1:blarglike:8; reason="The public instructions establish the enduring dungeon objective; the current screenshot is still the title screen, so ; refs: 0236e9b92bad4a4986e390bb64163ec7
- **6.84s | G1** Objective validated: Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number multiplied by nutrients g; obs=gga-1:blarglike:8; refs: 6b19f4a580f84aa1a96712fc355ccc56
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 354bb23ad6b64787a0d0248e5125330c
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 04b44131bf9144d0a3590ba8968f7ccc
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: f9f1b5e2b75c4f3684e86a33d7935e83
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c27013e3e873400e8b52185924f93cad
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 3c1a6a4fcc28431cba86deec004da076
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a36ba6d464064194a97792f7ce3f93da
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: fa2a2194052d4836bb2192e9b28e83db
- **7.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:152; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 781a963b020a4e77aad877488208b540
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: af51783b422b496682aa1739ce87b85b
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4ee8d5bc553d43d7b9d9c8088e323a5c
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 328d23634f6a48888dd2a2475688f10f
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 618e851249b045c2be45ae87ae2a074b
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.2s; refs: f3f072a50c5f49d0adce0fcc48d34c9a, 9161deaa0fcf478b9634e825182fa253
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 2d09549906724bb8879471d97def90d2
- **8.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=inappropriate; repeated 24 times through 13.0s; refs: 04d18d5e8283486eae1fbcc605977a0f, bac5a16a6a2e401a9a119dc28399e396, d6a79a0cfbf64f6d9a9532a857a5c657, +21 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowDown"; refs: 2adbcb87282d49f7b3c3b6dfc9ea764b
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=inappropriate; repeated 20 times through 12.2s; refs: 3d25e195141a473f8d293a326812bd98, 3138f111b7d94e539bccadf1f0e03aeb, 2d77ca0d049e428399977fc57d9d5a9f, +17 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 24f2fe078c4841668a98f5b1d4d3b847
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 43fa28ce7d8d450eb1faaff34cffe75c
- **8.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 11b2b9eb53f446ad8591d07a165fa2e7
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 4dca76a117584e009055d026a1b3388a
- **8.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:176; expected_effect="produce the documented effect of ArrowLeft"; repeated 10 times through 12.4s; refs: 5a33539db6ea4c03b7eed90f464dc33a, 3d070456a9b34448b06aef9f7bbdfbca, 9329e3f8ce534cd896447f651440d3ac, +7 trace refs
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 3d26ab88cea043d2b2f09c99da807fef
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 02d0605b8bd84e8985ed19184624062e
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: e32cc99010434fd8893ad2eec4aa834b
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 377acb3545a842cbad2207bbd4b63963
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1759c00e98dd4bdc948621c2fad341e6
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 85bae77d60274c3bb88f5aa06d96abec
- **9.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:192; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2ace0a315c2e47f3953ac45b1a2a60a4
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 33b604b57cf1466abbac02f1b4c772ad
- **9.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 25d70e469ce845d39f984e116bd90c9d
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: ae4b12291e324dc8a37f8d5eff6a1f92
- **10.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:200; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3d013ac9748444a0a56af0b16e957d8a
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 4c8ca88f0eb04550ac4fd6b1725086f9
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: c21702521e334148a717e2d2f78a53ca
- **10.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:208; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e1545feefe72476d8d2dcb577162bf8e
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 330b838c78604b98add513c54397216a
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3deb26aa4a3f42f387dea1f2d55a03be
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 4b729cfe3d30450da74fae40f9edb3c1
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ceef6484ff9349849fef0be1693caf73
- **10.88s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 228 times through 72.43604670802597s; refs: c1e1701ee42d47e2a8ef2881b7eda033, 81d7ffc57f914704aac8cb3c15ad1299, 60d6385266c841bf9edab75d337f9633, +225 trace refs
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: d58f460eb64f43cca72f936298191d76
- **11.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 04bd245d58d440f5bc59690a2102ad36
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 641cc2c8c9ee4fdc89b3b0552b734c11
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 2fe1327d38d5424996e54d9e066181fb
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 04e1e20f8d1042c39cab7cd43d822665
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: c9eb7bb920d744f9858bd7ebe3a84e64
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: ce0dff244e714770b2bfec3fb9daa645
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6d99cff6308b47b2a2ff8c45ce243b9f
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 6d0737a5c1fb4845974f9488a2a257be
- **12.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:244; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e60b979c616f4fc8a3e017b54150b6c8
- **12.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:248; state="success"; refs: 9840a4c5faaa4530968e5d91cc33d4ad
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:248; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 6809fab20027423d9d5d27261d530fe6
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 65e0e18e84b74100a8f7764f147d4d52
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9013511261024b7e9d30fef370e9519a
- **12.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 62302c35fe534bc486a81423ae99f22a
- **12.60s | G2** Lifecycle success; obs=gga-1:blarglike:252; state="success"; refs: 47b4ed0fd8514bec8559287936609531
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:252; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 13.4s; refs: 3e605fb8c1dc40c1b3605992734cc27b, f4f1ecf4d80042ffb07ca6c4a5330bec, 644c0ea179f04fa784e0fddc44466d41, +2 trace refs
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 0a2559529e084073938cf3a31f131312
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cc4f5f6f2a544b31befc74cad7e9d95b
- **12.80s | G2** Lifecycle success; obs=gga-1:blarglike:256; state="success"; refs: 60a0d75fe7be4d559b70355c0ac60722
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: c547a18dcaa544fbb131711d2a2de775
- **12.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: efdca5e6a7c54cfe81251371c049a645
- **13.00s | G2** Lifecycle success; obs=gga-1:blarglike:260; state="success"; refs: 3606f4fe0bff45749246ab9dd43e79e4
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 80e166b477094373be30e91b0c02f90e
- **13.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fba37af48f404f5898f7ee7f411c3826
- **13.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:264; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 10 times through 15.0s; refs: f232d3359601469ca2dbb1ffa0787b61, 00d67a7f8eda4b5e8efb27a37822b4a2, abcfbf7bee4a4acb9ddef003d064a99b, +7 trace refs
- **13.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:264; expected_effect="produce the documented effect of ArrowLeft"; refs: d19e5cf519534ac89151a3a9006cae11
- **13.20s | G2** Lifecycle success; obs=gga-1:blarglike:264; state="success"; refs: 5e72ec30d6cf477ea5233b46c3119fd4
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: c5e97e5569f04744b27c253e2c2295df
- **13.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:264; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 325b7558be42470990ebdbb928fa2818
- **13.40s | G2** Lifecycle success; obs=gga-1:blarglike:268; state="success"; refs: 20c2adc294aa4d2c8db87e26d882fde3
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 49cb97c6342a4fc68856dd932f3f704e
- **13.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ceee29d1d5f34dfdb50c1ed328e3a7de
- **13.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:272; state="uncertain"; refs: adb30996012340d79ad396b8acbcbc02
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 19.0s; refs: 13b99ad735be44dc90fbf27dd59bda9e, d53aa048f968439a9e9c2a52ba082621, 03f8fed07a9b4379b12a9541e0065a14, +25 trace refs
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: c4dfada8891d4dae85f3e44db816d541
- **13.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1e51aaa5c57d4eef9c4b226a66f2bf97
- **13.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 193d9133a23e42e8891f4033f87f5a24
- **13.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:276; state="uncertain"; refs: 4ac05f401ca44f3fabf6bbfda1298f59
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 1d47766708d04c7ea2db5575ee2043fc
- **13.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:276; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ca3ccc12473f42079c4ff8f45bb54220
- **14.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:280; expected_effect="produce the documented effect of ArrowRight"; repeated 13 times through 18.8s; refs: f48cce4a194a4f29859eacc64f01f0b7, 93c0132522e74058abbb3d3acdd65f5f, 3c11db543e3d41b1995fbb3b0c8fddc2, +10 trace refs
- **14.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:280; state="uncertain"; refs: 51a21de0236f4cc98b31c4a5b6eef267
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 3809c68d29e8467fbc6fad4859a01082
- **14.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:280; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 687fc8683e8243e39cdf6c3f07aecfcf
- **14.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:284; state="uncertain"; refs: 6d5ac9122d6d41549fc9d84522513760
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 61b433bac87441e381f4fe82148af0db
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 83db324e872244b7840232f121fa119c
- **14.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:288; state="uncertain"; refs: 64fc4dcc91ac4891bd7ad2cd60f04213
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: 3d43050fc7d94660b521043376204047
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 1d3bf3638e9c4fe8a374d0a9c52d92f7
- **14.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:292; state="uncertain"; repeated 4 times through 15.2s; refs: 6cea998cf2aa4632a4fbed1008f1e1cf, ec2015a2938d494bb251a3b777e5ae76, 659ec6e2c3e747ff9fd5c1726cfac026, +1 trace refs
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: b26b0fc87856411980c18162bb78e666
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3898, identity=0.66, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:3898"; player_identity_confidence=0.66; entities=[]; refs: 67dfd54c25844c6e9ef72e3ad1bf61b4
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 0af576512ce34cce8d60f6aeaa5c2709
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3898, identity=0.66, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:3898"; player_identity_confidence=0.66; entities=[]; refs: 501d481353ba46539ec789099b70c9bc
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: ab9f27383eee400fb09795e56da01117
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3898, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:3898"; player_identity_confidence=0.62; entities=[]; refs: ee847a61ceaf4eafa3398fd7b4efafca
- **15.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:304; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 15.8s; refs: 04e1db8b9dd143f0835c482e0385662c, 830deb7513664235a5f69efcbc92c274, 51f9388744994232a9de32d8e42d0fce, +1 trace refs
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: d8e873d68eeb4d83a903c5ae28e21932
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3898, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:3898"; player_identity_confidence=0.62; entities=[]; refs: a9933f2653b04db49ab10b34c3d6b6a7
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 8579bcb4612b4eccb34b5fc41caf616a
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 3ed2a240dfe34b4bb1f0a441cdfaf468
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3898, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:3898"; player_identity_confidence=0.62; entities=[]; refs: a06ab3008d504a0bb09d620f62e0e08f
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; repeated 8 times through 17.0s; refs: 7fbeac003fcb47c2ada9a9805340bdcf, 15a8b976c21345a6b8bed536d6fcbba3, a27004ac6b1a4c42b0ff5a3b675e391e, +5 trace refs
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 6730c52d323843559ecb1d578c05c00b
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3898, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:3898"; player_identity_confidence=0.62; entities=[]; refs: e57a164e302d485e90cd7268078f894d
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 69ceee9b471e4cc88d27ca6a18310aac
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3898, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:3898"; player_identity_confidence=0.62; entities=[]; refs: 38856d0104be4843b4f09b2cca350996
- **16.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:320; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 16.6s; refs: 7806b853e64e49f8b7f7580fcf8759c2, 973508bacbba429f9c584e7cc931db5e, 5642f98d06d14dcfa53118e758e38639, +1 trace refs
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: a0df13d3a4e44da4a3f6085e805bf67b
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3898, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:3898"; player_identity_confidence=0.62; entities=[]; refs: 9004563dcbc6424aba7ff53377b14b41
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 7d47b90656d64002a2fc430e9782d3fc
- **16.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3898, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_track_id="cpu-provisional:gga-1:blarglike:3898"; player_identity_confidence=0.62; entities=[]; refs: 43512ab4f9dc4e3983c350492446c7da
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 926471d16911491a89bb637832db3dbd
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3898, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:3898"; player_identity_confidence=0.62; entities=[]; refs: 3dad753e43514996879d23c31ec14ba0
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 180c45e5459a43dcb9b4423aff315096
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fa0622603af44dc2aa52bc9d2f0c23af
- **16.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:336; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 17.0s; refs: 9f02c20b34a4471db8aa9bb411ce6c79, 1387edacb89b4f4c9af26fb98ea6b484
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 453750f78abf4473a01ab8691808f7e7
- **16.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: daf745e0fef647b9af4a26869d5ee481
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: ec69b5e884444f468fc0ef6867dd8de1
- **17.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 25f989c3058f4e11be3d8ab812b6ad68
- **17.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:344; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 18.2s; refs: 7980d5dd579e454a935f7d796933d4b7, e3130bf5bf514210a6c36112e35208fa, ed4a9193e83b4f7babfcc252b0b8238f, +3 trace refs
- **17.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:344; state="active"; refs: d58308ccb462460db3242f418dbfe577
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 3cd47ebc13664092a0e2256a3e9a881d
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: b72d9b0efb664ef6954981f31a6d8b97
- **17.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4cb20e3af72642ee87b7f28454be8f27
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: ef9cfb32d5f34d54bc95d4516d94876d
- **17.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 71dedf9395e742a7854893b365ce8c49
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 31c467e88b3444ecb2fc1d3a44e9ff21
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: f641e57c4d2f4dddacca39cb6000b33b
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 5871ce6f561e41e495b02d4d50166158
- **18.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:368; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 18.6s; refs: 69af5452b9b1464fb08dea74d31ed20b, 56cb10c2eed248ac9b5f43fcd29fc570
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: b57322f7af6644a59076efdd1579e977
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 558fa921417645c4839bb87f245aa848
- **18.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:376; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 19.0s; refs: 02206bebe08146c691ea509958ed4ce1, 62d249f74afc42239172f54cbc76f6a7
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 0917973b85b84aeca15a8f669cf79829
- **19.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:380; repeated 2 times through 20.8s; refs: 42199a8aa2cf4a3db5dfa317458d08c9, 5f287e8ecedb4a8dba1f812e3e194e0a
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 6ae71cdfd9cd411baabc491df7fb1459
- **19.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:384; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=inappropriate; repeated 4 times through 19.8s; refs: 91eb91f606654af486938fd4d5b99c74, 9bc2a3e041fe42b9b3658cffc5530814, caa1f7b0bf1d41daac13273e6e6ad567, +1 trace refs
- **19.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:384; expected_effect="produce the documented effect of ArrowRight"; refs: 63e3ad152ff1454ba5a623e06bbfdd80
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:384; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=inappropriate; repeated 27 times through 24.4s; refs: 5c6ccc0e32574a56ba49575076161674, 649f4a6eb4854a2cb0dc00ccf9c74a5d, 7c13e4c444154e04acb0b62cefdba511, +24 trace refs
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 6bf9306004284e6d9778a7531e110ecd
- **19.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:384; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ca50179c3c134c48bee564f495434245
- **19.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 88d8bd487f6f4e20939b3bf56eb94faf
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 610d0b31a3d34d40a522dd2d89d10adf
- **19.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3ddda8702d954cf8839a08bac0f7e1a7
- **19.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:392; expected_effect="produce the documented effect of ArrowUp"; repeated 7 times through 22.0s; refs: 488bdd27781648f2849d001e8f67efaa, da8ae46d8d774d3ab08faee3d0153768, d9213fae207b4fbc8415b95ef89f92eb, +4 trace refs
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 91665e6faacc48cdb795b7cabd0c9fc5
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: bcab3c253cbb481f9d38e5f970843da7
- **20.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:400; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 20.2s; refs: ae39c09f25664c7d99bb575334b04bd8, a6339d11898641cbab4217339eda8e79
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: ed5bb9cda48a4e61a23d8e9555050a45
- **20.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:400; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c700e2e2651447bfbcfa4931f75bf7f6
- **20.08s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:304; repeated 20 times through 27.25737388699781s; refs: d1bfa0614a124f949ccdbb12f68ddf85, 34b9058c42f2404d816cc1b0a2c96e10, f14fc4423a8b47d5928f9f71c1b41672, +17 trace refs
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: 6932cfe88b6947518af17ccace21cb9a
- **20.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:408; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 21 times through 24.4s; refs: c769ba6ca60a44ab9aa1ad755d7c6192, 2f3038c413114b8f80aa59a2550f44b9, b1c9afac38664d6f9413b5d8eb49b333, +18 trace refs
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: d70825bf61674f7fac88bae9dbcfbfd0
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f9518bb53fec45979c1fe4604c110dcb
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 584c9f2dc5a84d93bc1b1d624c55d594
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: c58ac998a5bc4095a9187e78e499cd3b
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 6ae837ce50b24a7983ef470869ef92ea
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 371924557fce49b2b14fdbdfcb58b8b9
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8149cb341c114dd1a05840c3f83f99c6
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: c240f9f7ad6f4b74af23ebd03a1f2282
- **21.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:428; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 33c3ba915e674a5f8c417df348da3ac8
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 5713dfa5f45142eb996f69138da03b21
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 92ffa4aa88cb4af18e8a20f4b91a614a
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: cf9a282d436749b0b78110c10b2f6b75
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f47f4f7b558d418c85d7024145488364
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: bdc13e8596a342fc8a594f3fe1838d64
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 48ceb01653a64c2e8a6c9032573a106b
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 4344f439f0b3462d8188ab1a40343e4a
- **22.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:444; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a73dfdfc85f9451c9bbb77793a865ce7
- **22.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:448; expected_effect="produce the documented effect of ArrowUp"; refs: c8d82a1da8d1495a8465d93b6aae9f0d
- **22.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:448; refs: 3e1b54e8160d42a5994041d403d563a1
- **22.60s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:452; refs: b9f7ec7e93784f449910a7cac7d2595b
- **22.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:452; refs: 1da0035ed92a4d1c9d2f5e712a08072a
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e9f530b17a5d4abe8187ce93e7ee195d
- **22.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:456; expected_effect="produce the documented effect of ArrowUp"; repeated 5 times through 24.4s; refs: 658419ae224645229e153bced7f77a7a, ec8d0bb238614ed2aefb19f786d015a1, 46f2a31a6631444ea561c35354fd6e01, +2 trace refs
- **22.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:456; refs: f3ac34dcfddd4049808de2ee9601046e
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5c401be152644bbeaad614e23b0feff1
- **23.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:460; refs: 66cc9e0c497e457798872292b37f2a52
- **23.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:464; refs: cc2e0a1a0a8948b2b34ada07b9899874
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6079d603fc244773b811a40f86189ccb
- **23.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:468; refs: 7e6970e0b1fc4006a48cc5848ea2416d
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 18e3cb25d50b43cca81471de0b3a0915
- **23.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:472; refs: f7b229f927a94a948b0111c5a7f33f92
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 922822a5f7ea4ec8b6e4b6c4b9400311
- **23.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:476; refs: ddd1c756f06a46e48b8bb4a179ccd19d
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8b9e44848fb14855a0aca33a72ed5f1f
- **24.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:480; refs: 4fb48a7f8f454d31a8dea5d02e37c89a
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 741fe1be24314add86edc66154e18cbb
- **24.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:484; refs: dbc5196d3b2e4bc8af1a0c7e4e3698e4
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c484f32ec1ea44d3b479920ed446d10c
- **24.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:488; refs: 1489eebc1ef74ff3bb6bb3f935bfde47
- **24.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:488; refs: b772d4ea6f29427a8d2d452d501b6432
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8b62ad3f39b240eeb07325e3d23cb7fc
- **24.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:492; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 28 times through 30.0s; refs: 745973a78ec54ede9a3c3dfaf3966eeb, aa9b3329e6e84b73b04172fab50117c8, bba4cfc36bb244d4b318a0d103c5e49c, +25 trace refs
- **24.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:492; expected_effect="produce the documented effect of ArrowUp"; refs: e0661d3f6bc542e194d43e32bb15cd4d
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:492; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 34e9af6949d440c3b6c5b76dc0ac1e24
- **24.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:492; refs: ae9b3f9e0d2743f0b2e62e0f4ea0ecbd
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 88e0713bcaf9406ba11b11b9e4c2e48b
- **24.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: f0a3a829fe8d41faa98265113123aa1b
- **24.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:496; state="success"; refs: f8174f0e5ae04bebad1e3e3bc3ec8efb
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:496; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: f824c88b3bf542b6b7391efd477a34b7
- **24.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:496; refs: 24dcb356672046e2a4d4979bed8cc1ce
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+58 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 42237196c769447f836522bc9e033561
- **25.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: d010e8bc29b34778810e62f661fe1d61
- **25.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:500; expected_effect="produce the documented effect of ArrowLeft"; refs: 3eaa7653fa5e43abb55ecad40d875e5d
- **25.00s | G2** Lifecycle success; obs=gga-1:blarglike:500; state="success"; refs: 24ae63d2bbb849eeb9055020f554fa21
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:500; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 25.8s; refs: 3305a3de1dcb448387229316cfcbbde5, e54f953f8d4e48999fde101285b7d7da, 05ca34563abd4340a78b93f947c018b0, +2 trace refs
- **25.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:500; refs: f929e05c61a6452bbd82b709464d606a
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=58; refs: f89a659a04954487989be932cad09f72
- **25.20s | G2** Lifecycle success; obs=gga-1:blarglike:504; state="success"; refs: 6c927e0806c0448a8ffde450609c9168
- **25.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:504; refs: 7cfec6b315b84384b1df493931ec4d3e
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 005ae41ca9924d2bb36fcf16089c45f0
- **25.40s | G2** Lifecycle success; obs=gga-1:blarglike:508; state="success"; refs: f2f1e5a4454444dcbc8d01eb75b22b0a
- **25.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:508; refs: 4f7541c2209f4fab9a8d5c5fd1ed5fa6
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 37cfd8afb8594d84ab8ba6aaaf481cdb
- **25.60s | G2** Lifecycle success; obs=gga-1:blarglike:512; state="success"; repeated 2 times through 25.8s; refs: 50e5e2dd0c5a442e8806111d2b5813a9, a12298d278ec4272ab1f395a2ca56fd8
- **25.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:512; refs: f1c7e89044694e7fb8013f799063cf1b
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a532fb8b0b3548f5bc86da2988b52992
- **25.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:516; expected_effect="produce the documented effect of ArrowLeft"; refs: 7084ee3be1694f71b5cc9e71ac91747c
- **25.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:516; refs: 33c26cfe371f4e97857c40128eb06c01
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 056a704c30254f31b4140f14bf417f16
- **26.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:520; state="uncertain"; refs: 06385d5ad71841868b0ddf6c413f6e9d
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 30.0s; refs: 790ec2cea2634793bde26c9f0f19d8a4, 99b460fa404c42a8a064f90aed948497, 55465a253c2f426bbc310cf358249dd4, +18 trace refs
- **26.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:520; refs: a27312ec4c1140689317c2bfab599578
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 985a3257ff9d4e408b15af1d8ba40b15
- **26.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 633d10ef29d3403c982b4c0d14c6d1e1
- **26.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:524; state="uncertain"; refs: 590e745799b84d6d8d8a8af8f0794130
- **26.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:524; refs: df5beea4d3ee4fc08e6ae03e91f7dd1b
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0cbd79db3cb1445691a121df3e81167d
- **26.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:528; expected_effect="produce the documented effect of ArrowLeft"; repeated 9 times through 29.6s; refs: 5dd6c3f310fd44b1975bc3dcbcdf82dc, 1842b8dba509405dada9673bf254690a, 2abd3299de59409da1f75675a0b53dfd, +6 trace refs
- **26.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:528; state="uncertain"; refs: 3a5c4ce35ef84c29b7b03d2ce084a015
- **26.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:528; refs: a2e99420262143e0bc49ff4735f8ef31
- **26.40s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:528; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: ba21bd0281ab4b4ca0bd139506c74c86
- **26.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:532; state="uncertain"; refs: 653dccd1002442e09fd5356ab3df6a6a
- **26.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:532; refs: 447b7f52e897426d9d4970ce224d9570
- **26.60s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:532; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 32801fa639634bf590145fd3f68ac4c1
- **26.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:536; state="uncertain"; refs: c2bbf323cf4b4b5485af7a6d09dd0e46
- **26.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:536; refs: f75901cdfc744558826b822341161ac8
- **26.80s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:536; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 1dd3623f26604c958dc9c125f9328a80
- **27.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:540; state="uncertain"; refs: cc71124a799e4ddf9c5a76beeb8ffc1b
- **27.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:540; refs: d8e098d88cf941cd8fd27ac28dbaa98d
- **27.00s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: c691b1c1e4ed41a8b2ff0e6a2d37a297
- **27.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:544; state="uncertain"; refs: cd04d4fe521746568a8b764eab135108
- **27.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:544; refs: 50436862a5f544b2bc6698fa9c6093fa
- **27.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:548; state="uncertain"; repeated 11 times through 29.4s; refs: ca5fc9a797334e02af6fb5907cf6d91e, 46217bacef4442c68362e50c128b192f, b50807dd86b3448790f7ba54dd5857b5, +8 trace refs
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: f6cb8afef8dd456c951d553764089e65
- **27.40s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: a8df1682fd7e457c87e3df0cb8d22e44
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: c933f8b569ce438599628008751ccc31
- **27.60s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:552; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 6466071cb897446c95404e3a77c20e51
- **27.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:556; refs: 48a3abd5fbd74c8ca49d40137f9e8fe0
- **27.80s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:556; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 92578285b6564cb1a3a0f688472713b7
- **28.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:560; refs: 2ae0581b599f445e91d361ca60c04ec1
- **28.00s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 80cc56fa250a4a309488d1bf2e48adf7
- **28.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:564; refs: ff686b2c8e9d4991899310c6302f8e04
- **28.20s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:564; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 1ea854512342450dbeba9e6791881058
- **28.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:568; refs: 78d718cae72e44ad9d15837e131ca52a
- **28.40s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:568; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: eb7b135e38a149c4a50dbe248a7951ce
- **28.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:572; refs: 78c0c0f28aa7417dbe7d2540d4f2106b
- **28.60s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 1103ac1efcff4ef68c2cc34c1310b4eb
- **28.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:576; refs: f9cabeb740e945f6a7e345e104f1808e
- **28.80s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 8fefb324f40f4c789d6519fd2b2ea507
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: 370ac39d75714ca2abe6ee2d8a11266f
- **29.00s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: e3c367ec653a4ffe80b1adfcce42f43a
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: 0eb4c0f86c874d5e9e9ff962aeb79765
- **29.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:588; refs: 52660c5dd0ef4efcbdf13e33f74c066a
- **29.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:592; state="active"; refs: afd1347b39e74c9f8dd03dada9ddf220
- **29.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:592; repeated 2 times through 31.6s; refs: a5b1394300a44cb586d0576d70c7466c, 7019b47480e84256a2c7a9c50983eaa9
- **29.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:592; refs: 87b49938ddf245e0ab1820d045388174
- **29.60s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 4d726a63a379460b871bf3b856122d80
- **29.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:596; expected_effect="produce the documented effect of ArrowLeft"; repeated 3 times through 30.4s; refs: fb4c1bd5b8e44acc9ba8b057cdaf26d6, 5620e07c13414ebbbfc67f5680ca74a6, f15dc0a27685486a9a62b90d504d146a
- **29.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:596; refs: f748ec5449ea47f7b470de8873293b52
- **29.80s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:596; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: b57e4db744ff4687a1dbcc4537cb666f
- **30.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:600; refs: ab19bcd790ca4f24a89f755cdc2ac24a
- **30.00s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=65 (+58 provisional); obs=gga-1:blarglike:600; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: e6b4edc5a383456da02a9f4cb567eb0c
- **30.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:604; behavior="follow target:flower patch:begin run:entity:2623540d0d:flower patch:131"; action={"_behavior_expected_effect": "complete Begin the run by pressing any key; the current screen is the title screen and di; target_id="entity:2623540d0d:flower_patch:131"; visual=unclear; refs: c16373831c43457c94b81455b2df1510
- **30.20s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=181 (+58 provisional); obs=gga-1:blarglike:604; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: d4ed04a064344a47a9be37abc8c7ac89
- **30.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:608; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 8bde44c8c3a24e68a390883868056ea0
- **30.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:608; expected_effect="follow target:flower patch:begin run:entity:2623540d0d:flower patch:131"; refs: 950296af086b4200a67aa429cccd5d9a
- **30.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:608; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 32.2s; refs: a31b2f5472d741b1bc80b2e6ed52c9d4, 636e1fc35e45422cb22d4841d0c82066, 75132cb71d044a9db6f0e643c71f1145, +7 trace refs
- **30.40s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:608; refs: 9b862b7c6aa741bf9b27ddbbe5d595cd
- **30.40s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 6feed57ade77482692b55ed90a69612e
- **30.60s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: 37c1722178f44762bc0a7768eb1d96f6
- **30.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:612; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 9 times through 32.2s; refs: 0c290ce12df34f0f9dfc7ebe53944577, 9f2471a2944e4d82894f51b3b5f6b986, b019d21803a843bdb705e007f205b464, +6 trace refs
- **30.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:612; expected_effect="produce the documented effect of ArrowUp"; refs: 2911cbe96fc14bd89a562ee61c199a3e
- **30.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:612; refs: ce6768d44b814da5b5851d62868f9bf2
- **30.60s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=64 (+58 provisional); obs=gga-1:blarglike:612; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: ac1b958c053d4a0ba6753c9e2eb124ef
- **30.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:616; expected_effect="produce the documented effect of ArrowUp"; repeated 9 times through 32.4s; refs: 68d9180399274c88bfe9c25b4c6197e2, 29d85b0df350492f912b6e5f1382071e, 5da47efd20174758a11b32ba29ffee04, +6 trace refs
- **30.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:616; refs: 9424438707f9446eb1a25f4a0a0bf8b0
- **30.80s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 54f7cf98ab314f1293ea190e56e116f5
- **31.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:620; refs: a67d42a9538840c186a9a5e1aa49bd64
- **31.00s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=64 (+58 provisional); obs=gga-1:blarglike:620; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 46979f9fc1054e7287071eb443f8271d
- **31.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:624; refs: 17b37002fb214e61a496b119755d190a
- **31.20s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=180 (+58 provisional); obs=gga-1:blarglike:624; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 30ec9d1943804b498303e1de7fcb1647
- **31.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:628; refs: 5b27bb035a7d4bf0a96960b09648cdcf
- **31.40s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:628; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 92fba117ef2f4400a82dbe0022b85324
- **31.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:632; refs: ed91870d7ad94fa6a6a89daeac30d9c7
- **31.60s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=180 (+58 provisional); obs=gga-1:blarglike:632; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: f8a77643ed6649798573a5e2c595b2c0
- **31.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:636; refs: f2f888900f2e469190959dbe71fb572f
- **31.80s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:636; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: a29c2fd7aeb940ed81e773e0474723e1
- **32.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:640; refs: 0961d677de1442c7a13d9aea6bb46321
- **32.00s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=180 (+58 provisional); obs=gga-1:blarglike:640; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: bd7eca7090964a24a7c3e6cb663b6119
- **32.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:644; refs: 42910638410e4710af1c2496f1059cbc
- **32.20s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:644; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 9273fbeecdc148e1a0eaf5b943ca9dd7
- **32.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:648; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 54 times through 43.0s; refs: 5e452f5613364b4c9b85177f548ab75c, ec449dad9add4d279d1470bc7eb49beb, 93ee337808184f7aa2a7edc85c84abd9, +51 trace refs
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:648; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 37.2s; refs: c5afe67921e84bff99311b06db7fa0ed, d814ecc77b184b9bac2e185c1c07efbc, 1a3e0c252559421ca6377034db02a197, +22 trace refs
- **32.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:648; refs: 37769fb5c9e44493beb85f25ee2226f3
- **32.40s | G2** Spatial snapshot changed: player=entity:8d343e18ae:yellow_robot:1, identity=0.87, position=unknown, entities=180 (+58 provisional); obs=gga-1:blarglike:648; player_track_id="entity:8d343e18ae:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: fbd01352e50b48c4a44b4cc46b7d28a1
- **32.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e0ad22812595401bbe1f60ff333a553c
- **32.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:652; refs: dc07ed7a29eb4f2aaa210cb9e3edbf3b
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=58; refs: 70a4c784259e45dda01956ab47e4d725
- **32.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:656; expected_effect="produce the documented effect of ArrowDown"; repeated 13 times through 37.6s; refs: 521cfd94a4c34fc8b1ca51fedb108422, f876f9e98d6d45bfa3c3c5047de09f31, 4b951fe519b64963816b30d6dc2c690b, +10 trace refs
- **32.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:656; refs: 5b1315e641e94acc90c9b57a631b4cd7
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=180 (+58 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=180; refs: 4d55b166c9364e9d89a928e10b773db4
- **33.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:660; refs: 4e6292b0916e4b45981918e65100d9e1
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=58; refs: a113d084c9624fbd8b2bd378b673bd7a
- **33.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:664; refs: d54d2921e46b4f30b1f19bf893bb1e8b
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=180 (+58 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=180; refs: a1b901172ed24e0e8a4bc74136110561
- **33.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:668; refs: 6f98959a57a642d0bcf151cf9684e595
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=58; refs: 5ea6b48cb5a94983b3cb895b251a329a
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: ad169b8af7b646ce962f910be0879daa
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: bc70c7b3523942d3be6a35cf8de4ac37
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 65c25a345f4b4af5abe548e9f1f52ca5
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: e7705c4a8e5e4d7da6b57796cc69ae3e
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8872656eb11a4201ab97a265eeeb498a
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 08b08bb5b4f74789b6917db5330de10e
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 01f163870e294f1288a508fddbe9cfcf
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9d66310407204ca5a5faa5c70501c87d
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3357852e161e4acd84f76951a9ef9869
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: bf06a3a90b054b7f9eeb0d30e13a4746
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5af0d1c6e0de4a93afff75d8a12cb464
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9cd50139fcc94fc1b7b68dfad234cad1
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 33a7169fad6742cd92c79380d4376d72
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: ac8334453d124581870aef1ecb2fe2ea
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: b3d3ad877b4b473f80d2d1c9615373d7
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 29cda89762dc41c6b285325505959620
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: f8650e718d13480ab23d1a4fcbf6df23
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 188f22888b6f4208aaa0e6d1528821e6
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9ab4f7f6184247888b7c09bc92970030
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 16bf5df6ac22400fb116002572d43cf5
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9aeb990886d94fedab1cbc06e7649d1d
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 313a1045cc9a44ecba18025728d9b7da
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 54555f3924bc4e9a963bb1ba3ee70069
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6ee709ef63d9469b9803e7095e486e69
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 379347ba12fe451087cf61b09449107f
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: a0a2b0ee8b6e425c83c7877ceb8199b4
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 19a2830e97ff4bc7898cbf9f6a7a28b7
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5b4e19b8648f49e190b8cdd808029326
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 40f45de025484fbc99dd26acf8f7a58b
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6d3a09d12e104b9dab6662355ac3b704
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: b99fd69fc0fa4ec591b4ff4dbad02e02
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: bfbbfbefd1e04e5597432d2facae9ade
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9ab63d2867f34437ba0b0d13af941131
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: bc0c9a3a1ae14f65af493927e2d25f4f
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 23fb8fea1ef143abad68e8ada1a004b2
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 88aefef6b9524f5aa5b447fb49abe546
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0f1f90fbe2414557aade667015929d99
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 15f2de4ac3404a4f972e2bc3237574d5
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: b1a6c6bb1d2441e885e85aa187cfd009
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8edd6cb83016456899d1491064b813da
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3b556239248d40358776eacd775aa00d
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8da6f4ffc59842eb935b6f305ce52500
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 705dbbe6e7534bac818e6e30abf5478f
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: e6163519686f4410aee0a80ddd521b8b
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9e6357a818f44d3e8710e3333d06e248
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 394139b7181a4473875200dda7aeacd2
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: cbde5f3b700343eb91d73aa3f1a61877
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6adf7a5d0db84932be3856c7fc4b99a3
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: c4c8e4ffa1d945dca2eb5fd2c0a02fa9
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4b703cad39c2489c82be105de76dd033
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: bd27bb6848ff46148b62ee132edddcc3
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: c149fc4b02c541f4b0edd1bd72d40dcd
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4f5126a74d5f461fba46b5ee545af683
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 959490e2071742c3b3d1cf473571ae0a
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1f89aa1c885045c290280a9cd96040a0
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: eac6e9b3ef9c444fab3c4581531b2c4a
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: a40f2a0419b84d8a8340ed40a4d51202
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: e939b461f2864b7d8f424181f855c082
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: a4032adbaede4ccc90ffed4147a603f4
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: d8eef153c7024c1ebe5b16823edaf591
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 47d8ca38603f4456800a155c0a9b1e54
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 28da72cbb7d04024ab8745bae9044d05
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 232038d24a044ecea278080a128d7bf3
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: cd9c24b6173b4080affd85a131ffd305
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6f4e999bd8e44992b1167c3381e394de
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: df7022756e1943f48dda44db20995ff0
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: b447004562234beb8fe4ba314e0dfb68
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3915c5d79fd84b2683db3bf035524fb8
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6c9a7cec23a64c5b9eb405f695e731a9
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 549591f151ab4be192c24e1b135bdb4e
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: a146ec8d7581400d8f906b97e366b1da
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: e38abce5233d4b239edd02324663ce04
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 031e85295a6c43bc9ec8ff8fe393c812
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2c6b016143244b24b8cf284d4d9d4ed7
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: e768af30d1ee472db1b0d129b0875ba0
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1d39a1e99f1047feb728f2373edc7521
- **33.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:672; refs: a0aad890e15a4c51a8710a582c3484fd
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=180 (+58 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=180; refs: 9525b7fc72df4d8aa96374a0dc4c9f66
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: f13a8e245f8844d8b9a09ebf3cc52da2
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1ef8a2354cde4fba85dec8f37c0da7d9
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: b1b1c900422f498c868aafca11ffe047
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 36b50eb3d2b04114a9a4927a2286dc5c
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4ff6bda24c3c4170a165323e3ce909ae
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 243691cfaa83440a83da6b887d378528
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: d09c1431fc304b2fa9c36f668df06906
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: b71183e5607f49a7adf84e335488dbd5
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: c7e04c8713804a558e216cc794a5e37e
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2a917037d4b8477db6c71151baeeffbe
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1f84fa20a60e464983af4e1696a2bb5b
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: bf43aee4d0854e6abe26c136b41a30f2
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8ceeff8d68914b2aacfeaeb0798c7b1f
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 01c6284f30314777ae49acae98995a14
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5a2a9d68da094435824b05bc377fa974
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5f578acc286f4059a99453ceb264aab4
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: b0779039750844eba08466866b8fd98f
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 05ab737b0f7e4ffb8d6dbd44a91ec88b
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 49751c0aeca24408834b0d5b03df7f0b
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 25e2f35e99ac4c1399a71e13905a8994
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 13c93ac954bb4136ab985a4b7f59392c
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1de0fcac88174c05920953916e799c35
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 963d9d6907414a88ae1a6e9b3492284d
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: d40e1b5f4abc47159b2b6c0861e81bfd
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 93e567a81b554df98f1b4ec1426ea336
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 37d8ac52f2d542bcb6db765adb00598e
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: e02f538745fb41928a6f5b4c048a09d9
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: f19e5fccf7714473ba50af0972397d2e
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7aa18a0b091648cc843d13de2db5b8ec
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8ad684128f2145f8a7218de530a3101b
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 25224f1287d0406abd71eb5993f06308
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 878b5c8a01094d2da109da7cf4ce4476
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: effeda94e1d64a8da2b7f4c162fe3f69
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3a83db40b20c4c688d58ad798ac08a73
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5cd0f926fbf7462aa3d0a9031877d1f8
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9cd9c84c394147a8abaf15dd966bb40a
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 653ad429883c4af38340851879949691
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8122e4ffa7da46ccacf1b94e31ad9764
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1a363c260ef545d2ac061a878b29f8d5
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3a1332c10952493cbfc4399e4b5dacb5
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: f5c3eaba23684ead8e7aba9694f2cc30
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: f3c9c16c8a344df6b1e1c98504c6d857
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 20340793b35a472896fe0b67ced151a7
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 331f6d0e85c9420fb881901924a8f3d3
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 81de4d5e3f7742bb82e501ba19ce8042
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: b69848c1dbe141e9b77545adc13be197
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0fbbf49d44104a57b00a4a6ac85958b8
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: d430f23122244173a8f6eca01fbbcb9c
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: ecbc9e01fb1c4101b4442d1dd03cba18
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: e30f2b24c4534598bfb8f5c927e70f70
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: 34813814fadb408dbc6540a46b0dcec0
- **33.60s | G2** Entity state changed: resource appeared; state="appeared"; refs: e9d38951ccda48179cb2c827b221875b
- **33.60s | G2** Entity state changed: threat appeared; state="appeared"; refs: 70b082b7c8b24486af429461b60cfe39
- **33.60s | G2** Entity state changed: threat appeared; state="appeared"; refs: 2e4ddf26a3044bb997ca51c549797c0e
- **33.60s | G2** Entity state changed: threat appeared; state="appeared"; refs: 164f4161a2e5474c8aef3dac78ff644b
- **33.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:676; refs: 77e3ef858dbe4e8e89003ef6eced551d
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=58; refs: a48f9cd3260c4531a8d508dfca539682
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+58 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 10154c449b794cd095feefe3f0e4107d
- **34.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:680; refs: 5abd9a692a5644a1881a694a39e7a605
- **34.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:684; refs: 36a7a1d42ec54b56aac61f8658ab93df
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=58; refs: ee74207a587d4ea1af18d6dcc3922287
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=182 (+58 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=182; refs: 4b2cdad7a96149adb2ca72bfaa4ae8d6
- **34.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:688; refs: 1e345f77ad604a248523e837c224fe78
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=184 (+58 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=184; refs: 5779ad30b3ff4d3484e6663409c71bf0
- **34.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:692; refs: b2bd79d47c154da7b0e89f71e6bff861
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=184 (+58 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=184; refs: 3f64a9c682594dcda8e41cc65c145bc6
- **35.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:696; refs: 6f9d9b480c9c44a5b3aa4fc665ed64b9
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=183 (+58 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=183; refs: 6907d17deef449a5b7e6bc724ed3ee09
- **35.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:700; refs: 0637ad6553744c3b924393ce4a52561c
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=184 (+58 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=184; refs: 285841778bf042c8a66719476a945751
- **35.37s | G2** Entity state changed: player appeared; state="appeared"; refs: 95fdb3feb88040e49fdccdc4dfeda849
- **35.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:704; refs: fd5d4a8fe18640fc91b59ab30408e95b
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=183 (+58 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=183; refs: d6e34963c9cb4c7d98b5b85c448d9bfb
- **35.60s | G2** Entity state changed: player missing; state="missing"; refs: dc6eac6ffa544a349ca1be50743f14b3
- **35.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:708; refs: a4b822745d744d9b9f6e6dfde0a0a342
- **35.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:712; refs: 0de5444210544f93b6bfb9dc3bb381bf
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=58; refs: 6a761f4e604543148dbacc9faa41242e
- **35.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:716; refs: cbb30a0f67f34990af93be4b6c0c00a5
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=181 (+54 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=181; refs: c0e2262e67ad4b6b9bfccfaa42c54c69
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=173 (+55 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=173; refs: 04d7d26702c147f58a7abc94e258cc92
- **36.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:720; refs: 7e500412c103467ebfadf1103376b980
- **36.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:724; refs: 6a7dbd8d87c64cbcb79914d428082746
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=55 (+55 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=55; refs: ff77aa60f5184378bd7a6285c0a07803
- **36.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:728; refs: 30759ec200b24e929a2edc0dd3f16aca
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=175 (+54 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=175; refs: 22381e23ebd343a886f14ce25e5c48ce
- **36.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:732; refs: 49e6a631dc004910ab8d6c1a6676dd7a
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=54 (+55 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=54; refs: 71c565a685794837a787f08505a3d085
- **36.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:736; refs: efff935b585f4f49822e780c2b0fcf2d
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=174 (+55 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=174; refs: a0ddbdb6efa84dadbd1b8f7a6fd5dca7
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=58; refs: 57a8f1a46f8e4f22b4fb468c333cfa9b
- **37.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:740; refs: 3cd7f517270e4805bd885897d2ab76cb
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+55 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f9147be2d5884abdbf0c038ff5fddd79
- **37.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:748; state="success"; refs: 992e84f0216043989dee092740b618f3
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:748; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 8cd5c66c5d2541b3a434bcd71a9f3060
- **37.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:744; refs: 906d821aae394bb7b14f38e06fd481f1
- **37.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:748; refs: e74841e30e214f42bb141c91d153e596
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=55 (+55 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=55; refs: 8f53623df35d4fb3aa5a2f254257a931
- **37.55s | G2** Entity state changed: player reacquired; state="reacquired"; refs: c3a426f13de347b0938e05ff1e67626c
- **37.60s | G2** Lifecycle success; obs=gga-1:blarglike:752; state="success"; refs: 03a1e58a91d6470aa78331414205e099
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:752; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 112 times through 59.8s; refs: 442aa00ea7cb4f199beb3febe134042f, 549e8b27625849978bd9237243c9796f, b46be81bb424420c9f59511ff01a2378, +109 trace refs
- **37.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:752; refs: 9574cea5c56d48c8bc481282d46489d5
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=55 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=55; refs: 4b323e00ddc844bd80fbea9082900c05
- **37.80s | G2** Lifecycle success; obs=gga-1:blarglike:756; state="success"; refs: 70d3cbae3bf641da9bd5b089cb589adc
- **37.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:756; refs: c673f45a12a948ccb70f56ddbd2578b3
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5f621d6f09a343d7ab308cb348bdc50d
- **38.00s | G2** Lifecycle success; obs=gga-1:blarglike:760; state="success"; refs: cc36326627a348768a1bde3d1c2cb9cf
- **38.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:760; refs: b961e746be1d46358c3487c442f2b8a6
- **38.20s | G2** Lifecycle success; obs=gga-1:blarglike:764; state="success"; refs: d9ff170bf3f34d0aadbd6eceebcd967e
- **38.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:764; refs: 7febbd2e6638452d939f1e9d90c75291
- **38.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:768; expected_effect="produce the documented effect of ArrowDown"; repeated 7 times through 43.2s; refs: 4de9a10d8e4f494f817edb774404db22, 79752cbc30a847b6a018bbf87e967403, 5e3ab1274eeb4d7da4213a5b2d5c54e2, +4 trace refs
- **38.40s | G2** Lifecycle success; obs=gga-1:blarglike:768; state="success"; refs: 0388d4f0cd344c749400b4c71574f511
- **38.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:768; refs: 876d2069bc3a40c88a1b6ab81b382afb
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; refs: 7a231e683fd74555b28cfb176d85ddd1
- **38.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:772; refs: cac4f451f3844aa5aafb5813536c8c42
- **38.65s | G2** Entity state changed: player missing; state="missing"; refs: ef4f73af086241aaab42937d17598c1b
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: 2a51163beafb493fb0facf1e08fadd2d
- **38.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:776; refs: 6f2b7d1a8c414c59846986639ca7d162
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; refs: d138190aca734dfaba9bcc9fdc0150e7
- **39.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:780; refs: 2bbd6d242d034c1ebdada74a6dcc7378
- **39.20s | G2** Lifecycle success; obs=gga-1:blarglike:784; state="success"; refs: 445dabd50774468792828f6cb6661cd8
- **39.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:784; refs: 9ee8c36b63fd40d5bd94463a4ba284bc
- **39.40s | G2** Lifecycle success; obs=gga-1:blarglike:788; state="success"; refs: 5f5a68e1736e42ff973954af7656944c
- **39.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:788; refs: 4afbb0cd86d149e391fad4f38892a4cd
- **39.60s | G2** Lifecycle success; obs=gga-1:blarglike:792; state="success"; refs: aeebd2984f4749fa84ea5b9846355a49
- **39.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:792; refs: 205d02150a444b9bb7756e729fe37a26
- **39.73s | G2** Entity state changed: player reacquired; state="reacquired"; refs: df3d96453e974aee8f66cd73f4c3b385
- **39.80s | G2** Lifecycle success; obs=gga-1:blarglike:796; state="success"; refs: 871d16fa7b4b471b9170054ba240400b
- **39.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:796; refs: 63a2299e69f64df3b47eb14fdc97f86d
- **40.00s | G2** Lifecycle success; obs=gga-1:blarglike:800; state="success"; refs: 174bb1b517e44f73861cceb2ddc4376e
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: f3184abf68f248ab9867d68cb15baa3d
- **40.20s | G2** Lifecycle success; obs=gga-1:blarglike:804; state="success"; refs: fceb28c7eca34a25a08105ecd3e7dc63
- **40.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:804; refs: 22778ba8c07e42c09b08b0dda9d2adfc
- **40.30s | G2** Entity state changed: resource moved; state="moved"; refs: b9b8646ba4e74c1e819a2ef61574ff2d
- **40.30s | G2** Entity state changed: resource moved; state="moved"; refs: 05eb525d6026418e81e3fa82c9e415a0
- **40.30s | G2** Entity state changed: resource moved; state="moved"; refs: 52f5f6f9f5ec447ab30949deb7b6a06a
- **40.30s | G2** Entity state changed: resource moved; state="moved"; refs: a36c804cc39741ef9c11ccd44bfc013e
- **40.30s | G2** Entity state changed: resource moved; state="moved"; refs: 2e19f29064384657b222ec83abdbffa7
- **40.30s | G2** Entity state changed: resource appeared; state="appeared"; refs: 382452cb78794e47956264d20c243dec
- **40.30s | G2** Entity state changed: resource appeared; state="appeared"; refs: d51d07cfe15d4b20830aeb65dd451150
- **40.30s | G2** Entity state changed: resource appeared; state="appeared"; refs: 48343f6910d14810b0afa153f6a03443
- **40.30s | G2** Entity state changed: resource appeared; state="appeared"; refs: dc6d130aeb9d4876ba6b2c39a299a26d
- **40.30s | G2** Entity state changed: resource missing; state="missing"; refs: 8e240ba7901f490bb00c46522d71c958
- **40.30s | G2** Entity state changed: resource missing; state="missing"; refs: d06d25c044f3440da70a4c4b3c61bf26
- **40.30s | G2** Entity state changed: resource missing; state="missing"; refs: 7ee60166323b45a0a51caedd265d06be
- **40.30s | G2** Entity state changed: resource missing; state="missing"; refs: cfb41c3f45e1492ba49c7f0ce766da50
- **40.40s | G2** Lifecycle success; obs=gga-1:blarglike:808; state="success"; refs: 422dd9c7f1104e97a53043b6f5a53429
- **40.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:808; refs: f43394eaa9f4427289f77b6b166605c4
- **40.57s | G2** Entity state changed: threat appeared; state="appeared"; refs: 4108f80256244925ae4f392ba7c3eabe
- **40.57s | G2** Entity state changed: threat moved; state="moved"; refs: a21f0364aebf44ec8685a7c1f78ec5c8
- **40.57s | G2** Entity state changed: threat moved; state="moved"; refs: afee8aa5f6734d3a83f9c92725423e06
- **40.57s | G2** Entity state changed: threat missing; state="missing"; refs: 4801d316cd9545d88d1db1f1216c902e
- **40.60s | G2** Lifecycle success; obs=gga-1:blarglike:812; state="success"; refs: 1ff544c74ab64d4888fc05a7cf2b2c3b
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: a36536aa6d08467dbc83349ce7556944
- **40.80s | G2** Lifecycle success; obs=gga-1:blarglike:816; state="success"; refs: 33ffecc3e75c4b7896104f58766f69aa
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: d88ad56531254bc485be7ca6c139899d
- **41.00s | G2** Lifecycle success; obs=gga-1:blarglike:820; state="success"; refs: 5936eaa4df344f7780484b8f53302bfc
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: 4eada204b28342fdb9202d6fbedde7c5
- **41.20s | G2** Lifecycle success; obs=gga-1:blarglike:824; state="success"; refs: 036f6697666b49b3a750a8ec322c6b0b
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: d75a2d991ce94afcad581719550a102d
- **41.40s | G2** Lifecycle success; obs=gga-1:blarglike:828; state="success"; refs: 40e5aa3b30194171b169427e96e0c972
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: 00673acc2719424b99c9fd71d6e12460
- **41.40s | G2** Entity state changed: threat moved; state="moved"; refs: a8a5394a83654d7f9185590892fa43c6
- **41.40s | G2** Entity state changed: threat moved; state="moved"; refs: 41bd36bae22d47e29cf45a6ef3948084
- **41.40s | G2** Entity state changed: threat moved; state="moved"; refs: f2513bf41f3a40c28bd14e2ea71bbb52
- **41.60s | G2** Lifecycle success; obs=gga-1:blarglike:832; state="success"; refs: 61538e5711654a0288d2588cc087c62f
- **41.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:832; refs: 290f68ab520d45ccb5090c5798478b42
- **41.68s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 08634c29ff7444a38981dea478d98c25
- **41.68s | G2** Entity state changed: resource appeared; state="appeared"; refs: 89cb76a47b224865b1bcf6378bf610d3
- **41.68s | G2** Entity state changed: resource appeared; state="appeared"; refs: ff00701541424ccca6ccb115c1721dcf
- **41.68s | G2** Entity state changed: resource missing; state="missing"; refs: 2794321c50e04db0807ebabef5d4358e
- **41.68s | G2** Entity state changed: resource missing; state="missing"; refs: ff58d15170ed42d88abd135cc9007949
- **41.68s | G2** Entity state changed: resource missing; state="missing"; refs: ff0c1431a11342e58ee83e8ba24b165b
- **41.80s | G2** Lifecycle success; obs=gga-1:blarglike:836; state="success"; refs: ad276f41bf2741228a38f8e3b34aa675
- **41.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:836; refs: 1d19e99693e04fa6906e0a5699d1c4bf
- **42.00s | G2** Lifecycle success; obs=gga-1:blarglike:840; state="success"; refs: 01b45cc0b6d649188f6bf5a8b342602c
- **42.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:840; refs: 411fb5b7b5704474ac5696b791f07c44
- **42.20s | G2** Lifecycle success; obs=gga-1:blarglike:844; state="success"; refs: 300e6d32cfa34b9bbd9a089a42904051
- **42.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:844; refs: 0cf42093ab024046a27ad9ed9bf55a66
- **42.21s | G2** Entity state changed: resource appeared; state="appeared"; refs: cc0d6ae9788b4965816a145b2271ce88
- **42.22s | G2** Entity state changed: resource missing; state="missing"; refs: c171364e00c64fa488ad5029f529778d
- **42.40s | G2** Lifecycle success; obs=gga-1:blarglike:848; state="success"; refs: 4351166f43fb47c3af25f8e7bb13618d
- **42.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:848; refs: 1ac5fa52d24e4fc9929061488a349b6b
- **42.48s | G2** Entity state changed: threat moved; state="moved"; refs: 22ef08994c374cb3b98bc010a40ed674
- **42.48s | G2** Entity state changed: threat appeared; state="appeared"; refs: dad1597b5ce7494ea73f23f95698b52f
- **42.48s | G2** Entity state changed: threat moved; state="moved"; refs: 50ae91b5aaec4d5ab43fb8f10886fa24
- **42.48s | G2** Entity state changed: threat missing; state="missing"; refs: 01e11e6b6ee34f63af24feaad5d9e161
- **42.60s | G2** Lifecycle success; obs=gga-1:blarglike:852; state="success"; refs: 000897530025411080d7053f0923a71d
- **42.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:852; refs: 8ce212a153b74ea0976fde12d56b6140
- **42.80s | G2** Lifecycle success; obs=gga-1:blarglike:856; state="success"; refs: 32e7f47f04db483b8308e0e949c0fc25
- **42.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:856; refs: 3c44474624c24812989fdd0ff4073ccf
- **43.00s | G2** Lifecycle success; obs=gga-1:blarglike:860; state="success"; refs: 2e837d2d46254acd9b4c1856b0b9cfd2
- **43.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:860; refs: f843d23fe12b4d87a7964d0a162907ab
- **43.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:864; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 43.8s; refs: 131e46ce846f4064896c33a72382395f, 956f1524d24e44548cfa71ceb3d85c27, 41988f205add4272beaf911211af1760, +1 trace refs
- **43.20s | G2** Lifecycle success; obs=gga-1:blarglike:864; state="success"; refs: 60c28e9dba5045ed8e522a7a59be41c5
- **43.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:864; refs: 73cb0327f16849598362ede925be3485
- **43.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 928a9753cbe44c72a7377d09e0afa3e0
- **43.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: cf0a0c437ae54d879af5ff01d88a05a7
- **43.32s | G2** Entity state changed: resource missing; state="missing"; refs: 85b4422ab8a946bc8e47e460ec0e3673
- **43.32s | G2** Entity state changed: resource missing; state="missing"; refs: e5935dd405d248c482c32f6d0097f1ba
- **43.40s | G2** Lifecycle success; obs=gga-1:blarglike:868; state="success"; refs: 2c09e479c0454e8aa31ef23b2c61691a
- **43.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:868; refs: 796890ac2b714c149d2c8c926d27e057
- **43.57s | G2** Entity state changed: threat moved; state="moved"; refs: f70f64d39eac444f9d112b211b960ac9
- **43.57s | G2** Entity state changed: threat moved; state="moved"; refs: 60637e8b00da49c782aeedc65a0af21f
- **43.57s | G2** Entity state changed: threat moved; state="moved"; refs: fa594b31708e4ddab4af58d2920e0535
- **43.60s | G2** Lifecycle success; obs=gga-1:blarglike:872; state="success"; refs: 6ae232f38c724c2c8b9099e8950146cb
- **43.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:872; refs: ad956449e0bf4f5b879c2eb72b6f76c2
- **43.80s | G2** Lifecycle success; obs=gga-1:blarglike:876; state="success"; refs: 130259a02342471b8f9822946dc20bbb
- **43.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:876; refs: 5f36059be8de4798b48af954541007f0
- **43.86s | G2** Entity state changed: resource moved; state="moved"; refs: d6d9ec24aee54b7781aa25879856beb0
- **43.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: 57ee5fdb2e784ac8ab11750109359e53
- **43.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: fcba9d7fe260429fb4c5d262ec63d756
- **43.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: 32de91b8e82a44ba943dee7190187124
- **43.86s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 5b084d9acaaf47e5a4ee312394480f69
- **43.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8518fbf6710941b7b1b2cbb497fb5d51
- **43.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1912b07d7ec14708b5a5cb5ed7a92c85
- **43.86s | G2** Entity state changed: resource moved; state="moved"; refs: d40f28b5483c468b9433fb2f1c1d23b8
- **43.86s | G2** Entity state changed: resource moved; state="moved"; refs: 3ae0362abbcf41fbb1b8256bb8bd1711
- **43.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: 676b735e5c72417b83d6b1eb1df57c17
- **43.86s | G2** Entity state changed: resource missing; state="missing"; refs: 3b3a8357311848208e83f25d4eed4a07
- **43.86s | G2** Entity state changed: resource missing; state="missing"; refs: 4bd0d7ff679f44ddae26d1f32d7ee577
- **43.86s | G2** Entity state changed: resource missing; state="missing"; refs: 7782d3228b97431b9b6dcf22de514a25
- **43.86s | G2** Entity state changed: resource missing; state="missing"; refs: ac949eb6d19b46be8a209cac2da71536
- **43.86s | G2** Entity state changed: resource missing; state="missing"; refs: 7182d902582c48639a4e3e3a8aa43772
- **43.86s | G2** Entity state changed: resource missing; state="missing"; refs: e718423a7b5b431d8dafd7195fc020a7
- **43.86s | G2** Entity state changed: resource missing; state="missing"; refs: 031a0ff8291342f18bb8fb47df54041a
- **44.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:880; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 44.6s; refs: 5a9fa9bf26a5441cb19e926860ae1fba, b8da210214f34e96998bed8cb62fd73b, 08130b707ef343f78e0405f2884bdb3e, +1 trace refs
- **44.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:880; expected_effect="produce the documented effect of ArrowRight"; refs: 417506430606490d87701bf7fe44fd4f
- **44.00s | G2** Lifecycle success; obs=gga-1:blarglike:880; state="success"; refs: 30ae4d19aebd4c86afda06e301cbd27d
- **44.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:880; refs: 775d011275554fe894054da29cd47dfd
- **44.20s | G2** Lifecycle success; obs=gga-1:blarglike:884; state="success"; refs: 8406dd8ec0a4422988ddb03d79b6e4de
- **44.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:884; refs: b443d43df0584addbeb268f431b52287
- **44.40s | G2** Lifecycle success; obs=gga-1:blarglike:888; state="success"; refs: fe547b8847f644b99e54f17b5fbc2369
- **44.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:888; refs: 6d7d936a2e264842a230edd51c41fab5
- **44.41s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e4cb7f8c6bf645c995c78b12f6da3f3f
- **44.41s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: ab21276f05eb4eecb0fbed77ea85d7aa
- **44.41s | G2** Entity state changed: resource missing; state="missing"; refs: 5354d088a94e4a6186862b5e8b2a2de1
- **44.41s | G2** Entity state changed: resource missing; state="missing"; refs: d98ab77151f34e9eb0b06e1b896edf4d
- **44.60s | G2** Lifecycle success; obs=gga-1:blarglike:892; state="success"; refs: 8ab4fbb28bf6424f909da02cc8d99962
- **44.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:892; refs: 880bc1b3348647c58aea26fa4a9abc86
- **44.67s | G2** Entity state changed: threat moved; state="moved"; refs: 96baa096bbbf49e380a1b85664e3c06c
- **44.67s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 28cbac8fa42d4b4a9d2604449a04cb8f
- **44.67s | G2** Entity state changed: threat moved; state="moved"; refs: c1fafd813c624c9889bc93c13936cffd
- **44.67s | G2** Entity state changed: threat missing; state="missing"; refs: ed9e11841dd34ca49fc49b744fb1a798
- **44.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:896; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 46.2s; refs: bf0caf50d5c349a3a6dccfefb34587b5, 018700eb03b940df81ada6af30373a9a, e483e4ee7de042cea6a655282d8675ae, +5 trace refs
- **44.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:896; expected_effect="produce the documented effect of ArrowDown"; refs: 2c9174969981487cb5cac001ba6895bd
- **44.80s | G2** Lifecycle success; obs=gga-1:blarglike:896; state="success"; refs: 32b59903cffc44969decc613139a1015
- **44.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:896; refs: badc10f5f1844e098094c5d0367c1354
- **44.96s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 1f52464a3c584bc080c3cbfc688bc4fe
- **44.96s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a773f040b4bd41e6ae3d630ed64522b1
- **44.96s | G2** Entity state changed: resource moved; state="moved"; refs: 5e2c303408224808beadd6fc5fe7f7a2
- **44.96s | G2** Entity state changed: resource moved; state="moved"; refs: edf3be7f4d3f4b36ad6977dcfc01946d
- **44.96s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0d4ae4f067b6498bb4c10db5fa9a780f
- **44.96s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 38ee3d74e36d4b9e89b7557a6f01dc34
- **44.96s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: eb981ed4f43d427a8e0a0e1c786e9898
- **44.96s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: b58ca0ec074f45599c9197d2473087d2
- **44.96s | G2** Entity state changed: resource moved; state="moved"; refs: 318ecdae13f0456f8ad6de2887bbece2
- **44.96s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: ca432feb2e284c728a35fe70aa3068a3
- **44.96s | G2** Entity state changed: resource missing; state="missing"; refs: ada50dcad2014ecba627312974f6e1cb
- **44.96s | G2** Entity state changed: resource missing; state="missing"; refs: 95fd782682ea49f9aac59c03f7f49bc7
- **44.96s | G2** Entity state changed: resource missing; state="missing"; refs: cc30ad13ce814db28e86a2df838f181c
- **44.96s | G2** Entity state changed: resource missing; state="missing"; refs: f60d653b5c9d495bba1a44be93211cb4
- **44.96s | G2** Entity state changed: resource missing; state="missing"; refs: 0786df22eb264145aafede9d2507c2c9
- **44.96s | G2** Entity state changed: resource missing; state="missing"; refs: eecf587d40c1492cab0ac9eae677a2fc
- **44.96s | G2** Entity state changed: resource missing; state="missing"; refs: 6272b746817d4d56b61bc1b956417f44
- **45.00s | G2** Lifecycle success; obs=gga-1:blarglike:900; state="success"; refs: 595e3d562c2f42beb04f032ce90d63f5
- **45.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:900; refs: d9c60973c10b40a5aad424457cb9a09f
- **45.20s | G2** Lifecycle success; obs=gga-1:blarglike:904; state="success"; refs: d868da1019d546689114d0c8c97e96e8
- **45.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:904; refs: e75d03960b48418189ea22428e1baaad
- **45.40s | G2** Lifecycle success; obs=gga-1:blarglike:908; state="success"; refs: 6270e85e22864667a4ec11c294f41eef
- **45.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:908; refs: 610d1480923c4531acc2805df7fcea7a
- **45.50s | G2** Entity state changed: threat moved; state="moved"; refs: 5cae8c6906694a949f24901e461159b7
- **45.50s | G2** Entity state changed: threat moved; state="moved"; refs: 394ec0acca464ca490292da722cc28be
- **45.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:912; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 46.4s; refs: 2d4da1838d5c49bf8457c52085bcb0f5, 6bb08659e5924ae9a2bc73e71a165708
- **45.60s | G2** Lifecycle success; obs=gga-1:blarglike:912; state="success"; refs: 10d4a268fc3d400cb583630203fff097
- **45.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:912; refs: 8167918e1710476eb3ad2795c52ec0ba
- **45.80s | G2** Lifecycle success; obs=gga-1:blarglike:916; state="success"; refs: 2c0fcfde637c413fb86ef521d102d5be
- **45.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:916; refs: b06d95b066264b88be73b6ff3d57d66e
- **45.81s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6ccfc2dae7744da386ac0f256bf79733
- **45.81s | G2** Entity state changed: resource moved; state="moved"; refs: da99ea71253245fd8efa66011d2f8b5c
- **45.81s | G2** Entity state changed: resource moved; state="moved"; refs: aeee71ffc54546bf9570ccd225a5b70c
- **45.81s | G2** Entity state changed: resource missing; state="missing"; refs: d1e190a43d084ece8502bc6de3f17d88
- **46.00s | G2** Lifecycle success; obs=gga-1:blarglike:920; state="success"; refs: ea6c885ee01d488bbd661c29fce77b35
- **46.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:920; refs: 34aa05a9964248789bddf6165d940099
- **46.08s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 601c74bb60c34734a9b3d20a489ddd60
- **46.08s | G2** Entity state changed: threat moved; state="moved"; refs: 04b73c422ee14dbcb82a4649e6446025
- **46.08s | G2** Entity state changed: threat moved; state="moved"; refs: 1aa06ff5e341432ca1e752ea2d0d93ad
- **46.08s | G2** Entity state changed: threat missing; state="missing"; refs: dc99467e1a3845d387492b6062b7c8fc
- **46.10s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7e7f6e717c3a4e93b422c5dd2474b27a
- **46.10s | G2** Entity state changed: resource moved; state="moved"; refs: fcb8c1b02f4c4112a5b87511b861682f
- **46.10s | G2** Entity state changed: resource missing; state="missing"; refs: d7554f060a11452a8e931862343b74a2
- **46.20s | G2** Lifecycle success; obs=gga-1:blarglike:924; state="success"; refs: 3f0fdf05bdc9401fbded0f34fbc0a2f3
- **46.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:924; refs: 79bb4eee531a479ba09998c4af6ae62a
- **46.35s | G2** Entity state changed: threat moved; state="moved"; refs: da77ceeabe414310ac509de5baf97d65
- **46.35s | G2** Entity state changed: threat moved; state="moved"; refs: 69f553cc87004ba182ca032d1b8bf11e
- **46.35s | G2** Entity state changed: threat moved; state="moved"; refs: 1631dd71b4d446648f30fd896fe9309f
- **46.37s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 611dd18f94d44daea15f5ff8a04c4ca5
- **46.37s | G2** Entity state changed: resource appeared; state="appeared"; refs: bf5ed67f1eae480ba0f3d784ff18b453
- **46.37s | G2** Entity state changed: resource missing; state="missing"; refs: 0723326f17ed47e383c1c304fab9bbe4
- **46.37s | G2** Entity state changed: resource missing; state="missing"; refs: 8b04e383d3d44f9ba2b35d57ad749fdf
- **46.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:928; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 47.8s; refs: 53915a79a13a4222ba2e8582643fdde9, 2084375c8bff4bd7b6c438f620c63065, 6097ff8a0ff4493a8434ced2605feeda, +5 trace refs
- **46.40s | G2** Lifecycle success; obs=gga-1:blarglike:928; state="success"; refs: e6934ae01cf249d793c45d1c678dcb76
- **46.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:928; refs: 7534c998c4454fa09c0e54e7bbdb54a1
- **46.60s | G2** Lifecycle success; obs=gga-1:blarglike:932; state="success"; refs: 62830879516445b3a97fa8c9f02df4bb
- **46.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:932; refs: 897fe1e68297478aa90fcfa634cef7d3
- **46.64s | G2** Entity state changed: threat moved; state="moved"; refs: 5a27902423f0459f90d730b49594bef3
- **46.64s | G2** Entity state changed: threat moved; state="moved"; refs: db6228c1ecfe48aba38eda05fa46d6e7
- **46.64s | G2** Entity state changed: threat moved; state="moved"; refs: 892c351f04784e2ebb0efb7d55e1ec5a
- **46.80s | G2** Lifecycle success; obs=gga-1:blarglike:936; state="success"; refs: 70abfee297d24529a3f404e60cedfec8
- **46.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:936; refs: b7346940df7e4e6e8e82933242fa22c1
- **46.92s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7e019ac545644444a3ed1bdc67c30131
- **46.92s | G2** Entity state changed: resource missing; state="missing"; refs: 7f041d12e2f34b74895ce8c1a25c5649
- **47.00s | G2** Lifecycle success; obs=gga-1:blarglike:940; state="success"; refs: 245cb059c59c4bf6b4392a34691ad95d
- **47.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:940; refs: 85221a7ae0054400a50ea51bb72da08a
- **47.18s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: fcef5e9e57374f23a37e72dc14b814db
- **47.18s | G2** Entity state changed: threat missing; state="missing"; refs: e783c2d25d2f486f8bb421ebd92c25e4
- **47.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:944; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 48.0s; refs: 11185555719348a8acc44dcb13127d2c, 61c1fd1f0f1b488b8d83fb15d1782745
- **47.20s | G2** Lifecycle success; obs=gga-1:blarglike:944; state="success"; refs: 412d33b91e4a4979a3bce06c0a51faff
- **47.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:944; refs: 6d5e0d684fce41238e0241be93816390
- **47.22s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c26078ab02a14cd28e340a72a8718e5e
- **47.23s | G2** Entity state changed: resource moved; state="moved"; refs: 0c453abe840a44a3b9523b6974afd501
- **47.24s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f4739d641ca7452a99a092db81cc69c3
- **47.24s | G2** Entity state changed: resource moved; state="moved"; refs: 8a0cdb8dddf944c1a7f5c90c1ee9152c
- **47.24s | G2** Entity state changed: resource appeared; state="appeared"; refs: 34bf801a45d348abbbad9ef1689486e1
- **47.24s | G2** Entity state changed: resource moved; state="moved"; refs: 8e0e6d5eb2f14466a064279fa47c023f
- **47.24s | G2** Entity state changed: resource moved; state="moved"; refs: 582d7971b726464e96953a052b129d6f
- **47.24s | G2** Entity state changed: resource appeared; state="appeared"; refs: f8a85fafa792410e97fce63da4b714b6
- **47.24s | G2** Entity state changed: resource moved; state="moved"; refs: fbfc3fffc1ef4154be6a6ba7eb544b91
- **47.24s | G2** Entity state changed: resource appeared; state="appeared"; refs: b9af84a4f183446d9fa10254f0d6b372
- **47.24s | G2** Entity state changed: resource missing; state="missing"; refs: 38d4b00ff72f403ca313d140cc3a1702
- **47.24s | G2** Entity state changed: resource missing; state="missing"; refs: 969626889eee4cb2b8a88ebacfe23720
- **47.24s | G2** Entity state changed: resource missing; state="missing"; refs: e17be00ca1644569be7835069022558c
- **47.24s | G2** Entity state changed: resource missing; state="missing"; refs: c09421553bbf4d19bb6583360180ba41
- **47.24s | G2** Entity state changed: resource missing; state="missing"; refs: 73ef90b2d41144f5b505a6f5590c61ad
- **47.40s | G2** Lifecycle success; obs=gga-1:blarglike:948; state="success"; refs: 45a403564e0b406a907018ea285304b3
- **47.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:948; refs: 5f014e52c874472d86189bfc325436f4
- **47.60s | G2** Lifecycle success; obs=gga-1:blarglike:952; state="success"; refs: 2bf68b9e25d2488ea797747cdc3e33e5
- **47.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:952; refs: 052f9bdd80bc4aa7b40dc13e90ebb140
- **47.75s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 13f4e07882564ed694b6bceca37f73ba
- **47.75s | G2** Entity state changed: resource missing; state="missing"; refs: c6e37b6b9a014756b2027918fde4336b
- **47.80s | G2** Lifecycle success; obs=gga-1:blarglike:956; state="success"; refs: 550d8b77ad9d4d62aaf2df9bf734005b
- **47.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:956; refs: 5fb1f67f92ee4127b0323dc9ee7f0a91
- **48.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:960; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 48.6s; refs: b225bf3a78114a9c84a3e3d3bb06d098, b39bd8ff765a4a70b9fe1017cf0785f6, 5e5af91f43d8408485cf6b7f51531e10, +1 trace refs
- **48.00s | G2** Lifecycle success; obs=gga-1:blarglike:960; state="success"; refs: addcddf3e8ab48bbb7d560de29eaf096
- **48.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:960; refs: 225827eba3744c298efdc8fa34e7f2cc
- **48.07s | G2** Entity state changed: threat moved; state="moved"; refs: 80e3563e60914bfaad143b3ae5d43eaf
- **48.07s | G2** Entity state changed: threat moved; state="moved"; refs: ec34c5af169540ecbde1ab1a74fa8602
- **48.07s | G2** Entity state changed: threat moved; state="moved"; refs: a479a4a5ec3e4d6b8b44078e7021ec03
- **48.09s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e888580c08d043b985c5fa66c9ce216a
- **48.09s | G2** Entity state changed: resource missing; state="missing"; refs: 4ae1967de7634032b73dc4ce3a2e1340
- **48.20s | G2** Lifecycle success; obs=gga-1:blarglike:964; state="success"; refs: b9e877e9caac4bbdb1dc6d4afdcd8dcf
- **48.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:964; refs: f7977c29cf574428987d7bbf6d2c989f
- **48.32s | G2** Entity state changed: threat appeared; state="appeared"; refs: bd225f0df6494ed2aa5dc54925541363
- **48.32s | G2** Entity state changed: threat appeared; state="appeared"; refs: ed04694200364b7e947b33ee97173e34
- **48.32s | G2** Entity state changed: threat appeared; state="appeared"; refs: 4b8658f9429c4e9ba3067ff2ac385b3f
- **48.32s | G2** Entity state changed: threat missing; state="missing"; refs: 0152c4dd766d4fc1bbdbf8a0ff9b36dd
- **48.32s | G2** Entity state changed: threat missing; state="missing"; refs: fb856ec657cd42dba095b6bf91385b98
- **48.32s | G2** Entity state changed: threat missing; state="missing"; refs: d02f223d1f5b4fd39ca25d626e30a7c2
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 488367b69bb345898fb85726504396ea
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 09f003bb23184f9aa4d4f9a82c5c6630
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: d545381fc1974116b29e806ebaa52ff6
- **48.34s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c3d46a7720154ff1a7be7056d84ec93a
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: 33774fe0c4674e21b5048c147d9fd2fc
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: 9fc4b2d17c774ea68d0383ef92a2ad99
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: 1cd11f0c441a4b5bbc1e2457dfa1d3ab
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: c641bbf182fa433394d341ce1ee77859
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: 41ca9fc0e28d4371bba0ca19ba21bd10
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: e2b2fe3e50a34cd3b90306cf485552a2
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: e70c5bc5eaa54e6bba6d73e114aa08b2
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: 7ef6fb5538cb43c3bbd6edf74f6baf86
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: 6e0de38ce5464841add445500d8b3865
- **48.34s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 1c5b567347fc40429acae648de3aa07e
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: 3c1722c3801c4b868c035f2768e230a2
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: 7f44c5dd740f45f58474b2d561b61447
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 51f3aade5ee34ce0af79a25d51d2b0fa
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: ba5cb049d69f4bada126d0064c6333e3
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: 5f979dd7b377410ba10af1000b5e03ec
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 06bdc2a9efa94ef1bef3fce697f9b5cf
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: 0e26ca4ac0e146d8a4c0cfa9649bf184
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: 1eaa78518b7047f6b312cf469833ecc5
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: a7a64e2a3eb449af8cf756e177d801b3
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: a275d61f7dd84a1a854bf5c76eb89782
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 260e065ae6954c6db69fce6ea69e59eb
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: c9812fa1decc4955962cc10dd0df8a36
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: dd90effbd6a040ff9ebe73eb94e8dbf6
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: f769788c63834d269fcfd8235aa19482
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: cefd0bde6f7a430cb870c86080b4328f
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: e97fce4bd29a4f479584d5b1209e7eb1
- **48.34s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6fdac8eacb3441b3bcc680e82b09fe34
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 844b624b982247dc86a8d7667fb8999d
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: b2c1bbe38e0d477781b980aebf5f1114
- **48.34s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7f407b797ad74622aa0950b3432c4e3a
- **48.34s | G2** Entity state changed: resource moved; state="moved"; refs: 8a415c60b4eb41f0a895d5e94f47be82
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 99399d5ba2c2421181e3d376c58ad9a4
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4b8567d9dcc14abb8963bf43fe4de842
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5b951b1da466453ca8e16eb265ba3a73
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 28f5e3f5139c40e881a5d5c33c8f130f
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9d3ad8b1cf4a4a279eb1b77114bbef86
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 558660ac83234a59aa8a20a90b52d77c
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 762bd1a0b5af4d30a06eb0b5e20ab865
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0d04730315f440a79ebfbd6169a60f6f
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 22bf066d9c724ed48c96a3401385e05e
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 042b1a60a55b42549d41eb7f84101338
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: e5cb8f772b0c441db2e512e2f6940777
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: f1364cd81b664648ac8e7c67fba2f8ae
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 171bad1366db4213909febde86850c9f
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 828654141782440c8903e9951c78fccf
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8a6e30e3ac084e9796568939274df54c
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9532da85c5ca47e8a97f18ddb715df39
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0601a5245bc74ea8a8438e1c04bd0b23
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: f67f8d3f85b04224a1b23e656b6cf765
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: e03c803b95a644f4be9e8ad41a43d3fe
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5815f4a19bf64dca8077c1b7ae11e0e0
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: c00f3d09b24d45e3a978453b257f1dea
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: d79c44b2420a464599885560ed6f70a4
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: e47a5186d8ea4cc893789ba727729fa2
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: bf4a31797df64d3ab4926ff2928a9160
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 036384025a0245ac941209ca7af964b5
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: e813cdc76dc8465283c6bb9ce200f413
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2c1c4dc2399c411893103b372133ee0a
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: f1f99bcb20e04baab2cddd23b88cf6cf
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 39ed349a0a304e2d82e37471919959d1
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 25e6fdf048214214bca59fe6aa4d8b70
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3bc56896c9cd45a682836efc3536cca9
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: e9f841a97e204784b0f0f63c7e24695a
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: e7140cedea294371a5b027785fec3436
- **48.34s | G2** Entity state changed: resource appeared; state="appeared"; refs: c76c75b622454a2ea7abac913e6fb102
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: e2a2c64314fa4e51b0eebd3229e02796
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 7a4b7fd547474c799decba8552bbd38e
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: d42a200b5ea54a5280d49e482bbb1a5e
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: f9c353f55f054dd2859815ae4b5f2360
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 4f378f33e6ca44a09336d7a618c6f15f
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 129ee5b8b96648999a464cfae76127a8
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: fb9edbd3503b499aa3cc6f41b2857b17
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: e65a2b655629424d8c793b1eaf9081e9
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 322071f3bbb74f92aae423653d505261
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 2581724446ea4c09a2935dc9a47c3cdc
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 3219fa8cdbc94ed2903d1f5e29c699e7
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 8b29d3b3f1d849f0b41b0955ee93d661
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 9127887ac3ad46979832e06d6518c239
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: b4f5e914f373455f93dda6a2c29b92a7
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: d2fe60e929224ac9b83de3b848aa9adb
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 1fa9a8094bfb4d1698bb0d7e8744e867
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 7677b5bf15eb4de19c7d5bca94328287
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 076b920d8f9741ce960ab97b44cf0861
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: d40d74ffaad34beca2e148b051602cd2
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 44148181940f4a669c6f124228a7788d
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 6d1cd13dcd534767b95a2aaf95346dc4
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 22baadafa5ad44fd88194e4bc2778d04
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: cc84328e380c4090a3f3ed3bbd873c67
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 535c7419c19d43cc977c2c4c869bd178
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 5336f7e165c64376b7192260047b4cd4
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 2273bba97fd841d2b9628a17557800b2
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 7152f07e5e0b4a90a21f3ddf0471a8ce
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 2c74a8d2abcf40aeb4797af09d3123b7
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 1d8caab771914107883b235d76415ea1
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 6d4280ffe677480f975b7998eebe9217
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: d9be13ae71874135b1b720e145941e62
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: b05192baa9614aa2a1377759dd26695c
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: baf01469924a40db9b96f3b127615ad6
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 80223b94b68c4fcb8a473a969e31d821
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 230e23ac9cd644b7afa91bbef404548f
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 825da27bba524b8abbc102adccc039b6
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 6970419dda1d416f9a0645f56255bcf3
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 4b84bcabd6bd49a48b10704027bba704
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 43536d922c6e4aae85ed4d5c11d8df22
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 241f0242dd844d98b83f3f980c511270
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 4159e95326f04133b99c6e5742743b38
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 17776c2b9ab54eccbbea4d2c6f567ef9
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: aad5cf38b5bb4ba8886f2f8dea11e7dc
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: ed88712d38d64ba88295b98151642aa4
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 7c84ec2e81c942c398d8c2f310e887fc
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 8188961766e54f88bee8be373313d14f
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 962920aae5764055bbc7807f29b5dc0a
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 9e226d7ac89d48d1a3b8e75655262994
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 0cf1cc61cc714af2a8e07ba89f3feee0
- **48.40s | G2** Lifecycle success; obs=gga-1:blarglike:968; state="success"; refs: 19cea213ee134777adb4e50767e19cbe
- **48.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:968; refs: 37ec9c16d73a4f1cb8947fe19d5fa019
- **48.60s | G2** Lifecycle success; obs=gga-1:blarglike:972; state="success"; refs: e63cda85985146e394d3633375e2d7a3
- **48.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:972; refs: 782552ddb55c4442bfa2f95a0386fae8
- **48.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:976; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 49.4s; refs: 2133ff8a63d545688fc4981d372d6073, 575813231b3f4a23903c514a82ba66ef, 1f0da4d0b3c74107ad0d22ea74b8e690, +1 trace refs
- **48.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:976; expected_effect="produce the documented effect of ArrowUp"; refs: 7c6482b5e50a432190720d5fd81bc12a
- **48.80s | G2** Lifecycle success; obs=gga-1:blarglike:976; state="success"; refs: 6d92ff6ce47344cb90a87d633317648d
- **48.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:976; refs: 70b55d1049ea4eb7ab48f31b2e2f1d9a
- **48.92s | G2** Entity state changed: resource moved; state="moved"; refs: cd93e091290442e48f55763d7e08babf
- **48.92s | G2** Entity state changed: resource moved; state="moved"; refs: 9619491a5d654459b406d5b55f9e29fa
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 1f3e7581ce284a2988c6d0b7d929b37e
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 2055efcc367f46a2a425f4e77da0850f
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: f9b75402b84c406880e0dfbe416db2d4
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 3ca382c3252946f092babc68a8dd52f4
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 943ac2b3b69c4bcf80ea9d3df793bec9
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 76cffa9cd20a4368b650aab0348a01e7
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 4fa33d5e07b141b89cb8021d1701b0bb
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 34429e94005f4dc5aff4d40da47a3b19
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 3770a75ed41a47d692edeb4a2a6bc588
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 6376145398c94e6785109a43372594e2
- **48.93s | G2** Entity state changed: resource appeared; state="appeared"; refs: c57d2c650fe74414b3286c092b1b3316
- **48.93s | G2** Entity state changed: resource appeared; state="appeared"; refs: 179e956fbe274205a5e5f1a7611b55a0
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 50b72ff1aab94c119baec3134f21d374
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 687634f300184cf5baadb3357a18e56d
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: fc02c601da7841878018028db4e708c7
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: af4200ea679645c7b8b2ecfdbd66018e
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: fd77c606f89a40838d52269df65c2fd8
- **48.93s | G2** Entity state changed: resource appeared; state="appeared"; refs: b08f10b380694acca52a2e0951ea1a89
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: ef39c1e9731148e2b0357f6079b6aefb
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 08ad73b802a54224b1d66af421df00c5
- **48.93s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9f9140c5632748b0b3e88396c1a418a7
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: 607e9a72372f48c698b8218165d0631c
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: b5481439cea74878975a367bc4b76c3f
- **48.93s | G2** Entity state changed: resource moved; state="moved"; refs: c4446bf8ba1747a0b4ed0b3ce2ef7f28
- **48.93s | G2** Entity state changed: resource missing; state="missing"; refs: 1b572b57a8084c07a82041e43c83e6a5
- **48.93s | G2** Entity state changed: resource missing; state="missing"; refs: a1378721d48a4f44a134a80662a65b32
- **48.93s | G2** Entity state changed: resource missing; state="missing"; refs: 906470b9afb343a283cedf4e4460b71d
- **48.93s | G2** Entity state changed: resource missing; state="missing"; refs: 781b1a3da4ce4a65a62e613b2570e5d9
- **49.00s | G2** Lifecycle success; obs=gga-1:blarglike:980; state="success"; refs: 35a8e0bc657f4876ad8feaca468ea311
- **49.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:980; refs: 0f758dd113b64507bdf43f96fbe5a0e2
- **49.16s | G2** Entity state changed: threat moved; state="moved"; refs: b88d44b91e694bd89ed61499aea3ccc3
- **49.16s | G2** Entity state changed: threat moved; state="moved"; refs: ed1883d2dd0144fbb2b4c51f05c7cfb8
- **49.16s | G2** Entity state changed: threat moved; state="moved"; refs: 6cbdc7bc540d4990913c294e3debf9cd
- **49.20s | G2** Lifecycle success; obs=gga-1:blarglike:984; state="success"; refs: 57aa5e44c7aa46c99e5dd136f59417d0
- **49.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:984; refs: 19246ce402b44e578bdde899ffe8600e
- **49.40s | G2** Lifecycle success; obs=gga-1:blarglike:988; state="success"; refs: fc035f0ac8b44d3ab04a72d0381dcae0
- **49.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:988; refs: ca3a54a4eeb048d69fe2f0acf762913f
- **49.47s | G2** Entity state changed: resource moved; state="moved"; refs: e89749b4c47e41d39f249a81d7a2dd8f
- **49.47s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 5d253e509527470e844746213d390d87
- **49.47s | G2** Entity state changed: resource moved; state="moved"; refs: 5afd2d58bfc747f4872ce58afee06a76
- **49.47s | G2** Entity state changed: resource moved; state="moved"; refs: bafa924c03944559811c65e5f7ab50c6
- **49.47s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 4a8712de9e984fcabcae933458e3c526
- **49.47s | G2** Entity state changed: resource moved; state="moved"; refs: a44c79ceff484837b184aaae8d70fc3e
- **49.47s | G2** Entity state changed: resource moved; state="moved"; refs: 69e7cf93a8b449cfbfd53dab43dd7c93
- **49.47s | G2** Entity state changed: resource moved; state="moved"; refs: 5bca6a7f440b41d2b687ebcd0dce24f9
- **49.47s | G2** Entity state changed: resource appeared; state="appeared"; refs: 472a5f7f5f8c44bc82aa90077e0170db
- **49.47s | G2** Entity state changed: resource moved; state="moved"; refs: 0b1c600de1dc410db1197931cd5342fc
- **49.47s | G2** Entity state changed: resource appeared; state="appeared"; refs: 22ed6b8b1a194faa833da46c65a4b338
- **49.47s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: eed2f9128cdd41e58a86a8dfb2dc6079
- **49.47s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7d0a6464c5e344f3847eec8c8ea12604
- **49.47s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9dfe26e04ed04bc4ac803efa7ec045c5
- **49.47s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 32dd3d31ceb14aa9bcfafc481cc6592f
- **49.47s | G2** Entity state changed: resource moved; state="moved"; refs: 4fe1e85f0a504b7a98a50f28a8d80730
- **49.47s | G2** Entity state changed: resource moved; state="moved"; refs: f1c425a4c9c9465d877dcba1e4ff095e
- **49.47s | G2** Entity state changed: resource moved; state="moved"; refs: da1d3a3326dd4be2bc491e5962cf67d4
- **49.47s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8e9017eb79e74d3192c38d9052253134
- **49.47s | G2** Entity state changed: resource moved; state="moved"; refs: 41087d3cb5bb46e0bc39bddbb807220c
- **49.47s | G2** Entity state changed: resource missing; state="missing"; refs: a7bf4cf06633487bab5ffd6d6657540e
- **49.47s | G2** Entity state changed: resource missing; state="missing"; refs: 67cca2b07b3b4ebd96845bab016978d5
- **49.47s | G2** Entity state changed: resource missing; state="missing"; refs: f0bac20d7c774cb3a7ea5ae5349e6b23
- **49.47s | G2** Entity state changed: resource missing; state="missing"; refs: 9dd4c3f55653441685d2dcc6cf30dd6e
- **49.47s | G2** Entity state changed: resource missing; state="missing"; refs: a701ac8754e24740adc646403fb8df2c
- **49.47s | G2** Entity state changed: resource missing; state="missing"; refs: 128bdcb7113a42fead7a394a06d5f77d
- **49.47s | G2** Entity state changed: resource missing; state="missing"; refs: 4254c7fdc2c24b008ebd4fb0d27ea508
- **49.47s | G2** Entity state changed: resource missing; state="missing"; refs: b4bb2f509c8f4ae5b32399b5bfd9965d
- **49.47s | G2** Entity state changed: resource missing; state="missing"; refs: b8655f67732e4e1f963863c714bf93d6
- **49.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:992; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 12 times through 51.8s; refs: ffe9804fbaa54fe6ba6f7490e5ad3e20, 7886f3cd8b65491fae1e8fca9ec972d8, f6325ce4bfc44cf7b8bf48e1c0053315, +9 trace refs
- **49.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:992; expected_effect="produce the documented effect of ArrowRight"; refs: c869eb895f114ece947665323bcc1697
- **49.60s | G2** Lifecycle success; obs=gga-1:blarglike:992; state="success"; refs: 901af0fe82814cf18938bd25ee1cbe93
- **49.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:992; refs: af64540baaab4c5eb86c4db448f15f84
- **49.72s | G2** Entity state changed: threat appeared; state="appeared"; refs: 5bbb9dc656784b538fccb79aed1e5110
- **49.72s | G2** Entity state changed: threat moved; state="moved"; refs: a70e8a9d0a844351a3163c717cf00fed
- **49.72s | G2** Entity state changed: threat moved; state="moved"; refs: a3fe06cf9b2e489cbb43ad05a3d9d692
- **49.72s | G2** Entity state changed: threat missing; state="missing"; refs: cdde5449952b41dbbab2b67385290db4
- **49.80s | G2** Lifecycle success; obs=gga-1:blarglike:996; state="success"; refs: 619628ecf5944d50beca72cb75cbf59c
- **49.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:996; refs: 3d8da7fe78e84022aced030dfe28ef2f
- **50.00s | G2** Lifecycle success; obs=gga-1:blarglike:1000; state="success"; refs: a79fd816aa594cbaba7938ee63129234
- **50.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1000; refs: f7ded098657d46cead227b59824b8ecd
- **50.20s | G2** Lifecycle success; obs=gga-1:blarglike:1004; state="success"; refs: a654ed03b53444708dcd5c4384998c16
- **50.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1004; refs: a1434d545bda4b19a30295ab89692200
- **50.33s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: da9416b27d0c4e59b7207e748eed74bc
- **50.33s | G2** Entity state changed: resource moved; state="moved"; refs: 2407c86df8fa4e7698bb9b206b613c24
- **50.33s | G2** Entity state changed: resource moved; state="moved"; refs: e8dcbd61227c41c2afac84b9b182ef44
- **50.33s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 267335bec9e246939e86c41ac3040f74
- **50.33s | G2** Entity state changed: resource moved; state="moved"; refs: 6c97305c070f40f194fa9b7cd8aaeaaa
- **50.33s | G2** Entity state changed: resource moved; state="moved"; refs: e7c511229d914cf49750ee6712f45cf7
- **50.33s | G2** Entity state changed: resource moved; state="moved"; refs: acc6e5aeded84137ae04faad62fd3b9f
- **50.33s | G2** Entity state changed: resource moved; state="moved"; refs: ea3b0b81a8e444918b1b7c88c670c7ec
- **50.33s | G2** Entity state changed: resource moved; state="moved"; refs: d87a708cc7ea46efab31025bd74d981e
- **50.33s | G2** Entity state changed: resource moved; state="moved"; refs: d76cd89a82eb4cda88ae5f4b355512db
- **50.33s | G2** Entity state changed: resource moved; state="moved"; refs: 3d8b2ff89c414d93b9fd5383625eceed
- **50.33s | G2** Entity state changed: resource moved; state="moved"; refs: 176b0b6d5ccf46e39adff8f2a5ab8949
- **50.33s | G2** Entity state changed: resource missing; state="missing"; refs: 2dd031cae5bc4656b3e5e8c58d441be3
- **50.33s | G2** Entity state changed: resource missing; state="missing"; refs: 491fa15819344beeb8b451d57dd34cd9
- **50.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1008; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 52.0s; refs: 3771add0a3974f9b94e2236beb0fe87d, 96037bca76d9478481972942c62b9754, 1dcba11436f04b7aafc405ea867eca05
- **50.40s | G2** Lifecycle success; obs=gga-1:blarglike:1008; state="success"; refs: 4a248b8894c14448a22cd9c9fe04c899
- **50.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1008; refs: 82507e89aa5044abb72f76cf2e7f47e2
- **50.56s | G2** Entity state changed: resource moved; state="moved"; refs: f62b7effa9914a13b0a31807de8c4212
- **50.56s | G2** Entity state changed: resource moved; state="moved"; refs: 3713767983134fa887c1aa0dc97f8b58
- **50.56s | G2** Entity state changed: resource moved; state="moved"; refs: b6dbe6e188dd49218dfa7a4f79dd5f00
- **50.56s | G2** Entity state changed: resource moved; state="moved"; refs: c47ce74ed08944adbdf4a701d9f288cb
- **50.56s | G2** Entity state changed: resource moved; state="moved"; refs: d495299457e743808949588f175fe660
- **50.56s | G2** Entity state changed: resource moved; state="moved"; refs: c482cde282d94d6aa664f07727932088
- **50.60s | G2** Lifecycle success; obs=gga-1:blarglike:1012; state="success"; refs: b494b4cc2bc44513a58a16d31fa34fef
- **50.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1012; refs: e8c4c13e6cc9484da2e9c4a25acc2271
- **50.80s | G2** Lifecycle success; obs=gga-1:blarglike:1016; state="success"; refs: 58782deaba42455aab5616df2100d309
- **50.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1016; refs: 834cd07535d04838aed83c9f44ff88e7
- **51.00s | G2** Lifecycle success; obs=gga-1:blarglike:1020; state="success"; refs: a313c4b771974a3f8273a4bbf30b1b89
- **51.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1020; refs: 0c49cd1b765542d796e148a97971c52a
- **51.20s | G2** Lifecycle success; obs=gga-1:blarglike:1024; state="success"; refs: 0dfdabde6f09435b953ebc58be5e4c54
- **51.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1024; refs: ed3365a7d89643dc8d33e1c21eeb8a14
- **51.40s | G2** Lifecycle success; obs=gga-1:blarglike:1028; state="success"; refs: fc678d28718d4b17b5cb29651ff25fc8
- **51.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1028; refs: e39e3f08bf684ec49ee7fe5e4062ef0a
- **51.60s | G2** Lifecycle success; obs=gga-1:blarglike:1032; state="success"; refs: dd18e9a5f7a94113a8e6d2bdbb8be8f6
- **51.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1032; refs: 3e80fccb77a942849fb0f9ba081030c4
- **51.80s | G2** Lifecycle success; obs=gga-1:blarglike:1036; state="success"; refs: f7030c3554b84da2b77555decc97cc13
- **51.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1036; refs: 79f3c946f89e419887d0cbf51be5ec34
- **52.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1040; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 52.6s; refs: 7850e44096bb40b386a548c2167c9e98, 39d0b9eb3cf94591ad40fba730936b37, 475cab501b0446db82fde89ec53b5bea, +1 trace refs
- **52.00s | G2** Lifecycle success; obs=gga-1:blarglike:1040; state="success"; refs: e6df558778964de1b39f0844e0b81e1d
- **52.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1040; refs: 5be5309c53494cc0aa497f98c23327b9
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: dad27b5ad2544643808295e1d2ce6f58
- **52.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1044; refs: 7312d9ddb2d44fcc91c3c8d32e6cd45a
- **52.40s | G2** Lifecycle success; obs=gga-1:blarglike:1048; state="success"; refs: dc3fede2dc8b49e3a16d88805d04ec28
- **52.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1048; refs: 00539ed510e747aea5d07e437f58325c
- **52.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1048; valid=true; value=0.0; refs: 1f414125eadc44e18ddad0d87c54ba18
- **52.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1048; valid=true; value=1.0; refs: d7d168a34b794f2b8e5780a12d352fb8
- **52.60s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1048; valid=true; value=2.0; refs: e00eaa58ff984b29934e6da1986c1a86
- **52.60s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1048; valid=true; value=2.0; refs: 0730f339133f48c39e428e11689e0efb
- **52.60s | G2** Lifecycle success; obs=gga-1:blarglike:1052; state="success"; refs: dd1e0895f1b24630ba68ad2b1a6760cc
- **52.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1052; refs: 38b24a54b82c4b35942aa806a1989c9d
- **52.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1052; valid=true; value=0.0; refs: e0ac4fa568314a93a6b035601f003a87
- **52.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1052; valid=true; value=1.0; refs: d210c7245b8b48fe8cbc5a8b5373e857
- **52.80s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1052; valid=true; value=2.0; refs: c1b30808d3a74a70b4c9e0a181484764
- **52.80s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1052; valid=true; value=2.0; refs: fb8b424f82494e18aa04abfe947761c4
- **52.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1056; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 53.4s; refs: e550bac59c2546a2b40484c00f4d989a, 9791d5b49c254f47b59a2092f0541090, 71dcd6aaf63e497e975a36b580ca800e, +1 trace refs
- **52.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1056; expected_effect="produce the documented effect of ArrowDown"; refs: 4654873a2cac40baab07aec36dc7766d
- **52.80s | G2** Lifecycle success; obs=gga-1:blarglike:1056; state="success"; refs: 2ca966185c7a45e4a7517e62bb73ef70
- **52.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1056; refs: 67a0ff35041e47e7a1b5df690c5c25fc
- **53.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1056; valid=true; value=0.0; refs: 8cd736d24ec84c2e93f8e703101ef4d3
- **53.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1056; valid=true; value=1.0; refs: daf48ddbeb514dbab60e259561a47815
- **53.00s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1056; valid=true; value=2.0; refs: e01d01b49b2943d5b544ae41a9c31390
- **53.00s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1056; valid=true; value=2.0; refs: 383fc91d4f5d4291be17133530eed562
- **53.00s | G2** Lifecycle success; obs=gga-1:blarglike:1060; state="success"; refs: 6a9cd7ae1cb740d089e230ce22e81e34
- **53.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1060; refs: 6de604d084f347b08c00c680437d659f
- **53.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1060; valid=true; value=0.0; refs: 743f2ed55f7d47dcb73ac5ee726ff372
- **53.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1060; valid=true; value=1.0; refs: 3f863b1c3029450bbe6e8373265f83ff
- **53.20s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1060; valid=true; value=2.0; refs: 249262deb6c046d7b90eff0f574fe9b2
- **53.20s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1060; valid=true; value=2.0; refs: 21f12496ecf74b6ba8336b2ef69f1112
- **53.20s | G2** Lifecycle success; obs=gga-1:blarglike:1064; state="success"; refs: 054723505a2e4120b1f77270536a8c00
- **53.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1064; refs: 1f946e5a2a8041dd89a236e32ae3d051
- **53.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1064; valid=true; value=0.0; refs: fc41d0c74831419a8f9b87e0e185d123
- **53.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1064; valid=true; value=1.0; refs: 8f0664286e6d4260ade922b097090ec3
- **53.40s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1064; valid=true; value=2.0; refs: 52dd26f299524676a14065dcaad8c351
- **53.40s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1064; valid=true; value=2.0; refs: 57e4364ecb5a4537a613de94a574f1aa
- **53.40s | G2** Lifecycle success; obs=gga-1:blarglike:1068; state="success"; refs: 32121cb1a7024884823a51982cd051e9
- **53.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1068; refs: 011d0b3204db448a8aed7e03ba6d24d8
- **53.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1068; valid=true; value=0.0; refs: 499223b859744fae9d4bf17cd3709921
- **53.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1068; valid=true; value=1.0; refs: 63d814e822ce4efc8dc04fa6a8b6c1bd
- **53.60s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1068; valid=true; value=2.0; refs: 8eee1b6b94094433a0b9ddee02c190f3
- **53.60s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1068; valid=true; value=2.0; refs: debde26ea8c6415c8d4e8f60562f174d
- **53.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1072; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 54.2s; refs: 7527f3dac5604d379fe38fcf2249a671, 3e59ac9ab239465aa9056cd42255c149, 074b27eb57654758a508f3355c33f262, +1 trace refs
- **53.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1072; expected_effect="produce the documented effect of ArrowUp"; refs: b5e4caa978a544faa3034a341c0ef732
- **53.60s | G2** Lifecycle success; obs=gga-1:blarglike:1072; state="success"; refs: f9e462b9fa1d47b99945016bc7a0fabd
- **53.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1072; refs: d2e4d4d2991741909293216fcff1e8f7
- **53.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1072; valid=true; value=0.0; refs: 32d8d339f9524828baec8ec53888472e
- **53.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1072; valid=true; value=1.0; refs: 96f432f2569748c2aa2c30388d2e0ba9
- **53.80s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1072; valid=true; value=2.0; refs: bc5a941f9e8f4c58b8129a81a6602298
- **53.80s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1072; valid=true; value=2.0; refs: cdccf84df53c4a5496fe446f08b9b93a
- **53.80s | G2** Lifecycle success; obs=gga-1:blarglike:1076; state="success"; refs: 234117e0142d4f07a5d9c81a2d235919
- **53.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1076; refs: 90b1eb1cd7574cfbabd362393e35ea11
- **54.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1076; valid=true; value=0.0; refs: 6c67782f7669415488b2ed1c116d66c9
- **54.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1076; valid=true; value=1.0; refs: 30e31aab7beb4bea929753c57f69d3bd
- **54.00s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1076; valid=true; value=2.0; refs: b582282141f24e43980ffb4297373802
- **54.00s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1076; valid=true; value=2.0; refs: 1df9a2d5aaab42a6997f5e00df83c3f2
- **54.00s | G2** Lifecycle success; obs=gga-1:blarglike:1080; state="success"; refs: 1c8bf3e3c08a4a8292c2b8d95d5d803c
- **54.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1080; refs: 9ee5fc080ba64c1bbc61b9b59c8a4ea3
- **54.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1080; valid=true; value=0.0; refs: 5540e523a43343509d29cfea1248a133
- **54.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1080; valid=true; value=1.0; refs: 6524cee933d34ced895988cd33ce7d50
- **54.20s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1080; valid=true; value=2.0; refs: 71ffd047a1cf4cc8997757530dca8b26
- **54.20s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1080; valid=true; value=2.0; refs: fbddd00bd2b247aa8d87627b4cbe6adc
- **54.20s | G2** Lifecycle success; obs=gga-1:blarglike:1084; state="success"; refs: 4654465ee09c48d3bd9af2e042228727
- **54.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1084; refs: 6be9e6e391c04415b108ab1b6c54af04
- **54.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1084; valid=true; value=0.0; refs: 9f52d652eba2410599effc7bf7b8631f
- **54.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1084; valid=true; value=1.0; refs: 3b03e2e0bdc14b558328784d49398b40
- **54.40s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1084; valid=true; value=2.0; refs: 1d798890c6fd44dba2ff4fbadb1fccb8
- **54.40s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1084; valid=true; value=2.0; refs: 47ea826ca8894f5d89a9cb304bb5ba12
- **54.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1088; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 55.0s; refs: b668f0e320ef480d8b7e64ccd2e38755, 4bb3a2658cbb420594ec9e43fee14d36, d64293f080cf4868af80d0784303863d, +1 trace refs
- **54.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1088; expected_effect="produce the documented effect of ArrowRight"; refs: 4a38a735fcd246219a4177610b475826
- **54.40s | G2** Lifecycle success; obs=gga-1:blarglike:1088; state="success"; refs: 8708331a5bd24014a8e9a4f6f8b91f36
- **54.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1088; refs: c880b01fc3ad4103848ff9bc8b923e04
- **54.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1088; valid=true; value=0.0; refs: 69c3bc1e0b734fefb4dcc9a5aceca359
- **54.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1088; valid=true; value=1.0; refs: 762856daf85e482587502f88e01f0115
- **54.60s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1088; valid=true; value=2.0; refs: a63a1d5986f3494fba6639b359d8703b
- **54.60s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1088; valid=true; value=2.0; refs: 16712cc9289e4e38a6d0bde914f593f0
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; refs: 7dcaa2666cf1450bbaa5b96060b595a2
- **54.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1092; refs: 0b88bbb8c57e4596b4b32ea9f78ea9fd
- **54.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1092; valid=true; value=0.0; refs: 198f263e8f664b55a97252c315181463
- **54.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1092; valid=true; value=1.0; refs: c314035e92b5444d8a93c3952c3e0d17
- **54.80s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1092; valid=true; value=2.0; refs: 0f5a209b53c345ac87fbd743c7188520
- **54.80s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1092; valid=true; value=2.0; refs: 041ee54772464e0c97d89baf05ad467b
- **54.80s | G2** Lifecycle success; obs=gga-1:blarglike:1096; state="success"; refs: fbd9074ddc2a4cb4bef5a37c29254bc8
- **54.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1096; refs: 5db1f23fce814330a5c4e349b899800d
- **55.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1096; valid=true; value=0.0; refs: eefb551fdd3e4d61abf36331b6442797
- **55.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1096; valid=true; value=1.0; refs: b7aec8b836484e6285ade6b86f8580d6
- **55.00s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1096; valid=true; value=2.0; refs: 04ffea6009bf412d9414e9612f78e5ca
- **55.00s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1096; valid=true; value=2.0; refs: 2172e3c1a873417aaa854721131dec2f
- **55.00s | G2** Lifecycle success; obs=gga-1:blarglike:1100; state="success"; refs: 3b3044d377184bb8be8d3195051f7455
- **55.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1100; refs: efb93e4a849e4293bb75f18caa04860f
- **55.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1100; valid=true; value=0.0; refs: 53d31855f8f444028803b0c39ef9ca74
- **55.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1100; valid=true; value=1.0; refs: e707125b281940979f05a58262691c80
- **55.20s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1100; valid=true; value=2.0; refs: a3b89a64d4cb40de9b162da164115bb4
- **55.20s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1100; valid=true; value=2.0; refs: d79177fdab6249258d4d1ce0685c2770
- **55.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1104; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 55.8s; refs: 4236cdcb403740cdb31c992d400c69fd, 24633100b1b34382ae03a80af3d7a253, bc964e4de4d744569852ced44b3b0cc0, +1 trace refs
- **55.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1104; expected_effect="produce the documented effect of ArrowDown"; refs: a2f0b30a1d724f9b9a4aff240c2d59f7
- **55.20s | G2** Lifecycle success; obs=gga-1:blarglike:1104; state="success"; refs: f7e7771efd2c4f2aad0c571e5a690dcb
- **55.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1104; refs: f8b0a04a8f694339bcf9d16b4be19562
- **55.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1104; valid=true; value=0.0; refs: 1ece109eb59c45fd8ebd36346887b68f
- **55.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1104; valid=true; value=1.0; refs: 0f944e1dcff5404faf7746a9f4fa8d23
- **55.40s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1104; valid=true; value=2.0; refs: b823b03839f9471ba7bee8d19d59c6c2
- **55.40s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1104; valid=true; value=2.0; refs: f428333e46724b89ada80e607f41bcc8
- **55.40s | G2** Lifecycle success; obs=gga-1:blarglike:1108; state="success"; refs: 376b19ac922a4659abc3a83240274a25
- **55.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1108; refs: a7613d848c8d4cdd9465d8e04d2c081b
- **55.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1108; valid=true; value=0.0; refs: cb2c7ff6cc3e4597959509267057ed42
- **55.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: 7e168f7639384f99bcd7a843f4e24158
- **55.60s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1108; valid=true; value=2.0; refs: 088a9505ce29409e97b715d814c31180
- **55.60s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1108; valid=true; value=2.0; refs: 49a6d421ef754e349cf142011c776035
- **55.60s | G2** Lifecycle success; obs=gga-1:blarglike:1112; state="success"; refs: 0f77dc20d6ed481f9fc8c1ec80a1d550
- **55.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1112; refs: ffd96623cb134bd8a5eececa83035fde
- **55.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1112; valid=true; value=0.0; refs: db5b0b7759104ccf9a87746022dae00e
- **55.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1112; valid=true; value=1.0; refs: 7c84d686c4bf457891a4f884156a729d
- **55.80s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1112; valid=true; value=2.0; refs: 5b4392c0bd0c4a05ae73247e0b0332ff
- **55.80s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1112; valid=true; value=2.0; refs: 88097df8f60a40428edab3c74fdff931
- **55.80s | G2** Lifecycle success; obs=gga-1:blarglike:1116; state="success"; refs: 1d0da8c312354d8f86ce1c3aa6688660
- **55.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1116; refs: 43e7e9d4f7244057aaaf730eb1aa49ee
- **56.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1116; valid=true; value=0.0; refs: 04c15229843749d38b1ca7ae58e553ec
- **56.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1116; valid=true; value=1.0; refs: b89b3b68da3a4ca08729efd6ae37a7bc
- **56.00s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1116; valid=true; value=2.0; refs: d45ae4dc785742698359f1d6adb50506
- **56.00s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1116; valid=true; value=2.0; refs: 0a35f02075e148a88f063e1de9d4ae64
- **56.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1120; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 56.6s; refs: f8a66576d4214fe9a8c52dab1db10e3e, 925554b51798439c82fc25de19408ca0, b81c3735102b4427ad8ac37e4a9a9f3b, +1 trace refs
- **56.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1120; expected_effect="produce the documented effect of ArrowRight"; refs: 7aaf3fc8f9104fed8d27c9de1101d967
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; refs: 0630ed07507b4439b3344cbe8993e4cc
- **56.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1120; refs: b1b45cce2e40454c9db3e3ee6100aa8a
- **56.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1120; valid=true; value=0.0; refs: 89242d9980e34c4f8e1395c320b4d9ae
- **56.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1120; valid=true; value=1.0; refs: bc049a2827df490493ceb89f31501ba2
- **56.20s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1120; valid=true; value=2.0; refs: ae9a9f34cc8d4ec181d730709e87e9e8
- **56.20s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1120; valid=true; value=2.0; refs: b7071eedf2294489a57e4507762f9a58
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: 705199a8f3b042fa940d7c8ac74efe0b
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: 3bc75e6869bd4ab89fc6bac9742694ac
- **56.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1124; valid=true; value=0.0; refs: 58c55940f9e74b959fec1e26d811afef
- **56.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: af36fc5608aa4f77aa8f3210083015bd
- **56.40s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1124; valid=true; value=2.0; refs: f31d54a7c3c94988a3d295f420d1f9bd
- **56.40s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1124; valid=true; value=2.0; refs: 454164fb45ce4a428d32255fe7b2c545
- **56.40s | G2** Lifecycle success; obs=gga-1:blarglike:1128; state="success"; refs: 934e2b4ec69346dba68597d5f418ba21
- **56.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1128; refs: ebb0280131ee4580b225903cf3e208cd
- **56.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1128; valid=true; value=0.0; refs: 68fdbcae19ec4f1da27d2889ab154bff
- **56.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1128; valid=true; value=1.0; refs: 50b485b949414fa8962afe2f0a82f4d4
- **56.60s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1128; valid=true; value=2.0; refs: 419a888fb11548cdae2fa5824c980faf
- **56.60s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1128; valid=true; value=2.0; refs: 3f43bafd7752415c98e92a9982fdc83d
- **56.60s | G2** Lifecycle success; obs=gga-1:blarglike:1132; state="success"; refs: 49b39bcfb9eb48fa9c85a12106858ab6
- **56.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1132; refs: bdef1b641f29404e826ed7ed845bfdf7
- **56.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1132; valid=true; value=0.0; refs: 9aeeebecc7eb4139a6402c1c596c0457
- **56.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: f990f6b9a34f47779f9fa9ef3b3deadb
- **56.80s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1132; valid=true; value=2.0; refs: 29715c825fe34251bf7797b5f39a50ed
- **56.80s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1132; valid=true; value=2.0; refs: 970a6d04cbc2431d9f5e8b032ea90af9
- **56.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1136; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 57.4s; refs: d1b8e65369494f7091772db364ce89f5, a54b09e73e87496da21d8395876f4a4e, 8563780fbbc74ca2b9ae496e782ae47e, +1 trace refs
- **56.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1136; expected_effect="produce the documented effect of ArrowLeft"; refs: 80633de065444a7480790c5cdaea0748
- **56.80s | G2** Lifecycle success; obs=gga-1:blarglike:1136; state="success"; refs: 85c0cb2ae9ae4e0f94cd5f945ee20c5f
- **56.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1136; refs: 09cffd4281334ab4be42ce5a224a1187
- **57.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1136; valid=true; value=0.0; refs: 1876970d0aaa4038b4b87d0c7890b29f
- **57.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: 57c4a94964d34f2e8c00de5c6b4413b2
- **57.00s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1136; valid=true; value=2.0; refs: 2565366a4e204fe9b41c645d0579c184
- **57.00s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1136; valid=true; value=2.0; refs: 00cc0e495f664de7aadba3e630c1acb0
- **57.00s | G2** Lifecycle success; obs=gga-1:blarglike:1140; state="success"; refs: 4966c1a570a14b73b10956ccc5a0f732
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: 9aadb891fb544626b24133644e75e838
- **57.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1140; valid=true; value=0.0; refs: 71e7825874144c59940109fcd84c75fb
- **57.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: 824bd1650ce0430f850cd6722f856c04
- **57.20s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1140; valid=true; value=2.0; refs: b99cf331eab745168e062f63c41350ee
- **57.20s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1140; valid=true; value=2.0; refs: cbe9e9383c3941308c7e2c30ce1a3c43
- **57.20s | G2** Lifecycle success; obs=gga-1:blarglike:1144; state="success"; refs: 5da848dbc0244ff79fda564dc9c36a81
- **57.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1144; refs: 0349016d1ef14e488ea44d387bf3e8ea
- **57.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1144; valid=true; value=0.0; refs: 7c52cdc441214050b56561b3726eb665
- **57.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: 9780028e36ea4c6798137058504a50f5
- **57.40s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1144; valid=true; value=2.0; refs: a662e2f72c074351afdf52d156f45b05
- **57.40s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1144; valid=true; value=2.0; refs: d862a4d1774049a69f76add8aa80cd7f
- **57.40s | G2** Lifecycle success; obs=gga-1:blarglike:1148; state="success"; refs: 727e12cd53d347b9855f3982be0bbb16
- **57.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1148; refs: a8fa79e3fd2b4764926e4d2aa3ec8974
- **57.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1148; valid=true; value=0.0; refs: 6cbd254e1cad44c08736d59f0479e5e1
- **57.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: 82c135c7b6684c118882834142626108
- **57.60s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1148; valid=true; value=2.0; refs: f0d65571a48a4d418e3e968291ea186d
- **57.60s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1148; valid=true; value=2.0; refs: 39df6a66a65b4f058d47327fd382a8c3
- **57.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1152; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 58.2s; refs: 8fd990894f854b21a598f6c608c6b5aa, 5a649a525f2b42d29d1fd6b7eafe780d, 9419eff52bf04ba884cd38fc71be4a3e, +1 trace refs
- **57.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1152; expected_effect="produce the documented effect of ArrowDown"; refs: 9366a234e2f841758a599170dea83bb7
- **57.60s | G2** Lifecycle success; obs=gga-1:blarglike:1152; state="success"; refs: 5421f464eb81499cbd8b36559cdeae29
- **57.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1152; refs: ed245daa3323493cb4125c724ae9e54f
- **57.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1152; valid=true; value=0.0; refs: c84370a79b24474bb083f5c7de9e63dd
- **57.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: be548e20d0a74766b20983739ac35669
- **57.80s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1152; valid=true; value=2.0; refs: 9308a661b1f94c879c63effcc0332c6f
- **57.80s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1152; valid=true; value=2.0; refs: c3703eff75824a8e8991ba883b70dc1b
- **57.80s | G2** Lifecycle success; obs=gga-1:blarglike:1156; state="success"; refs: e3dd21fdfb27485da94e6c1061039301
- **57.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1156; refs: a2ba83c61ed24e42a4d71b30fd306238
- **58.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1156; valid=true; value=0.0; refs: 525532246fd843c29ba7522c901f8021
- **58.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: 99493e2174fe46cda04b55416c2b4bd8
- **58.00s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1156; valid=true; value=2.0; refs: e46b85d9e02948908388c1ed47059c2c
- **58.00s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1156; valid=true; value=2.0; refs: d7f66d15a8f94bfb9691144f1406048a
- **58.00s | G2** Lifecycle success; obs=gga-1:blarglike:1160; state="success"; refs: 731585220acc48ff9e5349451730b2ab
- **58.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1160; refs: 7cc379c1f0b140c99a792793ccaf50aa
- **58.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1160; valid=true; value=0.0; refs: ea0b2068ac1f4124935cc03ea50608bf
- **58.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1160; valid=true; value=1.0; refs: 6b08c536aa1e4249953ca1dd3d5836a2
- **58.20s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1160; valid=true; value=2.0; refs: 1ff5b96c8d8f4a11a32874512cfc10dc
- **58.20s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1160; valid=true; value=2.0; refs: 4a7b80694211459ba37439855ec85983
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; refs: 3c30f26494b44fbe95dd9f251fd75443
- **58.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1164; refs: 8f2296da696847369fc12fc51e0362bb
- **58.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1164; valid=true; value=0.0; refs: 8845ea384691408496e293ace92ca1eb
- **58.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1164; valid=true; value=1.0; refs: 587c3d8b5abc4d8590ec9c70bff6468a
- **58.40s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1164; valid=true; value=2.0; refs: dd886a5aed9340c5be59247d0e977667
- **58.40s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1164; valid=true; value=2.0; refs: bf598b898de34d8686f2a7cd4b1061f6
- **58.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 59.0s; refs: e0fc8c5edaf049d79fc1d2d741c32eff, 6c557c02a44348cc91a39e189f51a4c8, f595b2cc4ea3452a822b370cfc14ac06, +1 trace refs
- **58.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1168; expected_effect="produce the documented effect of ArrowLeft"; refs: 4ab79e4d36984552bf3f26445b56200f
- **58.40s | G2** Lifecycle success; obs=gga-1:blarglike:1168; state="success"; refs: f7a9370def4f49c5abc966f8e7e2314b
- **58.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1168; refs: aa1afa4c5db14132af71bb7e3bf2d94b
- **58.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1168; valid=true; value=0.0; refs: 9280671922264256a20e59cea560c5ad
- **58.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 6389e693dca143ef8ef4d42d8c44bed6
- **58.60s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1168; valid=true; value=2.0; refs: b26f617a825b4765904ca5c977b5e2f5
- **58.60s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1168; valid=true; value=2.0; refs: 9ec5c8a659e94fcf90f300301e942bd7
- **58.60s | G2** Lifecycle success; obs=gga-1:blarglike:1172; state="success"; refs: 50e54b229fce48739bf0451623aa9f9a
- **58.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1172; refs: 9c97d0151ed2461aaf8b36b04c78d231
- **58.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1172; valid=true; value=0.0; refs: 39ea02442c6846cbb58f2b74f90646f5
- **58.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: 6bde33bf564a4ed3a3681ce80acd0273
- **58.80s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1172; valid=true; value=2.0; refs: f8e29c9703b84ca991693089f08f09ec
- **58.80s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1172; valid=true; value=2.0; refs: 3111ae8b4c904a56bd49b00d0a9788b7
- **58.80s | G2** Lifecycle success; obs=gga-1:blarglike:1176; state="success"; refs: 381bc0fa9ba24a05ab0e6882fdd3fb99
- **58.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1176; refs: 3ef0df8a478844548833abe9392f4dc1
- **59.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1176; valid=true; value=0.0; refs: f4d430e263d3461c912a542a3e298af1
- **59.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 5e0ffffa7fa44b469aca1ecba7dd5230
- **59.00s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1176; valid=true; value=2.0; refs: d201f187c6a74ad4b88a7740496c6afa
- **59.00s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1176; valid=true; value=2.0; refs: d83083cba9194b8eb01b12fe13681d85
- **59.00s | G2** Lifecycle success; obs=gga-1:blarglike:1180; state="success"; refs: 3c9aade6e953497f8c9b26a0134849b4
- **59.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1180; refs: d413d614539a4c16af341242e5d2bd79
- **59.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1180; valid=true; value=0.0; refs: 3ff9a70628854b048db6a44ab41216f5
- **59.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 82426a9e95284cc98f1334648a012db6
- **59.20s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1180; valid=true; value=2.0; refs: cc76de211c67443889fac22dcc251e3c
- **59.20s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1180; valid=true; value=2.0; refs: 818a0d82041c4ba9bc8a60bc6fbf22bb
- **59.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1184; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 59.8s; refs: 0af1fca55b744251b747116c406267da, 0611184594284a6bba86c297e6358698, d0227518669046159cec67d32f08604b, +1 trace refs
- **59.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1184; expected_effect="produce the documented effect of ArrowUp"; refs: 017644ded8114c70be7751d24c6e89bb
- **59.20s | G2** Lifecycle success; obs=gga-1:blarglike:1184; state="success"; refs: f471866dc9a34f83ad0b52b8293ce742
- **59.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1184; refs: 9dc182769d294279883742cb7395e578
- **59.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1184; valid=true; value=0.0; refs: d722cb403ce84b9389f7b312d4c44a07
- **59.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 07b54da52a234a54a2b9ba27797f9918
- **59.40s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1184; valid=true; value=2.0; refs: c96d551a260b4c0ab13a47a0326ae0c8
- **59.40s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1184; valid=true; value=2.0; refs: cec985e04121423491462f44d09b3e0f
- **59.40s | G2** Lifecycle success; obs=gga-1:blarglike:1188; state="success"; refs: be6032e0e6ca477f892f208e6c7baad6
- **59.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1188; refs: d9021e3b478746c88ced8421847ea8d9
- **59.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1188; valid=true; value=0.0; refs: 3a8aec62c3a346fab341cf225b615b7d
- **59.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: 7102d3cd4044455f973f8ecdc846600d
- **59.60s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1188; valid=true; value=2.0; refs: 8c39757406fe4deb9f681304cf50a216
- **59.60s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1188; valid=true; value=2.0; refs: 40ecccf560f146908fa2ef3c53381e61
- **59.60s | G2** Lifecycle success; obs=gga-1:blarglike:1192; state="success"; refs: db257de6469e4c1ea426160b34af53ed
- **59.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1192; refs: 7ade92b43310479f82411127e764aa72
- **59.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1192; valid=true; value=0.0; refs: 839b68915fd34106bed5f4b5bdbcfdac
- **59.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: faac632951ee414da8140ecb85ba8b84
- **59.80s | G5** reward.indicator_measurement: floor_reached; obs=gga-1:blarglike:1192; valid=true; value=2.0; refs: 05fd56b3ca8347148a51ad690cab899e
- **59.80s | G5** reward.indicator_measurement: game_score; obs=gga-1:blarglike:1192; valid=true; value=2.0; refs: e232cc0683b149d78fe5eb6d06858e05
- **59.80s | G2** Lifecycle success; obs=gga-1:blarglike:1196; state="success"; refs: 2f89f90064e7418ab7a73f1be21e1007
- **59.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1196; refs: 25dbb9c317f843d49b446971541e152a
- **81.52s | G4** Inputs released during interruption; refs: 6b1431187bd64837a01502f4788cab7d

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 7 | 0 | 2 | 0 | 5 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | inappropriate | ineffective | 0.83 | associated | `04d18d5e8283486eae1fbcc605977a0f` / `gga-1:blarglike:168` | The player remains against the same visible wall area; the collision message is present before and after, and the action yields no apparent displacement. | event:04d18d5e8283486eae1fbcc605977a0f, observation:gga-1:blarglike:168, observation:gga-1:blarglike:172, execution:9a42f571056e4a5c8fcb01d19dbcb3d0, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000168.jpg, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000172.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.75 | associated | `91eb91f606654af486938fd4d5b99c74` / `gga-1:blarglike:384` | Robot position is nearly unchanged across the pair, battery drops by one, and the collision message remains displayed. | event:91eb91f606654af486938fd4d5b99c74, observation:gga-1:blarglike:384, observation:gga-1:blarglike:388, execution:1ad1161d23494e45bb99fb5e85453d4d, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000384.jpg, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000388.jpg |
| blarglike | cpu | appropriate | inconclusive | 0.61 | unresolved | `f91b275b2c7043e0bc59b4a078188a8a` / `gga-1:blarglike:48` | ArrowRight points from the robot toward visible unexplored/open terrain; the post frame's map reveal is not sufficient to establish the physical action's effect. | event:f91b275b2c7043e0bc59b4a078188a8a, observation:gga-1:blarglike:48, observation:gga-1:blarglike:52, execution:0db40712ca034889a3ce4d282ca1d65c, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000048.jpg, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000052.jpg |
| blarglike | cpu | unclear | inconclusive | 0.59 | unresolved | `745973a78ec54ede9a3c3dfaf3966eeb` / `gga-1:blarglike:492` | The pair shows the player changing location amid a camera/map transition; no clear target or safe route is established from the supplied frames. | event:745973a78ec54ede9a3c3dfaf3966e6eb, observation:gga-1:blarglike:492, observation:gga-1:blarglike:496, execution:377e7201655048928ede8d7a3dab9e9f, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000492.jpg, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000496.jpg |
| blarglike | cpu | unclear | inconclusive | 0.55 | unresolved | `7e8c85ef1a984c35a674d7b397a63052` / `gga-1:blarglike:56` | The robot is small and partially occluded in the linked frames; terrain reveal does not establish the action's outcome. | event:7e8c85ef1a984c35a674d7b397a63052, observation:gga-1:blarglike:56, observation:gga-1:blarglike:60, execution:f64c378eea944750ab91092ba185bfea, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000056.jpg, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000060.jpg |
| blarglike | cpu | unclear | inconclusive | 0.58 | unresolved | `683fdc8500b94012a0d891cffeef6cba` / `gga-1:blarglike:76` | The frames do not clearly resolve the robot's displacement or a nearby objective; execution completion alone is not evidence of effectiveness. | event:683fdc8500b94012a0d891cffeef6cba, observation:gga-1:blarglike:72, observation:gga-1:blarglike:76, execution:96b437dbe3c642a7bca60f96653450a9, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000072.jpg, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000076.jpg |
| blarglike | cpu | unclear | inconclusive | 0.66 | unresolved | `8bde44c8c3a24e68a390883868056ea0` / `gga-1:blarglike:608` | The player is close to terrain boundaries, but these frames do not establish whether ArrowUp advances through a traversable route. | event:8bde44c8c3a24e68a390883868056ea0, observation:gga-1:blarglike:608, observation:gga-1:blarglike:612, execution:e7a806f8f33a4508b4349db3a549e2ed, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000608.jpg, data/experiments/V10.2.34/20261208_2058/episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000612.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 3; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 2, "failed": 0, "incomplete": 1, "timed_out": 0, "unnecessary": 1}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `85.044s`; investigation duration this resume: `54.92s`; cumulative investigation duration: `277.285s`; per-issue limit: `200s`; new calls: `1`; recorded calls: `3`; reused results: `1`; remaining budget: `664.814s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10.2.34-01 | complete | complete | 54.92 | 200.0 |  |
| V10.2.34-03 | deferred | None | N/A | N/A |  |
| V10.2.34-02 | incomplete | incomplete | 74.071 | 200.0 |  |
| V10.2.34-04 | deferred | None | N/A | N/A |  |

Codex reported 4 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


