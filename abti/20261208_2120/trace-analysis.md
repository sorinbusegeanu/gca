# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.37", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 86.81166998576373, "source_observations_complete": true, "updates": 295}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d1e8ac6b2fe14f95b7213fa89cd4d15c` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `94c42859752a42d5b959be0f2507012d` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4e35aefef5ad470bb0f3d10d15a0c659` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2bc342d9534a4732b05cbc60fe940f70` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e7ad50263c1f4ba6a219789b1aa88bfe` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `54eb8ab8f6ca49c4a388290f4cb9aac7` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5770322c8b5e40b1a5440baa74cf0852` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `52bd7af8f18f485fbd2661f647bab7d7` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `669aeb6f7dbf41cd96974b923aac743a` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8013f8bd8d734030a39ae7a94197ed99` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dc1fe4539e694074ac2012bc0706d4d2` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bb864dc69eb94e518d85cd3d8132b3d3` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 4, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 14, "motion_identity_observations": 0, "physical_input_events": 130, "semantic_identity_observations": 14, "spatial_updates": 295}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `13e0576ec9f046ae8fb54e5440938913` at `23.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5075f06403fb4383a4db43b1a9d176c7` at `24.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `44e6e9dd82f04db6a478a333c3cf80de` at `24.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6e16da11d8ed4165ac8c79404ce476db` at `24.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d1386778de344914914e4e8a1c1fa0e4` at `24.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `07b7909fd84847d383e97766e2088fbd` at `24.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `20e1bf5e726741b6b6728dcf84a09022` at `25.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `18ea1e301e1b4d49a2efdccc1c470b16` at `25.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fbecfe02221b4301be03d3df034c139a` at `25.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d0203f16003f40a6af66f807800b54a1` at `25.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `004d63c152bb44cc986468cda71eb24d` at `25.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c813d7fd3c284bfaa437469999a1f8cf` at `26.0s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_2120_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.36"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5090, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [8.239885756047443, 18.434573957929388, 37.91426590899937, 8.191312521928921]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 5, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3353, "prompt_tokens": 91975, "total_tokens": 95328}}, "bytes_written": 19391638, "dropped": 0, "dropped_essential": 0, "events": 5028, "finalized": true, "flush_complete": true, "flush_duration_s": 8.968997281044722e-05, "instrumentation_overhead_s": 1.237473496934399, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.18434170295950025, "total_instrumentation_overhead_s": 1.237473496934399, "trace_bytes": 19391638, "trace_writer": {"bytes_written": 19391638, "dropped": 0, "dropped_essential": 0, "events": 5028, "flush_complete": true, "flush_duration_s": 8.968997281044722e-05, "instrumentation_overhead_s": 1.237473496934399, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.18434170295950025, "total_instrumentation_overhead_s": 1.237473496934399, "trace_bytes": 19391638, "write_errors": 0, "writer_busy_s": 1.1511597698554397, "writer_terminated": true, "written": 5028}, "write_errors": 0, "writer_busy_s": 1.1511597698554397, "writer_terminated": true, "written": 5028}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.076793, "p95_s": 0.0872, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.014664216633300876, "p95_s": 0.01678834401536733, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.111598, "p95_s": 0.1269, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `982498d74dd7485d82c344a2308229d6` at `80.47834254009649s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.3183604000369087 s; successful requests 296/296; stage samples 1182.
Value: `{"recommendation_age_s": {"count": 294, "mean": 0.29081547211580056, "p95": 0.3183604000369087}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 294, "mean": 0.29081547211580056, "p95": 0.3183604000369087}, "inference_s": {"count": 296, "mean": 0.06732758037538293, "p95": 0.11338217800948769}, "preprocessing_s": {"count": 296, "mean": 0.03234479521327287, "p95": 0.07571047497913241}, "queue_s": {"count": 296, "mean": 0.036813355096603266, "p95": 0.08007383707445115}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 294, "selected": 0, "visual_view_counts": {}}`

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
Value: `{"count": 1, "samples": [{"duration_s": 31.2, "end_s": 59.8, "first_observation_id": "gga-1:blarglike:572", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1196", "lifecycle_owned": true, "preceding_execution_id": "77306148343b4e87837c30821695dd26", "start_s": 28.6}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4cdb8bcdaae741eb8b96a5ca9404e57b` at `28.6s`.

