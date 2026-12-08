# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.27", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 89.78943503461778, "source_observations_complete": true, "updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `056692e1a9b44c11a9bba14f93c87425` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `33ec63c8235e4a3f917983207cd22bff` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e2cedef099624a28a6539ba7e94634a9` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f79fbdcefd0043d39156affd4d8c388d` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3515f9a116184206b0937a77f825d808` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f5a321f3e6714757925221c16f0cdc07` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `065d9103b2d64b5792f93eadbd586b36` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9e6880fbcc764ed5894251edd1fcce3a` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `21faf205c61040eabdbd54b260151b1a` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c48ecd3f8865417bba78d63abc3be1bf` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5a5526f4c7fb47058001f18fff77ede7` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6b9b3ac1b8b2426399dc49ed7028e1f4` at `2.6s`.

### S-02 — Input-grounded player identity evidence: PASS
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 2, "physical_input_events": 182, "spatial_updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fc458b4c02f640c68ee96d08b41cd8e4` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8bd9819e1aea45dbb7a70dd3c25e912c` at `3.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1703_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.26"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5221, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [18.93613920302596, 5.642132058972493, 17.159614703967236]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 4, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 1769, "prompt_tokens": 68177, "total_tokens": 69946}}, "bytes_written": 17903024, "dropped": 0, "dropped_essential": 0, "events": 5159, "finalized": true, "flush_complete": true, "flush_duration_s": 3.166904207319021e-05, "instrumentation_overhead_s": 1.1055996842915192, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.1778014770243317, "total_instrumentation_overhead_s": 1.1055996842915192, "trace_bytes": 17903024, "trace_writer": {"bytes_written": 17903024, "dropped": 0, "dropped_essential": 0, "events": 5159, "flush_complete": true, "flush_duration_s": 3.166904207319021e-05, "instrumentation_overhead_s": 1.1055996842915192, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.1778014770243317, "total_instrumentation_overhead_s": 1.1055996842915192, "trace_bytes": 17903024, "write_errors": 0, "writer_busy_s": 0.9393171705305576, "writer_terminated": true, "written": 5159}, "write_errors": 0, "writer_busy_s": 0.9393171705305576, "writer_terminated": true, "written": 5159}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.076346, "p95_s": 0.0868, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.013721836202249333, "p95_s": 0.015959787066094577, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.110433, "p95_s": 0.1235, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 1, "trace_errors": 1}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `76c38dfd5cc1451eb079d6e11f231e47` at `35.6s`.

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure or response parsing failure occurred during gameplay.
Value: `{"completed_requests": 3, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 4}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ce42d34649104f74a31f993bd9944422` at `80.0574476160109s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.32850812398828566 s; successful requests 295/295; stage samples 1174.
Value: `{"recommendation_age_s": {"count": 289, "mean": 0.29645503876903206, "p95": 0.32850812398828566}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 289, "mean": 0.29645503876903206, "p95": 0.32850812398828566}, "inference_s": {"count": 295, "mean": 0.07373356513828987, "p95": 0.203610670985654}, "preprocessing_s": {"count": 295, "mean": 0.022761704260483386, "p95": 0.05961904302239418}, "queue_s": {"count": 295, "mean": 0.028293626993831436, "p95": 0.07015228492673486}}, "submitted": 295, "successful": 295}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 26, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 289, "selected": 0, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 4, "responses": 4, "unmatched": 0}`

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "official_executor_teardown": {"count": 0, "samples": []}, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `{"count": 1, "samples": [{"duration_s": 19.4, "end_s": 59.8, "first_observation_id": "gga-1:blarglike:808", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1196", "lifecycle_owned": true, "preceding_execution_id": "cd5fe97412dd4558899c1b6557ce6588", "start_s": 40.4}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fa6faf05c7384d5cb46da1e9fc1279cb` at `40.4s`.

### R-10 — Lifecycle ownership: FAIL
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: Prolonged gaps with valid action proposals.
Value: `{"count": 1, "samples": [{"duration_s": 19.4, "end_s": 59.8, "first_observation_id": "gga-1:blarglike:808", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1196", "lifecycle_owned": true, "preceding_execution_id": "cd5fe97412dd4558899c1b6557ce6588", "start_s": 40.4}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fa6faf05c7384d5cb46da1e9fc1279cb` at `40.4s`.

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"blarglike": {"decision_count": 296, "lifecycle_samples": 296, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 182, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 296, "cpu_suppressed_by_lifecycle": 117, "dispatched_actions": 182, "effective_actions": 183, "physical_inputs": 182, "selected_action_decisions": 183, "selected_decisions": 296}}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 17.159615, "p95_s": 18.936139}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 19.469793552998453}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.16161616161616166, "lifecycle_s": 59.4, "observed_s": 9.600000000000001}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 11, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 19.469793552998453}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1703_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 19.196868543047458, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "late", "objective_request_delay_s": 0.01478475402109325, "provisional_before_first_decision": true, "request_id": "1a99c7b1780f4736b69d9a1f2551f5ee", "stage_timings_s": {"commit_s": 0.24150870006997138, "eligible_wait_s": 0.0014514779904857278, "inference_s": 18.936139, "request_preparation_s": 0.00027038599364459515, "route_to_request_created_s": 0.0007290850626304746, "scheduling_s": 0.013337324024178088, "validation_s": 0.0014423809479922056}, "validated_objective_delay_s": 19.195170463994145}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261208_1703_r01_01_blarglike_blarglike/trace.jsonl` event `f658ae50bec648df8b3edd397b379f13` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 42, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_1703_r01_01_blarglike_blarglike", "guidance_event_id": "6a8c34d361a54f24843843b5a94be6e0", "guidance_request_id": "1a99c7b1780f4736b69d9a1f2551f5ee", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1703_r01_01_blarglike_blarglike", "guidance_event_id": "49d6b6bf50b04f4ba59666f492266a85", "guidance_request_id": "1a99c7b1780f4736b69d9a1f2551f5ee", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1703_r01_01_blarglike_blarglike", "guidance_event_id": "90c2661d9f9c4f3cb7eecce338a86cc4", "guidance_request_id": "1a99c7b1780f4736b69d9a1f2551f5ee", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1703_r01_01_blarglike_blarglike", "guidance_event_id": "3f3fe25eda714120b9dfac26277aa8c1", "guidance_request_id": "1a99c7b1780f4736b69d9a1f2551f5ee", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1703_r01_01_blarglike_blarglike", "guidance_event_id": "4a2d1f26d4984cfc943f3708f2511e09", "guidance_request_id": "1a99c7b1780f4736b69d9a1f2551f5ee", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6a8c34d361a54f24843843b5a94be6e0` at `14.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `49d6b6bf50b04f4ba59666f492266a85` at `15.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `90c2661d9f9c4f3cb7eecce338a86cc4` at `15.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3f3fe25eda714120b9dfac26277aa8c1` at `15.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4a2d1f26d4984cfc943f3708f2511e09` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `06a502fce59748efa66adf1cdb92f355` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ecea94dfe9fb4b1eb5408bd9082990be` at `16.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `46965ee464ba46ea80b058cee4710416` at `16.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `13de23a020f2450396f73d21902c7593` at `16.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8d1783a55aea4bfd8db78e99866e9001` at `16.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `aea6fffeeb714011b9231ca3840735dd` at `16.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `279e6f38b93a4ba2b0737c6930f94b45` at `17.0s`.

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
Value: `{"context_reuses": 0, "events": 277, "malformed": 0, "scene_transitions": 0, "trial_events": 277}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 297 | 222.589 | 0.00881492885720198 / 0.01134170894511044 | 297 / 0 | 179 / 117 | 0 | 0 | 179 / 0 | 182 | 0.23586849292041734 / 0.26046969601884484 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 297 (100.0%) |
| Tactical LLM | 295 | 221.09 | 0.09749854762793787 / 0.25433528795838356 | 295 / 0 | 0 / 289 | 27 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 289 (100.0%) |
| Strategic LLM | 4 | 2.998 | 13.912628666666668 / 18.936139 | 3 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 4 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 182}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 297 | 0.00881492885720198 / 0.01134170894511044 | 297 / 0 | 179 / 117 | 179 / 0 | 182 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 297 (100.0%) |
| Tactical LLM | 295 | 0.09749854762793787 / 0.25433528795838356 | 295 / 0 | 0 / 289 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 289 (100.0%) |
| Strategic LLM | 4 | 13.912628666666668 / 18.936139 | 3 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 4 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/297 | 0.0% | no attributable action-effect or objective-progress evidence (297) |
| Tactical LLM | 0/289 | 0.0% | no attributable action-effect or objective-progress evidence (262); recommendation rejected without an execution outcome (27) |
| Strategic LLM | 0/4 | 0.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 2 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 148 | 149 / 1 | 50 | 50 | 1.0 | 0 |
| 60.0–80.05777374701574 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `5d2889c2abf349059e3376512fbf3cb5` |
| 1.2 | 0 | 0 | 0.0 | 0 | `84bcdcf68bcb4b5abf45f1674dc6b7af` |
| 2.2 | 1 | 1 | 0.0 | 1 | `3b252a799acf4e3a80ef0eb60fc0a973` |
| 3.2 | 1 | 1 | 0.0 | 0 | `75238a1fa20942fa9e0d42a769cccd0d` |
| 4.2 | 1 | 1 | 0.0 | 0 | `69be3805a686432fb65a1bedfac497e3` |
| 5.2 | 1 | 1 | 0.0 | 0 | `a82957058c364fc39b9da02bbc1a3f4f` |
| 6.2 | 1 | 1 | 0.0 | 0 | `1ea731befe24438ca36a7bd916256dc8` |
| 7.2 | 1 | 1 | 0.0 | 0 | `d3c2850db36e4d7f8e6d50820cccbeae` |
| 8.2 | 1 | 1 | 0.0 | 0 | `fddb9d018fc04cc691979a78dccecd36` |
| 9.2 | 1 | 1 | 0.0 | 0 | `5fb20491009544908e631062899271cd` |
| 10.2 | 1 | 1 | 0.0 | 0 | `375aa0c97f3e4be087ab0498b03dcff8` |
| 11.2 | 1 | 1 | 0.0 | 0 | `86ec64013ce14c49a91b0f659328d8b6` |
| 12.2 | 1 | 1 | 0.0 | 0 | `e23751b7bbb84703b26a59ab93833abb` |
| 13.2 | 1 | 1 | 0.0 | 0 | `726625b3aff44a79a65c1cee05072da3` |
| 14.2 | 0 | 1 | 0.0 | -1 | `b7b74bed71324aa0860a97f5e6b94995` |
| 15.2 | 0 | 1 | 0.0 | 0 | `78bef9e69f88464dbb6aea49977cb521` |
| 16.2 | 1 | 1 | 0.0 | 1 | `4f4b71a1046f476ea19b10c20d57b989` |
| 17.2 | 1 | 1 | 0.0 | 0 | `2927fb3025e147d883c56aff68a65358` |
| 18.2 | 1 | 1 | 0.0 | 0 | `e02c5bf2b08941bcb34cf80b8b2d0748` |
| 19.2 | 1 | 1 | 0.0 | 0 | `0b0f2a0a4e4a4aa392f6154a50f3ffcb` |
| 20.2 | 1 | 1 | 0.0 | 0 | `87bd9eb2626043f6965478e0b5094e58` |
| 21.2 | 1 | 1 | 0.0 | 0 | `40ca7eee7d774f53a50b3a17edc54fd1` |
| 22.2 | 1 | 1 | 0.0 | 0 | `97929738824941d480ed3f064e473202` |
| 23.2 | 1 | 1 | 0.0 | 0 | `1ceac6c6b34944e4939bda66615c4c5c` |
| 24.2 | 1 | 1 | 0.0 | 0 | `35545a7deb484d33b5d4b3e1d51cdcd3` |
| 25.2 | 1 | 1 | 0.0 | 0 | `b361a16903494531b2a1d2d159b3dbfd` |
| 26.2 | 1 | 1 | 0.0 | 0 | `544b65bea3124071a2ca2a9131efa204` |
| 27.2 | 0 | 1 | 0.0 | -1 | `088eba4f0acc4ba38ef03c33617cf821` |
| 28.2 | 1 | 1 | 0.0 | 1 | `f086dd894aaf4d70923f6593edad212f` |
| 29.2 | 1 | 1 | 0.0 | 0 | `ab8398f9348d46d08931554f04cfe8e6` |
| 30.2 | 1 | 1 | 0.0 | 0 | `272b7e81781e4f628a8fe57354036d68` |
| 31.2 | 1 | 1 | 0.0 | 0 | `87d4785197f24c829152f02704824ba9` |
| 32.2 | 2 | 2 | 0.0011098779134295228 | 1 | `08408609b7e24c04a3f66342854c7f8b` |
| 33.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8092a06c4a244ec8b3316e9811383fb9` |
| 34.2 | 2 | 2 | 0.0011098779134295228 | 0 | `fb4056f7ad87413b87cb3e381bc5ff17` |
| 35.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7f9a6ef819e6488b946892f5c78034d8` |
| 36.4 | 2 | 2 | 0.0011098779134295228 | 0 | `66caf6541b6844b4adc8f1b37bc96632` |
| 37.4 | 2 | 2 | 0.0011098779134295228 | 0 | `384d6b5554d9495e967e620b76e93549` |
| 38.4 | 2 | 2 | 0.0011098779134295228 | 0 | `6c70ed82404a446cb83c86a7b3a9acbc` |
| 39.4 | 2 | 2 | 0.0011098779134295228 | 0 | `06380b37d7b34678aac64cdfa6e6f2ac` |
| 40.4 | 2 | 2 | 0.0011098779134295228 | 0 | `b7e41ae9c9d7409db6d2dd5fa5dd30bf` |
| 41.4 | 2 | 2 | 0.0011098779134295228 | 0 | `f6ae569f14a845bca17b699ea513b3a3` |
| 42.4 | 2 | 2 | 0.0011098779134295228 | 0 | `caf71dfc66944da688e4949b4e8fbba1` |
| 43.4 | 2 | 2 | 0.0011098779134295228 | 0 | `8527dca5d9db4c7b9370af378309a2ce` |
| 44.4 | 2 | 2 | 0.0011098779134295228 | 0 | `e21b316e94ff4f00a039e7b163a12fee` |
| 45.4 | 2 | 2 | 0.0011098779134295228 | 0 | `14d5c6eb8ca840a4a6f8f97912189405` |
| 46.4 | 2 | 2 | 0.0011098779134295228 | 0 | `1e1ff98258a84d60b8dfc7b43f3d6609` |
| 47.4 | 2 | 2 | 0.0011098779134295228 | 0 | `c3a54190336a4a279e14d38dae9a96eb` |
| 48.4 | 2 | 2 | 0.0011098779134295228 | 0 | `6cf9c789b9514ab99733a168f56a18b8` |
| 49.4 | 2 | 2 | 0.0011098779134295228 | 0 | `68f5d77f18a7411cba9aea34917ff465` |
| 50.4 | 2 | 2 | 0.0011098779134295228 | 0 | `707e66b66b6b412aaf8d307ca434f7d7` |
| 51.4 | 2 | 2 | 0.0011098779134295228 | 0 | `c0a3040a69bb409d83d450083826e6cd` |
| 52.4 | 2 | 2 | 0.0011098779134295228 | 0 | `d84b121deff440a68766900807b99637` |
| 53.4 | 2 | 2 | 0.0011098779134295228 | 0 | `428499acd44c4962ab5a1976e690d4bb` |
| 54.4 | 2 | 2 | 0.0011098779134295228 | 0 | `a719101f600a453ab1a469e905c12fd8` |
| 55.4 | 2 | 2 | 0.0011098779134295228 | 0 | `4ac822fb86c84661bea7ca2899664307` |
| 56.4 | 2 | 2 | 0.0011098779134295228 | 0 | `ff5396e560a6477c8b37a524a5e16a16` |
| 57.4 | 2 | 2 | 0.0011098779134295228 | 0 | `23626886f0d64a00ae82d55438af2750` |
| 58.4 | 2 | 2 | 0.0011098779134295228 | 0 | `0a43ec3c3f0740cfbc5c054fd5ca58b5` |
| 59.4 | 2 | 2 | 0.0011098779134295228 | 0 | `b01fec434b514ea7a46d8b3939d21bb9` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 0 | `0d3da0bbd50e4d82808f599e353cce57` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | bcb7c0126c6d4435a5f45e66417b3930, 662540fe53834d8999d60db239b79c6d, b035e63c4ac44f84851f3f2bb6d11756, d67b6418d2a74108b61375686375c641, 004b1b536b084d3eab51a35f2fc0f1f6 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 62924d899dae43e79aeb30d15fb05856, 3ea9afdd173842eba6aeb06126bd35dc, 2563d828375c41328a8d32041ff8e6f6, 71834fdbda924595b748e219915cc23b, 752aa09c28e34386b85f8ed7f0b413ab, 4a30bb745f8e4237951f152e972243c6, 01979e4256214c4aa7675bcc6ab97102, 4c35ffe8d9f24cbabd21b36b6abc9146, ba206f28641e407ba9aa5539af618717 |
| repeated_stagnation | ineffective | 0.9 | f1d7ceae72d74aad9db964b7b941db6f, d5813ab0a4e64751946a6a14661f45d3, 3e34eb1deddf4628b1e411c3529672cb, b32ecf43fec64134b5acff398b9bb07d, 0494470e0f7644f5b444d929e8a1ce95 / action:88dec47c43791522 | 3a72c0b8637d49d0a21c233a22c6cfe1, 50b1203d6ba34ee8a6ffab51a770df1e, 32c3b28d46ea41ad8feb3f89d1a31057, 6364831f9fa94093a6a89c3a9417f2ab, d64cafc4bb474551a253a39d35d174ab, a8a7e05b6e234bd38566e06de50f5b06, 1b39bce11f5946dc94ee866162f212b3, 14a65037cd3b4fd0908a65ac6ca2673a, 819726012935464387a7a5ab9e37394a |
| repeated_stagnation | ineffective | 0.9 | f1d7ceae72d74aad9db964b7b941db6f, d5813ab0a4e64751946a6a14661f45d3, 3e34eb1deddf4628b1e411c3529672cb, b32ecf43fec64134b5acff398b9bb07d, 0494470e0f7644f5b444d929e8a1ce95 / action:88dec47c43791522 | 1c0bb90a2ca9417ab50733103a0aa405, 50b1203d6ba34ee8a6ffab51a770df1e, 32c3b28d46ea41ad8feb3f89d1a31057, 6364831f9fa94093a6a89c3a9417f2ab, d64cafc4bb474551a253a39d35d174ab, a8a7e05b6e234bd38566e06de50f5b06, 1b39bce11f5946dc94ee866162f212b3, 14a65037cd3b4fd0908a65ac6ca2673a, 819726012935464387a7a5ab9e37394a |
| repeated_stagnation | ineffective | 0.9 | f1d7ceae72d74aad9db964b7b941db6f, d5813ab0a4e64751946a6a14661f45d3, 3e34eb1deddf4628b1e411c3529672cb, b32ecf43fec64134b5acff398b9bb07d, 0494470e0f7644f5b444d929e8a1ce95 / action:88dec47c43791522 | 14ec7844353947c3afa2877b974cf389, 50b1203d6ba34ee8a6ffab51a770df1e, 32c3b28d46ea41ad8feb3f89d1a31057, 6364831f9fa94093a6a89c3a9417f2ab, d64cafc4bb474551a253a39d35d174ab, a8a7e05b6e234bd38566e06de50f5b06, 1b39bce11f5946dc94ee866162f212b3, 14a65037cd3b4fd0908a65ac6ca2673a, 819726012935464387a7a5ab9e37394a |
| repeated_stagnation | ineffective | 0.9 | f1d7ceae72d74aad9db964b7b941db6f, d5813ab0a4e64751946a6a14661f45d3, 3e34eb1deddf4628b1e411c3529672cb, b32ecf43fec64134b5acff398b9bb07d, 0494470e0f7644f5b444d929e8a1ce95 / action:88dec47c43791522 | ad74ba42e83748fcb8354c30a877cba3, 50b1203d6ba34ee8a6ffab51a770df1e, 32c3b28d46ea41ad8feb3f89d1a31057, 6364831f9fa94093a6a89c3a9417f2ab, d64cafc4bb474551a253a39d35d174ab, a8a7e05b6e234bd38566e06de50f5b06, 1b39bce11f5946dc94ee866162f212b3, 14a65037cd3b4fd0908a65ac6ca2673a, 819726012935464387a7a5ab9e37394a |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2e0ee4aefd1c4269b8e5d492e0befdc5` / `gga-1:blarglike:76` | 5d99b712b11c4ece8014595675103c57, 511987f6b6bc4e97bb0309e92083858e |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `f9aa2c731008467986961bbb8a2499ff` / `gga-1:blarglike:328` | c6ad1649d3fa4291971eef4165af88b4, b829668550204f52a27ea36a4d40d051 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ffad89adbb5b41e48db27e61ff2f4d4e` / `gga-1:blarglike:332` | cc0163e90cac40e0833ac0852bd0ca5c, 6f3af1b5e0b845d18ca06fbd122ccb87 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2250ea92865147619577ed16e142bb11` / `gga-1:blarglike:336` | 5f590687b4ae44369c6b30ede5b46478, 0d55b7f477d54a2b914e5eabaa980058 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e09ff0600c9d48eab662ce31d468d679` / `gga-1:blarglike:340` | 82e365f4ef6c4d0383539e365d667c30, 17fcdc837b2b4305b261802c2dc3f0b1 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c04b56fbe3da47459df6a4d702f97a67` / `gga-1:blarglike:344` | 2eace83faf5b457fab1972a54ab7324d, a92001e61176439eb872d0ca8de80f40 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `cbefd5ca58094e03bda952bbcd4c9209` / `gga-1:blarglike:348` | b0db4e01e82747fdbbf1703efc16d166, 4c02f72344554321b2341316a211bf1c |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `cfb82c247e384efda47994f248a55fda` / `gga-1:blarglike:352` | 20fd4e6cfcf34920bd82ad10bcc63dcf, 393107faa48047edbf4b86149684814a |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `01d5a849dd3447eabc29398a76261caa` / `gga-1:blarglike:356` | e4467c4924164e839748827337c82572, c065c37fb6114e85bbbbcf79f3ea6e71 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `4175ddba447c4ecabc88907d3ab2bcfb` / `gga-1:blarglike:360` | 69ceb9223b4044fab424befff6f04456, db0f0642d0b04e0cad645efcfd884b15 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `68cacdd3bf0c44359523b0253603c603` / `gga-1:blarglike:364` | 45ee375980294c66b4a0a03ae095c8b7, feb71af6a04f4add943882bff0b5ac50 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b55dd040fda646148499740371b1dfb4` / `gga-1:blarglike:368` | 6a69e4e278254912be4bf78f90751dae, 75f95c821520416cb1e11d696de4813e |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | ce42d34649104f74a31f993bd9944422 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=297
- **Tactical LLM:** insufficient_outcome_evidence=289
- **Strategic LLM:** insufficient_outcome_evidence=4

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 0 | 0 | 0 | objective_model_unavailable=1, another_strategic_request_selected=2 | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | indicator_discovery_or_registration | no_indicator_definition_proposed=1 | 90f38ed807bd4fb19c025659419f67f2, b74d5297eede4a2d8539ad1c07ad722e, 81ac140e5eb243aeb07c759f529da776, 4321276cb28d4cf5b58f1a5f95a82364, b7344792b60948f2821bad9c731155b3 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 131 | 6 | 48 | available (168) | no_positive_active_gameplay_evidence=165, two_frame_activity_or_title_transition_confirmation_not_reached=165, no_confirmed_post_dispatch_gameplay_input_interval=161, feature_frame_not_fresh_valid_or_same_episode_scene=148, current_terminal_loading_or_overlay_evidence_blocks_active=108 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1703_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 93c9649e8352490d9c4ba20da8b0401d
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 13cbf2ceec2947a5bb64e6d4bb35426d, f59a3d771713407e9696a7f18b089f1c, 0b74b86043c24219b570b9f25d797116, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: ed9064e2913a4acf8060a9a0254e52d0
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 35.6s; refs: 90f38ed807bd4fb19c025659419f67f2, 81ac140e5eb243aeb07c759f529da776, 4321276cb28d4cf5b58f1a5f95a82364, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 65c2c666206c4a5b9ef1de39a393d873
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 056692e1a9b44c11a9bba14f93c87425
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 17e4abc0b76f42fd95595dec9cdc1c04
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 468d6ae05d794a6eb955d15dfc283f5b
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: d44e920b76524033bb82ddf06e07e647, b8f94b19ffa749febce94840bfd6ff00, 7b58e0eb05ee49a58aeafa8e36658e12, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: e5281a38d36048418495489a38fafd48, a6fc80ad9f19482383b3dc3ebd2d4caa, b2df1bae5bb6461495811513029e6e28, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 33ec63c8235e4a3f917983207cd22bff
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 528163480952472d9525313ccae1de19
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 4f0a6b8ec52542ec901a90d32d1e22f8
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 2ee3a58935d74dc79b34ffe73cffa874
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: d032706245ad417b9bbc96c8a1f19da6
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 721ee30f298d4d11a82fbbb578b113d5
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: fd1a619da844403fa84557d7f14740a8
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 0fce3a0e32524cf9b0cefe8246ef962a
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 48df5005423949f78b55e7202dc8151c, 662c2f9d14f543a596099a224b3de10f
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: bb8eec5b1c404ec68aa4725a60a6e22c
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f646230013ad44049610177991deebaa
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 16b7c8b2dd5641fca43ff546470f9e1b
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 946e1eb39f504a0baccb517cb6663641
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9e6880fbcc764ed5894251edd1fcce3a
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: a4fa6093c46946efacfb328a2dc93057, 7bc124f88c45418eb845ce8cc8eea834
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 2563d828375c41328a8d32041ff8e6f6
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: cb83d8e494f24b9982d4bf136b1ae6d8, 735053bbecf54b6b98cc7438ab782527, ccb32c1f50bb4518b1f3981b20c46b32, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 715cf7fb4ea34c668ac296263915b028, 0af8342772fa4ea2a16fb3e236fc30c4
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: b44996837e4c41d2a39aae0edf52a24e
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: 21faf205c61040eabdbd54b260151b1a
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 0c9fbe6f3d944536a1011849e2465e7c
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 223ff9316a72433f8ec415acd7b733c6
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: c48ecd3f8865417bba78d63abc3be1bf
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 904df059a0044226a8846f30100e9729, 85521e8e96f1418f993cc76bd2dfc44d
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 61f688d20672456bbae94809c406504c
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: b5d3d80fde134e888832768b2f70d7af, afc0a3965b054246b628905947b9bd3e
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 92ee7969d695434e826ff9ff4b3eb77c
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:468, identity=0.43, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:468"; player_identity_confidence=0.43; entities=[]; refs: 5a5526f4c7fb47058001f18fff77ede7
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: a470636ea2ed4be88f2a35cec4fcfe67
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 227bca80879c4c4689327c58c6c4b542
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:468, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:468"; player_identity_confidence=0.36; entities=[]; refs: 6b9b3ac1b8b2426399dc49ed7028e1f4
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 50ca8d9ba0424afab9ca101d3c76163c, ce38bc6a230f4b3b98f145263f37c686
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 752aa09c28e34386b85f8ed7f0b413ab
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: a8df5a45bea34b5e946c31557a675cf3
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 8.2s; refs: fa26f904ba1743b5a5ec41a3c7073157, 49a58bcef1d847a7aaa6bbcdf6ec4d23, 0ba9ea86a77248ee9d3bd39123c1a469, +25 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 24c959b88d514db58ac7d03d9801c174
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 189ca6b9575b4a459a7bee533d09d2a7
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: bdf9ce3a379a4eb79f7c064c9fa19eaf, daa5b934066f4e20b36cd07fb27c326b, 41e57349a83f4120b998fbbdf1aea56c, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 06dbde753dae45a9b4b177366bc9f72a
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.66, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.66; entities=[]; refs: fc458b4c02f640c68ee96d08b41cd8e4
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 26 times through 8.2s; refs: 1eb89b61164143e294a7eb889ecb1932, 18cd86e7f0b4423cbe0b86b503fec76f, 1633aa2d0b644c78b9ba5ff9f89a7485, +23 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 13 times through 8.0s; refs: ee3b0b057e6545e38a24c4e07e3ec9b2, 719ee78f4de544fa814782436e650c76, a44e389683434b47bb85dfb01b0d916f, +10 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 9936b3c9a50f412fa90eb2e84e27994c
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 6970383d9a38415a93ee46eb201912f2
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.47; entities=[]; refs: 8be6b71ed1a24ce1932a3f7b5b220cd1
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 06438b98e46f49d89c0c913b45d1283b
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:643, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:643"; player_identity_confidence=0.51; entities=[]; refs: f70a3d51e6624bbe9d06a1e0cf6f7726
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 11a907473f06447c9efc1f4e59d04901
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:804, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:804"; player_identity_confidence=0.53; entities=[]; refs: 889e5efaef6943179581ab035ea4a772
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: e18d7bbac6e74deea03faa5992cbe6ce
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 97e638cd7fc0491e8a8078588a3ee6e5
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 8611dfd939754e5fa232e9f7b09720ee
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 840cd7adb6854f009a36810b286adcc7
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: c524a80114f94c8487c58c03d1e5386d
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 7ecc284b621a41fc8c2b87b6409c6e19
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: b59a1ff53e8040a7a9d9e80a289696d8
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 51358c065e1a48daa355eb091398689a
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 5a86e37c18aa4fa1b12224f86e8c6ee2
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: fadf235555914bdda75dfefa158809ea
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: bf64e56c99ca45daa848b419e0ae656b
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 2093d499cab748e38c6febc09fe04c3f
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 507c46c876d040c495e9c410c627db38
- **6.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:124; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c73e5ea456c24624803d9e9caefb78f4
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: ee517fb9c50742928875ac5084a13f09
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 341605c8b64145478318d1d70f72fd67
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 1c3a6d4e00d742668ed5c04271ebb2c8
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: eb99ee7495bc49bd848f6f514706bf7b
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 2215f1f4ec6d4026bb173d7d91256dd3
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 03129d3d436e48faa82b9c3cd6aa6f17
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: b08d7b93780b4a2d95b2e5fdd583dd70
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: d3a059f2ea9046cd8f07985cdcb22544
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 5a297d6ed2e8415c9f740b6bc4e7966f
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.0s; refs: 1adbcca7d3a744dcae21d2eda10e83c7, dfce3d62abda42708bc1f71d53c8e2cf
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 7baad546d19d4d4788004df022209f7b
- **8.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 27 times through 13.6s; refs: 0a786e7256ab40f1addc43418484c46d, d0a496e4451841478f861d5b5aabf84f, 8d58359f48a84bdfad4d9d724fab9581, +24 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: 5b123112ed4f45d9aa34fd6328880c04
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 13.6s; refs: f97e8eb0cf964b2d983df5b9c25aae8b, 544f55488b684add8cbddfcf8ecc7617, 59c6e674a2494128a51bde0fe6b3f07f, +24 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: adf6fe1c4cec421a84914e37f527b230
- **8.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 14f7232058ac4dd58514f4564a59f516
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 43e5b96509e341dd82d9634a187ac776
- **8.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:176; expected_effect="produce the documented effect of ArrowDown"; repeated 13 times through 13.6s; refs: 9ddc039b425249e5b00b2e7870945f67, 69e90bb7322640448adb12242a68cf5b, f65d9b846f7b444a88f5b9693af6f1fb, +10 trace refs
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: be31767532094d61b7d97ca3adce6cde
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 2cca34f7765e49d89d53546d71b48d90
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 9bb44b4259694dd0b1ccf461e7984aa6
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 2d9d4177ca52421ab2aeefa95200477c
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: dbf7dbd5bc4546aba259998aee858ab7
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 1fe6abddba564fe489826614525b4a79
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: ee9108ff8fef4b268ed1ba1187fa04fe
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 195247ebdee44276a48f050d0be803f3
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 465bcd3c245d4f31909ac2eaea38d303
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 00e3e1a99ccb47ec9c3f97d2a5c7ee08
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 5d85fe422ca643f89e1fbf508a3ebf10
- **10.82s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 257 times through 79.29683135799132s; refs: 8ab8e3cd1ba247dc99683bb0c466b25a, 1d6d873cdae9452aa449ad653551e966, bdf216c3a5914aa3815ecb05dade2fe9, +254 trace refs
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 81f706d2398f4c95a15ef79f9faecc70
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: a511dbefe0044f509e6e5d67a9955765
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 29091e4443204fa3860aa7c3fda450cb
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: da993031bc8a4beab0d16cbe1742dff7
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 95341a2728e84dd5b0ff334358884c9c
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: c6883f695e7a4afb8d7bb29bad4bc000
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 4dd311d7d9d2435a8768a197ca0941b4
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 3733f436f50d4469b9a1c807fe958314
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 66c282ebc9d84e0aac08794c6ef1f598
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 6cee6bf2ea7d46d58fdbf5cfd9fdd2bd
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: a7eb86bebfdd42b297ac9ff5489e8afd
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 0ef7973072e44f11a80f9752b7ab33ec
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: a1456ce3397348f49f4d26bc666b97b0
- **13.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:272; refs: e4f07ebda95d4b14b1b91916ae10bb32
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 7c10a1c91cb847b69e9ba3e6d36b1f29
- **13.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:276; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 5 times through 14.6s; refs: bb98658564a7492295d1327205f8742f, 68b7f5a84d3e4b84803a7699fe4d1078, b1e231f549d8408e9e11d49bd846348c, +2 trace refs
- **13.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:276; expected_effect="produce the documented effect of ArrowDown"; refs: 155f340b130f42c6881a25fa7630433e
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 7e9481948b17480f95eda1db6932806e
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: c5897ac9d1464b7e919918788f676671
- **14.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 495f3462c3654d3c8d0160021210017c
- **14.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:280; state="success"; refs: b547b0abdf0a4f0db53a74ffeaf69211
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 82af309f6c344d8693a039ee88c05dca
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 41a340b48f5045269fc4dd22306107f2
- **14.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: f53a92cf57144e8e915215a11a164187
- **14.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:284; expected_effect="produce the documented effect of ArrowRight"; refs: 8661a3a8f4f8451b94a37b8fd28c33df
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: 90a31a40c5db43019406a879d9bfca4f
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.0s; refs: c92b0c48ccdb40a39ad56e23208619bb, 5001667751234cfabbf7994515c1f6f4, 9bb92efaaa6d4f378582dd1a159da531, +2 trace refs
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 1c0d5067089046488bcadfeb5739fbca
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: f51b02f752f94f2e9b8ae0f7300cb049
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: 97dc37a07b264f26a58069ecd4c63fca
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 0e38956fbd6a4acc8d163a5867d41bd8
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: c7aea6f273a24acc984f01ff06bfee92
- **14.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:296; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 16.2s; refs: f25bcd601dec4712b44f9995ebab432b, f115efbbe8c24f1c877dac4c38ff2834, 63955b7dc7a8467dbcb1a71e407c8d32, +5 trace refs
- **14.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:296; expected_effect="produce the documented effect of ArrowRight"; refs: 12a858a205b34c7781b5831029c1e07e
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: b699f59706dd4d928191819e6dd67041
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 87da8fe58e0b4ad3a5289b4dc0a3b0ed
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; refs: 563d71763d6d449cb7012e0b86532008
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 13bb1773c90e4a01864f495c63f06926
- **15.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: 1f775678696e40fea1419474e284480c
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:304; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 20.4s; refs: 6c34e0551b22495f933e97194fb1a090, e423259c67de4d1f88d2aa6ef70c872b, ebea69063848469a88dfe0a5ebb879fe, +24 trace refs
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 1c538726c86b4645a0c27047f1122029
- **15.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 766159ce2277492395333d24efe4041d
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: bdd5dc47eebe40c2b37262252d4dae7b
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: cef34dc765454aa385ce73841baa6c6b
- **15.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:312; expected_effect="produce the documented effect of ArrowRight"; repeated 13 times through 20.4s; refs: 01979e4256214c4aa7675bcc6ab97102, ba206f28641e407ba9aa5539af618717, a18b8c59593d459ca4160a2d1e599e48, +10 trace refs
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: c03ec80fb11443f78698cdfc81d291c5
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 1f55e6b60191486080226e4e588ce389
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d876bc70a6024c38ab27038a0caa10d7
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 4672f379bc5f4186b4aba86f7c5b3576
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 6c8e54607ffa4853b57c2d3c562d867b
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: a60adf4675e34ea2a0eab389e15d110d
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: 116dce405b4f4fe9b3499befed2b9536
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: aa8df244b774490aa4cd52f2357d516c
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4332, identity=0.41, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:4332"; player_identity_confidence=0.41; entities=[]; refs: ea10c69df5e342e2948f1851fc1c9c67
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 7f705eccee044484886554494656ac21
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: eb17b93d68924bd38759cebbb634aae3
- **16.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4332, identity=0.34, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_track_id="cpu-provisional:gga-1:blarglike:4332"; player_identity_confidence=0.34; entities=[]; refs: a3d237c28c9e448baec83464c2651893
- **16.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:328; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=appropriate; repeated 8 times through 17.8s; refs: 59a4b227ae4b4bcd81973ae73b34df04, a283a948866444d7aa1c622a309059d0, 78bac16cbb5547d190bf586fdf984836, +5 trace refs
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; repeated 10 times through 18.2s; refs: 5e302cc6f8464e318b5182217cc5fc4c, cf1cc80e5c994005a3b4e4797f0c7df7, 161022c433b24cc8821d2027c5e588b9, +7 trace refs
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 8a4f56f7d1e845caa454d2e94a3d1b1e
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4394, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4394"; player_identity_confidence=0.56; entities=[]; refs: 211a9dee1ffe46eda19e33d77a2cd5c3
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 8bdd8a0af26f4602b85acebcbd8fbf1e
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4482, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4482"; player_identity_confidence=0.54; entities=[]; refs: 2db161684d92424d8177d32db414a486
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 1e125e19df794974978e3d612cb70309
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: d4e385f8f5784325a8436eaca317e789
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 86725ff846eb49fb917dbf0336a211d9
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: d141ac2d351a4101a8b36a6526e2a70d
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 785892dede734d19b2f74cdda57751b4
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: cbf39788b39f4e8b871c355ed31737f3
- **18.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:360; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 18.2s; refs: e14b121c78fc4b63ac20bba3afeae236, 6feccce4f14a469ab286ca765e553d74
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 78f73a08638145938c48c2caf22aeb81
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 2da8dc1e1beb4eec8e79b6aec1e0e728
- **18.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:368; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 19.8s; refs: 39d10acac9e24e23b8df01d17d28b01e, db239c90d52d4af9ade2b53a6ec0e0e1, cb71c0c9466b46a999fb964b569b2440, +5 trace refs
- **18.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:368; state="active"; refs: 25f8ee31ac0a4e4396eb7cc412e83b00
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 736a2ec50bde4164bea1ec9c45ef64b4
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 9efd8bce836b4caa8a2de461b2931747
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: fea5a3fa27cb473ab0520e18f1cce0aa
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 0bcb3190219242aebdf6cab7cfee8c06
- **19.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0f0600d931814d30a08c8e6c3dd0f709
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 6d7e47d93d29476f982df377c5f6c543
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: fd5da97d8556450d9111ed46c5007362
- **19.47s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, collect nutrients from flowers and batteries for power, then descend the stairs before the battery runs out.', 'source': 'doc; obs=gga-1:blarglike:8; reason="The attached frame is an instructional start screen with no measurable gameplay HUD yet."; refs: 1bf8cdf0ff8948fab454222469eae457
- **19.47s | G1** Objective validated: Traverse the turn-based dungeon, collect nutrients from flowers and batteries for power, then descend the stairs before the battery runs out.; obs=gga-1:blarglike:8; refs: f658ae50bec648df8b3edd397b379f13
- **19.48s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:296; repeated 42 times through 30.225170059944503s; refs: 91772e253cc2439fbb75710780431bae, 2cf04f271b8843b9b1571bf09047310c, 9c74c2ab80814b8f89422c2b15372822, +39 trace refs
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 76be37e5539c4d44936c919197968ffa
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 16e3ed66ac06444bb90afd8fefff6eeb
- **20.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:400; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 20.2s; refs: 7dc87b36694c4d78aac53dedebbe05bf, 57d234ef5e424b2087145302907fb3d4
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: ac3526a2053645469978dacd1b3d7826
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: 9221cccba7664400b6bb2cf9aebd0704
- **20.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:408; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 2cbbd84fadfe4066b40ca70ad0e995be
- **20.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:408; repeated 2 times through 22.2s; refs: 5ff7c938cb514742890cf9f2aa8ede66, 932975d7e47f4cc09c7e17df8ad28cde
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: d8c50538e2a34170bf0e70a72bb827ea
- **20.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:412; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 20.8s; refs: fdcac7a94cbb435da24261bd2bf46eb8, 99282c7648a14261821dbb7299cb0667
- **20.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:412; expected_effect="produce the documented effect of ArrowRight"; refs: ff2867e6ba75421fbdd0e8107fa5fbe5
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:412; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 26.0s; refs: 5d70fb61de074a9bbbb312865c1d7de0, 47cc58706a1048c1ac7c955212a64e78, 1c30b2fd89484ba69b89b1dff93fae24, +25 trace refs
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 8cd9eed63bab41dda68f3aeeded946c9
- **20.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 1a769b2ed40f475e814ee2b03e7f0a35
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 890bd91880c447d9b3c8b6ffa2c74cdc
- **21.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:420; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 21.2s; refs: ef7331f61ea647348766853ea97e9ecb, 608660ac44c349f79ce29513c98af3c6
- **21.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:420; expected_effect="produce the documented effect of ArrowLeft"; repeated 6 times through 23.0s; refs: 0a7c679df8d04777bb5f2a193051fe46, 3d323da59ff94bd28fce7929fe38766e, 2226aa9a87fa4552a778c29dbc1947dc, +3 trace refs
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 05b860096a584614a1291cb353605a3f
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 087098101ab24993b01b12eca7074faa
- **21.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:428; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 9 times through 23.0s; refs: 516275ff599347b99048fcc2c691df9c, bf99338642054f238954e916aa8df247, f44ca2089d344829ad052d0a3a3ca7b1, +6 trace refs
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 366b591ad1fd4ad2b971ba7eb6b31597
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 13390440f1d940b8acccb24706b0a0c2
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: fde9fe55f7dd4cf59f6080c82b5c8177
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 3bbce1d0d4404e7fa18f27021bbe7066
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 1e767e20396a4c36aa2051ed23498175
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 8ef819bb6d93426f92f3c5fabc110a2e
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: 483753178bd94fde9a98ebb66803760b
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: b368b1b03f984a849c3fb26c349eda9a
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 83a9de2b68a64ce086b236dbabeaefb5
- **23.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:464; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 39 times through 30.8s; refs: 744f3a7304884ebf8d9346a4c11a9a97, 3885bb6567514c399ddeaea38bcec20d, a160af4924e14da48b3f2769fcd658ec, +36 trace refs
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowLeft"; refs: 8e685d02125a4cb3ab5ecdfee822ea8a
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: 757602b43bae4086b6036443debe81db
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: e57e67084926417bac67dea801d47fc4
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowLeft"; repeated 6 times through 25.6s; refs: 28198c96c9794a4d9bc4b0f1e5fad2a9, a6164ff5350c483bbca69a05a0471fa1, 3cf363439df84570912b3761f87ad557, +3 trace refs
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: 47dc5cf24fc848a1bf22a19fad6fa2ff
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: 1da366943fb34a35b6c9405dc2ca74c5
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: 9f294f92787246ad9a6ed9747a740f13
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: 20886c32a755421a84992005a0305a99
- **24.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:488; refs: 085ef7ed64bf449ab21b787c4cfb8516
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: 7381612d2e7e4b1093bded379dfebe6b
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: b0c6c3a5cd0b432a9d035c0fc4b33011
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: e82a8802a1b54eed8b1d773148a12409
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: 310fd39e0363410da493ba5a24824905
- **25.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:508; refs: 92368478302b418fb92a4615db2e55ac
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: 0e6f1b28bd60407fbeac041ded769da6
- **25.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:516; repeated 3 times through 32.6s; refs: 426bd30cca2a4594b54dafcbdf65eecc, 9bf21a06b53c44f78aab005dee637fbf, 3cff27d3009147e887026a5ac5833339
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: cb3cdea884b04db18a2f31a77bc1f525
- **26.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:520; expected_effect="produce the documented effect of ArrowLeft"; repeated 26 times through 31.0s; refs: f9d0a3f9d4f843668c36d179522b9ef0, 15b2c31810404389b256e84a14734632, ec9e466a5a934f718aefdc605f253069, +23 trace refs
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: 02de32a1b91a4c78bdd8b4fc96375062
- **26.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:524; state="success"; refs: 8ee0a7c8af0147298626835d1d14cddf
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: f72fdb656b6b468f80567f485c77b7af
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: f73f6021d2ba4eaeb5bf6f596c06e6ce
- **26.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: cea246bbc6fb4265967c28567b84e9bb
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: 125dc77436754495b12a23f8274c1afd
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:528; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.2s; refs: 03fed050ea9a445b9740a0b88175a49d, 8771d2c34ce34c27b8a734c890d93a9b, 9773d7cef5c64dc9a3a932c0b3640227, +2 trace refs
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: 8080b8f6b7f94c9aaa6bd411d8812629
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; refs: 1c9f68c8cd2d4a4390319d7fb7c44f7d
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: 2e4a78cca788492886d8a9a42b477bcc
- **26.80s | G2** Lifecycle success; obs=gga-1:blarglike:536; state="success"; refs: 78d9ca35b2764ed08831f63641657c92
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: 4424c65132e348fe98be6542917042fd
- **27.00s | G2** Lifecycle success; obs=gga-1:blarglike:540; state="success"; repeated 2 times through 27.2s; refs: 1cd52e586a5f4dd7bfd1ac90d98bd127, bef1b24d51a64aba851eb71a08123b44
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: 688f3979115f4d23bc3dc1714f79097a
- **27.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:544; refs: c52929428aaa4366af91c6100b537813
- **27.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: ac1957a172c94b6ea3a9241f790cc473
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:548; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 30.8s; refs: b437b5fb8ba74f7984732ad91c192c58, 6068ab16fbd64f1880547c5c9e3905e2, 0631b88ec4ea4222894458c4b03d2846, +15 trace refs
- **27.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:548; refs: 5d1d6f3d41b948889488cdc05eee7361
- **27.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 5258716a2474462d9d7be4e3e755d78b
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: 02e7ee1e92444ad7afb988536b100231
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: bb678cdb3e334df3a8a4d325a614b984
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: c61d390c172149b193c606d16c0f807c
- **27.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:556; refs: d35f4d2186ed42399dc9e4537589f4f3
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2c194182d0cd44b8a658b80477bdd561
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: b89b55ac24bc42ff860d7c5cb647caf2
- **28.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:560; refs: 0a745e7f9e0e4a7999ef4ce933b1a570
- **28.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:560; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 4efe5d118f7948b49d09f7038526d6c7
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: 99eb6eab933d4d7cb5bc99efd3cbcb44
- **28.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:564; refs: b338216efa2e47b7a23ad781776aba61
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: f91b030565a143699f7460b18d8729d7
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; refs: ce2e98019f8045eab6725a37d91dbbd8
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: aca77ee977bd4afcbb2f5b78b8992ef7
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f5acbb9f1dec41f58aa9cf388f465a5d
- **28.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:572; state="uncertain"; refs: 54a13a5b73684bd6bd19cc2c3bdb1a99
- **28.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:572; refs: 926ce011e4fb41dcaaf6585b48bc1a82
- **28.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:576; state="uncertain"; repeated 10 times through 30.6s; refs: 117d586d218a43ffbb748cad7b1344f6, f3d8ec73a8c843a6a23c465cb8efc80e, aac7c2f694ab4ae8b24512cca9ccc3d8, +7 trace refs
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: 5e6c133bd1754d86aea18859cebecad0
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: e595cef3406c43b9a73a54fb0fad01d2
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: 7cf6a3665ebe43b994e145d137a29c38
- **29.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:588; refs: ca3087ba2d0b44ddb2fed882bc47b33b
- **29.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:592; refs: c52bfc41b0a54cddb810bebc4c561efd
- **29.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:596; refs: e080436b6bd4483bb75d320feeded737
- **30.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:600; refs: a33e300864f040579bede55e26ffcfd6
- **30.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:604; refs: 802e3e514c18414996adf478eacdf393
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: 965a2980711744c5b92864fa6671d50c
- **30.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:612; refs: 3d8e4fc47f494696ba28fbb2fac3e41c
- **30.77s | G6** Learning update: action_sequence; obs=gga-1:blarglike:468; outcome="repeated_stagnation"; repeated 5 times through 71.32812445401214s; refs: 62924d899dae43e79aeb30d15fb05856, 3a72c0b8637d49d0a21c233a22c6cfe1, 1c0bb90a2ca9417ab50733103a0aa405, +2 trace refs
- **30.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:616; state="active"; refs: ae21b1e6605b4e0ba11578a957be416b
- **30.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:616; refs: a11e31f9ff1f42afa1e6fbfab4aac09f
- **31.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:620; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 9 times through 32.6s; refs: c5a8d547bd7d482698a74af22f97c108, a813ec0d8b8149d695e658998105e536, 087b5aaff75f4412b39151a9b9d28b16, +6 trace refs
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:620; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 32.6s; refs: 8baf55e012714ff6a2d67733ed0b7180, c6af0e69e4b049cfa74513351d900941, 1604d4fe87984da0877ae8b93c511e01, +6 trace refs
- **31.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:620; refs: 86e3c43f6cb24ffc983e44b602e359cd
- **31.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 02f6d466875d4ef483e11742ab9a8d61
- **31.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:624; expected_effect="produce the documented effect of ArrowDown"; repeated 9 times through 32.8s; refs: 2d954dc5af6245729d38e040dab93bf5, 0c3f17488a464effbfdae9101f514580, ba5be2d96d3b48cbb9a3f937173bdaca, +6 trace refs
- **31.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:624; refs: 58c5b0f7853f4882810505602114df9f
- **31.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:628; refs: 88e7764bef6644d587b5905fb96d4918
- **31.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:632; refs: 7c29f8bf72bc4db6aad49107bebce33f
- **31.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:636; refs: b09718d215bb4b78abcebea004ee769a
- **32.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:640; refs: 8bbb86720d314a11b4c6ff06611848fd
- **32.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:644; refs: 25b430e0dd2746809bf0222a931dfe23
- **32.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:648; refs: 00c6262115984be8b26fee2216b60091
- **32.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:652; refs: 4b7d00f2758f4889ba86c02f0efdd068
- **32.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:656; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 17 times through 36.2s; refs: 08765f80c4c44317826cdedefcaa965d, 3ee14b9703944bcf99d50a12f4316618, cc307cded8f6458b8f032c3399a93cdc, +14 trace refs
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 36.2s; refs: bb703c2cc56a4fe08cb14b5e9de19fae, 5e787f180f0a40dc97a9307c10d867e0, 29af27b82d3747128a25ea591e61ff24, +13 trace refs
- **32.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:656; refs: 720c201d35d84fe8aa0f73afbf25d5fc
- **33.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 402621bb5cbc4dc49358651e71de7cac
- **33.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:660; refs: 80be6932d39a4a078c592755961764cd
- **33.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:664; expected_effect="produce the documented effect of ArrowUp"; repeated 8 times through 36.4s; refs: c71b49b336fd435e8fc12400bffaf255, c7d75e8994604bd39bbfd6a8dc7d6730, cd4465002f7046c5a86a66951f5df9f7, +5 trace refs
- **33.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:664; refs: 0a70bbf51f2b4d81a524cb128921f591
- **33.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:668; refs: d6010a1314884827957a73706253e7e8
- **33.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:672; refs: 52b65be8229349f2ba819e5c6d39fc0b
- **33.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:676; refs: e9e44fc5809b46a1a7aa4def85106097
- **34.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:680; refs: b07abd49d5d04ea6953b78f856fe8206
- **34.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:684; refs: 90946c060c3d4728b1df2d47a9a82f2b
- **34.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:688; refs: 366dd0be41474963ad0d3194ad5f1830
- **34.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:692; refs: df8fe40f00c646cf92d4f2c1b92f91ff
- **34.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:696; refs: fd9148938a9d46559c7703979c320669
- **35.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:700; refs: ddb9910b3f1c4f35ae502f0ca1347ecd
- **35.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:704; refs: 366f9a609ea0465182d5d4e912526d4f
- **35.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:708; refs: ad8365c690fd462fbc0058773f65395c
- **35.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:712; refs: f62618f3fb56414ca3f6c4fc0af9bd47
- **36.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:720; refs: 70d0aeefe0074ed9b02de275411e27d6
- **36.20s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:724; repeated 2 times through 39.8s; refs: fc0f444bac314bb995993d6fc4649725, 10751b786f6f43ae84314350352534a0
- **36.20s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:724; refs: fa2fff178a0e420cacd88e2c2042f0bb
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: fb6a6868ad0e4d44a603707cf9289b20
- **36.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:728; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 44 times through 45.0s; refs: b5bded256c5f4d38b9e3c04fa1baa821, 6a84ee783ba94d04ac87545715c9372a, 3c755b37869c4cd793fe68a693f5554f, +41 trace refs
- **36.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:728; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 40.0s; refs: d2ece17c38a14a0b9391eb17950ffeaa, 2fcebc37f9bf47a1aa25fa48f9f61912, 65adb5fd8ede4366b9db9b45a4270100, +16 trace refs
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: e22ee3c983c24b6d9fca6a03e1059633
- **36.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1d652a82ed4c431bb2046d47868b7143
- **36.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:728; refs: ad68ca46d6944c9282c7ecfeba7fa107
- **36.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:736; expected_effect="produce the documented effect of ArrowDown"; repeated 10 times through 40.4s; refs: 4111959fec0547a384256ea6003747b8, f7adb0f7c938468e9f9fd62c41858dff, 18ca3de3793d46d396892ac155585084, +7 trace refs
- **36.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:732; refs: ac9bf3c3a7a942a5b63f8b3c9976d633
- **37.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:736; refs: b9282471585c4d22b2130f0bc7055932
- **37.00s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:740; refs: be54fc084fc14ddcaedbb2713e4ec6ce
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: b0978b557cba4613ae133cfff45d5d25
- **37.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:744; refs: 5a13bdc22c604abbbbf37c3b06d46dac
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 3b29919e2efa4cf69545d076fdf6d2c2
- **37.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:748; refs: 35721139909947c0a5066510008ad4bd
- **37.60s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:752; refs: 6fdd8e355a204dfd8f750d762b4fa050
- **37.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:756; refs: 38dd10cc3c26423cb8257cc750f38e9b
- **38.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:760; refs: 3764bba43cfe44a4b45aecf54273b924
- **38.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:760; refs: 1a711f058e994e49842da9c5864cf822
- **38.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:764; refs: 92325aefd84e467ead083d6554be1f19
- **38.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:768; refs: 8b8c2217f2084b0e9f3637b71165f53e
- **38.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:772; refs: f36998d98c1b45a5b044b99f5b926027
- **39.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:776; refs: 1d33e45c0c084a428676450b69fd45d8
- **39.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:780; refs: 7a41913bdccd44dd906f326521475d6a
- **39.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:784; refs: 7335b361fd4d4724b9be96b74f790d08
- **39.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:788; refs: 9303499cb60f46858053e8e2425ca944
- **39.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:792; refs: 3be4ac8bc5d04ab09f068c585e066969
- **40.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:796; refs: 0fc9f79954014e2e82bf86d105b7eb71
- **40.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:804; state="success"; refs: d10bebd849814ee0ba5abd42e6d3ffea
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:804; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: bcd569a91ce14ff7b38d4c134288024f
- **40.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:800; refs: c9a92fa10f284698b764fd54feb09a7b
- **40.40s | G2** Lifecycle success; obs=gga-1:blarglike:808; state="success"; refs: f4f23d69cec545068dbb33223a5fc7d7
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:808; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 98 times through 59.8s; refs: fa6faf05c7384d5cb46da1e9fc1279cb, 79bf348f79db4e648e3e340a937c3c70, 11dc8f9b27084ec98c17cce3b3dba93d, +95 trace refs
- **40.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:804; refs: c907c1ff35e2409695c96b629591f57f
- **40.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:808; refs: 3c837685afba49bc9752b16970195a3c
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: da997e9726cd45bf8c6b7a3223573d18
- **40.60s | G2** Lifecycle success; obs=gga-1:blarglike:812; state="success"; refs: e2b8992ce1c8405f91a5258fcb55d378
- **40.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:812; refs: bda340b4696a4c299a5b6d8a2e0ba07a
- **40.80s | G2** Lifecycle success; obs=gga-1:blarglike:816; state="success"; refs: e77995c021054b1e9eeb9a72e600ce00
- **40.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:816; refs: 46c972138db2487baded64698949d989
- **41.00s | G2** Lifecycle success; obs=gga-1:blarglike:820; state="success"; refs: 819b15a58d53465eb865487bd4ece891
- **41.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:820; refs: bfac99310b524a89b13295877ee0ecce
- **41.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:824; expected_effect="produce the documented effect of ArrowDown"; repeated 6 times through 45.2s; refs: de91e9caf80e489c883b863109e5bad1, 8ed2c62de59c4afab73679e6af286862, 7fe15c1eea904194bd82bfca25cd63d5, +3 trace refs
- **41.20s | G2** Lifecycle success; obs=gga-1:blarglike:824; state="success"; refs: a556c7c746b0453e8b4daba35a58fd1f
- **41.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:824; refs: 50bd92b4404746a99f63772e4ee813fd
- **41.40s | G2** Lifecycle success; obs=gga-1:blarglike:828; state="success"; refs: fc87e27d6bcb476786b65c2be69239a1
- **41.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:828; refs: cf91adf0a77e47ff96411e01c55e26b8
- **41.60s | G2** Lifecycle success; obs=gga-1:blarglike:832; state="success"; refs: 8721eac7378b4fc79f1540359859b29c
- **41.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:832; refs: 9c2914888d6841c8a845764c72691088
- **41.80s | G2** Lifecycle success; obs=gga-1:blarglike:836; state="success"; refs: 7e40f6ac99cc48eab446a1313c57f5b6
- **41.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:836; refs: 3fe9a780f1184f0a9c88be056ce59931
- **42.00s | G2** Lifecycle success; obs=gga-1:blarglike:840; state="success"; refs: ae954f3f6492486ca81dae7ffa801b18
- **42.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:840; refs: d253860f1bd9417490ae26b379fac839
- **42.20s | G2** Lifecycle success; obs=gga-1:blarglike:844; state="success"; refs: f099c0e25bdc485eaba471063561edc4
- **42.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:844; refs: c82975de279949f8920d832675e6fa15
- **42.40s | G2** Lifecycle success; obs=gga-1:blarglike:848; state="success"; refs: e5f62e2873624996b42fe6a8182888d7
- **42.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:848; refs: 1297dc7500e24c1f9ad031f8dbaca9e5
- **42.60s | G2** Lifecycle success; obs=gga-1:blarglike:852; state="success"; refs: 43579228280a4c83ba91061e806944e2
- **42.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:852; refs: 643b911b3c684f5d965dcce939600a71
- **42.80s | G2** Lifecycle success; obs=gga-1:blarglike:856; state="success"; refs: f66439f4269f4eae8627f08260799e06
- **42.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:856; refs: 8c52c6875a7d48de910eec909a5a8686
- **43.00s | G2** Lifecycle success; obs=gga-1:blarglike:860; state="success"; refs: 89ad9e67ff3c4c4ebc2d4bb1c67e412f
- **43.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:860; refs: e62d4108788049c2a7abeccda9c0b06a
- **43.20s | G2** Lifecycle success; obs=gga-1:blarglike:864; state="success"; refs: c95e3992696f4abfab7e64d89be83868
- **43.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:864; refs: e41765876d1f473c8c2247bb57a35a03
- **43.40s | G2** Lifecycle success; obs=gga-1:blarglike:868; state="success"; refs: 393e8bfda5d74a81a7c3e087622ac594
- **43.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:868; refs: 53490ec449b74946978fd2b169351f83
- **43.60s | G2** Lifecycle success; obs=gga-1:blarglike:872; state="success"; refs: e8ace6ce95de43c1aaa25eeef8624a1d
- **43.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:872; refs: c9b3a2801a0c458487805d73f90d8467
- **43.80s | G2** Lifecycle success; obs=gga-1:blarglike:876; state="success"; refs: 0bc42120fdab46b3b4a1aa5551de8adb
- **43.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:876; refs: 6d1ed567e2574f81ae6932d94b149010
- **44.00s | G2** Lifecycle success; obs=gga-1:blarglike:880; state="success"; refs: 0b4eee94fa9b4acfa62f88b425c7483a
- **44.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:880; refs: 2a4863a4ca01499388f83324acf46fab
- **44.20s | G2** Lifecycle success; obs=gga-1:blarglike:884; state="success"; refs: d6888ef6abb94df491c3c10a4c59dd63
- **44.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:884; refs: b41093f312344edda9268eccde0553ad
- **44.40s | G2** Lifecycle success; obs=gga-1:blarglike:888; state="success"; refs: 44854df03eee47fc98c87b1bc43df2e2
- **44.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:888; refs: 9df77b1e6e06403d8f1d2789b1a35234
- **44.60s | G2** Lifecycle success; obs=gga-1:blarglike:892; state="success"; refs: 445e919083fc44d58e5b5a85ad50efb9
- **44.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:892; refs: d4855aa2533b4a1eb3bc832fd556c1c8
- **44.80s | G2** Lifecycle success; obs=gga-1:blarglike:896; state="success"; refs: afa02e9bb61640f1b9195376f266d6c6
- **44.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:896; refs: 2516257dc5e24aafae1e74c61e5e9e32
- **45.00s | G2** Lifecycle success; obs=gga-1:blarglike:900; state="success"; refs: 81e4c6bb46f4410d8faad6198eee8bfb
- **45.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:900; refs: 63366754e76b4d6cb01987e8d3957f44
- **45.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:904; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 46.6s; refs: 84459aa29e1e496d810495d9f97fe1b8, 754270d4029b437da4b7917cd22f8540, c8ce4b924ef448afae8b5421279abf57, +5 trace refs
- **45.20s | G2** Lifecycle success; obs=gga-1:blarglike:904; state="success"; refs: 62f7e2abeff74c79bcf806d715e06beb
- **45.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:904; refs: ede7987b22d0492987f793efd7a1f8af
- **45.40s | G2** Lifecycle success; obs=gga-1:blarglike:908; state="success"; refs: f536b3a037d3452697806085ae40da52
- **45.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:908; refs: 25738291288145bbad88c75d399bb166
- **45.60s | G2** Lifecycle success; obs=gga-1:blarglike:912; state="success"; refs: 2b09c0f7013c4d808a1b06abd79e2390
- **45.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:912; refs: 6c388838a09e4b7bb817925f4d7d36b4
- **45.80s | G2** Lifecycle success; obs=gga-1:blarglike:916; state="success"; refs: 1cc07aeef0ff436c83d36354b9cd4fd1
- **45.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:916; refs: 0bb007fe30434d95b01bf67663dec08f
- **46.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:920; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 46.8s; refs: 7f617e701d21472c931b35884fc88819, 144cea11e2c2490b9ea5c54bbfbd26a6
- **46.00s | G2** Lifecycle success; obs=gga-1:blarglike:920; state="success"; refs: 05f8476e7d4a45188a78de430f923fce
- **46.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:920; refs: 040e82a0aaa544f5b54b0bc284557509
- **46.20s | G2** Lifecycle success; obs=gga-1:blarglike:924; state="success"; refs: 489bf2ea98d34264ad986fc6a30db1e9
- **46.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:924; refs: 9803fbcb3b7c4e278310ccf470078383
- **46.40s | G2** Lifecycle success; obs=gga-1:blarglike:928; state="success"; refs: 13b672c486ba459fa0ed5000ca301ed0
- **46.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:928; refs: a7536c37ef1a4ce4876c6398739f9000
- **46.60s | G2** Lifecycle success; obs=gga-1:blarglike:932; state="success"; refs: 55d34344b901498d97c82bf496c6b407
- **46.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:932; refs: 6c634d0884dd41da89ff1a07987c02c0
- **46.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:936; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 48.2s; refs: 8767b79f4ef040388d5754291001b098, dee3cb73ede64691ae14ec44a9434b69, de203f073feb4196a7a73c33aa37bd18, +5 trace refs
- **46.80s | G2** Lifecycle success; obs=gga-1:blarglike:936; state="success"; refs: 01ef156b1ce2494b8e7098bbccca11e7
- **46.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:936; refs: a8b616865b3a46afafe486854324a6f3
- **47.00s | G2** Lifecycle success; obs=gga-1:blarglike:940; state="success"; refs: 71adc81fc57543dda8f1c67533e17598
- **47.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:940; refs: bce8410c97274f288a0ff933da0086b7
- **47.20s | G2** Lifecycle success; obs=gga-1:blarglike:944; state="success"; refs: 96f5c308c49f42beb796d0980cd88564
- **47.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:944; refs: 857e7945395f4b079a2519931f850d39
- **47.40s | G2** Lifecycle success; obs=gga-1:blarglike:948; state="success"; refs: 49e0fb3d3d8d42e391e18f46660a47e9
- **47.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:948; refs: 53ac9b86490749238835e6c57b292c92
- **47.55s | G2** Entity state changed: resource appeared; state="appeared"; refs: b80fc6e5693d40f88f02c7a627882f4d
- **47.55s | G2** Entity state changed: resource appeared; state="appeared"; refs: cb5f9e5abca14e75b6c6996fa2ab31f7
- **47.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:952; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 48.4s; refs: 7b3d71a31e654c2fb84b6b2749c2353e, ddb213055fb940c89cd01d602d52b56f
- **47.60s | G2** Lifecycle success; obs=gga-1:blarglike:952; state="success"; refs: 5c891c52d77748e291754aa01d2c82b7
- **47.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:952; refs: a83cfe952e4d4b98ba3f49b6cba1cfcc
- **47.80s | G2** Lifecycle success; obs=gga-1:blarglike:956; state="success"; refs: bcb051abf3b44c84a9bacf39b353c827
- **47.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:956; refs: 4cca4984ad744f77ab6f9171820b90bb
- **47.80s | G2** Entity state changed: threat appeared; state="appeared"; refs: f9578a897d474184b7452d38c3be7a50
- **47.80s | G2** Entity state changed: threat appeared; state="appeared"; refs: 3d5227d0a0994ef8abe5d06781232353
- **47.80s | G2** Entity state changed: threat appeared; state="appeared"; refs: ae7af1a4d0b84047aee6b1019d2ad80e
- **48.00s | G2** Lifecycle success; obs=gga-1:blarglike:960; state="success"; refs: a60a0fef60e942fa9570ac1205ebc06d
- **48.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:960; refs: b1eb200d41ce4b14b17cddbe07359bd0
- **48.07s | G2** Entity state changed: threat moved; state="moved"; refs: 33737fc0bfcc491fa4e5fe58b2f012dd
- **48.07s | G2** Entity state changed: threat moved; state="moved"; refs: f789b26850a14693b4d346dd8fa1976d
- **48.07s | G2** Entity state changed: threat moved; state="moved"; refs: ec9c27ca72714d269cf1bc2ca09f974f
- **48.20s | G2** Lifecycle success; obs=gga-1:blarglike:964; state="success"; refs: c6a2594a1692444892f16f88dea85326
- **48.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:964; refs: a1dcca24a695410eb289802963f1af6d
- **48.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:968; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 24 times through 53.0s; refs: e621d7ec63b049c69539adb4effaea9b, 40b91d05e9944762826d2ff9b0b2bca1, d9866431a89048ecb399d20c6a19b92e, +21 trace refs
- **48.40s | G2** Lifecycle success; obs=gga-1:blarglike:968; state="success"; refs: 0d1721b14b644b97a86607f30febb0d5
- **48.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:968; refs: a4caef2fb338460bbc4ad0b3d33067e9
- **48.60s | G2** Lifecycle success; obs=gga-1:blarglike:972; state="success"; refs: fd5a30b01b54485bbc429f4976d6d25c
- **48.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:972; refs: 810aa369a5d24dbc9f5566927e63d5e0
- **48.64s | G2** Entity state changed: threat moved; state="moved"; refs: 8e32acc629094142a3c637a63d138ecd
- **48.64s | G2** Entity state changed: threat moved; state="moved"; refs: 4027c60ce182438eb180bdbb06c6b9d2
- **48.64s | G2** Entity state changed: threat moved; state="moved"; refs: 1246b4b0ccca4fa1bc7c12eabbef8db7
- **48.80s | G2** Lifecycle success; obs=gga-1:blarglike:976; state="success"; refs: 1f5f46eeea5c4e03b7f182119c1f8924
- **48.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:976; refs: a6813da2a8f6406fab503f970059ce66
- **48.92s | G2** Entity state changed: threat moved; state="moved"; refs: 09c6ae034aba4bbd95d8d48f96616bc2
- **49.00s | G2** Lifecycle success; obs=gga-1:blarglike:980; state="success"; refs: 3ac9fab046ab4b3cacc09fc6ef0d8367
- **49.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:980; refs: 57d54f48a8ff4fd9b0ddc59a74e68b6a
- **49.19s | G2** Entity state changed: threat moved; state="moved"; refs: df85ebb7eb6141b7a463e2ce7270a198
- **49.19s | G2** Entity state changed: threat moved; state="moved"; refs: c4539121a97a43c4889bc0a230e5ec3e
- **49.19s | G2** Entity state changed: threat moved; state="moved"; refs: ab9633a9a2be432abf63c7905b8cb74a
- **49.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:984; expected_effect="produce the documented effect of ArrowRight"; repeated 6 times through 53.2s; refs: 90c0eca1261f4593a6126f0bf326e221, aa020abb128745bfa96fbade51736a70, ef0b685d507742b5941d9503e1063376, +3 trace refs
- **49.20s | G2** Lifecycle success; obs=gga-1:blarglike:984; state="success"; refs: 14bf38e5d8a94fd299f5016a822749f3
- **49.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:984; refs: 0f9d10a41ecc4c0583e5951c003c4aac
- **49.40s | G2** Lifecycle success; obs=gga-1:blarglike:988; state="success"; refs: 858cac5617cb471ca30acd12d51588a1
- **49.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:988; refs: 1f0a6d1a119148eab40eec092df502d1
- **49.47s | G2** Entity state changed: threat moved; state="moved"; refs: eab828fc75244a70a6ef4a0a653bc33e
- **49.47s | G2** Entity state changed: threat moved; state="moved"; refs: 3496734fb5b94a7cb56d3f6bebfe40fa
- **49.47s | G2** Entity state changed: threat moved; state="moved"; refs: 3dffdba33d7748baa9e50d0c5edb0db7
- **49.60s | G2** Lifecycle success; obs=gga-1:blarglike:992; state="success"; refs: b99effb98e6e44ccbaeb70dcedb1692a
- **49.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:992; refs: 089d3ccdf21b4c3a8b02d65c6da90386
- **49.77s | G2** Entity state changed: threat moved; state="moved"; refs: 2d2398625e604a0db6a153481e69ee21
- **49.77s | G2** Entity state changed: threat moved; state="moved"; refs: 7f0c14f3dd444df681e0eafff464c2dd
- **49.77s | G2** Entity state changed: threat moved; state="moved"; refs: 4c8126a895df4fedb7ede0dab824754b
- **49.80s | G2** Lifecycle success; obs=gga-1:blarglike:996; state="success"; refs: 1ac0d67c10a040b496b9cf4621f757c5
- **49.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:996; refs: a0840b2e86ef4a45a98876eb93c80714
- **50.00s | G2** Lifecycle success; obs=gga-1:blarglike:1000; state="success"; refs: 9d6da3aa33db4eae837619d2e845dd47
- **50.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1000; refs: 05395c39ace4486dbf1f618c4eb8d7dc
- **50.04s | G2** Entity state changed: threat moved; state="moved"; refs: 6ba04298dac743c883f9981378f5d81d
- **50.04s | G2** Entity state changed: threat moved; state="moved"; refs: 03cd089716634e788f5ccc0950bd9b37
- **50.04s | G2** Entity state changed: threat moved; state="moved"; refs: 68e33c76d3fa4a278a6f8fe56cf63df1
- **50.20s | G2** Lifecycle success; obs=gga-1:blarglike:1004; state="success"; refs: 26c7cb23e42a4a8b8e7fbea6279dec26
- **50.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1004; refs: 45ba3e9ac22448249bfba5479f01a178
- **50.40s | G2** Lifecycle success; obs=gga-1:blarglike:1008; state="success"; refs: df082710ec594f5ba9da05fa71969928
- **50.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1008; refs: 3f13f48b53b84bc283e95ed083553ffe
- **50.60s | G2** Entity state changed: threat moved; state="moved"; refs: d87c066cd9064e198ad34d622e6b93d7
- **50.60s | G2** Entity state changed: threat moved; state="moved"; refs: 1ede84977e674b849042d5fd1a9c4a5a
- **50.60s | G2** Entity state changed: threat moved; state="moved"; refs: 2ec6134cb4bc4d6eb362c2720d245daf
- **50.60s | G2** Lifecycle success; obs=gga-1:blarglike:1012; state="success"; refs: 1aa9efc71c1744c2a45d6cca9e457f2b
- **50.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1012; refs: 1afc6218ac294d398dd8e22c686c2d8a
- **50.80s | G2** Lifecycle success; obs=gga-1:blarglike:1016; state="success"; refs: 9b293cd57ae241a08146da1ac9b6134c
- **50.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1016; refs: e46194d9c7d343bdaeaa5be2d22b792f
- **50.89s | G2** Entity state changed: threat moved; state="moved"; refs: a3bcb8f612f94a8c97d1947e25adf818
- **50.89s | G2** Entity state changed: threat moved; state="moved"; refs: 119d92655ff8417f9fd3f793098fd1a5
- **50.89s | G2** Entity state changed: threat moved; state="moved"; refs: 623eeacc89274d32a816c449fdbae076
- **51.00s | G2** Lifecycle success; obs=gga-1:blarglike:1020; state="success"; refs: f5fba4f18a694a59a5e6cc7bf3ad918e
- **51.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1020; refs: ac91430587a1449f922ee9d0bf113034
- **51.20s | G2** Lifecycle success; obs=gga-1:blarglike:1024; state="success"; refs: dbf250e6d2cb48d29f3f549917826aea
- **51.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1024; refs: ef982e2e2f91438293bdb5754044923f
- **51.40s | G2** Lifecycle success; obs=gga-1:blarglike:1028; state="success"; refs: b067c0a56bca4307a2d2ade3c420ec27
- **51.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1028; refs: 9ae363857aac4a34a151a8b5ff57df45
- **51.60s | G2** Lifecycle success; obs=gga-1:blarglike:1032; state="success"; refs: 35ae68fd30454a68a67083c1751982da
- **51.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1032; refs: 0d17bfab4bbf40f89850a4093608be2a
- **51.80s | G2** Lifecycle success; obs=gga-1:blarglike:1036; state="success"; refs: 87d35cc1cee044a596a180ceedc73d3c
- **51.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1036; refs: 7e44c1bf9d6543e9b22f78859a439877
- **52.00s | G2** Lifecycle success; obs=gga-1:blarglike:1040; state="success"; refs: 80b7cca350a34a779d6b53783c1afe57
- **52.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1040; refs: ddb7a15390db494cacb9025588a5baca
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: 3a591b485eae400381312b8743d9f0f8
- **52.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1044; refs: 3455908d03b6477da7326e4e50a6bda5
- **52.40s | G2** Lifecycle success; obs=gga-1:blarglike:1048; state="success"; refs: 67abecc5458042ea9da9cc05242c0ca4
- **52.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1048; refs: 219a486e3be84978aaa2db663955259c
- **52.60s | G2** Lifecycle success; obs=gga-1:blarglike:1052; state="success"; refs: add4bc5b16a045bd8480164b29e50ba1
- **52.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1052; refs: dea25f0a514a45aa972b9e9f2b505107
- **52.80s | G2** Lifecycle success; obs=gga-1:blarglike:1056; state="success"; refs: 7f572bbd00c941f7b23e116b4d8adf72
- **52.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1056; refs: 71a74b668da04d539813d937bcded1d5
- **53.00s | G2** Lifecycle success; obs=gga-1:blarglike:1060; state="success"; refs: ebd3cafb4df5487e83c7cd37b87f93d7
- **53.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1060; refs: 322d7d8710d34b3991dd034a164dd521
- **53.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1064; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 53.8s; refs: b967446e9d5240dda958d89f474c5eca, a9f39e65951a44ddbda8786a26e53159, ec3d58637d8a4dd194371b47b470a65a, +1 trace refs
- **53.20s | G2** Lifecycle success; obs=gga-1:blarglike:1064; state="success"; refs: 275042302e654493ba725104a8f020b3
- **53.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1064; refs: b7621504771741aeb76c5199c67ec291
- **53.40s | G2** Lifecycle success; obs=gga-1:blarglike:1068; state="success"; refs: fa7267bfc2cc4d05871a7b3dd948a9df
- **53.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1068; refs: 1d5bbb86fc35482482a4c42143834a50
- **53.60s | G2** Lifecycle success; obs=gga-1:blarglike:1072; state="success"; refs: fa2a08d9489a4c9c96c8738fb3bfc1f8
- **53.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1072; refs: a92089196bb542ca94e209b62dca4cad
- **53.80s | G2** Lifecycle success; obs=gga-1:blarglike:1076; state="success"; refs: fc4b95463b034d858aedf6d9cfddcbd7
- **53.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1076; refs: 901e579f137e4131b4850bc749d97b4d
- **54.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1080; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 54.6s; refs: 418ad62a7c624b5cb54cb1550076b99c, dce7ad19b5b0471684de75e53ad62828, 3ecb4206460e44109464be9948d437e8, +1 trace refs
- **54.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1080; expected_effect="produce the documented effect of ArrowDown"; refs: 4fd6ea81315a42dc8f3cf0acd0c737d0
- **54.00s | G2** Lifecycle success; obs=gga-1:blarglike:1080; state="success"; refs: 6462292566f34bd6ad667a29dfe1f23c
- **54.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1080; refs: aaee220007ed480092161f75d2884c5a
- **54.20s | G2** Lifecycle success; obs=gga-1:blarglike:1084; state="success"; refs: 17f51c5531e64488a4d309d476ed1d5d
- **54.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1084; refs: 1d3cc72c62144de081d8a0dd484cd0af
- **54.40s | G2** Lifecycle success; obs=gga-1:blarglike:1088; state="success"; refs: b48d0e30e2434c4d93c7e7528e797177
- **54.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1088; refs: 2e1315f4c757455e86cae19d15615b09
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; refs: a7dac144b79f45389120051f3b39b560
- **54.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1092; refs: cbbb08300cc84545b11977815fd1da92
- **54.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1096; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 56.2s; refs: bff45f7c80674a71a3d2c16ca36710e9, dff36b3d265e4317aa9a3dd3e54e9cff, 9976273f62d84b10b9bd9370c428a996, +5 trace refs
- **54.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1096; expected_effect="produce the documented effect of ArrowRight"; refs: 21af3e3151104ffabc43da345050c4df
- **54.80s | G2** Lifecycle success; obs=gga-1:blarglike:1096; state="success"; refs: f40605ad3f78464db6950bb2a8722fc0
- **54.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1096; refs: d6fc3c278674468b977aaf4501dd4264
- **55.00s | G2** Lifecycle success; obs=gga-1:blarglike:1100; state="success"; refs: ac7965fb54c940378489f60ce257b8d9
- **55.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1100; refs: d63021dd58c84fd5a216a5830a7d259c
- **55.20s | G2** Lifecycle success; obs=gga-1:blarglike:1104; state="success"; refs: 53956f836c7448af8e55ed28517f8195
- **55.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1104; refs: ff2f4e1dc49c4f358a17af6c9b879d6b
- **55.40s | G2** Lifecycle success; obs=gga-1:blarglike:1108; state="success"; refs: c864abbbb5744edf980f36992e7110b0
- **55.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1108; refs: b0be3743c3db4a8facaa6b01c10612df
- **55.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1112; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 56.4s; refs: 92500303d9954210a365b58cfddd4316, 4517473858f8459e99c73abac9db2e9f
- **55.60s | G2** Lifecycle success; obs=gga-1:blarglike:1112; state="success"; refs: 1d349a93267c47539353266bbcfbf644
- **55.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1112; refs: 5b63a796ebab47f2a30613d105eabe4a
- **55.80s | G2** Lifecycle success; obs=gga-1:blarglike:1116; state="success"; refs: 3d3aacc4d2584228bed51a74ce6271af
- **55.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1116; refs: e0236b3e1364409ab255461ca2a65074
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; refs: 5c7e152ee2ab4cf9b496baae88342fae
- **56.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1120; refs: b68ffb5676334fc6a6dabe664f0064eb
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: 6e84f9af3d2f45e4a92a4de2d878ce9d
- **56.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1124; refs: 144fceb55b9c451bbc48baf0e4521c6c
- **56.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1128; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 57.0s; refs: e726e2e4f2074080a35923bc3c2f524c, ca02bf2bb3e34eb286d837ea17d71a9f, 53a954b478ab45f19d868cc95ae83b2d, +1 trace refs
- **56.40s | G2** Lifecycle success; obs=gga-1:blarglike:1128; state="success"; refs: 7a3b53e001e94d7b87a5c9834754a636
- **56.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1128; refs: b6ab6723e9ac4992978969c06921f9c3
- **56.60s | G2** Lifecycle success; obs=gga-1:blarglike:1132; state="success"; refs: fc81a93308874c1a83e9ef859feee266
- **56.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1132; refs: 2508e28515b04bf89ce01e693491574c
- **56.80s | G2** Lifecycle success; obs=gga-1:blarglike:1136; state="success"; refs: 2da2fdfcc0d14ec1b1d94cd8ca58a1c8
- **56.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1136; refs: b956a0a4c7284fa39cf680a47d6c8386
- **57.00s | G2** Lifecycle success; obs=gga-1:blarglike:1140; state="success"; refs: 179d9cf42f5b4fd48934bcb78c3bed3e
- **57.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1140; refs: 8162be68fa324a859b4f61893402d65e
- **57.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1144; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 57.8s; refs: da3ed7100fb84070a39e1d1a99f8613a, cd22cc85fa07458cb1c7adddc801f0bb, 8e481451428f4136a6eeb6b3aa65df32, +1 trace refs
- **57.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1144; expected_effect="produce the documented effect of ArrowRight"; refs: b36f1377364c4a139e9e193cdb8bd4f9
- **57.20s | G2** Lifecycle success; obs=gga-1:blarglike:1144; state="success"; refs: 430cb4d2863e41e39817f1fbf844b4f5
- **57.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1144; refs: e347f30b3b1a4dbb857e46f7a5728ed8
- **57.40s | G2** Lifecycle success; obs=gga-1:blarglike:1148; state="success"; refs: 1581e97cdd4a48928b9258ab267fb29f
- **57.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1148; refs: 1e623f66406943b9aad6ff1a0783a748
- **57.60s | G2** Lifecycle success; obs=gga-1:blarglike:1152; state="success"; refs: 7d8e664426fc4797a2d8d7edd7692757
- **57.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1152; refs: 525be4dc26644bc580649db4a459956a
- **57.80s | G2** Lifecycle success; obs=gga-1:blarglike:1156; state="success"; refs: 3d9bbcfee2c94e95ad678aafff2b4dac
- **57.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1156; refs: 8b59f1c26f7746a88802a5caa8dcdc56
- **58.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 58.6s; refs: 195c4e5f9b484e66a18320ea5e610087, 8fafb51b2dfc4d35ad2b63ea5dffb112, 7c7a1a75adf74d70bb21dba52f6d1ca6, +1 trace refs
- **58.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1160; expected_effect="produce the documented effect of ArrowLeft"; refs: a2a457ae7de2457e91d8cc5d8a295d35
- **58.00s | G2** Lifecycle success; obs=gga-1:blarglike:1160; state="success"; refs: ade4decbfec24d299d8d9cf0cd1d6a54
- **58.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1160; refs: e5411d68d3c549f6b596a55d20c41dc1
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; refs: 1ed57a9f07dd4124a380fa10a783640a
- **58.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1164; refs: a9749fb4df9f4cf981540b4492558d55
- **58.40s | G2** Lifecycle success; obs=gga-1:blarglike:1168; state="success"; refs: 34035ce9cf4a403e8defddba5c5643d7
- **58.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1168; refs: 8b87873a63064ba5b4096b5832f3e644
- **58.60s | G2** Lifecycle success; obs=gga-1:blarglike:1172; state="success"; refs: 23001449ffde4ed5ae5ac580b523a279
- **58.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1172; refs: dfaf9a7967f44f829f9a872a03344ac0
- **58.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1176; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 59.8s; refs: e654df4a8aeb4b408aeab6d2133ec298, e161e17d371b4f7db69a4678cb09d00a, 6e1e93b5be9a4e84b362f39dc6b73570, +3 trace refs
- **58.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1176; expected_effect="produce the documented effect of ArrowRight"; refs: 6da218231da3452ea7b500253d5052b3
- **58.80s | G2** Lifecycle success; obs=gga-1:blarglike:1176; state="success"; refs: ebcf8439798e4f0189069c4bcb225c10
- **58.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1176; refs: bb8f8b4bc7bf4fb69bae22315b52ce0a
- **59.00s | G2** Lifecycle success; obs=gga-1:blarglike:1180; state="success"; refs: 174fe8dcfc9349f685ad0186aad5d0d0
- **59.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1180; refs: 06b9fe2445c3427bbb8a48b37d80884b
- **59.20s | G2** Lifecycle success; obs=gga-1:blarglike:1184; state="success"; refs: 28016ba877934db6ae28fe8d5ec01b60
- **59.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1184; refs: 9b60fabfbd8f4aaeb44434d2c47d5d60
- **59.40s | G2** Lifecycle success; obs=gga-1:blarglike:1188; state="success"; refs: 02e553f03a10462681ff7d9105a5cdbe
- **59.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1188; refs: 5759950b2052473a81f417ba08839a7d
- **59.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1192; expected_effect="produce the documented effect of ArrowDown"; refs: b5ec8d66526945a698d9647f1faf4754
- **59.60s | G2** Lifecycle success; obs=gga-1:blarglike:1192; state="success"; refs: 77947b0cfadd4c5fa0cd7c27cb3c4cf1
- **59.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1192; refs: 20f9ede3932c4f38a86d4a2cb616ee77
- **59.80s | G2** Lifecycle success; obs=gga-1:blarglike:1196; state="success"; refs: 280a950bb0cc4bee902d5f8183eb99af
- **59.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1196; refs: 46235ccb49a84d939cd5ad279919a7c9
- **80.06s | G4** Inputs released during interruption; refs: e7318e1d8fc248b5bc62c98536a9db72

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 4 | 3 | 1 | 0 | 0 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | effective | 0.65 | associated | `a041b01b05d8423abeaaf3186272d4ad` / `gga-1:blarglike:76` | Pre-action frame 76 and post-action frame 80 show the player moving upward through open space; no immediate wall collision is visible. | a041b01b05d8423abeaaf3186272d4ad, da9d9ccab3734e70910f740330cbf78e, 48fd07f3a2314310be2e84ceb9e8051a, 8e41cdfaab8f4ef9b57bb8521b84418e, data/experiments/V10.2.27/20261208_1703/episodes/20261208_1703_r01_01_blarglike_blarglike/screenshots/frame-000000076.jpg, data/experiments/V10.2.27/20261208_1703/episodes/20261208_1703_r01_01_blarglike_blarglike/screenshots/frame-000000080.jpg |
| blarglike | cpu | appropriate | effective | 0.63 | associated | `44bd0045626e4254a064c20b4d931b3e` / `gga-1:blarglike:328` | The paired frames show the player shifting right into open corridor space. The images contain visual rendering artifacts, limiting confidence. | 44bd0045626e4254a064c20b4d931b3e, 5a41fa894caa4eb7afea19eed305109d, fb288f428a7a4d56b969b45f217b89a9, data/experiments/V10.2.27/20261208_1703/episodes/20261208_1703_r01_01_blarglike_blarglike/screenshots/frame-000000328.jpg, data/experiments/V10.2.27/20261208_1703/episodes/20261208_1703_r01_01_blarglike_blarglike/screenshots/frame-000000332.jpg |
| blarglike | cpu | appropriate | effective | 0.58 | associated | `7b25174f6dd74e3192258a56ac69ed53` / `gga-1:blarglike:332` | The player moves right between frames 332 and 336 into apparently open space; the broader route is not established by this pair. | 7b25174f6dd74e3192258a56ac69ed53, 90433ff3bac1498fbd185707bb3b764b, fa0fdbc99734404f8dcec817cd52314e, data/experiments/V10.2.27/20261208_1703/episodes/20261208_1703_r01_01_blarglike_blarglike/screenshots/frame-000000332.jpg, data/experiments/V10.2.27/20261208_1703/episodes/20261208_1703_r01_01_blarglike_blarglike/screenshots/frame-000000336.jpg |
| blarglike | cpu | unclear | ineffective | 0.55 | associated | `4b59fc8f592947acbe8e75468757b015` / `gga-1:blarglike:336` | The player appears nearly stationary between the paired frames, but visual artifacts and absent collision detail prevent a confident judgment that ArrowRight was inappropriate. | 4b59fc8f592947acbe8e75468757b015, 26ca429f7c1c1a642971c0e9b2e1f280, aff0f3c81e18444d98999a9467e083aa, data/experiments/V10.2.27/20261208_1703/episodes/20261208_1703_r01_01_blarglike_blarglike/screenshots/frame-000000336.jpg, data/experiments/V10.2.27/20261208_1703/episodes/20261208_1703_r01_01_blarglike_blarglike/screenshots/frame-000000340.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `88.148s`; investigation duration this resume: `460.299s`; cumulative investigation duration: `460.3s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1257.163s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| R09-R10-20261208 | incomplete | incomplete | 149.191 | 200.0 |  |
| V10-PLAYER-IDENTITY | incomplete | incomplete | 153.888 | 200.0 |  |
| V887-01 | incomplete | incomplete | 77.56 | 200.0 |  |
| V887-04 | incomplete | incomplete | 79.661 | 200.0 |  |
| V887-03 | deferred | None | N/A | N/A |  |
| R05-20261208 | deferred | None | N/A | N/A |  |

Codex reported 6 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