### R-10 — Lifecycle ownership: FAIL
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: Prolonged gaps with valid action proposals.
Value: `{"count": 1, "samples": [{"duration_s": 31.2, "end_s": 59.8, "first_observation_id": "gga-1:blarglike:572", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1196", "lifecycle_owned": true, "preceding_execution_id": "77306148343b4e87837c30821695dd26", "start_s": 28.6}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4cdb8bcdaae741eb8b96a5ca9404e57b` at `28.6s`.

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"blarglike": {"decision_count": 296, "lifecycle_samples": 296, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 126, "completed_programs": 2, "completed_without_physical_dispatch": 0, "cpu_opportunities": 296, "cpu_suppressed_by_lifecycle": 169, "dispatched_actions": 127, "effective_actions": 127, "physical_inputs": 130, "selected_action_decisions": 128, "selected_decisions": 296}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 2, "started": 3}, "terminal_executions": 2}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 13.337230000000002, "p95_s": 37.914266}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 8.604061957099475}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.11111111111111113, "lifecycle_s": 59.4, "observed_s": 6.600000000000001}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 6, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 8.604061957099475}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_2120_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 8.353147853980772, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.013468940043821931, "provisional_before_first_decision": true, "request_id": "9e2cc24b63844d6f9512183e9aec8529", "stage_timings_s": {"commit_s": 0.0980213830480352, "eligible_wait_s": 0.0007543989922851324, "inference_s": 8.239886, "request_preparation_s": 0.00021134002599865198, "route_to_request_created_s": 0.0006287499563768506, "scheduling_s": 0.012187612941488624, "validation_s": 0.0004793780390173197}, "validated_objective_delay_s": 8.351709068985656}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 81, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_2120_r01_01_blarglike_blarglike", "guidance_event_id": "50baa4f3dcf1464691e7cd265f174acb", "guidance_request_id": "9e2cc24b63844d6f9512183e9aec8529", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2120_r01_01_blarglike_blarglike", "guidance_event_id": "2514c79134034c37bbc6b99ed0faa615", "guidance_request_id": "9e2cc24b63844d6f9512183e9aec8529", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2120_r01_01_blarglike_blarglike", "guidance_event_id": "7ad22178ca6b4eeeabd667ad675a4bb5", "guidance_request_id": "9e2cc24b63844d6f9512183e9aec8529", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2120_r01_01_blarglike_blarglike", "guidance_event_id": "e7739ee6d0944d3092d11d2e6e22d94c", "guidance_request_id": "9e2cc24b63844d6f9512183e9aec8529", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2120_r01_01_blarglike_blarglike", "guidance_event_id": "020e2caf28a44ff9866ad96a5044a6bb", "guidance_request_id": "9e2cc24b63844d6f9512183e9aec8529", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `50baa4f3dcf1464691e7cd265f174acb` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2514c79134034c37bbc6b99ed0faa615` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7ad22178ca6b4eeeabd667ad675a4bb5` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e7739ee6d0944d3092d11d2e6e22d94c` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `020e2caf28a44ff9866ad96a5044a6bb` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e77a900c053d424a9136afa9a3b863d8` at `7.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5ee5f7b2e561464d961da942e9625ef8` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `776b4117094b44bfa329537370b8e6bc` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f0e04f696e534b479480314c317871cc` at `8.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0fbcbb1436934f26a02dddb053d3c9ca` at `8.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `20c42fc35c26485da3365a10991f7d12` at `8.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f14d3ffd88a64a419974ad83ae7ef641` at `9.0s`.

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
Value: `{"context_reuses": 0, "events": 215, "malformed": 0, "scene_transitions": 0, "trial_events": 215}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 296 | 220.68 | 0.008782648537669809 / 0.011181843001395464 | 296 / 0 | 127 / 169 | 0 | 0 | 127 / 0 | 125 | 0.23670181754465786 / 0.2589536299929023 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 296 (100.0%) |
| Tactical LLM | 296 | 220.68 | 0.10098703096013491 / 0.1894719370175153 | 296 / 0 | 0 / 294 | 45 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 294 (100.0%) |
| Strategic LLM | 5 | 3.728 | 18.19500975 / 37.914266 | 3 / 1 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (20.0%) / 4 (80.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 124, "hybrid-cpu-explorer-async-vlm-v3": 1}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 296 | 0.008782648537669809 / 0.011181843001395464 | 296 / 0 | 127 / 169 | 127 / 0 | 125 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 296 (100.0%) |
| Tactical LLM | 296 | 0.10098703096013491 / 0.1894719370175153 | 296 / 0 | 0 / 294 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 294 (100.0%) |
| Strategic LLM | 5 | 18.19500975 / 37.914266 | 3 / 1 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (20.0%) | 4 (80.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/296 | 0.0% | no attributable action-effect or objective-progress evidence (296) |
| Tactical LLM | 0/294 | 0.0% | no attributable action-effect or objective-progress evidence (249); recommendation rejected without an execution outcome (45) |
| Strategic LLM | 1/5 | 20.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 147 | 147 / 2 | 130 | 124 | 1.0 | 0 |
| 30.0–60.0 | 149 | 149 / 0 | 0 | 0 | 0.0 | 0 |
| 60.0–80.47860601800494 | 0 | 0 / 2 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `9a8b71c5724b4a35a4833d75024776bf` |
| 1.2 | 0 | 0 | 0.0 | 0 | `ef7b4eeab8e84382b89e327c6586afb6` |
| 2.2 | 1 | 1 | 0.0 | 1 | `99229c7017144c36931bf0ae75628dbc` |
| 3.4 | 1 | 1 | 0.0 | 0 | `329d97a5063a4c75bc82e5efb1db5dfc` |
| 4.4 | 1 | 1 | 0.0 | 0 | `a87d656dc7754593889205be5092d572` |
| 5.4 | 1 | 1 | 0.0 | 0 | `b817ea82c90d41d48581449cb3f0eecb` |
| 6.4 | 1 | 1 | 0.0 | 0 | `350f0689831e4f0686525586f3dcc368` |
| 7.4 | 1 | 1 | 0.0 | 0 | `8d8d81c059ab45a7bcf110ae53ce7f8a` |
| 8.4 | 1 | 1 | 0.0 | 0 | `bf9c34a550dd470c888fe16adc5b63d6` |
| 9.4 | 2 | 2 | 0.0011098779134295228 | 1 | `6c8e155019e2452e940a999214fad406` |
| 10.4 | 2 | 2 | 0.0011098779134295228 | 0 | `54dfc2205a1848798c024af28402fd50` |
| 11.4 | 2 | 2 | 0.0011098779134295228 | 0 | `ac54e000020943e68c972dfe3407f0b7` |
| 12.4 | 2 | 2 | 0.0011098779134295228 | 0 | `4d0c311f9df34abbb24c67e68c7e0b43` |
| 13.4 | 2 | 2 | 0.0011098779134295228 | 0 | `c42cc089590541588249ebc09b000cd8` |
| 14.4 | 2 | 2 | 0.0011098779134295228 | 0 | `c97479a4369440528f2bd19cfd2f93b6` |
| 15.4 | 2 | 2 | 0.0011098779134295228 | 0 | `0069bf891ca8448d93fe6133b439aa84` |
| 16.4 | 0 | 2 | 0.0011098779134295228 | -2 | `d2b1fdee93274082a43fe96e6358e1ad` |
| 17.4 | 0 | 2 | 0.0011098779134295228 | 0 | `b15872f4365349b5af63d2509c9a97ef` |
| 18.4 | 1 | 2 | 0.0011098779134295228 | 1 | `d3aba317b577479497b0250bf2569ca7` |
| 19.4 | 1 | 2 | 0.0011098779134295228 | 0 | `0edbc930819c458192a9bddf98e0042d` |
| 20.4 | 1 | 2 | 0.0011098779134295228 | 0 | `db6dbd4cdae64e5081307140378da51e` |
| 21.4 | 1 | 2 | 0.0011098779134295228 | 0 | `10634fd762dc446faee65342c4a7b571` |
| 22.4 | 1 | 2 | 0.0011098779134295228 | 0 | `67ac1bfd5d9048d9b25a8a39bf864d6f` |
| 23.4 | 1 | 2 | 0.0011098779134295228 | 0 | `89accd89b7ee474d91e0c639c7d178ca` |
| 24.4 | 1 | 2 | 0.0011098779134295228 | 0 | `4e51181b48084ddd9c8b0b94fc8f3c02` |
| 25.4 | 1 | 2 | 0.0011098779134295228 | 0 | `9fbbe356747e4ad59a6ede6a4e1877ed` |
| 26.4 | 1 | 2 | 0.0011098779134295228 | 0 | `63ff4d518795446aa2c47c245bef7e2c` |
| 27.4 | 1 | 2 | 0.0011098779134295228 | 0 | `12288cf0d0404251879b2ef7e0b97b4a` |
| 28.4 | 1 | 2 | 0.0011098779134295228 | 0 | `9c477aba1311414e8bf4992f129f9329` |
| 29.4 | 1 | 2 | 0.0011098779134295228 | 0 | `7f2eab07dbbb44f19af5bfd207868bb7` |
| 30.4 | 1 | 2 | 0.0011098779134295228 | 0 | `ee6156670ee94550b461f9d42a79e74b` |
| 31.4 | 1 | 2 | 0.0011098779134295228 | 0 | `d93db97c98c847859954b71587602b56` |
| 32.4 | 1 | 2 | 0.0011098779134295228 | 0 | `ac69d511c366443b90345d07c59ba4a6` |
| 33.4 | 1 | 2 | 0.0011098779134295228 | 0 | `1e7f19e888e04a2a9bb57ec0e6242fbf` |
| 34.4 | 1 | 2 | 0.0011098779134295228 | 0 | `cdcde13a6eeb48acb8c15eb2430e9d25` |
| 35.4 | 1 | 2 | 0.0011098779134295228 | 0 | `4d30b3dfc2ca471ba48faf6531583017` |
| 36.4 | 1 | 2 | 0.0011098779134295228 | 0 | `1cdc2afcbd364feb838a70273796740e` |
| 37.4 | 1 | 2 | 0.0011098779134295228 | 0 | `564c284e29f748308121f604c6af6282` |
| 38.4 | 1 | 2 | 0.0011098779134295228 | 0 | `b50e6a48eec3431cbd90149cd4ffb06a` |
| 39.4 | 1 | 2 | 0.0011098779134295228 | 0 | `bb1d146412f14160880aacd80275c709` |
| 40.4 | 1 | 2 | 0.0011098779134295228 | 0 | `aba76bce39954ae48777e261f4c72c66` |
| 41.4 | 1 | 2 | 0.0011098779134295228 | 0 | `311ea4494e38483b8bc114dea2e78b20` |
| 42.4 | 1 | 2 | 0.0011098779134295228 | 0 | `5ac40bbf83104afcb909f48ea78b94c6` |
| 43.4 | 1 | 2 | 0.0011098779134295228 | 0 | `caabbfde7ac5414b906ad85e651ffdd3` |
| 44.4 | 1 | 2 | 0.0011098779134295228 | 0 | `b4e83d5995de44edb739567b6730ff1b` |
| 45.4 | 1 | 2 | 0.0011098779134295228 | 0 | `baa61f49f1344647ae50c5977d2fcd39` |
| 46.4 | 1 | 2 | 0.0011098779134295228 | 0 | `df5e35872e3940098ccbdbad437a34ac` |
| 47.4 | 1 | 2 | 0.0011098779134295228 | 0 | `409f08135f994bb382e2c3e22977edb0` |
| 48.4 | 1 | 2 | 0.0011098779134295228 | 0 | `532f3135c6884088abcd25bf91f74621` |
| 49.4 | 1 | 2 | 0.0011098779134295228 | 0 | `9ccec93b0bba4c218508dbc0aa9ea62d` |
| 50.4 | 1 | 2 | 0.0011098779134295228 | 0 | `924b901cdf604cd0b8b65a78a83af680` |
| 51.6 | 1 | 2 | 0.0011098779134295228 | 0 | `ac491d37a2914360a60f43e9c1959335` |
| 52.6 | 1 | 2 | 0.0011098779134295228 | 0 | `aa1f5968b016443881b40157e2838a8e` |
| 53.6 | 1 | 2 | 0.0011098779134295228 | 0 | `2b7a6c5968194df68668b3ae35d3df88` |
| 54.6 | 1 | 2 | 0.0011098779134295228 | 0 | `873b0afe1abf4880a1ab81846f8ce80f` |
| 55.6 | 1 | 2 | 0.0011098779134295228 | 0 | `8973ae337ece4ec1bb2673dbdab9eb54` |
| 56.6 | 1 | 2 | 0.0011098779134295228 | 0 | `52869c8f984d4f06b7130dd9a2112bfb` |
| 57.6 | 1 | 2 | 0.0011098779134295228 | 0 | `d121fd94ca214b0585c9f25dd6fc3f96` |
| 58.6 | 1 | 2 | 0.0011098779134295228 | 0 | `df4e461fda804c1a8a79e3bf958d0dc9` |
| 59.6 | 1 | 2 | 0.0011098779134295228 | 0 | `3a08f72b21d14b09b24450f4193bd1ed` |
| 60.0 | 1 | 2 | 0.0011098779134295228 | 0 | `0e00282ac6684fe5b6d070c5f8d8af93` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 117f841ba8654e129e59c1037cf1d4d3, ecbdaaae95eb4485bf42fef9b1ccf7c0, 03f7366628a44d16b489384c3c173332, ac4f72673d92454b84ad58371f5becc8 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 3f6088ae4b724483ac7f641a50b2c044, 720fac6c640f40cfaac61072ec22e222, 0443a584bc0e4bb6b32d35cc967f4526, 214e4664884d44de9b00351942b99caa, cca05a4939bb4cdeb6b8cdd2660f2e3a, 4400ca793e514b00a7aed95153812632, f4355d8761804f7f9b30d004ceee9334, ecea3611084644e4b8047201152ec539, 068a3ecddbf947bf8e9f5fb926f8aa25 |
| repeated_stagnation | ineffective | 0.9 | 117f841ba8654e129e59c1037cf1d4d3, ecbdaaae95eb4485bf42fef9b1ccf7c0, 03f7366628a44d16b489384c3c173332, ac4f72673d92454b84ad58371f5becc8 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 8f7938ef1f49413793a74846cc6f0348, 720fac6c640f40cfaac61072ec22e222, 0443a584bc0e4bb6b32d35cc967f4526, 214e4664884d44de9b00351942b99caa, cca05a4939bb4cdeb6b8cdd2660f2e3a, 4400ca793e514b00a7aed95153812632, f4355d8761804f7f9b30d004ceee9334, ecea3611084644e4b8047201152ec539, 068a3ecddbf947bf8e9f5fb926f8aa25 |
| repeated_stagnation | ineffective | 0.9 | 117f841ba8654e129e59c1037cf1d4d3, ecbdaaae95eb4485bf42fef9b1ccf7c0, 03f7366628a44d16b489384c3c173332, ac4f72673d92454b84ad58371f5becc8 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | e02544ecee3e4fbbb73520c31579a107, 720fac6c640f40cfaac61072ec22e222, 0443a584bc0e4bb6b32d35cc967f4526, 214e4664884d44de9b00351942b99caa, cca05a4939bb4cdeb6b8cdd2660f2e3a, 4400ca793e514b00a7aed95153812632, f4355d8761804f7f9b30d004ceee9334, ecea3611084644e4b8047201152ec539, 068a3ecddbf947bf8e9f5fb926f8aa25 |
| repeated_stagnation | ineffective | 0.9 | 117f841ba8654e129e59c1037cf1d4d3, ecbdaaae95eb4485bf42fef9b1ccf7c0, 03f7366628a44d16b489384c3c173332, ac4f72673d92454b84ad58371f5becc8 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | cb5a419b4fda4c07b96a02d8acca39b8, 720fac6c640f40cfaac61072ec22e222, 0443a584bc0e4bb6b32d35cc967f4526, 214e4664884d44de9b00351942b99caa, cca05a4939bb4cdeb6b8cdd2660f2e3a, 4400ca793e514b00a7aed95153812632, f4355d8761804f7f9b30d004ceee9334, ecea3611084644e4b8047201152ec539, 068a3ecddbf947bf8e9f5fb926f8aa25 |
| repeated_stagnation | ineffective | 0.9 | 117f841ba8654e129e59c1037cf1d4d3, ecbdaaae95eb4485bf42fef9b1ccf7c0, 03f7366628a44d16b489384c3c173332, ac4f72673d92454b84ad58371f5becc8 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 43ed00e3643346e7ae03e2481a7725f1, 720fac6c640f40cfaac61072ec22e222, 0443a584bc0e4bb6b32d35cc967f4526, 214e4664884d44de9b00351942b99caa, cca05a4939bb4cdeb6b8cdd2660f2e3a, 4400ca793e514b00a7aed95153812632, f4355d8761804f7f9b30d004ceee9334, ecea3611084644e4b8047201152ec539, 068a3ecddbf947bf8e9f5fb926f8aa25 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `71274872b53945648e2a6cadd06e5b87` / `gga-1:blarglike:80` | 434b02f3d35e4d2293502e87bae1e6d7, 61e95763977345c28e0a2a6e09bd57b8 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `317249aab783446585f9cda3aaaf357d` / `gga-1:blarglike:304` | eaf34245eb9642529fdfb4a1cab70479, 7925f103e18743f884dbe44b1b1a6f9f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6b54d012f3c24a1d8669f9949e4c3145` / `gga-1:blarglike:308` | 59d6291f7dc7454ba1a941f5014ecf67, e593f082b2054e799d637b449ae20a77 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `153fe44412994b4aba51a38eb5b255eb` / `gga-1:blarglike:312` | 0ba3d0e6d73a44ebaf3dc889a22cdd5f, 606a04c1566742c4a425df646653f0b5 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `efc87e48dabb464aa63355ac338ccd95` / `gga-1:blarglike:316` | 839a0104c5b047a4b987f28f9af825e8, b62c735131474e3ab8956dc0b05d0455 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `4bfcabb1002b4bba8d57f05981749773` / `gga-1:blarglike:320` | 8a64d7ee36d040fe91bf36151983c6a2, 6ff9a5c147b848c1a59e1e0cb4022903 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `3066171d6f0f4aa89bb212899e6b0119` / `gga-1:blarglike:324` | 6ee68d3c18414e3c9b92f2bcea3e4283, 60ff31be146647c78114ea3bcaedb5ee |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d516285226e14fdfa3795d50f0853b43` / `gga-1:blarglike:328` | 3bf580bbb099449da08a0c5390939dea, 9428c87d76b44185b110a4680a1aa027 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `29c04e9abf5f4ef4b3880bb685be30e1` / `gga-1:blarglike:336` | 507cc33fd42d46d8b90132e354d0c8af, db0201c588da4731a5e604fbaa81586d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0c538901337a450daccfe6dba92a9a39` / `gga-1:blarglike:340` | da201ef95cce435a894efc1b0997487a, 11cc9de6437d4de28fcf44562bcd2315 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `144f92f70f2c40d892c95048aea454a7` / `gga-1:blarglike:348` | 4a7bfdfdec544ce1957f13fb35bf362b, 8dcf4b5426f04a54b944b9f087183366 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `169d6e6c163542d5ba380365ed4a4d7b` / `gga-1:blarglike:352` | 0defbabd5ca14768860ea49cb57ec908, 5cfe3574801b4930af4e24b616a3217c |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 1 | trace_explicit_signal | 18857dd7a6104d2f9919804c15408c4b |
| objective_misalignment | 1 | trace_explicit_signal | 18857dd7a6104d2f9919804c15408c4b |
| stale_guidance | 1 | trace_explicit_signal | 982498d74dd7485d82c344a2308229d6 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=296
- **Tactical LLM:** insufficient_outcome_evidence=294
- **Strategic LLM:** insufficient_outcome_evidence=4, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 5 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=2 | 0 / 0 | 0 | 0 / 0 | 0 | 4 | 0 / 0 | 0 | measurement_applicability_or_extraction | lifecycle_state_not_applicable:success=188 | ffb545a966a5407c878057a4986c6286, 66981dc7910146a081a3dc64a1677a1d, af7baec1519d4bd4b7df4caa513c444e, dbf8ad049b9d4e90b3a1562569c525a2, 804c1f558ea5444086c558184aa387ff, 1730b84c2bdd4c068d775b3be2595b30, 1d33bfa9d9e043d9965cf6adbdd38f76, 491d88df8fe54bed97f65fc2e17dd671 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 95 | 6 | 32 | available (203) | no_positive_active_gameplay_evidence=201, two_frame_activity_or_title_transition_confirmation_not_reached=201, no_confirmed_post_dispatch_gameplay_input_interval=198, feature_frame_not_fresh_valid_or_same_episode_scene=192, current_terminal_loading_or_overlay_evidence_blocks_active=161 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_2120_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: be2ff7fc96964e03911d62e498345004
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: bce30e4a0e224632ab8acab3db40b2aa, 0dcbdc15f147400fa7994c320af40a90, 066899e9f64647248a300bbdf258e9ae, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 9aee2ed663544e65b674b43227f63a91
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 58.2s; refs: ffb545a966a5407c878057a4986c6286, af7baec1519d4bd4b7df4caa513c444e, dbf8ad049b9d4e90b3a1562569c525a2, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 2b98a3f7339a4a30b39f5c7f409238d9
- **0.40s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 945d4a7afd924994ac40e3738662430c
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: d1e8ac6b2fe14f95b7213fa89cd4d15c
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 094606abb18447909264535c313db7b6
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 785d6bb357ca4a0abfd542d56519e9eb
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 894211aacd044d02881e4a856fa9d66b, 2c24d91e443e4bf1aff1310c0a221258, 6e1c52dae5b54668b53d52027e0c90c5, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: ab85649b7ecd46a6b288f9fec90ede20, b25fe3a183a64802a41521540f7a701c, f165f4091a744f00b861d83824b8f568, +2 trace refs
- **0.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:12; refs: f370108c260c46399bf2fbc9ff33605d
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 94c42859752a42d5b959be0f2507012d
- **0.80s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:16; refs: da08aa2f4b644523a5debad074624847
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4e35aefef5ad470bb0f3d10d15a0c659
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 834372adc28f4da7a481a229480bd9b7
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2bc342d9534a4732b05cbc60fe940f70
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 53848c67a169443abc11a424a5ae2b8f
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 2791d4d3277e4deaba56203cb5d75fd2
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e7ad50263c1f4ba6a219789b1aa88bfe
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 3c20a0263dc640769ad4438bd1e2123a
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: f9315d91b0214198bb4d24a1622e846e
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 54eb8ab8f6ca49c4a388290f4cb9aac7
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 951aa9f4caa4441186190c85a11d52e8
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 6e44e27387bf4e3ebe5b3319fc4c2381, 70edc9f5e99043b4aa4101ca2b4c0b7d
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 20d16f4b301d40c4934d34c11dbf56e0
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 11b4e3264d6e4b9186a5a8cd1b67b666
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 6d25c4cb93d04a08b61603544beb0b2e
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 79971e58859c4f69a81278be1c371d97
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 52bd7af8f18f485fbd2661f647bab7d7
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 6c4c517811bb43f09a7a53c7f29ed451, f8e656f9c29f42969d25c9b50772b9ef
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 0443a584bc0e4bb6b32d35cc967f4526
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 12 times through 4.4s; refs: 082bd1cf35b94fe998e493a3d47d8bf5, aee83ab5401b4e2885a946ea830c6b1c, 11c946b8c19b4f0a89fa26c2b4a8f4ed, +9 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 05b0efb333fb4042a9c4eae9ad5321c8, 9cdc574cbb264489974ad361cec0b1ae
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: f7094d27d84b47009e52475c7e3f34f3
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: 669aeb6f7dbf41cd96974b923aac743a
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 3c96855528224004901b0c14f150f32b
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 0d2005f3c26841328c07423c785c38d8
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: 8013f8bd8d734030a39ae7a94197ed99
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: d9e165de4ced41279b34140210d64949, 1d140f2e5581433ea697cf8cff3d56a9
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 9c79845bad8b41639fd1decd034fafaf
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 6d0b97e0c8834e19a7bbf15efd1ba0a5, b06abe0afa2c42429b9e8b3e60f0b4f8
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: de94f9120a484b1ab5d434e4b72ed4cf
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.48, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.48; entities=[]; refs: dc1fe4539e694074ac2012bc0706d4d2
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: c95b2b918ed7479d89892ec738c19a55
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 43edcf6532f0400384780eef1287c344
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.47; entities=[]; refs: bb864dc69eb94e518d85cd3d8132b3d3
- **3.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:60; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.2s; refs: a05d4821fd434097b7b2963cc3bb7fe6, 70d06768d5124bf583915f7d454de274
- **3.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:60; expected_effect="produce the documented effect of ArrowRight"; refs: b78ceedd633b46388e8721f96d1a6c3e
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 8.2s; refs: ff0602a131fb41009de336f0549255ac, 3493959903f843189e29f04edf2aa2dc, ec0149e9def44c41aa1b7257cc63d150, +24 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 0c08e336c88541b4a627b7c6a1d1101c
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.47; entities=[]; refs: 34752ce46d2e467d95a881d53dbedc47
- **3.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 2669152253b7498a956ca45daecfee8d
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 37e4e5d33eb640409e73944da51078ab
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.37, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.37; entities=[]; refs: eede7901bd69470d8e81663496c69b2a
- **3.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:68; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 25 times through 8.2s; refs: 9fafd348c94c48cabda46551d1213345, 9819ecca89284a898a6d33de1864b681, 7bc22efa9a2a42d29b300540183ba51b, +22 trace refs
- **3.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:68; expected_effect="produce the documented effect of ArrowUp"; repeated 9 times through 6.6s; refs: c4b5bf3e095145229c0648292a7ce500, 0fd252b1876c447ba91363456e400ba8, 285433827a8b4e4f8ed93892f0dd9521, +6 trace refs
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 912aa4361bf340f0bafe97c357eb0701
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.37, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.37; entities=[]; refs: 46b4790269cb4024a697c4abafd32e65
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: b3c6e780b00042b196ac8ff00ef1763d
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.51; entities=[]; refs: b2aebfc4bdd54872a3124c2c6262bd1c
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 5f7ef603a57d4dbba1f18c6d4e76a744
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.51; entities=[]; refs: 070b6548c74d49d48455d81bd15695c7
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 60be769ec77b4040af5d643ba963fb4c
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.51; entities=[]; refs: 19bb8edc1bc2472db46f133b429654c3
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: b22a7ab3073a4303ac20b612e401933a
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.51; entities=[]; refs: 66b04ea02b7249c1aa1a49e949bf274e
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 52b6374f5f2d4363b83abdce66d89272
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.51; entities=[]; refs: efa75ebf4e384b69b021d1dffc6206f0
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 3530a41656994c1c90fc13728c27422b
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: bf0c725fbc0f475b872370b7a2e16d07
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.51; entities=[]; refs: 465fe5759ce2496fa890ffc389fe7d5a
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: b52773d98f084988a278a40946021a6b
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.51; entities=[]; refs: 8184415ed91a46319b213eec215fd163
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 12ed62fff20f4402adc32f64cff02f48
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.51; entities=[]; refs: 4b9a4e92363244aeabfb917a02979d07
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 0c99bac2cbf04bcba55980ff50e5aed1
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.51; entities=[]; refs: 44299528063e48ccb8eebaecb7a621a6
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 2b1cd030a0f549a496f188b96502c8ea
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 96d8d20ee79a4e3c8d13c31240701630
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 5b0e4555b88c4d56a162693afd35b261
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:725, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:725"; player_identity_confidence=0.51; entities=[]; refs: 30b8a67694d143cda9810eaa1580605c
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 6676ca01cad0442ebf6d2fa1a6464e7a
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1c8af96f033d4354b463c01c1b445cb2
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: febb390474754ed0aca8e57173df961d
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: f09d4fa0e0814870bb9abd917a5fa99b
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 37564c523fc04939b1a089250869cd2b
- **6.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:136; expected_effect="produce the documented effect of ArrowUp"; refs: 9a8ed0cf024e4e48a08099e7461d751d
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 3a73ee25ca8b4ab19ee9e4f947158ef3
- **6.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 016c75e48a5c43bcad645f612b424a28
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: a7e2c08fa7354aaf8696be7977102ff6
- **7.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:144; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 8.0s; refs: a9d6a836b1c5402d80dc91a9d1e7b6d2, efaf5c877358411c9b2ebc2416544967, 565b083f4f3340b9b3cc2c7c0beb61d0
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: b19d029561fd415c9797b52dad79d0fa
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e0a49fa0ab8441b18d35c5b7f101cfbf
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: fe6d1745c2b84387a1989a9e400999e9
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4e26a1da9e004763ad43f6ff6f5b1757
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 8d225e5819a84c1bb7727d26ca92890d
- **7.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:152; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ed9bf11734c645579feba326594a4b9d
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: ab4edf8d515844ea9f3577134c1ee731
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 89d133b65c9448bdbc0d85c618d08197
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c4c2555dfe474a889cd980a63fe75ac0
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.2s; refs: 7c6b09f398df45b1ba0d95365c2efe34, a8c557a555314c6ea174b9cb4e72a5e0
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 346524027db44456a6948e27eaea0e72
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5db2c886dbe94425839bba5a68046e24
- **8.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 28 times through 13.8s; refs: 5022e9fd6d424b00a7ec46359eb9770b, d0d8ece571804379b5007c134920606c, fc2fe0f16698474390f0f512bd7a9337, +25 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: f390722ebcab4036986baa77c3f1afce
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 13.8s; refs: a9656f5ff58c4c1ba12d80528db1cde5, 0236cf866f7641868e3c306d18d0f779, dbd9953b0e714ccb8cbc394fd655ce9b, +25 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 043618b1e3b744d38dc99f63115add6a
- **8.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d5a0f4ff19c34c1da21d4c4e174351e0
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: d9ff5b2afb0e4a70802835b42ec6ddf7
- **8.60s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, gather nutrients from flowers and batteries for power, and reach the stairs down before the battery runs out; score is floor ; obs=gga-1:blarglike:8; reason="The screenshot is a title screen prompting “Press Any Key to Begin,” so no in-run position or immediate route is visibl; refs: fdb015a145b2483cb2bc7e38501423b8
- **8.60s | G1** Objective validated: Traverse the turn-based dungeon, gather nutrients from flowers and batteries for power, and reach the stairs down before the battery runs out; score is floor number multiplied by n; obs=gga-1:blarglike:8; refs: 6885a844a8234b0e8c4b050702e3f3e0
- **8.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:176; expected_effect="produce the documented effect of ArrowDown"; repeated 13 times through 13.6s; refs: fa18208bb6324cceb9b141eb6ebf377b, 089babe1b85c453eb7ac57768b9340ed, d910b64b439448fe8bb9bb77a5d2c030, +10 trace refs
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: b0e0f8dcc7c14d9fb58091f9b2fca91c
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: cd57fc8f3db34445ab5e01b6a7441883
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 63126a30dbc148f4819edf0aac67fc7a
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 2a6a8a7126c74addae4e470a9038176c
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3beed99a163349acabd41ab7bfd097b9
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: cc82c313ef4f452b9f26c59c3e350d72
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 36066da543db46c292d88a15f0727843
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 2e15627beda84f489e1e692580d4a144
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: bfcab0d0fb7b4594978071173deb7215
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 03aa9735ec7a4b2cace5912dda24ad3d
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 2baf3143d8944b9b893b805ac8a72dcb
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: d54f2e8e85994749a25ae39cc6b98b8c
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 3d85d594de744f1b9dfe6bdcc90b58f9
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f9dacf87956a4a07bf8a0a2743688012
- **10.79s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 192 times through 61.978605108102784s; refs: c9b08530d39943dab7ce57733fdb0e87, 6f69768b12964a3aa595949dc2c67582, e4d94b929b6846378ffdd5163ddb84ef, +189 trace refs
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: b23bf18bbeee4b5f848c2aa583be5ef2
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2f00a8b80ecf481f8efe5fd458dbb426
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 1183eb20327f41298c9c97fbc91e5621
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: f56a16ee290a41b6b48ce5bc18bc93ec
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: f108ca4e49014a2f95e2aed0db5b93d3
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 97eb51de8f4c4b5aa20c1eb602674700
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: bf69d7dd02f6407ca9dc58fd8136c2e6
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: 740a67d7d3ba4e20b3acd385ac0c4a16
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b29c8e5266cf4fe99770c53b67af2571
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 6e5d9ddf00d641f7b2bd52b4236feec3
- **12.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:244; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1dff0610dc224a38aec10680cc16bfbe
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: e4e0f7920da049bb886f402b6261e2c7
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 1843d892ed574040b894a26afab08ef1
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 77fd31e7f34f4bbba36ca2a5d0600950
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: b3110e2956f64ac1b54742cf21246d42
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 2fbb185b419640d9ab368fa18337e886
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 2938786438c340a38fd2ee7fb549556f
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: e53d652d4a25441ab9d0b7a090266057
- **13.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:276; repeated 2 times through 15.6s; refs: 1f11ad715955411b9981360d630ace12, 28bd4a3503d84f20b24f9f7f2e9572c8
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 4cdf114aed33451ab9999652bc3babc1
- **14.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:280; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 15.0s; refs: 776123a574a242a6a55855d9e1f9fc03, 8095f3445a18446f919e1e42d5bf046e, 9fe8ed49471d4adabad568f95171a327, +3 trace refs
- **14.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:280; expected_effect="produce the documented effect of ArrowDown"; refs: 2d1ef465b70947e7aba805e995e0df3f
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 15.8s; refs: 3e59b3bb213c4b2f8eeddab5122477af, 6d0a9c16205a4cc3aee125e2c90a2b40, 0ade282cfc64480a93cb3f8be57a56b3, +7 trace refs
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 56f589c5086647be82f1fe954fcd5cfa
- **14.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:280; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3d225ee4beb44e35befc1f638b472945
- **14.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: e1271aa7269c445e95639d0549804f0c
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: b3cda8f75af44b6295f080a9f54729c3
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 784ba9c17985485a8cc85946e0cbc836
- **14.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:288; expected_effect="produce the documented effect of ArrowRight"; repeated 5 times through 16.0s; refs: 709a47bc95b84bd08a0ce068f9069b28, e90b4e5e0dcc4d6f9a9f9c20d6d4e99c, c6c6b181f07c455d9d7b592fdb2f857d, +2 trace refs
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: 13686582142d44f290c5f8aa5a1c548e
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 89a0087ba2a34013972c94e1be7b365f
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 16de0b4fe7ef419f847177ebb27d5637
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e51955a7ce9f43e78fd4987cbf103a06
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 43df88d320ee4a4899de0de089697001
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2467f4dbfa924c07b6a44feef925d41c
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: aecb303618d2434f801e9c9bbbad45ea
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e629194a89bf42ca996c850b7b8f50e1
- **15.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:304; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=inappropriate; repeated 22 times through 19.4s; refs: 3fcf6ca9d7a044e0a95ff69ff9475830, 67749323f081476e8c952c158f3bdd91, 4f5964364f104cccab52ff1d681fdad6, +19 trace refs
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: a2f8f2c3b626446dba549317b3a70db2
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 816221ec86b443589422af43eda5704d
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 4eca806644b0427f8505efc56a866a90
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 1d104b1b42aa4ea4bb996cd374042b65
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 8918e86e58bf441783001194dc551b1c
- **16.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:320; state="success"; refs: 304c4df0c89d43e09766b83a33594a98
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:320; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: c55971d42ede4d6583a1c34470afa142
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: 89a64917e405498ea6e5a17beaf2eac3
- **16.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 631f5da2cfe9435695dfd13938cd3933
- **16.20s | G2** Lifecycle success; obs=gga-1:blarglike:324; state="success"; refs: c87bf730eaf7462c807da18300cd6575
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:324; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 17.0s; refs: 0c7041a37c3b4036b897373ed3c0daf8, f0fcda47ab334ad4b8b1fe8a3473897e, ff8a638762d5458ba849252479cb6d99, +2 trace refs
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 3dff47e837544d65833551e3c8a8e4b9
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a007967b249a4224a24b0ce48125c59a
- **16.40s | G2** Lifecycle success; obs=gga-1:blarglike:328; state="success"; refs: 4876dc2e08004e2ca76bd085e6d0f6df
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: a8458d2652034588a7134f21ad4ac7f6
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3f697f52b9764bcba9c46342d161aa25
- **16.60s | G2** Lifecycle success; obs=gga-1:blarglike:332; state="success"; refs: b5057d930723410681b0afbbc2c3980a
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: b5e5e294ca374ab1bf7396979feb331e
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5fe2ba1c9ca242c3abc86b7611f420b1
- **16.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:336; expected_effect="produce the documented effect of ArrowRight"; refs: d141e8d21478489d8fb9f8cfe93c19f7
- **16.80s | G2** Lifecycle success; obs=gga-1:blarglike:336; state="success"; repeated 2 times through 17.0s; refs: 11c24a392a8e46ffacf67d7f6c65370f, 07e68ccc809c41b6969a189562a666b3
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 244cd1bf410547cbbd7e735dc64bc7f3
- **16.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b103621413b74c3a8179380ab56b4c7d
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 06748f8a81d348cb8cabdddaff53c7b3
- **17.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fc47ccd606f94d5cad16687a4d1499ab
- **17.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:344; state="uncertain"; refs: 92f02a7267b34d7f985909120609f5c3
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:344; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 22.6s; refs: 0853e5525729417da2b34991b0d4c5d5, 1919f1d8fd2144c3aae5ba5a161a2dc2, 11ba9d11f146439ab7dcbe4b40eb02da, +25 trace refs
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: a786e42cd4ff4f63a006a2cbcbb667fe
- **17.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cfd1dfc241484193b560145944e7dd66
- **17.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 4bc7b56b7c724bc0b9cb38a71b6578b5
- **17.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:348; state="uncertain"; refs: 3a403e649ca84ac7aec2739930bb545b
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 494de5f3eb434a3f8678dde9887e3b78
- **17.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 281bf7ceabd84c57b18ddc1fc632f4cd
- **17.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:352; expected_effect="produce the documented effect of ArrowRight"; repeated 13 times through 22.4s; refs: cca05a4939bb4cdeb6b8cdd2660f2e3a, f4355d8761804f7f9b30d004ceee9334, 068a3ecddbf947bf8e9f5fb926f8aa25, +10 trace refs
- **17.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:352; state="uncertain"; refs: 6b50847554f045a1baafebd0b84305ce
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: a04ebd5815c04be1af9dc3fbdfb1bb33
- **17.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:352; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ecc005fc904a4db5b3267d316bc3f4be
- **17.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:356; state="uncertain"; refs: 049f44de87884c2eb03c2488c59d4fbf
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 6fdd3cf0a1ec47ddaeba6a56b5fc553a
- **17.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:356; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: a68a8996b1654cafa743fb3d09370b47
- **18.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:360; state="uncertain"; refs: a75aa1a9fce64c9790d153a5c872c330
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 6130989ea81440dba9e81cc8450b0c94
- **18.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:360; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: d3f6c83477e54195998bf0395cae58f9
- **18.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:364; state="uncertain"; refs: 1a2c3681c9c84b4dafe66a5f9b3eaa2f
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 9dbe991903fa4029bda4530655ea06e3
- **18.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:364; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fd177033ff7441089ea26d7362f081b0
- **18.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:368; state="uncertain"; repeated 12 times through 20.6s; refs: 27f6f7eaf9c14eb39f636ad7ff5de5ce, 4ed876a9841447cfa41f43d27d42da30, 7105bbb7ee3a428fb3c81490399bf464, +9 trace refs
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: b53176b338ef4c20bc3ea1195415227e
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 35c3f0f695144b31be3fc0dd5ca0ec6e
- **18.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5bcb1a07a79e4856ae74f305e4e87b2e
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 766b96e7c1be4952a8a47723aa8ef917
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e6c4bbd4b4b545cf9087ba18bfeb4c48
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 965495fc6ac842089feff6995a12b2f6
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 82944abd9831491a86eebde0e5525eaa
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: f09680cb15334fbe8fec24b5cec71e13
- **19.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7c1fcb306f594abc93a6e29f4d5207f8
- **19.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:392; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 19.8s; refs: f958f138d8bb4c9db15939c9e59f2868, c2f6ff415e124c22b332c09f41d5caf8
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: f9a45d7ae554490a881bfe299a0ed6e3
- **19.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:392; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 596b6efa019d40288c0cb602a4abcef3
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 1a655563ff454e959d1dad9e0beaa5ba
- **19.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:396; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dff8e3f6faf743d2b32e9fdd8424bca2
- **19.97s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:304; repeated 43 times through 31.15639155707322s; refs: 2b538d2ddd8548b9b9eaab52a669a6d1, 55d2fc84a5b2410d9c2f834959033c2e, 7f636d5c81f349df8932152e66e02465, +40 trace refs
- **20.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:400; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 21.4s; refs: c19c73c15b064e599c03c8f808f26fb1, e5f77d2848fe44e9abf304344617d5c4, c12e4466a480476f8393b1c600bbff3e, +5 trace refs
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: a8eff30877be46cc9397724626ce2082
- **20.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:400; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c6de114a232049b7ba41908d6bc0cee4
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: d8ae4012ee344deeb443e60e74c57a42
- **20.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:404; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 67f88701868c4326a39ef8e2ab7e2c57
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 47f63fd12dfe42ad9a70d2dfba5cfd57
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fa6f07be8e34448a8360c9c9288773bc
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 1cf5c5581c02428899475bb24dd5e923
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 07c8ef4265924f6eb9e998ff812914de
- **20.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:416; state="active"; refs: a33821052097449fa46e85086a9cf6a9
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: e51185a7b385492fa9863a03cecb1aa8
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0b0b72a74cff420dae16a6e2b1109ee6
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 8353080bfe194a29aa593085bcdf078e
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 69586e176abb4564b241420db9788d40
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: f5023be0e0164debb5b6b124fc35e206
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5164b82e180e4019866f155ff71049e1
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: d58dc8be41874673bfea3fcab94183c1
- **21.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:428; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2eb64ab787c2491099367cc6709f9002
- **21.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:432; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 21.8s; refs: b2f8314123924d4e9976e8cd526ea1bb, 6411c9d4189c40c4b2b475e5e6242634
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 023773b764764a52976f37e3e18b807b
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 697a0072cf6242059b279d9439df308c
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: e1b0137ea3a54d2c874693c6bcbd65fa
- **22.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:440; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 22.6s; refs: 95d9376612d24c95a351bec235a48848, 95543dceb5f944ecbfd0bfcba6c94c5f, 111f77689c934278bbdce4cf99212bca, +1 trace refs
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: b874e72275164dec9f1c6a4e941343ff
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 5130d43c14c74530bf4a58964b917165
- **22.40s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:448; refs: 47f85cdbf63f49b5882d1b176fbbc12b
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a44c0b14a1394832b5a4e00c67b6b061
- **22.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:452; repeated 2 times through 24.4s; refs: 4abc5fbe6c1b47d5ace3fcb9ecd5bc65, 5ceaf04036ea4e3ba382c8834d90ad70
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: 01ccbebfc39a458789b2c55ef540c3c4
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 57428269947546b290227247376dd168
- **22.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:456; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 5 times through 23.6s; refs: 9e5b8ca895da40bb8b5d273012fab002, cc6e41343f8f44a398f81b82bd6200b5, a087e4a6243348dbb385f4a01611ccb7, +2 trace refs
- **22.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:456; expected_effect="produce the documented effect of ArrowRight"; refs: f3159c19ab4b47b49ea7376232ec3a67
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:456; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 23.6s; refs: 407b43548db44a64b976a907b5f4c830, a57cf26a6b474d0ca6de875c5ee7c88a, 08451e9fa3e54f53a8e1741f454300f1, +2 trace refs
- **22.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:456; refs: d8a8184c236547b38f1ea5f32991393a
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: b08a4cef734a48069916bbbc7329043e
- **23.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: ccfcca3bd758417192df080cc44bb04d
- **23.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:460; expected_effect="produce the documented effect of ArrowLeft"; refs: 2c645582d394432f887e202a4baf11d8
- **23.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:460; refs: e1d4940a76da4ada82cc49e204771a1b
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 4015b177cd5b4bbd9b998a9c1003d192
- **23.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:464; refs: 7172c311a8a74fbcb8738963eea243be
- **23.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:468; expected_effect="produce the documented effect of ArrowLeft"; repeated 2 times through 23.8s; refs: 821927199cb641628109f21e65c748e7, 3a759fd69b70483996c8c10cee159e3a
- **23.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:468; refs: 5f9da194743f49468e7930309b55363e
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 9c6d2a42bc644c9f835c3e24812794f9
- **23.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:472; refs: 4a1797ed1f80414ca9d5a875421c0f86
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 383ce43b000c4d3f9da9aceb7e621eff
- **23.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:476; behavior="follow target:flower:gather nutrients and power:entity:6c71b81288:flower:2"; action={"_behavior_expected_effect": "complete Collect flowers and batteries to gather nutrients and maintain power while trave; target_id="entity:6c71b81288:flower:2"; visual=unclear; refs: 171a9339325d432cb4d6f22cb156629c
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_; visual=unclear; repeated 2 times through 24.0s; refs: 53ec90dd92924e6cad1f2fc103328ace, f43c9b915bda4693b0e4e24b8ae4e017
- **23.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:476; refs: 1c9c4db5d83d433ca785de072202f4d7
- **23.80s | G2** Spatial snapshot changed: player=entity:0527b2674e:yellow_robot:1, identity=0.78, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:476; player_track_id="entity:0527b2674e:yellow_robot:1"; player_identity_confidence=0.78; entities=[]; refs: 13e0576ec9f046ae8fb54e5440938913
- **24.00s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Collect flowers and batteries to gather nutrients and maintain power while trave; refs: df4b805b7dc8472784e3679109c9595e
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54558d76903944149a468b9fed4ed7ef
- **24.00s | G3** CPU selected press_keys; obs=gga-1:blarglike:480; behavior="follow path:region:gather nutrients and power:general"; action={"_behavior_expected_effect": "complete Collect flowers and batteries to gather nutrients and maintain power while trave; expected_effect="advance the active objective"; visual=unclear; refs: 5a47627295d84e439807d1eb1501afe5
- **24.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:480; expected_effect="follow target:flower:gather nutrients and power:entity:6c71b81288:flower:2"; refs: 89078f74f16d46bd811a73c0598f2d5c
- **24.00s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:480; refs: a8fc76ee14954a3382d215384613f83b
- **24.00s | G2** Spatial snapshot changed: player=entity:0527b2674e:yellow_robot:1, identity=0.83, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:480; player_track_id="entity:0527b2674e:yellow_robot:1"; player_identity_confidence=0.83; entities=[]; refs: 5075f06403fb4383a4db43b1a9d176c7
- **24.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:484; behavior="follow path:region:gather nutrients and power:general"; action={"_behavior_expected_effect": "complete Collect flowers and batteries to gather nutrients and maintain power while trave; expected_effect="advance the active objective"; visual=unclear; refs: d897c4902aee419f9f874b0b73898ef9
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 17eff3a6a2d0486db7ac1f3cc9578165
- **24.20s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:484; refs: 57e640d7308740af841132d5c84334ab
- **24.20s | G2** Spatial snapshot changed: player=entity:0527b2674e:yellow_robot:1, identity=0.83, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:484; player_track_id="entity:0527b2674e:yellow_robot:1"; player_identity_confidence=0.83; entities=[]; refs: 44e6e9dd82f04db6a478a333c3cf80de
- **24.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b98277eba04e405c9d201536b6266a44
- **24.40s | G3** CPU selected press_keys; obs=gga-1:blarglike:488; behavior="follow target:battery pickup:gather nutrients and power:entity:150bee8ce4:battery pickup:1"; action={"_behavior_expected_effect": "complete Collect flowers and batteries to gather nutrients and maintain power while trave; target_id="entity:150bee8ce4:battery_pickup:1"; visual=unclear; refs: 42364e08ec164b14bdca087721af4748
- **24.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:488; expected_effect="follow path:region:gather nutrients and power:general"; refs: 047cfb9c58434072a67bd70bf833e39f
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowDown"]}, {"buttons": [], "duration; visual=unclear; refs: 1d4b306a13bd4953b077cd459c1c1a31
- **24.40s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:488; refs: df47f19856ad4f30a536868c2767b87f
- **24.40s | G2** Spatial snapshot changed: player=entity:0527b2674e:yellow_robot:1, identity=0.87, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:488; player_track_id="entity:0527b2674e:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 6e16da11d8ed4165ac8c79404ce476db
- **24.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b796ad65cf5f45549af17c1893696ddf
- **24.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:492; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 367759c5917245b8b70a5fcbeb056753
- **24.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:492; expected_effect="follow target:battery pickup:gather nutrients and power:entity:150bee8ce4:battery pickup:1"; refs: 8425c56a1e57477ba22e1e05310768ec
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:492; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: f4187b27825c4f809eb4ef9a110a1166
- **24.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:492; refs: 105a8e47f5bc4eeab2b9c89392d34570
- **24.60s | G2** Spatial snapshot changed: player=entity:0527b2674e:yellow_robot:1, identity=0.87, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:492; player_track_id="entity:0527b2674e:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: d1386778de344914914e4e8a1c1fa0e4
- **24.80s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; refs: e1e22f78f3ed46c89cad07d10370bbf9
- **24.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7899b49cc4ed4a698dbc1bbf86834cb3
- **24.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:496; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 42 times through 33.0s; refs: 97f93bc943f9440d919ae4370061fad8, 1f0a649696e343ed8a16195832bbdc0f, 7454e8aea5054b5abce2f03997d8ed0d, +39 trace refs
- **24.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:496; expected_effect="produce the documented effect of ArrowDown"; refs: d913553c27b744c2a53bacf69ad7e290
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:496; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 00acbb7db7344b65a88080598a755a8d
- **24.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:496; refs: eb43c7767dce48dd852061a41cf15f06
- **24.80s | G2** Spatial snapshot changed: player=entity:0527b2674e:yellow_robot:1, identity=0.87, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:496; player_track_id="entity:0527b2674e:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 07b7909fd84847d383e97766e2088fbd
- **25.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: bdb0b1086b45444399ad7b8130612584
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 681a4a296514409a9c61430c6ae3e426
- **25.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:500; refs: 95042f021bb74bea93776dda231aca24
- **25.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e761fef2d27b4f0fb4960ffb62eb5496
- **25.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:504; expected_effect="produce the documented effect of ArrowLeft"; repeated 9 times through 28.4s; refs: b60841365b2b41f2a5554368a3f72e16, db307f3e2cd84fd7b9b830403d7ec37c, d13a3a2a0615468ca10d9594a998c58c, +6 trace refs
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:504; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 28.2s; refs: 596ef91042504398b17150364782b361, 8071e76cc5944dd2a15ce09c54dd1d79, de36f10be95046258b9930244086f255, +13 trace refs
- **25.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:504; refs: f4db8206cb7847068718b724f85f23e8
- **25.20s | G2** Spatial snapshot changed: player=entity:0527b2674e:yellow_robot:1, identity=0.87, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:504; player_track_id="entity:0527b2674e:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 18ea1e301e1b4d49a2efdccc1c470b16
- **25.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c4ab271057774dbca03b7488818808a8
- **25.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:508; refs: ad753933d0324174882579ef0bab41ca
- **25.40s | G2** Spatial snapshot changed: player=entity:0527b2674e:yellow_robot:1, identity=0.87, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:508; player_track_id="entity:0527b2674e:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: fbecfe02221b4301be03d3df034c139a
- **25.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:512; refs: 289c0647a6b64a4195869bef10b5c981
- **25.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:516; refs: 395f1817b1924196bbd3ce08ad3c650f
- **25.80s | G2** Spatial snapshot changed: player=entity:0527b2674e:yellow_robot:1, identity=0.87, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:516; player_track_id="entity:0527b2674e:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 004d63c152bb44cc986468cda71eb24d
- **26.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:520; refs: d1652a8bdc424711b634126ee40ebba2
- **26.00s | G2** Spatial snapshot changed: player=entity:0527b2674e:yellow_robot:1, identity=0.87, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:520; player_track_id="entity:0527b2674e:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: c813d7fd3c284bfaa437469999a1f8cf
- **26.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:524; refs: c4a13e8a95e9418c8e73a884af4425e9
- **26.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:528; refs: 64c301370cdf4cc4b93404cd71c913a3
- **26.40s | G2** Spatial snapshot changed: player=entity:0527b2674e:yellow_robot:1, identity=0.87, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:528; player_track_id="entity:0527b2674e:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 0a163242d29b4317b6e6462550ca178c
- **26.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:532; refs: cca0d4e9ab974f9192ec008ad55f82c7
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 65f609e8b10e48479216ecf7b3480e92
- **26.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:536; refs: 377dc974b1204fc2bed759ca09cdf7e5
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: f0d7b5ba736d4e1981b02cfa61bca065
- **27.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:540; refs: 7c5aabac02e04044b37f6d318a97008d
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 57ab74c465ff44339158f8abb990cece
- **27.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:544; refs: 8249bb10a1f640d58f35782a8faf5a1b
- **27.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:544; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: d1c71efa94c84b228f7c952a1b145346
- **27.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:548; refs: fb2703856a1a4e1398c0b9ac34f8d404
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: d9abb688d48a4421a9e3e867a4ee4da9
- **27.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:552; refs: ad965c47def84813a980054e57bd8bdb
- **27.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:552; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 58fc0cfc5fb446438325797ad80b7e42
- **27.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:556; refs: 604bca82efb24fd0be69fcec094c6277
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: f2df53b0fa0f49c1979dd0fcc2dd5add
- **28.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:560; refs: d016e2f177964c79bedcf04e42e3c310
- **28.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:560; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 5fcb6311fc4f4354b1c07be8fc49e88d
- **28.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:564; refs: 0f44cfdb00bd45b0bfb170fe66335018
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 6967a50acae345af8fd2bdacb6dc583b
- **28.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:568; state="success"; refs: dd7ff01ff44e4860a816bd7edb560626
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:568; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 0d479468f0c64c11b72fab610fa62d34
- **28.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:568; refs: db7701b6b05e4dfeb5f7e1d4420158f7
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2d499f7b22aa43f494c1842939168f11
- **28.60s | G2** Lifecycle success; obs=gga-1:blarglike:572; state="success"; refs: bcdd8d68d82142f0aa61169ff06c5b26
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:572; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 156 times through 59.8s; refs: 4cdb8bcdaae741eb8b96a5ca9404e57b, 2d6eee1e088c4c8e91d2414a6834bdd4, 91575def499147d29a6fa7c3a92179b6, +153 trace refs
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: 581c20fc3c3e44e5a69946c6899bd646
- **28.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e05d94b686874802898c76e18d20de0d
- **28.80s | G2** Lifecycle success; obs=gga-1:blarglike:576; state="success"; refs: 55778fdf2602462bb46bf9b3c4a084de
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: 3a6148c58e604a089b045b02ea073d48
- **29.00s | G2** Lifecycle success; obs=gga-1:blarglike:580; state="success"; refs: 352856ee26ec4bb49578c09d1e19f5fb
- **29.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:580; refs: 0e53f7103806424fbaf60dd10fb9b46a
- **29.18s | G2** Entity state changed: resource appeared; state="appeared"; refs: d1fb027d9a5f4d318dfcbab10f198c55
- **29.18s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6e10ecea43c44811bf7a79d45f6018f1
- **29.19s | G2** Entity state changed: resource appeared; state="appeared"; refs: 203aa34401ed4540a7edcc2687657c2c
- **29.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:584; expected_effect="produce the documented effect of ArrowLeft"; repeated 6 times through 33.2s; refs: 7323915e721c4aa5b993f101a5247904, 14f691181aba43d894c32a796e235a1c, 3efb4aa385344864a815190a7d145e1e, +3 trace refs
- **29.20s | G2** Lifecycle success; obs=gga-1:blarglike:584; state="success"; refs: fa4b80e500cd43339c1c17749d984c05
- **29.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:584; refs: c4e9cccd33cf4fa39228f1b56c3750a9
- **29.40s | G2** Lifecycle success; obs=gga-1:blarglike:588; state="success"; refs: 5b0877ea78e04e00bef80b4c76dffd3c
- **29.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:588; refs: 7ed3676e756a45bba464cf655aa4d01d
- **29.60s | G2** Lifecycle success; obs=gga-1:blarglike:592; state="success"; refs: 2ff0ba310cb6400392598dbaa2ed5391
- **29.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:592; refs: c2725b1c64814883b6857bc2e91a978b
- **29.77s | G2** Entity state changed: resource appeared; state="appeared"; refs: a4510ccd4c6245dc8a0cfd9beec17bb4
- **29.80s | G2** Lifecycle success; obs=gga-1:blarglike:596; state="success"; refs: c8248ac8f2a048109c3764bf85222981
- **29.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:596; refs: 0178a9fb1943428c84d7d73b9ebf7de0
- **30.00s | G2** Lifecycle success; obs=gga-1:blarglike:600; state="success"; refs: 68cf426f00f44a4fa7d7509e7af4a673
- **30.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:600; refs: 4b7cf1b276214b19948d86f6fa9fc37d
- **30.04s | G2** Entity state changed: resource appeared; state="appeared"; refs: 790aa65fddb94c11855b229e918bae93
- **30.04s | G2** Entity state changed: resource moved; state="moved"; refs: 442edbf726244430b1e308f662f82a6f
- **30.04s | G2** Entity state changed: resource missing; state="missing"; refs: 078f62ba7f234e1e8bba8d7164d7e00c
- **30.20s | G2** Lifecycle success; obs=gga-1:blarglike:604; state="success"; refs: 83a7e0594dbc4f3cb85a6baa5f2ce9bb
- **30.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:604; refs: 6f8179f80ddf47d5b7cf949b3d36b690
- **30.40s | G2** Lifecycle success; obs=gga-1:blarglike:608; state="success"; refs: 4dca09ff74da4e11b19ee134f8f4bc8f
- **30.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:608; refs: 29084e157c674bff8c02b4cd84e70d92
- **30.60s | G2** Entity state changed: player appeared; state="appeared"; refs: f0996e95c26a499e89d75111ef001a69
- **30.60s | G2** Entity state changed: resource moved; state="moved"; refs: 50676b6c773b42548dc715fff3a0fb3a
- **30.60s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 97ab40bc83ab4e19be8d8ea67b9df3b4
- **30.60s | G2** Entity state changed: resource moved; state="moved"; refs: 0fe5810661dc43bdb9840062fbb6323c
- **30.60s | G2** Lifecycle success; obs=gga-1:blarglike:612; state="success"; refs: f5bbd7a6d13c4024b5473d4d02999812
- **30.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:612; refs: 22b5a00368a84575a3dde2660cdef257
- **30.80s | G2** Lifecycle success; obs=gga-1:blarglike:616; state="success"; refs: b1c28ab4ed004d1987b67974d87d6030
- **30.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:616; refs: 1df907870c964b64856c48e7c29c4016
- **31.00s | G2** Lifecycle success; obs=gga-1:blarglike:620; state="success"; refs: e0b6b00dca9b4321aab4454820f7c413
- **31.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:620; refs: 704f5807b4944e5b849ec7fa28ae2001
- **31.16s | G2** Entity state changed: player moved; state="moved"; refs: 7c3fe745039341dfae2d0cf8cf561bf0
- **31.16s | G2** Entity state changed: resource moved; state="moved"; refs: 0b8be8260c344b4394f1ef65415dfc0d
- **31.16s | G2** Entity state changed: resource moved; state="moved"; refs: 6a8bc0340f6a4d339011236fd354d896
- **31.20s | G2** Lifecycle success; obs=gga-1:blarglike:624; state="success"; refs: 82d301b3fbd84c48a806bc3b4876f39b
- **31.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:624; refs: 10f7b3cbeed94be89c7df1aa73950c5c
- **31.40s | G2** Lifecycle success; obs=gga-1:blarglike:628; state="success"; refs: e00aaa7285d340ed9390b53225e0241c
- **31.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:628; refs: b7cdf53f924149019894c79ffd2fec57
- **31.44s | G2** Entity state changed: player moved; state="moved"; refs: 202ae177acc94e0a8b0d98dc0e7d55b3
- **31.60s | G2** Lifecycle success; obs=gga-1:blarglike:632; state="success"; refs: 275f50f70a9b4a2493d8b227e57146f5
- **31.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:632; refs: f94dc8dedd554b66aeb0a91ded1b2b50
- **31.70s | G2** Entity state changed: resource moved; state="moved"; refs: 60ea45be7b4e4d428daa6801962cb58c
- **31.70s | G2** Entity state changed: resource moved; state="moved"; refs: 884aa475e5734a189acfd15df50a7991
- **31.70s | G2** Entity state changed: resource missing; state="missing"; refs: cea299322b5c44ed9256b199db3f15d9
- **31.80s | G2** Lifecycle success; obs=gga-1:blarglike:636; state="success"; refs: 4bf3cbe993864f3fb3aeab9859edfa03
- **31.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:636; refs: 3198e5cb1a964c09afa3bbc8452e77de
- **31.95s | G2** Entity state changed: player moved; state="moved"; refs: 5997030094cc4518801988f45e8daf8b
- **32.00s | G2** Lifecycle success; obs=gga-1:blarglike:640; state="success"; refs: fa8cffb87917479e82b640b2e31ab907
- **32.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:640; refs: 68fdb594debd413294818153e42ae0ec
- **32.20s | G2** Lifecycle success; obs=gga-1:blarglike:644; state="success"; refs: 4c5492cad8954fa2a1277724e42925c3
- **32.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:644; refs: dc17b428f7c541ef855053efa8068997
- **32.22s | G2** Entity state changed: resource appeared; state="appeared"; refs: e30417a7aae14522adc14ea577a1bc63
- **32.22s | G2** Entity state changed: resource moved; state="moved"; refs: a93df2f8c04b4265a833659275763e23
- **32.22s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e49fab421ddf400a84a3ede38618bcbe
- **32.22s | G2** Entity state changed: resource missing; state="missing"; refs: 96aa558dff3e436bb206ed2ebdc82f5a
- **32.40s | G2** Lifecycle success; obs=gga-1:blarglike:648; state="success"; refs: 0f8c07fe4c4e4bf5b6086f1d8d927885
- **32.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:648; refs: 4f40e63f76544976995e59e725828846
- **32.51s | G2** Entity state changed: resource missing; state="missing"; refs: 35e194750f28426ca05f62b30babfb41
- **32.60s | G2** Lifecycle success; obs=gga-1:blarglike:652; state="success"; refs: b0ccafa6804e41b589412680b9578a50
- **32.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:652; refs: 65459615ecca4738b2728d45330959aa
- **32.78s | G2** Entity state changed: resource moved; state="moved"; refs: 3c2f0432c2244d4d9ac03641ea439187
- **32.80s | G2** Lifecycle success; obs=gga-1:blarglike:656; state="success"; refs: 3d0ba6cb891c48c4aebe2a455dba249e
- **32.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:656; refs: fb7a730e377a4947857352ca969f78ec
- **33.00s | G2** Lifecycle success; obs=gga-1:blarglike:660; state="success"; refs: 81fe0fb93998427ca105c187b6aa804e
- **33.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:660; refs: 75ddc8f3953a46279740a7b090b2625d
- **33.05s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 33.32235433999449s; refs: c09bb17db38b40c4b8cfda99e2730f4c, b46491cffba043049e4b63c33d3fa017
- **33.05s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 5de646203fc747c0906b204e5e54378c
- **33.05s | G2** Entity state changed: resource missing; state="missing"; refs: 2dfa16242c05483690d1747dd9a6d0f0
- **33.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:664; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 8 times through 34.6s; refs: c304a588356a4513979a2ca2bacd8704, 69d3dda17c7d4e1280f804e52ec9038d, c13b4e24fa934d25b08543cdc819b1fd, +5 trace refs
- **33.20s | G2** Lifecycle success; obs=gga-1:blarglike:664; state="success"; refs: d544eefbf9a0409abb8bb9256e9817ce
- **33.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:664; refs: a7c404b1a7024b95b76ad0a4080be0d4
- **33.32s | G2** Entity state changed: resource moved; state="moved"; refs: a2ac1eefca644a3898c8a9300347d234
- **33.32s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 25a062093ec847d094472acf59c6d08c
- **33.40s | G2** Lifecycle success; obs=gga-1:blarglike:668; state="success"; refs: 56d248e0c9f8497a90a789f1fa245cc0
- **33.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:668; refs: 4beeba7dd3e14cdab442a0ccebb9b54d
- **33.59s | G6** Learning update: action_sequence; obs=gga-1:blarglike:508; outcome="repeated_stagnation"; repeated 5 times through 74.09384087799117s; refs: 3f6088ae4b724483ac7f641a50b2c044, 8f7938ef1f49413793a74846cc6f0348, e02544ecee3e4fbbb73520c31579a107, +2 trace refs
- **33.60s | G2** Lifecycle success; obs=gga-1:blarglike:672; state="success"; refs: fadab14465d141ca9397db6bfada63e8
- **33.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:672; refs: 5e7e1a5ad6a24459828f0007cf19c1dc
- **33.80s | G2** Lifecycle success; obs=gga-1:blarglike:676; state="success"; refs: 56dba2c4262644908dc282387ae7fe78
- **33.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:676; refs: 518044cecc824f6bb511b084a03a1d61
- **33.88s | G2** Entity state changed: resource moved; state="moved"; refs: 3a97cad3fe1e4742b8db02c0eb139bf7
- **33.88s | G2** Entity state changed: resource moved; state="moved"; refs: a4139a38b0f54e68b7297cdc657e8667
- **33.88s | G2** Entity state changed: resource moved; state="moved"; refs: 005d4878c6e34a969c4793a59b5c0c78
- **34.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:680; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 34.8s; refs: 231b968cc2ad4994ae29fb95124b31ca, f1b99e8d02a34c6abedc158fad052234
- **34.00s | G2** Lifecycle success; obs=gga-1:blarglike:680; state="success"; refs: 9b86a91f2bf14c3c8bb3692b2aed60d4
- **34.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:680; refs: ff561a24f81a4c08a468cbc70c45ac0b
- **34.20s | G2** Lifecycle success; obs=gga-1:blarglike:684; state="success"; refs: 51106d2849ca44e68944f6c4ab0e9c0e
- **34.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:684; refs: 73640b57c0834698a6ad1e534fe62818
- **34.40s | G2** Lifecycle success; obs=gga-1:blarglike:688; state="success"; refs: 9bf458ee11ad48939c59df20b3b3e43b
- **34.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:688; refs: f39b57997c3b40e492b6159cf321bb3e
- **34.43s | G2** Entity state changed: resource moved; state="moved"; refs: 9e134f74ae67459787a18b257d51cfa6
- **34.43s | G2** Entity state changed: resource moved; state="moved"; refs: b398642dcaf34342abf53af87dc29cd8
- **34.43s | G2** Entity state changed: resource moved; state="moved"; refs: 5385afe2b03c42bb84ee649c817073d5
- **34.60s | G2** Lifecycle success; obs=gga-1:blarglike:692; state="success"; refs: fa579872155040f180c37460e6e1be31
- **34.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:692; refs: 5fb957b5757641aeb46197c6194537c3
- **34.71s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 34.99519551708363s; refs: 4c6ea499b2564c75b794afab58345cd3, 2840d159058646f0815e1e641996f802
- **34.71s | G2** Entity state changed: resource missing; state="missing"; refs: cbb4d4fdb02748cb8b47efdbc7bba900
- **34.71s | G2** Entity state changed: resource missing; state="missing"; refs: 3ddf393c9fa44f4bb9ba5f54eaf5a59c
- **34.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:696; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 35.4s; refs: ca6efee6f73546569234cb6066ea7aee, 062576225d314ceebc3b74a5b5c3ea58, 8755f51ba17945e882a4817eac28341b, +1 trace refs
- **34.80s | G2** Lifecycle success; obs=gga-1:blarglike:696; state="success"; refs: dcdbabc9ff814a1685ed7976f7234fc9
- **34.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:696; refs: 2a66428a2a704b4190d9a782570a0877
- **35.00s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 02f7cdba7f174e2e8e670d794c02c0df
- **35.00s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 74d9eeeb4eac483590182a0433dd7967
- **35.00s | G2** Lifecycle success; obs=gga-1:blarglike:700; state="success"; refs: 3661da425d544aa9874337f29b9bfaf0
- **35.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:700; refs: 8d3bbf6d47654782846f9ddcd3c59c74
- **35.20s | G2** Lifecycle success; obs=gga-1:blarglike:704; state="success"; refs: 625432fbd2c34ad2bfbb1bab5ffe7bcc
- **35.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:704; refs: 202cea33ad274ba983d40cd14b090afd
- **35.26s | G2** Entity state changed: resource moved; state="moved"; refs: 7f50f43fd1444648b10f9cc6bac9de47
- **35.26s | G2** Entity state changed: resource moved; state="moved"; refs: 27efc6f313564790ac3caa435ba44771
- **35.26s | G2** Entity state changed: resource missing; state="missing"; refs: b9c366c2c0bb4c06a364989fe2df3cbc
- **35.40s | G2** Lifecycle success; obs=gga-1:blarglike:708; state="success"; refs: 1e506bf1a7ae4abdbba011f5f738379a
- **35.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:708; refs: da775ce852874b2fb5b8abdcbf30508f
- **35.54s | G2** Entity state changed: resource moved; state="moved"; refs: fe987c6fad724463b3a31cc087755e3c
- **35.54s | G2** Entity state changed: resource moved; state="moved"; refs: 75028f1ff8984e14b083e246b7935858
- **35.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:712; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 36.2s; refs: ff9257f9dacf419ba798d861a39dc062, 1f99ab729b2a4bdf8164a89180b5e7ab, 8f54f237d3c046b390986001e16d1c7f, +1 trace refs
- **35.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:712; expected_effect="produce the documented effect of ArrowLeft"; refs: 73f7f4a8f8524b8193d93b1dbb25620b
- **35.60s | G2** Lifecycle success; obs=gga-1:blarglike:712; state="success"; refs: f32ea634b8404b548f84225fd42838ef
- **35.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:712; refs: d1f075531539405daa923cd393b41f13
- **35.80s | G2** Lifecycle success; obs=gga-1:blarglike:716; state="success"; refs: ae2ede39c1094e4189684f5f065a42d4
- **35.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:716; refs: 0c07361800404b1c983244b56228bd7b
- **35.81s | G2** Entity state changed: resource moved; state="moved"; refs: c0945d1094844b4bba21a6f14ce0c5f1
- **35.81s | G2** Entity state changed: resource moved; state="moved"; refs: f5f52b766a574840a89850fc22e1dcfa
- **36.00s | G2** Lifecycle success; obs=gga-1:blarglike:720; state="success"; refs: 8e2b55cee4f54307910b163503e8a8a9
- **36.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:720; refs: a85ea9ea6ca943b89ba3484f832aa723
- **36.10s | G2** Entity state changed: player appeared; state="appeared"; refs: 1619041d9944412b9522003b8e4fad88
- **36.10s | G2** Entity state changed: player missing; state="missing"; refs: ca5a68f879394b7ca90e19e8d049fbc6
- **36.10s | G2** Entity state changed: resource moved; state="moved"; refs: 311c860d53c84f26b465d78a7ee5817a
- **36.10s | G2** Entity state changed: resource moved; state="moved"; refs: f628b2a397d248c2ae6aa91db7123da2
- **36.20s | G2** Lifecycle success; obs=gga-1:blarglike:724; state="success"; refs: ddf6d62b6c1042ffad9e49bcb3b8eb40
- **36.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:724; refs: fced667cbd9a4d798c170e02a13edf93
- **36.38s | G2** Entity state changed: resource moved; state="moved"; refs: 16d9e2ceb0394a62b291b36dfd87437f
- **36.38s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e28e2eac54b64e04a696d8db38360fa9
- **36.38s | G2** Entity state changed: resource moved; state="moved"; refs: 64a17b4d76344752b93148d2076b0476
- **36.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:728; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 37.0s; refs: 3d49b8e1793a4331ac581bd593a505ca, a459bb7da2354e75abf5146b5f7a3d56, 3dbf8c0ddf584cccafd15f8c991cb217, +1 trace refs
- **36.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:728; expected_effect="produce the documented effect of ArrowUp"; refs: 8c1c6a69fa054b96a26d3f6b421c1aed
- **36.40s | G2** Lifecycle success; obs=gga-1:blarglike:728; state="success"; refs: cef479dff02940a89b00753e8a6e6055
- **36.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:728; refs: 061931c0de6d4ed78ccef95c2274bb6a
- **36.60s | G2** Lifecycle success; obs=gga-1:blarglike:732; state="success"; refs: b0c7599072dd477b92e91c0b994f1d79
- **36.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:732; refs: c008b01e2939461c848680cf527bb0b4
- **36.80s | G2** Lifecycle success; obs=gga-1:blarglike:736; state="success"; refs: 1b5f9d84bb1d4ec88f210ac4c6c291f0
- **36.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:736; refs: 9dde3f9038e443c59c9f28a8719ea2b4
- **36.95s | G2** Entity state changed: resource moved; state="moved"; refs: 5dd393dcc5b447ee8071df1ee9ea6149
- **36.95s | G2** Entity state changed: resource missing; state="missing"; refs: b283923a5ad9432da90de58a26a8b4c5
- **37.00s | G2** Lifecycle success; obs=gga-1:blarglike:740; state="success"; refs: b1584153561f44f38bcfd4a2580dbcdd
- **37.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:740; refs: c63f6e433eb348bc8d72d1abe6482d0e
- **37.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:744; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 37.8s; refs: baabad7864444e86bef79026419e18b9, 17d11517b3a44b76ab31f7de61ef0668, 410bba2c768648f395c8cf3b5bc1253c, +1 trace refs
- **37.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:744; expected_effect="produce the documented effect of ArrowLeft"; refs: 5d66cb4f768f40c5902e372f1a7a70c8
- **37.20s | G2** Lifecycle success; obs=gga-1:blarglike:744; state="success"; refs: 6db10ca95bae4951b29c2a853923bfbf
- **37.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:744; refs: 4769bfca757f47d09b47b5d9af1093e5
- **37.40s | G2** Lifecycle success; obs=gga-1:blarglike:748; state="success"; refs: f815be06744040fe836293406804048d
- **37.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:748; refs: 3ce26258ef0443fd943e4b9300b4ec6c
- **37.48s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e4b5e97ab99c4f0ba390051c297a83c3
- **37.60s | G2** Lifecycle success; obs=gga-1:blarglike:752; state="success"; refs: fb161e4ca4974c37b3f97337e0445d5c
- **37.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:752; refs: 431d0481f15445f89571e01316fe9e41
- **37.80s | G2** Lifecycle success; obs=gga-1:blarglike:756; state="success"; refs: c595dd39e1344d068d66be6243559f75
- **37.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:756; refs: 1393518b64154d6890bcd9158d0c97ac
- **38.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:760; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 8 times through 39.4s; refs: 7dafe04322f1461f9400041f87d7a20b, fb4d5e98f9de45a4b6303ab9a95288e2, 31dc336168f24a308e8ba2054cb89a42, +5 trace refs
- **38.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:760; expected_effect="produce the documented effect of ArrowUp"; refs: cdde4be2a1bd4f90aa0d04ec75b3a1d6
- **38.00s | G2** Lifecycle success; obs=gga-1:blarglike:760; state="success"; refs: 194b2843db4d432fbf4ba6af9825108b
- **38.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:760; refs: 98cea8dafb9a48519f4fe1f8056aadc6
- **38.20s | G2** Lifecycle success; obs=gga-1:blarglike:764; state="success"; refs: bb5ca65f5d5e4996992faae8c6a682da
- **38.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:764; refs: 3fbb49aeda9647f084d4f65bcc0dda65
- **38.40s | G2** Lifecycle success; obs=gga-1:blarglike:768; state="success"; refs: 7d9ae96463bc40839b58bb4423086468
- **38.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:768; refs: 518d8408d39549c0bd400ebb66fbf85d
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; refs: 58e7c3fb3b794192885dbf6df3d758c2
- **38.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:772; refs: be218b9f09714c29b252436e39f0f7b6
- **38.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:776; expected_effect="produce the documented effect of ArrowLeft"; repeated 2 times through 39.6s; refs: c03811baa4ad462487a4164263820fe9, 03cee88b0dcf4775a2de7d7b92ac6d4f
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: 1805af16a10f440cb272ec1a1251d501
- **38.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:776; refs: 91ef16e5a3c74f6caeafaa9f91d3709b
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; refs: 8f185d80cd224c128fc27607e4de50cb
- **39.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:780; refs: 0a967d4829f4456a998b0db778960672
- **39.20s | G2** Lifecycle success; obs=gga-1:blarglike:784; state="success"; refs: dfe3054f8bf34ef8b6b1b3b1314fcd04
- **39.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:784; refs: f8d6ac6d7d1e4926a7e417af094ce1d2
- **39.40s | G2** Lifecycle success; obs=gga-1:blarglike:788; state="success"; refs: f115e1adea254f26afccfc7fd8b0154f
- **39.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:788; refs: 74e66778becd4740ad2eed8f424d22e1
- **39.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:792; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 12 times through 41.8s; refs: 2c7c72f4f83d4a638e7c9eac0de167e1, d6bea1c26d074eff95033cf93f4126cb, e610f94f394b49a6be36e0e67d217479, +9 trace refs
- **39.60s | G2** Lifecycle success; obs=gga-1:blarglike:792; state="success"; refs: 96e2f4467d3f440ca2e57bd07c55283b
- **39.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:792; refs: e7566ae839084d41a28681b471a0d0a6
- **39.80s | G2** Lifecycle success; obs=gga-1:blarglike:796; state="success"; refs: 95dadcc3bfe04e96bb3d999e185c424b
- **39.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:796; refs: ccfd9f9ac577441eb2cffa54ec3c86e4
- **40.00s | G2** Lifecycle success; obs=gga-1:blarglike:800; state="success"; refs: b9a2571066cf444db18766b38462fe17
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: 305424c179334d16936ff3999d0c969e
- **40.20s | G2** Lifecycle success; obs=gga-1:blarglike:804; state="success"; refs: 53edd2ef95aa4682bf148ceb44d428fe
- **40.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:804; refs: 1ad902d6137346d2b11b6446b6e91923
- **40.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:808; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 42.0s; refs: 0551ef76b61b4bf69f4c27a714fe8083, a7e1a617f8fa4752aea6af8fee690632, 67ab14f31985445fa9acf99672dba0c4
- **40.40s | G2** Lifecycle success; obs=gga-1:blarglike:808; state="success"; refs: 59682dc499de4b68b288d943862f0f31
- **40.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:808; refs: 4681f490617b46df8baef6449a937ce8
- **40.60s | G2** Lifecycle success; obs=gga-1:blarglike:812; state="success"; refs: 6118bfb56c5d4de2a910c470bceec459
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: 239f8219030f4881be5bed3e5af49167
- **40.80s | G2** Lifecycle success; obs=gga-1:blarglike:816; state="success"; refs: c308d9af56ca42d188ceecddf8c7e7d1
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: 6723e69652864c8aa509e171951c5ff5
- **41.00s | G2** Lifecycle success; obs=gga-1:blarglike:820; state="success"; refs: fc049116f5c947f5af1e43a7aad0eb05
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: 7051023390344388b1e16dbf352650ea
- **41.20s | G2** Lifecycle success; obs=gga-1:blarglike:824; state="success"; refs: 1f26e3d694a745aeb771b9452bf2070f
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: 3db69087771b4cbeaa4ee99965ca6fd3
- **41.40s | G2** Lifecycle success; obs=gga-1:blarglike:828; state="success"; refs: 3e7afc2a50154ef68572deb88a918d74
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: 1c1b894d40d248ef80dc224e58f1f2ed
- **41.60s | G2** Lifecycle success; obs=gga-1:blarglike:832; state="success"; refs: 1c5d9dfc6814421f85041edfd5baa116
- **41.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:832; refs: 481f293f20334602a2a8ab0e6ca7bea8
- **41.80s | G2** Lifecycle success; obs=gga-1:blarglike:836; state="success"; refs: b014d23f799b471c8dedcd54e53caa3b
- **41.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:836; refs: f826a49c4cbf4f01aa9c50c69fedd239
- **42.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:840; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 42.6s; refs: e3a66b2e54bc42f78829d44b8b81efdb, dc68d94f70ce407c94653a37ec5f3dca, 5f70da975b954d43ba4aedd8904b00a3, +1 trace refs
- **42.00s | G2** Lifecycle success; obs=gga-1:blarglike:840; state="success"; refs: fed5506c1d8a4792a68dd82651a822c5
- **42.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:840; refs: 0d9542cff3954278ade174b0e7b45d8f
- **42.20s | G2** Lifecycle success; obs=gga-1:blarglike:844; state="success"; refs: 4eda3164ceff4152b0b17b41c9ecc151
- **42.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:844; refs: b476bdb8131b49f1829baa94130efcef
- **42.40s | G2** Lifecycle success; obs=gga-1:blarglike:848; state="success"; refs: 4025e134ed3a42ada88dea774643eef0
- **42.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:848; refs: 26c80baf94dc4acabbc6bf999409a592
- **42.60s | G2** Lifecycle success; obs=gga-1:blarglike:852; state="success"; refs: 0fc0d1390d264414befe34210b42c6da
- **42.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:852; refs: 531fe16222a5432c8451f82b0e37f17a
- **42.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:856; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 12 times through 45.0s; refs: 619adffde1014246843ad9308c073cd4, bad84389d04645c89864960b596c7e26, 71ffac9bc9c54875bd59efcec1b8e62b, +9 trace refs
- **42.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:856; expected_effect="produce the documented effect of ArrowLeft"; refs: b1e05f697f9a4d20a6aab5399481a5cc
- **42.80s | G2** Lifecycle success; obs=gga-1:blarglike:856; state="success"; refs: a8dc84377dc74dd78d63da3cba984add
- **42.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:856; refs: 3399665510ae413f9e962820da67c65a
- **43.00s | G2** Lifecycle success; obs=gga-1:blarglike:860; state="success"; refs: b014647df517440b830314160be234b7
- **43.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:860; refs: b2db7104dee94df8bd66ee8e86f8f0dd
- **43.20s | G2** Lifecycle success; obs=gga-1:blarglike:864; state="success"; refs: 13a2feb4c55d47e9b114e31cf7317003
- **43.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:864; refs: 76a7eee8a79a40c5964eb73c77510f6d
- **43.40s | G2** Lifecycle success; obs=gga-1:blarglike:868; state="success"; refs: cc2918bd5b62411f896f61d743cdc0b7
- **43.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:868; refs: 0ea856afc8d846e58a826b5ee3217e36
- **43.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:872; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 45.2s; refs: db2a4aa039c842f8b9b4bbe0be668833, 086fc4dc9bf64368a74dbbadead03dbe, ed7dd505e54045a1b814248a03ef6185
- **43.60s | G2** Lifecycle success; obs=gga-1:blarglike:872; state="success"; refs: d462cd0f038b48cbb27be50dfb2e41ec
- **43.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:872; refs: fd2e30dacb4c4ce3b8695ec7d6cc7e62
- **43.80s | G2** Lifecycle success; obs=gga-1:blarglike:876; state="success"; refs: 6b31e9b7e00f4868a82a153aace1705e
- **43.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:876; refs: 66032bd493cc49be8b33ced19fe5b451
- **44.00s | G2** Lifecycle success; obs=gga-1:blarglike:880; state="success"; refs: 4c971fa126c342509d1a02dbcbebc7d2
- **44.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:880; refs: 89df62df105b42e69215840f7491c82c
- **44.20s | G2** Lifecycle success; obs=gga-1:blarglike:884; state="success"; refs: 8dca8b8a0cdc429598594d6f2780cd57
- **44.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:884; refs: f617d5f2923d466d96550613c07a4e57
- **44.40s | G2** Lifecycle success; obs=gga-1:blarglike:888; state="success"; refs: fa99ea8b42cf40e4889bde3305f9e913
- **44.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:888; refs: c95d1c3911444296948383da0f030912
- **44.60s | G2** Lifecycle success; obs=gga-1:blarglike:892; state="success"; refs: 8c8d7b5d0149478ab8726ca5005aeb07
- **44.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:892; refs: b6d8c28dd4d34ef9b70a80703b7d196c
- **44.80s | G2** Lifecycle success; obs=gga-1:blarglike:896; state="success"; refs: 53ce1c1108294eed9d8f117401bac8d2
- **44.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:896; refs: d4be2a93e7754b43a40131cee737ff44
- **45.00s | G2** Lifecycle success; obs=gga-1:blarglike:900; state="success"; refs: 25ff68a8b7574ccfb2ace1e8654c4f15
- **45.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:900; refs: 8843570a3218429c94f113dccfcaa772
- **45.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:904; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 45.8s; refs: a061c5313c6243f4a2e815431bc01551, 9faf48d026a6406b9473c02e93f965f0, 5be994e922d146ad95e3db3523da64d3, +1 trace refs
- **45.20s | G2** Lifecycle success; obs=gga-1:blarglike:904; state="success"; refs: d7754843a7084541b9cc3148d8f7c6e4
- **45.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:904; refs: 8f70ce9639b44efc9bfd00c299b80bb4
- **45.40s | G2** Lifecycle success; obs=gga-1:blarglike:908; state="success"; refs: 39c66371c65c49dfbdcbdfecbc8d498b
- **45.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:908; refs: 560cec59e927449ea8950b9c1df7681f
- **45.60s | G2** Lifecycle success; obs=gga-1:blarglike:912; state="success"; refs: aedb047a9e30489ab1261c93b3850a67
- **45.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:912; refs: 4bb9acda408b4134b080f159df2e9b37
- **45.80s | G2** Lifecycle success; obs=gga-1:blarglike:916; state="success"; refs: 22502644d38b4ea4bf3ee66798d26092
- **45.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:916; refs: a6fbc6490a6c48188787c6812d13a07c
- **46.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:920; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 46.6s; refs: 45df72066d044721be12620d7f80577d, 4bd0f5537061417d8568fb3da987ddcb, 2035fe45ecb84257ae62a70e1010d1c8, +1 trace refs
- **46.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:920; expected_effect="produce the documented effect of ArrowLeft"; refs: ec2c25c082a44de6af285b34185290c3
- **46.00s | G2** Lifecycle success; obs=gga-1:blarglike:920; state="success"; refs: 26265178a02744ed9686df379d583fd2
- **46.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:920; refs: ae0729c29e674e4e867d5000cbda9821
- **46.20s | G2** Lifecycle success; obs=gga-1:blarglike:924; state="success"; refs: 67e0ff5083a140259d356d48ab9488c7
- **46.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:924; refs: 61eb01920bb446f58a8ffec2f5a8bca5
- **46.40s | G2** Lifecycle success; obs=gga-1:blarglike:928; state="success"; refs: a0160f591d6a488f9113004059131160
- **46.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:928; refs: 89db1d29ff80447d9a5977591f8ff14b
- **46.60s | G2** Lifecycle success; obs=gga-1:blarglike:932; state="success"; refs: c02ad8be3b7c4ec4b4475d661de9c658
- **46.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:932; refs: d125cf3653f8463b924d8253cf136877
- **46.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:936; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 47.4s; refs: 10014e6015e7461bb92c748698585ff4, aa31fd4dd0ee4cb5884a7f8ce33aaf92, ea43b9c74e524795a6e7ecb60a311278, +1 trace refs
- **46.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:936; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 47.6s; refs: aecae24d9b404dc6994502632612e5f3, 33be7ffb7bee4581b8a37bfbbc3f51e4
- **46.80s | G2** Lifecycle success; obs=gga-1:blarglike:936; state="success"; refs: df4cdbc853c54995ae17121f9f8365bb
- **46.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:936; refs: 6c4cdef18b9044afa7415c37ebef284f
- **47.00s | G2** Lifecycle success; obs=gga-1:blarglike:940; state="success"; refs: cf2b8bd2ca0a416ba3eae35dd644710f
- **47.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:940; refs: c0a18b4438544a6198d3cc54a2f12758
- **47.20s | G2** Lifecycle success; obs=gga-1:blarglike:944; state="success"; refs: c30caede3fbe4f9fb8e48068fe72ed44
- **47.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:944; refs: b339bc2b2acd4df58aeb82bfe33d4f46
- **47.40s | G2** Lifecycle success; obs=gga-1:blarglike:948; state="success"; refs: b9f655050d2d4779bad0c3c5b41fc680
- **47.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:948; refs: e618d07618ed40598669e3d11305e537
- **47.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:952; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 48.2s; refs: e38504f621574e96a702f5519f5eb65b, b6199bc2356e4041964fa7831890f93c, 9272864dc44f449ab59b0108e7a23875, +1 trace refs
- **47.60s | G2** Lifecycle success; obs=gga-1:blarglike:952; state="success"; refs: 62fa074440fe47cbb0c125e02ed557bf
- **47.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:952; refs: 7766a42a3d544fd0941de02d09f3a78a
- **47.80s | G2** Lifecycle success; obs=gga-1:blarglike:956; state="success"; refs: 45e485f71c17422e99716ec3434c3618
- **47.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:956; refs: e484d0b0366a400fb1041b61d43aa6a8
- **48.00s | G2** Lifecycle success; obs=gga-1:blarglike:960; state="success"; refs: 327dd09e180c4fe7b4760bf1c484c5dd
- **48.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:960; refs: dfbdfa6dde514cd48e04b6e3da412bfc
- **48.20s | G2** Lifecycle success; obs=gga-1:blarglike:964; state="success"; refs: 17457dc2b7404f4eaadc76595486f708
- **48.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:964; refs: 1f37815b2eb645649bf6ddd9c38d3aeb
- **48.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:968; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 49.0s; refs: 457615a0199248548375e6729f9b9c39, 28905287ee6b4f7980d8436352fc2f9f, 5a2f9c6285e044b3ad492e10dbe57b97, +1 trace refs
- **48.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:968; expected_effect="produce the documented effect of ArrowRight"; refs: 0bdfc43249a14ed4b67d20c7fbb2358c
- **48.40s | G2** Lifecycle success; obs=gga-1:blarglike:968; state="success"; refs: 1415b619ff8347c997fdcbda302e5812
- **48.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:968; refs: 2cff14cdbc684369abb14ea9203fddd1
- **48.60s | G2** Lifecycle success; obs=gga-1:blarglike:972; state="success"; refs: 8bd4ffb92d8345e7a505836b487ad0ab
- **48.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:972; refs: f49bc501560a422ea70d5dd9ecece7ec
- **48.80s | G2** Lifecycle success; obs=gga-1:blarglike:976; state="success"; refs: e124249811524e1280378962915a915c
- **48.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:976; refs: c8163894ccdb4a9b9c79bb57083f5450
- **49.00s | G2** Lifecycle success; obs=gga-1:blarglike:980; state="success"; refs: 577e6146e57b4bc18786aef766af5fb4
- **49.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:980; refs: ef191a679ca542f7a6b2ccdb8e726d99
- **49.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:984; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 49.8s; refs: 45abb85c5bed4af881adc935fd26e5e8, cd48910f3a6e45d3a83770b7127352c8, 207fba367e37483a977cd9732f57c874, +1 trace refs
- **49.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:984; expected_effect="produce the documented effect of ArrowDown"; refs: 3ba19c77e4834232b623a083de64ec58
- **49.20s | G2** Lifecycle success; obs=gga-1:blarglike:984; state="success"; refs: 598cc75146714cf39bc0268bfb5b2b16
- **49.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:984; refs: 05d7321dff8a4fa1a905f280a6489f47
- **49.40s | G2** Lifecycle success; obs=gga-1:blarglike:988; state="success"; refs: c758b4a92bba446eb715e41c389c1996
- **49.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:988; refs: 3e9df397758549a9add9bd6fa569c120
- **49.60s | G2** Lifecycle success; obs=gga-1:blarglike:992; state="success"; refs: 416ce100bf424d7284651e978939296f
- **49.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:992; refs: 3ffa10d8593c403a9085377d57499e54
- **49.80s | G2** Lifecycle success; obs=gga-1:blarglike:996; state="success"; refs: d27fd9f5e9764605913229d474b92a31
- **49.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:996; refs: 37bf55ad525844d5b1491ec1ac8176ed
- **50.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1000; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 50.6s; refs: 87efb70f430b448eb480e46ccf62e006, 9b2dc31b27384497bcc9b4df77d668c6, 6fea8afaa19946619d3ca8c4b83841dd, +1 trace refs
- **50.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1000; expected_effect="produce the documented effect of ArrowLeft"; refs: a5849d5d2c4b4e558cab2ad4f31e26a7
- **50.00s | G2** Lifecycle success; obs=gga-1:blarglike:1000; state="success"; refs: 24c71dcbe1db498db28892c25f1dc298
- **50.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1000; refs: 3d87eb664c5c4efb9cd3a8b9d541d3b8
- **50.20s | G2** Lifecycle success; obs=gga-1:blarglike:1004; state="success"; refs: c7490c7c77cf4062b130a8342468fd39
- **50.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1004; refs: 4eb6b2a4b61e41748074331788121a3c
- **50.40s | G2** Lifecycle success; obs=gga-1:blarglike:1008; state="success"; refs: a18a37aa09c54f739fc6cdc0a68e60e8
- **50.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1008; refs: dc32a07aa2f8438e88716b77edc86d4a
- **50.60s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1012; reason="lifecycle_state_not_applicable:success"; refs: 1d33bfa9d9e043d9965cf6adbdd38f76
- **50.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1012; reason="lifecycle_state_not_applicable:success"; refs: 491d88df8fe54bed97f65fc2e17dd671
- **50.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1012; reason="lifecycle_state_not_applicable:success"; refs: 44051e306fa948de8b86b50428c3ae3c
- **50.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1012; reason="lifecycle_state_not_applicable:success"; refs: 4f496a8c347a48d18889c7f894298a30
- **50.60s | G2** Lifecycle success; obs=gga-1:blarglike:1012; state="success"; refs: d7614b1da95a4a88a90f82439deab8c1
- **50.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1012; refs: 3c2bfc43661f42f99fb1f50d7c2af647
- **51.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1020; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 51.6s; refs: 4ac674d19ffd45fbb3f82d5a780346e8, be34933645c84318a2bbf9c45885eacf, 1060faa21fec46f4bfc16a085393dce3, +1 trace refs
- **51.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1020; expected_effect="produce the documented effect of ArrowUp"; refs: 48d61cb92a8d4908bb8feb8a2201b11b
- **51.00s | G2** Lifecycle success; obs=gga-1:blarglike:1020; state="success"; refs: f07c862a8d0747c0be25e2652dd0ad44
- **51.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1020; refs: 38ec3e3a65e74e85bdd68a61e2c1023b
- **51.20s | G2** Lifecycle success; obs=gga-1:blarglike:1024; state="success"; refs: 2a1d1eb801cf429b9fcd3a541a02ba71
- **51.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1024; refs: f39deeec958a4befb23a04671c8de7ca
- **51.40s | G2** Lifecycle success; obs=gga-1:blarglike:1028; state="success"; refs: f0aaaba65b604c2f875c2407608a7d93
- **51.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1028; refs: e2fd60bc753f4f61b0c06ab969d2fd50
- **51.60s | G2** Lifecycle success; obs=gga-1:blarglike:1032; state="success"; refs: 5414e21e2b234676ba2544721e88290b
- **51.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1032; refs: 6d0b325e855d4dfaa8a38bfa262d55a2
- **51.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1036; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 52.4s; refs: 8dfafde752784ef29491e7b09b6e4db1, 3ffacd25423945b6a018d3fa9500f0ba, 704d50c8cb1242aa914d4d51199f773c, +1 trace refs
- **51.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1036; expected_effect="produce the documented effect of ArrowDown"; refs: 9960ca9a90cd42cf9d0acfeb8a5576db
- **51.80s | G2** Lifecycle success; obs=gga-1:blarglike:1036; state="success"; refs: d300aad25f7546d4b297318923f452aa
- **51.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1036; refs: b022a34594824c348d8c0bd668bd9696
- **52.00s | G2** Lifecycle success; obs=gga-1:blarglike:1040; state="success"; refs: 0e627f6fa55046d8b77fceb35a7ec95e
- **52.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1040; refs: 7f7aaf7d44a44e4e932bc86ef389a380
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: 59c583007fa94e6eaa0189c720bedd22
- **52.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1044; refs: fb6796a1aa294bcc8c60c4c66d92221b
- **52.40s | G2** Lifecycle success; obs=gga-1:blarglike:1048; state="success"; refs: 37f2704bdc1a4c8b8dfdf8be67ee7995
- **52.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1048; refs: 2aa01a4003e74e0cab98ab369d433f0e
- **52.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1052; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 54.0s; refs: d4ae00469e334610becc42e8f45662a8, 2b2bbe6b08f743f0a57175309ae4d95d, 2a38fa517bde4a5c806aaee58fd40364, +5 trace refs
- **52.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1052; expected_effect="produce the documented effect of ArrowLeft"; refs: 3910e62995a84b31be28c4d0c5efa531
- **52.60s | G2** Lifecycle success; obs=gga-1:blarglike:1052; state="success"; refs: fda0dc30e2f04cf9ab933693a5da95fc
- **52.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1052; refs: f5f4dbc8d2ba48bc84b28d7e99fc8b9e
- **52.80s | G2** Lifecycle success; obs=gga-1:blarglike:1056; state="success"; refs: 8a1116dca3f1499d9749d016c1d19616
- **52.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1056; refs: 197a04eb90f94dc7b3e8b4ce8b476baf
- **53.00s | G2** Lifecycle success; obs=gga-1:blarglike:1060; state="success"; refs: 0ea72d058ce442d9b49df1fcd225d697
- **53.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1060; refs: d726ffc951664321b79cd17204619066
- **53.20s | G2** Lifecycle success; obs=gga-1:blarglike:1064; state="success"; refs: 7bb62401dc4b4f7b892ebdce34f7ba47
- **53.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1064; refs: bd1878bd1f7a499fbe08d961e107b212
- **53.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1068; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 54.2s; refs: aaf643e151bb45fb80461e378be826dc, f8b11a1bbf204b06a1ecb40fa737052e
- **53.40s | G2** Lifecycle success; obs=gga-1:blarglike:1068; state="success"; refs: ca741eaa248d429ab31c779c0d7464a9
- **53.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1068; refs: 6cb66d3523f747b6a13491903cebd07c
- **53.60s | G2** Lifecycle success; obs=gga-1:blarglike:1072; state="success"; refs: 86d99a7e96b84e8d96137d6fbfaef48f
- **53.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1072; refs: ca7eafeb11704c29a9f0ac6f3143396f
- **53.80s | G2** Lifecycle success; obs=gga-1:blarglike:1076; state="success"; refs: 07039171d3784435b0fa1b5b4bd8d07f
- **53.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1076; refs: 291aa67c9fb94b5eaf1e4eb92638f20e
- **54.00s | G2** Lifecycle success; obs=gga-1:blarglike:1080; state="success"; refs: 0e48e1fe3b004c02a126ed23a32c8066
- **54.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1080; refs: 7c797f2d1a6d4c0e9553ee3442ae3ec7
- **54.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1084; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 54.8s; refs: 553c9833c1a84d5c832e8c4a3864498c, e3849a04842c4602a993bec44dff7eee, 49c54dc620884a0aaace488fc2a27aca, +1 trace refs
- **54.20s | G2** Lifecycle success; obs=gga-1:blarglike:1084; state="success"; refs: b1b15bd9757849c08bc9f380b59c2cc5
- **54.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1084; refs: 17072fa05037430a90ee7ee32a33b480
- **54.40s | G2** Lifecycle success; obs=gga-1:blarglike:1088; state="success"; refs: 998a7e053e9d41a390a320d83c8a2724
- **54.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1088; refs: 1b6dd850f4264ec081ca1df957bd5219
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; refs: 60edd0a5f071412580d65fde23a9a180
- **54.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1092; refs: 933ae6cb8b034e1aaf9fe95c827a4240
- **54.80s | G2** Lifecycle success; obs=gga-1:blarglike:1096; state="success"; refs: c0e678ac945a429199cc83cd59d0ecbd
- **54.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1096; refs: f1a2bc5f645f43e7aef47fb953d7f7d7
- **55.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1100; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 55.6s; refs: c0f575dca02546f39b7b57c3e7b0ab6e, d0e60dd8abb34c1a9e842008b118a3e4, f687ca6ce53344eda8f10b1270292887, +1 trace refs
- **55.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1100; expected_effect="produce the documented effect of ArrowLeft"; refs: 86e65ecfc2704c908a6565941507b089
- **55.00s | G2** Lifecycle success; obs=gga-1:blarglike:1100; state="success"; refs: e20c30bc0f4946268c3a92f4d95b7098
- **55.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1100; refs: 76fed27d85634764affa0029a3408454
- **55.20s | G2** Lifecycle success; obs=gga-1:blarglike:1104; state="success"; refs: aa7b8a539e034044b3e853583ade0af4
- **55.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1104; refs: 641f3e54d63d4ffab134d3f79579c52c
- **55.40s | G2** Lifecycle success; obs=gga-1:blarglike:1108; state="success"; refs: 0278a7aefd7e45c082a4aa0bf0778992
- **55.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1108; refs: 44c47588b6fa4a1b9ea99c2a9f5c2b0f
- **55.60s | G2** Lifecycle success; obs=gga-1:blarglike:1112; state="success"; refs: 8895510e39264ee4afb29906132fd83a
- **55.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1112; refs: c527b178ef2249d8b5578c05acb8161c
- **55.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1116; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 56.4s; refs: 3dddec71a8984f28bd9449a24467c997, 5d880433fb114a318dd2b1d454f3f361, 12c2300367274ad9991685be617234a1, +1 trace refs
- **55.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1116; expected_effect="produce the documented effect of ArrowDown"; refs: e4b02a848701448d85607e7ec2b4a606
- **55.80s | G2** Lifecycle success; obs=gga-1:blarglike:1116; state="success"; refs: f1f5ff654fbf42deb96249ea9764cb87
- **55.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1116; refs: 2f73b857d0e54233ae4f20bdacca825b
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; refs: 81ca7f21402c44b191921e1a74e8698e
- **56.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1120; refs: 5f4245ca41454c6c9a5ea1ae664aa83c
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: a5b56656a7ef4789a724bdb5e0a25a6d
- **56.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1124; refs: 734d1d1e94ff446093b3e164c21c8c6d
- **56.40s | G2** Lifecycle success; obs=gga-1:blarglike:1128; state="success"; refs: 5200879335714cf5a9e9d4ebdecf1291
- **56.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1128; refs: 3ad92c2e11814dd99067718941437442
- **56.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1132; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 57.2s; refs: 7ba4d713a7574bf4af5a5fbfec5f966c, 22bb10115c644437bf7c697072a0c7a2, eded93c1ae5944e593b54aa6e6d7f81f, +1 trace refs
- **56.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1132; expected_effect="produce the documented effect of ArrowUp"; refs: cc0acf640baf40048df44049d102cf9c
- **56.60s | G2** Lifecycle success; obs=gga-1:blarglike:1132; state="success"; refs: 9b6c05e5defa4d18a3735b0ec27f6e09
- **56.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1132; refs: d33b7b58784549239938d27582b7b93f
- **56.80s | G2** Lifecycle success; obs=gga-1:blarglike:1136; state="success"; refs: 4211635edd5b4934aed84969034282dc
- **56.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1136; refs: 5562880008014f05a02ea15888f425da
- **57.00s | G2** Lifecycle success; obs=gga-1:blarglike:1140; state="success"; refs: a274c651d0d94360ae6ce5b10da15886
- **57.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1140; refs: b1bbcd99f02b492f9950fa78214fffac
- **57.20s | G2** Lifecycle success; obs=gga-1:blarglike:1144; state="success"; refs: 1de29f02a48048eca699b9e34285fc94
- **57.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1144; refs: 0794655f5a9d4160b51486dff8ffda4c
- **57.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1148; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 58.8s; refs: 8a89a54043b64da9811bfa42fe15e4f7, fd066cbfc70640dead93fc7ce8cb70e7, db26105e20cc4e149551e7f5e53f3bfb, +5 trace refs
- **57.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1148; expected_effect="produce the documented effect of ArrowDown"; refs: a928d473e7b74325bd01ee74a7b439d1
- **57.40s | G2** Lifecycle success; obs=gga-1:blarglike:1148; state="success"; refs: f6eac2ad046c439eaf369700809c2ff0
- **57.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1148; refs: 8fb3c1c0a067461384cb2f136b8eca41
- **57.60s | G2** Lifecycle success; obs=gga-1:blarglike:1152; state="success"; refs: be461308946c41759bab04deee95fba4
- **57.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1152; refs: 057b87b4a179420eb6b2b2c2440a9ffb
- **57.80s | G2** Lifecycle success; obs=gga-1:blarglike:1156; state="success"; refs: a1c9401d1eeb4f53abf6254da824cd1d
- **57.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1156; refs: c044f4b4930c4099a6b3ed028549be22
- **58.00s | G2** Lifecycle success; obs=gga-1:blarglike:1160; state="success"; refs: 3cc473177a0e4157abef5921b59f0231
- **58.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1160; refs: 2dfa7e72f8d848d18a585929c0358a9d
- **58.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1164; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 59.0s; refs: 17c5c080642042278a316c40ebcd9d48, c058bdbd1d1344759986df5bb4859ae9
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; refs: 7b13d066b71141d7945fd6e17fea2e81
- **58.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1164; refs: fd46afc23b9b40a5ad454293688e80e5
- **58.40s | G2** Lifecycle success; obs=gga-1:blarglike:1168; state="success"; refs: 872b4be5ae7f40b0ab966c7b1997c155
- **58.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1168; refs: 26031c07b8b24b65ba017b69526d9064
- **58.60s | G2** Lifecycle success; obs=gga-1:blarglike:1172; state="success"; refs: 5dad0092cc0b4fea858afd05f524463b
- **58.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1172; refs: 85355246ecd643a2b2151fccc1798821
- **58.80s | G2** Lifecycle success; obs=gga-1:blarglike:1176; state="success"; refs: c5f7bd65f1ad40fd9d181ecc5763f025
- **58.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1176; refs: 185b7f39962f4a27aa88096328d5f7b7
- **59.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1180; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 59.6s; refs: 1f124133e8424fc2bde8d006c504e8d0, 2ecaad49c09d4cb599a1457d48f4588b, ab259aaae64944f3b24f58d63bf249d7, +1 trace refs
- **59.00s | G2** Lifecycle success; obs=gga-1:blarglike:1180; state="success"; refs: 41c8695de72d42d684ee96a2a14aaaac
- **59.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1180; refs: 8d85fa2cb15d4891b25574584159c3cd
- **59.20s | G2** Lifecycle success; obs=gga-1:blarglike:1184; state="success"; refs: b42b680811ca4c36a830638aa13dda1f
- **59.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1184; refs: ae6a462b1cd74adc84026b724007ba7b
- **59.40s | G2** Lifecycle success; obs=gga-1:blarglike:1188; state="success"; refs: 9e02920d357b4ea98ee81620a308a873
- **59.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1188; refs: 41cb6cef612342658876a91f54a94646
- **59.60s | G2** Lifecycle success; obs=gga-1:blarglike:1192; state="success"; refs: eefe20066e54434d96b66f1d9cc8ee99
- **59.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1192; refs: 141df295580546c48cdadd3e4dfa2fd4
- **59.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1196; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: d19f61b5a63941f1a4f4233897e9ed80
- **59.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1196; expected_effect="produce the documented effect of ArrowDown"; refs: 1c070afdfcd344a48206550759a6f913
- **59.80s | G2** Lifecycle success; obs=gga-1:blarglike:1196; state="success"; refs: 146325b4854a4f24909495fbcab6f656
- **59.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1196; refs: 3db6ca0877c24cbf948daf0bc29851da
- **80.48s | G4** Inputs released during interruption; refs: 86679e62052244ef832ba670b54028de

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 5 | 1 | 4 | 0 | 0 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | effective | 0.78 | associated | `f500fb4313fb4c1d90e2383112d312aa` / `gga-1:blarglike:80` | The player is adjacent to open ground above; the next frame shows it moved upward into that space. | f500fb4313fb4c1d90e2383112d312aa, 867b5e8f834140dfa024b755463d4916, data/experiments/V10.2.37/20261208_2120/episodes/20261208_2120_r01_01_blarglike_blarglike/screenshots/frame-000000076.jpg, data/experiments/V10.2.37/20261208_2120/episodes/20261208_2120_r01_01_blarglike_blarglike/screenshots/frame-000000080.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.86 | associated | `c1c7aa1f6a8048cab3ef6fc92100b79b` / `gga-1:blarglike:304` | The pre-action frame already shows mission success; continuing a movement action on the terminal screen is not useful. | c1c7aa1f6a8048cab3ef6fc92100b79b, 86a567c9a28b4af38421f45d32f170b0, 9363eec9924b406b9d1d21b4802fc218, data/experiments/V10.2.37/20261208_2120/episodes/20261208_2120_r01_01_blarglike_blarglike/screenshots/frame-000000300.jpg, data/experiments/V10.2.37/20261208_2120/episodes/20261208_2120_r01_01_blarglike_blarglike/screenshots/frame-000000304.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.88 | associated | `0a55694746824967948f1bb47a699a3e` / `gga-1:blarglike:308` | The mission-success banner is already visible before the action and remains visible afterward. | 0a55694746824967948f1bb47a699a3e, 65dba5560f994e86b0118664e2f87ef4, 28e23be20cfd4cddb5712191acf51bda, data/experiments/V10.2.37/20261208_2120/episodes/20261208_2120_r01_01_blarglike_blarglike/screenshots/frame-000000304.jpg, data/experiments/V10.2.37/20261208_2120/episodes/20261208_2120_r01_01_blarglike_blarglike/screenshots/frame-000000308.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.88 | associated | `4cd0451d5e4441bf9b49ae0ba0fb78ba` / `gga-1:blarglike:312` | The mission-success banner is present before and after the action; movement does not appear to serve an active objective. | 4cd0451d5e4441bf9b49ae0ba0fb78ba, 5677ecca1acb4e779e4f2d0755ddd8de, 00b9aa205c3542c58d1bf79c07406258, data/experiments/V10.2.37/20261208_2120/episodes/20261208_2120_r01_01_blarglike_blarglike/screenshots/frame-000000308.jpg, data/experiments/V10.2.37/20261208_2120/episodes/20261208_2120_r01_01_blarglike_blarglike/screenshots/frame-000000312.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.88 | associated | `86276777027b407a8cd2e4666e00ec9b` / `gga-1:blarglike:316` | The terminal success banner remains visible across the pair, so continued ArrowRight movement is not visually appropriate. | 86276777027b407a8cd2e4666e00ec9b, d4576e060c2f42c4890dd48cb735ce16, f2b6e184a38047649c5afc95f0d651a9, data/experiments/V10.2.37/20261208_2120/episodes/20261208_2120_r01_01_blarglike_blarglike/screenshots/frame-000000312.jpg, data/experiments/V10.2.37/20261208_2120/episodes/20261208_2120_r01_01_blarglike_blarglike/screenshots/frame-000000316.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 0, "failed": 0, "incomplete": 1, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 1, "timed_out": 0}

Classification freshness: `current`; classification duration: `177.588s`; investigation duration this resume: `354.282s`; cumulative investigation duration: `354.282s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1154.75s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V889-01 | incomplete | incomplete | 106.595 | 200.0 |  |
| V889-03 | complete | complete | 80.667 | 200.0 |  |
| V889-05 | complete | complete | 167.02 | 200.0 |  |

Codex reported 3 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


