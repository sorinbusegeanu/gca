# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.25", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 37.70238603465259, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `04009e6dec44448692139a5d754292ea` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `56d7fa632ef0433f9302693f6fddb069` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0875d449deec4dff9be31361f799879e` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `45098e0daabf417e8c24ca431db1307e` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4dbe6a8232024a9595ab1458ea3613cf` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0bbbac98500e41ed8ceb1e15cd90f869` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2f15e1989b464ae9b3973e86b359d323` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `24caa2be9f634c0493d75a0e204b9177` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2427842cfef144d7b885e626b8f1410e` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3983b4fa478641ef8075d869544141c0` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e014a85693924df5bd35429d0602d4c6` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a51f430d19684c36a9540d24c5ca57a6` at `2.6s`.

### S-02 — Input-grounded player identity evidence: PASS
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 11, "physical_input_events": 272, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a1c4b2d2c2c94f009031341a9781fb77` at `31.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0cab415c9b1a468eb2dcdec4304dadd5` at `31.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `284a2d1bedea4c68a2eb6eb29d5c6e21` at `31.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b59352434299409da4168f3d059e6b5d` at `32.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `225c6ef72e6a409188fb4c1128be5e27` at `32.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5a6162a7529146be86d20f6822e9906e` at `32.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f931791ec9a845e68357dede8df93b0c` at `32.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3f399459d3724e97934923a51bfc37db` at `32.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c35a88fb718f4b7bb2e6cd7146a11bd3` at `33.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f9660be37c594a36ac08e25844f983ea` at `33.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `50ea19e4e29e44019729077cf4277620` at `33.4s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1536_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.22"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5659, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [20.885916396975517, 15.735154347959906, 37.22173930192366]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 4, "rejection_reasons": {"expired": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3648, "prompt_tokens": 67342, "total_tokens": 70990}}, "bytes_written": 18686946, "dropped": 0, "dropped_essential": 0, "events": 5597, "finalized": true, "flush_complete": true, "flush_duration_s": 4.782003816217184e-05, "instrumentation_overhead_s": 0.8490016456926242, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 18, "saturation": 0, "serialization_s": 0.18234727752860636, "total_instrumentation_overhead_s": 0.8490016456926242, "trace_bytes": 18686946, "trace_writer": {"bytes_written": 18686946, "dropped": 0, "dropped_essential": 0, "events": 5597, "flush_complete": true, "flush_duration_s": 4.782003816217184e-05, "instrumentation_overhead_s": 0.8490016456926242, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 18, "saturation": 0, "serialization_s": 0.18234727752860636, "total_instrumentation_overhead_s": 0.8490016456926242, "trace_bytes": 18686946, "write_errors": 0, "writer_busy_s": 0.6732601078692824, "writer_terminated": true, "written": 5597}, "write_errors": 0, "writer_busy_s": 0.6732601078692824, "writer_terminated": true, "written": 5597}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.076495, "p95_s": 0.0873, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.013606994729660976, "p95_s": 0.017383554950356483, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.110766, "p95_s": 0.1255, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3ab31d4687484c0bafcab2b1af6e25f3` at `80.50365339999553s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.31573271297384053 s; successful requests 296/296; stage samples 1181.
Value: `{"recommendation_age_s": {"count": 293, "mean": 0.2884914224479449, "p95": 0.31573271297384053}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 293, "mean": 0.2884914224479449, "p95": 0.31573271297384053}, "inference_s": {"count": 296, "mean": 0.06096231379676799, "p95": 0.0935046219965443}, "preprocessing_s": {"count": 296, "mean": 0.017556601337305067, "p95": 0.033966303104534745}, "queue_s": {"count": 296, "mean": 0.02139663486820142, "p95": 0.03816096903756261}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 6, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 293, "selected": 0, "visual_view_counts": {}}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 20.885916, "p95_s": 37.221739}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 21.258248582016677}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.20875420875420875, "lifecycle_s": 59.4, "observed_s": 12.399999999999999}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 3, "cues": 17, "unattributed": 3, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 21.258248582016677}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1536_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 20.992047400097363, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "late", "objective_request_delay_s": 0.013827822054736316, "provisional_before_first_decision": true, "request_id": "77702f1fbc8b4ea2ab808275a03fcac9", "stage_timings_s": {"commit_s": 0.0901519360486418, "eligible_wait_s": 0.0014774769078940153, "inference_s": 20.885916, "request_preparation_s": 0.00026144192088395357, "route_to_request_created_s": 0.000717037939466536, "scheduling_s": 0.012356326915323734, "validation_s": 0.0005486719310283661}, "validated_objective_delay_s": 20.99033339798916}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261208_1536_r01_01_blarglike_blarglike/trace.jsonl` event `59e18b6f8026477ebd8a8c69d3cde223` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 34, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_1536_r01_01_blarglike_blarglike", "guidance_event_id": "d198d11b71b340af82f22b4410e53042", "guidance_request_id": "77702f1fbc8b4ea2ab808275a03fcac9", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1536_r01_01_blarglike_blarglike", "guidance_event_id": "b029d7eca5324c6c8099d43580a0b9a0", "guidance_request_id": "77702f1fbc8b4ea2ab808275a03fcac9", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1536_r01_01_blarglike_blarglike", "guidance_event_id": "2e36c2a9c5b44ea38f73c2dbf56cb41d", "guidance_request_id": "77702f1fbc8b4ea2ab808275a03fcac9", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1536_r01_01_blarglike_blarglike", "guidance_event_id": "60cd578c1e4a458d94cfdd4aac41b661", "guidance_request_id": "77702f1fbc8b4ea2ab808275a03fcac9", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1536_r01_01_blarglike_blarglike", "guidance_event_id": "1db4e274ed0b415898a07570e10119d7", "guidance_request_id": "77702f1fbc8b4ea2ab808275a03fcac9", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d198d11b71b340af82f22b4410e53042` at `16.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b029d7eca5324c6c8099d43580a0b9a0` at `16.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2e36c2a9c5b44ea38f73c2dbf56cb41d` at `16.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `60cd578c1e4a458d94cfdd4aac41b661` at `16.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1db4e274ed0b415898a07570e10119d7` at `17.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dea951de128e49d8963d31edbcbfa2d4` at `17.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6d86891d7e41493483b3dc711dfbdbbe` at `17.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c7d3eb9c108b434982b021aa680b1626` at `17.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `94f3ba0e0e2442ce876de6b09d22c43d` at `17.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `be83754b048b4a3cbca82d222d66a5c1` at `18.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ddd7ec89a3e9455d9b6770d0ab5045cd` at `18.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `94dba115dd0a4feeac34608ed67368f4` at `18.4s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 55}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 15}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 15, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 71}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 15, "pairs": 0, "reward_events": 1, "score_samples": 61, "uncertain_measurements": 14}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 367, "malformed": 0, "scene_transitions": 0, "trial_events": 367}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 222.101 | 0.008676731112434985 / 0.011186216026544571 | 298 / 0 | 268 / 30 | 0 | 0 | 268 / 0 | 272 | 0.23565539440032274 / 0.25845220196060836 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 296 | 220.611 | 0.07881834002516887 / 0.1256874050013721 | 296 / 0 | 0 / 293 | 7 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 293 (100.0%) |
| Strategic LLM | 4 | 2.981 | 24.61426966666667 / 37.221739 | 3 / 0 | 1 / 0 | 0 | 0 | 1 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 4 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 272}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.008676731112434985 / 0.011186216026544571 | 298 / 0 | 268 / 30 | 268 / 0 | 272 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 296 | 0.07881834002516887 / 0.1256874050013721 | 296 / 0 | 0 / 293 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 293 (100.0%) |
| Strategic LLM | 4 | 24.61426966666667 / 37.221739 | 3 / 0 | 1 / 0 | 1 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 4 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/293 | 0.0% | no attributable action-effect or objective-progress evidence (286); recommendation rejected without an execution outcome (7) |
| Strategic LLM | 0/4 | 0.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 1 | 134 | 134 | 0.0 | 0 |
| 30.0–60.0 | 150 | 150 / 1 | 138 | 138 | 1.0 | 0 |
| 60.0–80.50385737302713 | 0 | 0 / 1 | 0 | 0 | 1.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `c4edeb249dea49ffbfa1eb7bdf560f20` |
| 1.2 | 0 | 0 | 0.0 | 0 | `842d8ecc03fd4ee095fe84b3214d9c94` |
| 2.2 | 1 | 1 | 0.0 | 1 | `b364b95369e54702bf8a45ebfbb5c62a` |
| 3.2 | 1 | 1 | 0.0 | 0 | `fe4a69e1942b49ba9bd16b316d3624f0` |
| 4.2 | 1 | 1 | 0.0 | 0 | `e9dbc1bc2d244e5ca5c81136f50c3390` |
| 5.2 | 1 | 1 | 0.0 | 0 | `6ee8f2213ec34de7a6af88570683939d` |
| 6.2 | 1 | 1 | 0.0 | 0 | `d3d7aeb305914d2fb3dc00572290c525` |
| 7.2 | 1 | 1 | 0.0 | 0 | `205219e88a0a4f109dc87c487dedca93` |
| 8.2 | 1 | 1 | 0.0 | 0 | `0f3c027b2512408790326c0ac08f50fd` |
| 9.2 | 1 | 1 | 0.0 | 0 | `db97fbda3c2d400d8e420bc8bff8da31` |
| 10.2 | 1 | 1 | 0.0 | 0 | `fd09b2560d8a43e7a053efc448fc2a0e` |
| 11.2 | 1 | 1 | 0.0 | 0 | `b46e5c2c116047d693c03c214cdb4e35` |
| 12.2 | 1 | 1 | 0.0 | 0 | `bdeeb93abe444c0a9af3169ec5ee4b67` |
| 13.2 | 1 | 1 | 0.0 | 0 | `b0d45e1976eb44218d8c23248e741ae1` |
| 14.2 | 1 | 1 | 0.0 | 0 | `b3731dc700664763855770c3a56f6bf7` |
| 15.2 | 0 | 1 | 0.0 | -1 | `dc840387331c456e8f0d4278ef45dbfc` |
| 16.2 | 1 | 1 | 0.0 | 1 | `3ea36e39a2984bca929f53ca73a1234b` |
| 17.2 | 1 | 1 | 0.0 | 0 | `b86363e39e604fc4be0f97cf4c9d63d3` |
| 18.2 | 1 | 1 | 0.0 | 0 | `aeacd4e50b1a46729ff9f8231233dbd5` |
| 19.2 | 1 | 1 | 0.0 | 0 | `c5c537bad70e43a096f6e26de61f0266` |
| 20.2 | 1 | 1 | 0.0 | 0 | `957e06995695442eb529412593b30b8d` |
| 21.2 | 1 | 1 | 0.0 | 0 | `efdac81ec483431093904004a165eaa0` |
| 22.2 | 1 | 1 | 0.0 | 0 | `f9dd17bcb22a4f8a93f8aa8efb805b19` |
| 23.2 | 1 | 1 | 0.0 | 0 | `81fade6ecc7e4545ad13936a5d391a69` |
| 24.2 | 1 | 1 | 0.0 | 0 | `cf817b91269c435eb9420e239b9d6e54` |
| 25.2 | 1 | 1 | 0.0 | 0 | `1a8722a08d26405cb4fb0a36a3188832` |
| 26.2 | 1 | 1 | 0.0 | 0 | `b08e969b9fd5414fb1e57e35c71ff6a8` |
| 27.2 | 1 | 1 | 0.0 | 0 | `d198d6c855d74af8875f45bc6a25125b` |
| 28.2 | 1 | 1 | 0.0 | 0 | `73f08cc899d24221aa82b97aef08e551` |
| 29.2 | 0 | 1 | 0.0 | -1 | `2d7ee45470e64fbba52c2556806834a1` |
| 30.2 | 0 | 1 | 0.0 | 0 | `a70c01211547403d853a9e860a5a3bb9` |
| 31.2 | 1 | 1 | 0.0 | 1 | `404fc351542840f0973a1ef22d8eca4c` |
| 32.2 | 1 | 1 | 0.0 | 0 | `93f758e586ab415891fcf64e854b1512` |
| 33.2 | 1 | 1 | 0.0 | 0 | `7d97f4dbf1e94c2cbaecf800f438e53f` |
| 34.2 | 1 | 1 | 0.0 | 0 | `a251d36515d1411cb0dd4d2da17a19df` |
| 35.2 | 1 | 1 | 0.0 | 0 | `623ff04cde8d467d95c37e6e82321254` |
| 36.2 | 1 | 1 | 0.0 | 0 | `9d62dfae0e9749b1bdfc4b0f9e42d029` |
| 37.2 | 1 | 1 | 0.0 | 0 | `60b379fa0e1b4c81923cc08582642c03` |
| 38.2 | 1 | 1 | 0.0 | 0 | `d0e2d5080e6641bfb4aad36abb2a15a8` |
| 39.2 | 1 | 1 | 0.0 | 0 | `d21c8a6a033948b9a99317c468fd548b` |
| 40.2 | 1 | 1 | 0.0 | 0 | `18893dc8a58f4888a2da081739ec7f6c` |
| 41.2 | 1 | 1 | 0.0 | 0 | `b0de214fccd84410ae341cf0cc0fd1c2` |
| 42.2 | 1 | 1 | 0.0 | 0 | `af3d57a5ae9d4b1bb51b62fe6e1a53c5` |
| 43.2 | 1 | 1 | 0.0 | 0 | `6b980c847a8841288b8221e445b748ba` |
| 44.2 | 0 | 1 | 0.0 | -1 | `7871aaec27aa4692ab1f10411d4feb6b` |
| 45.2 | 1 | 1 | 0.0 | 1 | `b5bc991e41374d80b6a0751098da66be` |
| 46.2 | 1 | 1 | 0.0 | 0 | `58c2e96f23ca48debdb507c311632717` |
| 47.2 | 1 | 1 | 0.0 | 0 | `5c85f6a18466463b956e366f9855b052` |
| 48.2 | 1 | 1 | 0.0 | 0 | `9098c42e240a408e82d43b5c0d6d93f9` |
| 49.2 | 1 | 1 | 0.0 | 0 | `b89536ba76124c359f9c8702afe3dd34` |
| 50.2 | 1 | 1 | 0.0 | 0 | `1a25313cee234d79ac4a85f125a855d3` |
| 51.2 | 1 | 1 | 0.0 | 0 | `77ab9f1916d148b9b052939e2f6e119a` |
| 52.2 | 1 | 1 | 0.0 | 0 | `4b1825712ca24ef1b91a91322808f5ef` |
| 53.2 | 1 | 1 | 0.0 | 0 | `1c130a35b5884c4e918cda6ad220abd5` |
| 54.2 | 1 | 1 | 0.0 | 0 | `3cef7a48c388435a967befb2bf09f071` |
| 55.2 | 1 | 1 | 0.0 | 0 | `924c16dc1cff4f5aa0c89c0219657fc4` |
| 56.2 | 1 | 1 | 0.0 | 0 | `e20e7aedb63a42df9424727ab391fa11` |
| 57.2 | 1 | 1 | 0.0 | 0 | `0e34132967fc4b9fb2efa0c6afa022fc` |
| 58.2 | 0 | 1 | 0.0 | -1 | `7fbc00caa35a47a1bbbb4e56acbaa66f` |
| 59.2 | 0 | 1 | 0.0 | 0 | `4aa191ef400b4ec187575538393ccf35` |
| 60.0 | 1 | 1 | 0.0 | 1 | `94dd848a72e74d7f8a62e27737ea36a9` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | eb67d465415149038a2d92dee2687ec0, 7c8fd0083e6f430f8c818e7360f6511d, 08388866965a4bac82981c5aa616a851, f8a8588cc41941298274d490f6f4fb1a, 092628860f6e4257860ca3a15b06f90e / action:0d44223ff9a2d01f, action:88dec47c43791522 | b0fe00ceffb041a9a15d606dd8690e34, 3fb984de30f54956b330874a8fb6434c, ff1cd9e8c44d40e7a8d2e0e15c333a9f, f724b63261e442cc93c20db98e81cda7, 41108ef3850f41f1898e96eedcd80162, 0d80f2ff8fba4df1b8a8caec97c71aed, f645576e61ce425c9a439a918485b582, bbb4d30c04844a6991473c5baf6c88e7, 2759ecbd53c64c0db135d4e3d795b564 |
| repeated_stagnation | ineffective | 0.9 | eb67d465415149038a2d92dee2687ec0, 7c8fd0083e6f430f8c818e7360f6511d, 08388866965a4bac82981c5aa616a851, f8a8588cc41941298274d490f6f4fb1a, 092628860f6e4257860ca3a15b06f90e / action:0d44223ff9a2d01f, action:88dec47c43791522 | b614523273064f678e6bae0bd5f7cc0a, 3fb984de30f54956b330874a8fb6434c, ff1cd9e8c44d40e7a8d2e0e15c333a9f, f724b63261e442cc93c20db98e81cda7, 41108ef3850f41f1898e96eedcd80162, 0d80f2ff8fba4df1b8a8caec97c71aed, f645576e61ce425c9a439a918485b582, bbb4d30c04844a6991473c5baf6c88e7, 2759ecbd53c64c0db135d4e3d795b564 |
| repeated_stagnation | ineffective | 0.9 | f8a8588cc41941298274d490f6f4fb1a, 092628860f6e4257860ca3a15b06f90e, 3701356990fe40d197aecf8233e0357f, 9b3e1c1bdcb64860bf24f238520cc5d2, 35ab890597454973b06942f0f3346ac2 / action:88dec47c43791522, action:0d44223ff9a2d01f | aefce96b00e540e095c5361eb4f7bb0d, bbb4d30c04844a6991473c5baf6c88e7, 2759ecbd53c64c0db135d4e3d795b564, adff23cfbe154873b8aca53d7ff5e311, b5948fc169984422ae8c347eda973296, 4cb2e41053d04264b47a9c42c98d7d8b, 7dc285c6541948d0bc0fa38c83f2871b, 8ecff9c639284d2da515d77629cdf57a, d59c7a9156e34e6f914dcf0a7b2a2200 |
| repeated_stagnation | ineffective | 0.9 | f8a8588cc41941298274d490f6f4fb1a, 092628860f6e4257860ca3a15b06f90e, 3701356990fe40d197aecf8233e0357f, 9b3e1c1bdcb64860bf24f238520cc5d2, 35ab890597454973b06942f0f3346ac2 / action:88dec47c43791522, action:0d44223ff9a2d01f | 1182476c82f84f469f14c0eaa3c41b1b, bbb4d30c04844a6991473c5baf6c88e7, 2759ecbd53c64c0db135d4e3d795b564, adff23cfbe154873b8aca53d7ff5e311, b5948fc169984422ae8c347eda973296, 4cb2e41053d04264b47a9c42c98d7d8b, 7dc285c6541948d0bc0fa38c83f2871b, 8ecff9c639284d2da515d77629cdf57a, d59c7a9156e34e6f914dcf0a7b2a2200 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0cdb965ae1ae4d25bdfe706645662970` / `gga-1:blarglike:76` | 3d7517870d874661b81e07c88b76d45a, 74c6e5db36fa49f397e2f6bd34b6d256 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `574eb0eaf6db4fe28ffc09f123f8b506` / `gga-1:blarglike:440` | 0120cf40ec8948a9821d05aca8353681, 8d256f17bc854b61a4a157073b354758 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `1c9f2ed8664e4389b283df51e3074639` / `gga-1:blarglike:444` | 7f8632fc29fc4257b7c9407319fb62da, e8e4339fbcdf49a9922a77b63ba6b614 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `4ea9e845258242e8af5b3960c3ec25c6` / `gga-1:blarglike:448` | de56d7f4eb3e407aba4406c0bb77df01, 54e17428739f49739e14b63762104958 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5c9c3c5fc4164a36bcd18bc2fe19fde0` / `gga-1:blarglike:452` | 22861ebf204f49d7b6a8b8ae95b2ade2, 2dca689f5b294e98baa925422aecf7eb |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `1d5af28eaff5436a93b384cd7877e427` / `gga-1:blarglike:456` | cdd3771bee4f4311a094a6780a9bd6ae, 22f32718558045908e0792631d192330 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0c5f22ccb24d4e01ad952bcea1ddd888` / `gga-1:blarglike:460` | ea262eedd9704203abe817837bc850d3, 59f956c309ae45a49b19a7bd9d6b27fd |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| learning_failures | 15 | trace_explicit_signal | 9dc3f2e4b0bf4182ae7033be84d5d2c0, 89d2bf499cb545b1adb376eb6fa3e04b, 31f6220813fe49ec96b58704647f0d2a, 157192a3c2e9486d8a673d976485aa0e, 4d09ced711e144fabd9838b8c7b5dd4e, fcceb7c308e043948cd962251ebc9019, d8715371e7d840e394455eb0b18fa319, c583b9e483d44d18ac1e0b182fef752c |
| stale_guidance | 1 | trace_explicit_signal | 3ab31d4687484c0bafcab2b1af6e25f3 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=293
- **Strategic LLM:** insufficient_outcome_evidence=4

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 5 | 5 | 5 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1 | 53 / 55 | 34 | 1 / 0 | 6 | 15 | 0 / 15 | 0 | action_trial_or_execution_attribution | lifecycle_state_not_applicable:active=11, no_compatible_confirmed_baseline=6, confidence_or_extraction_invalid=12, unchanged_within_tolerance=34, lifecycle_epoch_or_applicability_changed=16, alternative_visual_anchor_missing=7, lifecycle_epoch_changed=6, change_met_confidence_or_repeat_threshold=1, extraction unavailable or outside expected range=4, lifecycle_state_not_applicable:uncertain=20, reward_has_no_action_execution_or_trial_link=1 | 9d9fd7d9308643898074e0e7a3338e25, 76a1ac48820a4b6bb131a4623872bb7f, 184e13f571f04f91a9c7b3cc5a92df46, 84f541dd7f184d94b06736d7ded85826, 8289a738bf584a35a36c281073c63518, 817d5a73b1c44dcea8e571c20899f3db, a3ad4095ac6942d8b1f3c673dde21ef7, 89ab3c2f86054e06ba5c5a57dfb2ef8a |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 205 | 6 | 63 | available (97) | no_positive_active_gameplay_evidence=93, two_frame_activity_or_title_transition_confirmation_not_reached=93, no_confirmed_post_dispatch_gameplay_input_interval=91, feature_frame_not_fresh_valid_or_same_episode_scene=73, current_terminal_loading_or_overlay_evidence_blocks_active=10 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1536_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 6d250a92ccad48b5a7335ed4de626760
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 5b920d4001b348de8a39bab3ab6188f9, 10033da433d34cd5b28913cbec260a54, 020ac151aeed4946a0d339d144fa6bcc, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: ad5e2773eb6b4f6ca130e0aca686ae90
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 56.2s; refs: 9d9fd7d9308643898074e0e7a3338e25, 184e13f571f04f91a9c7b3cc5a92df46, 84f541dd7f184d94b06736d7ded85826, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 2e9b2420a0654c2692502b2dd18ad954
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 04009e6dec44448692139a5d754292ea
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 2 times through 1.8s; refs: 6e52acd0972440a2a32f7819b6b5d180, 79e04d7a656c45438267a0e2e1fd6b82
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cd4937349e104d1d8d65ef18c78bf060
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: be765bc42fcb448d9b4f4357de699d13, 140cac1e0373497192f6d1df4c5d6258, c4de41c0710c4b339814139dcadcc7e8, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 0590f0bb95b04886831e384854838bbb, 3375c138093d4de5b3cab2f222a8ff17, 11e1c92ca3364a908838998cd51c187a, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 56d7fa632ef0433f9302693f6fddb069
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 6761e26cfc5a4fa6868344ce4dc668e9
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: cafd4e06d9aa4e64815ccbefae4c8ba1
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.29, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.29; entities=[]; refs: 45098e0daabf417e8c24ca431db1307e
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: edc5795c9c0f4381bf8fcdfd8881b1a9
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 9dac8f9d65974a31981aa2e829b6e2e5
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 4e1868458a5946cc9c3208ee31d415d6
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: bc40fc5494de40c6b170be8e2ffbe00d
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 891f89c7721c4673ab6b53193253edc6
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 89398d348f8d4e5f9d5100c87cdf4e3d, 0072a03c4bef479fb0cda81030536f68
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 9faedd8217eb47f8954b012489207ced
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: c0da949cd7ad4c43b81a22cdf12b4a4b
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 5d9696b1ddf442ec997e75c518f5bf0d
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.13, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.13; entities=[]; refs: 24caa2be9f634c0493d75a0e204b9177
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 63c4c90d33744067bcf76a8fe95fe8e8, 31954f6b3c34455392ea419a21f12575
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 86d30735c82a43b1826635708dab7259
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 12 times through 4.2s; refs: 3ddd9737a4ff4dd99208ea2acb5e6ca1, 97f4c2b2c18e482b9c7256389e7e4422, bdb9b998d89349d9ae6c571e5791bbc0, +9 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 18e3986a269d48068a198bf189d4a4f2, 8c350c6e7f7c46508d96502b1fb7d222
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 458c100332764ec2bc3b3d146031d08d
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.12, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.12; entities=[]; refs: 2427842cfef144d7b885e626b8f1410e
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 18f47a2072ce452084869ccfcf653dab
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: e80a144045ae444b9e9ddb74bd9cef2b
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.12, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.12; entities=[]; refs: 3983b4fa478641ef8075d869544141c0
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 407309cf3b5e4c57887f79cbd1c41530, 930f15f05efa48558ab766391df7208b
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 540394b936034a33a89b89efd60d6e83
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 8a95ae84176b425f940a5ec807fbba40, 50103f1a125f45d8944852da98f77e1c
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: b78a2194faa04a0b8af4335a17882255
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.12, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.12; entities=[]; refs: e014a85693924df5bd35429d0602d4c6
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d35edbbd67934f629447e2ea3f0f9b98
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: dc877c229bb944e98a3a94042b4f144e
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.34, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.34; entities=[]; refs: a51f430d19684c36a9540d24c5ca57a6
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: bb65690ccf6f48d7923b1f617671b391, 996dcd747fca4b219a898820fc60bdf3
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: e14b00c68bd34f4aa60bbfa40be1db6e
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 7.6s; refs: 2b1eeb242fa34c56b1d9f91ee2991bcd, 32ca15d3993642929446179de802f6b1, fb41a0dd6dde4655b4cb7b5f6f2d0e18, +22 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 5190ec32df34497a9bd9411259db81d5
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 65cfd7a2b5ad48e1b85554df9546d3de
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 35c7b32dcbb9408598f36296c4283130
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 23 times through 7.6s; refs: c6855f588bdf4abe95b8c8e1ffdfe782, 569472d732464bceae43d4d787d99137, 49a782588f3e401b812b400906dd345d, +20 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 12 times through 7.6s; refs: cecfda59f0b74ab881cef58de6f1c1a8, b885155a29e745669a248fe6b1b52345, c701e426ff1842e786b88eb4a6effc86, +9 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: f0ecf5ea0c7949649cf42ab9d4442ce5
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.59, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.59; entities=[]; refs: 8b9b38fa033d4b659f242a7fc2c5fde3
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: a1dd975edf7c4936b8a6530982a70f00
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.41, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.41; entities=[]; refs: 6a6adfe0722d47d080639aabaa0788b7
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: ad0ae29daf914653823c7e0c6fbe523c
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 69f46df62f5e48e7b6ea4d0b42e6863f
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: df70033c368645288fbd38dbc49b291d
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 45a4306c07cb4c4e9a5694222d1522d4
- **4.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:88; state="active"; refs: 315b9988e25d41b991a4ce0c273fbc0b
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 1f8879d2cce649e6981eeea3be9a5a43
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 9fecaa76ca0843b3b5192fe1de0f5079
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: ee33ee50bff44c1a824c76856020b098
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 6ac2f5888bc141a899dfb7c7a0c98f91
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: f23957b519c644cc8d004e873a4138fe
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 6fec6f4666ad4de380e21d948110f066
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: ce39e95e552e4c32be88a5b24a72f1f5
- **5.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 254f5160aea040079b57a7f15c1efee0
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 5259e8a69b04498cb6c43a0471e362d0
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 9a4feb5c679648a2b214dfeae3904aec
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 3528073fd7e14961aa83accfc3c9a6ea
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 928afcf4010342b5b20bbfd88e70b2fc
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 0674e98bd69f45d5aa514ef1456e8d55
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 68019ea8b8054a9dbe2ad8943dfd770c
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 2a5d317a6e6c457696f1523e0cd3c4d7
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 54b179ad88a745e3a95b6a33ca8c8c45
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: db1cb73c7e814d0d9d98f99cd12eba98
- **7.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:152; repeated 2 times through 9.2s; refs: f56230f415ea4b439e35f9e9f85c71ec, 649e6713722245eabd355eb194c38f31
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 0792b7b13cd244d79fddf41c5862bcea
- **7.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:156; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 26 times through 12.8s; refs: 7d3adfc80a8649318a0371b2c4d73fc3, 29253afebbc447f68042a6984cb179a3, d7da4cb8eb4b44ad8e5a4b63649a21dd, +23 trace refs
- **7.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:156; expected_effect="produce the documented effect of ArrowUp"; refs: 1d833fd33e3b4d64b6d73c55d8eff8b4
- **7.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:156; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 12.8s; refs: 5874871005ca42769f88236751647551, 0195686af5ac450385a2cfa851d4094e, 927b4061a5e0448c8e1f3a539b9ac0ac, +23 trace refs
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 9bc88f03d0284fc6849588cd4c56ab23
- **8.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 4a1cd445f2be487599a3e06221c391f8
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 90459c827d064776a6a737e963f013d0
- **8.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:164; expected_effect="produce the documented effect of ArrowLeft"; repeated 12 times through 12.6s; refs: 34b389274ad64beb925a66a8a5ba4c18, b3edb1867be04d65a04c7b182ec816f0, 39186d4409974e9b9f12a0342f058721, +9 trace refs
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 174f10db7f194b0dbb2b58f5013afba5
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 1b59810831df4adf90c03d709beb980f
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 9021b9d801c64902a1167c5f99d57aaa
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: d2e09b0371bf40769c39c375b5ea6f5a
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: abb6a80ac03e437aa50d39dd20fb9eac
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: c9990056b4db4adcaae464d4db014c26
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: acf7a9c81ddf4abd92b636be7384d48f
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 50b80b9f0a8d499fbac2b262d20715b4
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: cbbb124a8d7843af8d06cb777fb6c6d4
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: f6ce047a546345eaa829f6da3a7dbca2
- **10.06s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:156; repeated 261 times through 79.69308727805037s; refs: 6b812eef415b442faa0d055d3e3babb1, b1a6c188412c43e59a532d6e0b6ae065, 0e5f6ffcc5984e37aa9280f3ed9bdab1, +258 trace refs
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 0b73293271c3453ba9f384260933600b
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 457659028ff14937bc64f2ea40d0d517
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 218ba7a4a3c04ab1937ec5b62cc6e342
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 7910aaade5d340119a158bec260c2194
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 344e136609fe4409bd7980a00f1b77b9
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: eac3c77ac8a54658898fd1c9828edc10
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: b7d828e696dd4e37a6fa0e4b9fe7f71e
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 68312edee5d94191bfb39a7049f64992
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: b6bb20e06ba04923a4a399d38cf73f4d
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: ffdd15ddc87046fb897b416b1a0f883d
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 3113d75171cd4e1480be08be02da58c1
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 840f2233cc9b4c48bdcdc86950aa3697
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 8fd225d23e474fafa3e59458f4c70338
- **12.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:256; refs: 78539de7529c4eb7ada5527554220fce
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 96d3a12348f54383a24b3c413ace0c20
- **13.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:260; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 16 times through 16.0s; refs: f3883cfa00124414af3fb47cb48e3f61, 187fc5c6aed84d64aeaadbcd05294ac6, 1d655fd67f404d639b2453c9b10b01ff, +13 trace refs
- **13.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:260; expected_effect="produce the documented effect of ArrowLeft"; refs: 2e44d2485bee45a69035aae556562bb0
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:260; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 14.4s; refs: 64a5cc177e234600b2a7e89c60df8211, 7de8a9238e7e43328687667cefae0478, 8d0b47f270df415480f80ff823360968, +5 trace refs
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 61b1a4d85b3d4fceb9b8e5fde76fe992
- **13.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 6110eb7845f34b5d80233252d49fc794
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: aebf18c861ab42b39740252c0cb95a91
- **13.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:268; expected_effect="produce the documented effect of ArrowDown"; repeated 4 times through 14.6s; refs: 4a0aa7b6de0e4477ab0d1c97c07f1c1e, c063104b8efe46b99cd61abc7429c6b4, a6fcc9fc3fca482f8ceb2aa1e5a2efa1, +1 trace refs
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 6766a7fe52054ddf81eb59b206eefad1
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: cf4790c038d345338acc247867f765a8
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 59d5ec9815df414cbf2fccca6d27687a
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 349bf1150f2d4ef6a9d3d73f85c3cb7f
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: f35295236720478a9193ae5fd34da406
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: faea377d87384e56a2c8592259f93080
- **14.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:292; state="success"; refs: 1570c69648aa4f03a8c1a5684b0f15a4
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:292; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: bef5a321261748b5937f0aea86113bc3
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: c0c809ce788247fd8b7bd171381d3b94
- **14.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: bd26fe7efa8247e9b535799646b5ce02
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: 6366dc2ad7364140b81269f9264ea183
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.6s; refs: 77d16bb4b4bc480ab78af129b702d424, 0563062e0d2d4ad8937ee48966339204, b2161a942e2742d1831005042f8b371a, +2 trace refs
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: b33af2144dbe43429fc6536d4ae3bf0b
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; repeated 4 times through 15.6s; refs: c828187b05294529bb45782155e96f8b, 4cffd2f3d6f747c3b90158221aff29f1, bb53e0e682204136a8938c4bed8e250d, +1 trace refs
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: f600b6466dcc47a9bbc202c6d2952ebb
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: c1d137edad5a416a8cbba9ccc31464e3
- **15.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:308; expected_effect="produce the documented effect of ArrowDown"; refs: 541b18f74fb84b40af9ab010d1d3bbe6
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: d4777c4fb19b4106a5b81d6f57400157
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 0dceefc5e17646799e2bf81577be4a10
- **15.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: b0d84108e30246469b56e3dfbaca6514
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 20.6s; refs: 1cfaf1cb93824982a06fecd298eef8ca, 68e0f8abb1c740f7b9c86ef2039f7b27, 4eed3070931f4aa8ab41531c5a7ee2a9, +22 trace refs
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 2445a4ba50a84fb08e537cbe50617ff6
- **16.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 31a87d2dd8bc44baa9af9f86e9f35926
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: 8472afd222314c89ae8b64f4e8b08bfd
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: 099b924b98684598888567f44d23e134
- **16.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:324; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 23 times through 20.6s; refs: f72451ec126a4496a7a4b48d735b880e, 05ef8ad538164e768a420ae30b2f1b10, 87df4e7eef414140a6569e70eeb9f0c1, +20 trace refs
- **16.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:324; expected_effect="produce the documented effect of ArrowDown"; refs: 301d61a2b6574ba7b7535bb25b942096
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: e2ade52c33854514bc5fcfe2782d5885
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 04124654da234348bcc9b86b3727e602
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a5847a914d78481e82d0405d6c4a1f50
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: 70dc21ab990342e0846af00475c15caa
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: e82ae43731a9452288a4d10a822ecc2c
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 6f1dd59f6c0e429abcd09c82e97f46f8
- **16.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:332; expected_effect="produce the documented effect of ArrowDown"; repeated 11 times through 20.6s; refs: 59fee2e7d16a431b9a64c85e3913e781, ff1cd9e8c44d40e7a8d2e0e15c333a9f, ec7722de97e34e41a418c3f8d332fc88, +8 trace refs
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; refs: 87ec06dbaac245e4a5319b8de08673ad
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 8fbd6bf168224c9c8e251c1efb347186
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: a38c7b10f80646fe80c5af3f7cff69cf
- **16.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:336; state="uncertain"; refs: 088b466f40ed4792ad623987bf492eda
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: e0ec4bf41c0f4e3ab9c11df75a00c415
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4162, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4162"; player_identity_confidence=0.55; entities=[]; refs: 97f0c54d9df042649f1347cd146dca89
- **17.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:340; state="uncertain"; repeated 9 times through 18.6s; refs: fa641ce95bb44296816783ab95058d48, f9ec577f81a1495b9a0400d0bd1bbc4b, b603966f811b468182ce783958d00934, +6 trace refs
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: f8aea19b6cdd40859c68145bf08d1626
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4162, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4162"; player_identity_confidence=0.51; entities=[]; refs: d213bff7eb26428d8708ca41804bd01e
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 5c0b2fe736844a56b17edbb61c1bc720
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 39d7e31447084594b0bde730f3f308fc
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: b2808ef04b6f4ff38020dfe5e21e421a
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4162, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4162"; player_identity_confidence=0.48; entities=[]; refs: 89988eac51ac4f61bd4fe9331a166861
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 3d7669da96a84cc5a45583f28a1fc46a
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: a27bef52a4404c969c9fac05d49978e5
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 8b69c23907d0427b86c2caaa88ba607d
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: bce3e1c13b49477889a33a8942aed284
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: add26fbb4d8d4a10a16b9baff7baa5f0
- **18.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:376; state="active"; refs: 7b5bbfb15e694faf8ca80a81cbf498bc
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 4caf1fe1da3846009949bee1450bd24c
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 3b8006dfa35e49c5ad8737726dc8ff59
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: ef9a93c5e4334b1cb33ef50e94f1191a
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 8d87a1981cbb4b008125a3f4a240aaf5
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 6da0fae1c42b4ca190f944c5df0bef4b
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 5f0e3680007a4653bd07ceccb49a20b1
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 4afbe17400324bef8e8da8113e95d4a5
- **20.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:400; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 11564578c3b34d3c8a644301b768da31
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: f4d240c35a434cc0b2e3ea65dd5b4550
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 2be20714b6024018b4944948e5737f36
- **20.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:412; repeated 2 times through 22.4s; refs: 5d0e9af019ee41a5897004b0c6db75b7, 3236421bcefe4d349798d1837f1c5392
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 92bf9d502f1e4b439d2e2340a82bbcb0
- **20.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:416; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 21.8s; refs: 673b7bf27583430287784407ec7d0868, bb26059d7ad64238abddda9058c952ef, 6cfca6c0410f4bf99f9251c5295b135e, +3 trace refs
- **20.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:416; expected_effect="produce the documented effect of ArrowDown"; refs: 44dcfbfc3a834c4aa2a5db23bcf9cbd5
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:416; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 34 times through 27.4s; refs: c78c543645f0452c9992bcb06ad15e2b, 84485e649aa44dcd99f1551f0094f76a, 8b8ea17c6ddf4c4087c74b5d5a29a5b0, +31 trace refs
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 15bbdaad74a04591b065239540c03d16
- **21.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d55fabbd22da4033bab7464e8d90bf87
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 25fc8a8ff2ba4688b0325ca1d44a0b4b
- **21.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:424; expected_effect="produce the documented effect of ArrowRight"; repeated 5 times through 22.8s; refs: 9a13365d6c0d4157b9768f1a22d1018c, 2c490f66144b4cc394bebf622289f749, 6d0d182a37914e1ab655a7af7bdf2afa, +2 trace refs
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: db3bbf6eb6974630b84320beb6a9f59c
- **21.26s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, gather nutrients, and descend stairs before battery depletion; score is floor number × nutrients gathered.', 'source': 'docum; obs=gga-1:blarglike:8; reason="The current observation is a title screen with a start prompt; active gameplay state and measurable HUD indicators are ; refs: 8cd4932d8d8243e6a4a1e01adc2c7e77
- **21.26s | G1** Objective validated: Traverse the turn-based dungeon, gather nutrients, and descend stairs before battery depletion; score is floor number × nutrients gathered.; obs=gga-1:blarglike:8; refs: 59e18b6f8026477ebd8a8c69d3cde223
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 78a4cf0444044135a9a5d40b80fecb58
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: adae50ed96d240638032a231fffec109
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: e557b986377e45eeb57fb7bfa51984a5
- **22.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:440; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=appropriate; repeated 5 times through 22.8s; refs: eeab00c12e8b4e66a1d23df5a3d567ba, 1b829613feaa400186aaddf6b2df5023, 49c99122b66f4c259a40fb335c1f13b3, +2 trace refs
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 3f226d9d277d4191998737108fa68fdc
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: b3ac8aee9bab4595a7e8131d06ab9f36
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 809bdcf34cc844e19e5245592d96be8a
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: 18eb284efbdb4e1c8af382ccb7b6d964
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: a0f8432896a9453db9e049fc10f3365f
- **23.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:460; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 23.2s; refs: de763c24aced4f67b924e56d919d8578, 7670f69a297c457894e3f40db225eac3
- **23.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:460; expected_effect="produce the documented effect of ArrowRight"; refs: 6e0e82293838422a8ab63ade710b70b2
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 7a0d5e52c4a1424192a2b775c98de797
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: ab40071f41f0446e9f05ea162ee1b716
- **23.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:468; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 21 times through 27.4s; refs: 9e3621eebe074a93b23330fef5a105ff, 5b93286780fb4a60b6f9d82862849d1c, b7d315e48a5345d8b0384c5561186ee5, +18 trace refs
- **23.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:468; expected_effect="produce the documented effect of ArrowRight"; repeated 6 times through 25.4s; refs: d2adf390676a4ccf98e32289a24fa5cc, 68cef03acd494ab29b987705ca24924e, b89415bfa78d44fda4da2f3a4b0031ef, +3 trace refs
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: 31cdb53c5bea45d59a84018fec3c88a2
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: 2247fb350831452ca4b5f360c3c42c4f
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: 968b341f18a24cc49d638d891292b9d2
- **24.00s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:480; repeated 3 times through 53.0s; refs: a93e52801050410093a945a8316d88e9, 526fe40fc2fe42029201761c515e05a0, 89f60307c56c40229fcc4a87d78244df
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: ed968066176e4c4c98e8af5b250b3d6d
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: 37b8a29e6cd246799a5d9b7a502ef684
- **24.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:488; refs: fa3c121390ba42f09bb525bc024141cf
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: 02c381a2814745469dd70173f4438fc5
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: a3514c3ea75546b8b5f0d0b8c42a7b26
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: a8152e9b1fcd472d80e6980110c64b15
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: 7797f813df074362808492295162fa30
- **25.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:508; refs: b352da47791d4a0cb0015a4bfa621545
- **25.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:512; repeated 2 times through 27.4s; refs: 045731f93f8e402ebca9fb2a4bde420c, db077d7bbdc343b58da61ccc9ffe4987
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: ea8a7988c05a483fa980f1725264070f
- **25.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:516; expected_effect="produce the documented effect of ArrowRight"; repeated 10 times through 27.6s; refs: e4713769eed0498f853e1427558f3934, 937cf5a2ecf44446a2c3ae84c13c138c, 4e01c048d8f64ade9837145e3e788be2, +7 trace refs
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: b0d736b9d31a4a699fd2163af0da6bb5
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: 35ea18e628e8476f9c9b68d198127715
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: 03b3b6ba428044048f99adad8ae43121
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: 2e289b9d0bf4464ea6b438e33cb52da9
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: ea1dd214411e4ec4a18e11f5445c7f38
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: 9aaee4d30eb843cb989492482a7e3866
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: 29a9acccd388463bbb820e401308f29b
- **27.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:544; refs: 497a87ebf64c469a96b253ebf308e646
- **27.33s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:416; repeated 15 times through 79.69817116402555s; refs: 9ee37458ce504229a26a34b8ea2ad6c3, e3e9e9ee45d04e2aa667feaad189c964, 6a12190837464477a97040a1717f1088, +12 trace refs
- **27.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:548; refs: e319b64fbbf24af7b5e035235725ff2d
- **27.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:552; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 22 times through 31.8s; refs: 482096a474f8421fa097d81ab2e9011e, d7cc7c2ae2cd4779a0cac4fdcd9966d6, 847293beeb14440093e27002f26ade8a, +19 trace refs
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:552; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 28.8s; refs: a78e94a0fbb94586822769ef98946787, f663924e84534f34b61e2a698630eecf, d105087dd884486fa0c7439d2906338f, +4 trace refs
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: 83b6b872fec04f3f9f91fd819ca034bd
- **27.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b0aaa3fed8e5468daad6ca44b5c37c4c
- **27.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:556; expected_effect="produce the documented effect of ArrowLeft"; repeated 22 times through 32.0s; refs: 66f0b7d4543d4f0b9cd7dee2c4be9f52, 6014f3a4d969401cb385cf5e0b51250e, 82d515b7ddd44c8f9da848ee613c89a2, +19 trace refs
- **27.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:556; refs: 1d243a0d30714ff2b5192735883a9f0c
- **28.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:560; refs: 131374e7f223402eab674c911d1e6e5a
- **28.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:564; refs: 7b78ae380fe04d699e559898ad763cdb
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: 99baf7c41adc4c0dbdfc8b037132d1ce
- **28.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:572; refs: 540efad018994079a770ac8009ddf09b
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: 8b423a6addde4a428dc51b4ef01c6d41
- **29.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:580; state="success"; refs: 54d2601bed90477d98ecf48b6c563f04
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:580; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b9d3919db073445c845fbe77a0b23a2e
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: 0e89307bebb241c6bcc0ea951c8cc753
- **29.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: d310be539d574b4bb00ab76e67c64656
- **29.20s | G2** Lifecycle success; obs=gga-1:blarglike:584; state="success"; refs: f3f1f40271f04705a9d48faa2e21e95c
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:584; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 30.0s; refs: 7c4c782ab104447fa1ae6cebde4b574a, 1b451e6cc1c04326a5b104c2e306efd6, 858f51487d7d4d1a9a9d0baa202a292f, +2 trace refs
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: 0f2f11c050fb4bb9a000c605734fdc30
- **29.40s | G2** Lifecycle success; obs=gga-1:blarglike:588; state="success"; refs: 4e2f2e612a484b86a11a0ad03fe048b8
- **29.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:588; refs: ba0285e72e4a47a4b37fc73d6b5d1af6
- **29.60s | G2** Lifecycle success; obs=gga-1:blarglike:592; state="success"; repeated 3 times through 30.0s; refs: 6fb33e7e5a524903a43881aafa9f375f, 6f51972199d04cd0a56511be75ddce06, 84d3199c51f546fcbabe34430c753af6
- **29.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:592; refs: 5f147c2172ea4569873d654c1bccffe0
- **29.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:596; refs: 1836bc8cf9e244ef8e4b89dbad7d3c3b
- **30.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:600; refs: d514f0046db94b8097abf5fe881ed74a
- **30.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:604; state="uncertain"; refs: 14af465bcd67485f9721d3a4b4fa3a35
- **30.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:604; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 31.8s; refs: 0611c7974bd94f2d8b8d7d222463f7aa, 3c6ccecae1474da48822a96e03520b49, c2ad3f1eed944ae8b127337a4307984a, +6 trace refs
- **30.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:604; refs: 31a77c5d73b44996b4794efb8cd586c0
- **30.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d6f9f67e0d6542a5bf1554d26efc6a96
- **30.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:608; state="uncertain"; refs: db3acc6fdd1040c0b244ce62da734b19
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: 3e985f175d7f448baf6ffd7b1d136a9f
- **30.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+54 provisional); obs=gga-1:blarglike:608; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: becaaa0a94d244fc8b72317cf6304111
- **30.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:612; state="uncertain"; refs: 8c97b4b936744f85b70da91f6d6f901d
- **30.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:612; refs: 693a4519fd6040c9838ff08e7567172f
- **30.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=54 (+3 provisional); obs=gga-1:blarglike:612; player_identity_confidence=0.0; entities=[]; entity_count=54; refs: 5da6a20cd13f4550b68c3291d6681c9e
- **30.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:616; state="uncertain"; refs: c56893d9f3d2423192f8727ed9676015
- **30.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:616; refs: 1ce3cd02cc954e74bcecde75ce26fbf1
- **30.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:616; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 52ab720662b34558a2dc87e4b23106e2
- **31.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:620; state="uncertain"; refs: 8438fb39a23e49bf9f6c7ffef90dedf1
- **31.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:620; refs: a4daa4ee0d5b402f85185c87656555af
- **31.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:620; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 3c3b65b7499d4d1693db19d997ba23a7
- **31.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:624; state="uncertain"; refs: 78ac378adbd04454bb12552146fc9e60
- **31.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:624; refs: 2c3e13983086444bb35e30fb4482674f
- **31.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:624; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9040142783e3437f9e1d779d63a8a644
- **31.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:628; state="uncertain"; repeated 9 times through 33.0s; refs: 7680bbe230bd48438f539de9100b9a76, 150241bad7bf4c6bb7b21f16f0e5a1be, 1c41f6766995415bac66535b9ff386b2, +6 trace refs
- **31.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:628; refs: 599984b3ddde4369aeb65ab4d564aaf6
- **31.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8334, identity=0.66, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_track_id="cpu-provisional:gga-1:blarglike:8334"; player_identity_confidence=0.66; entities=[]; refs: a1c4b2d2c2c94f009031341a9781fb77
- **31.60s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:632; refs: 99d125b488c042cd8a4a4ffd2a077d44
- **31.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8334, identity=0.62, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:632; player_track_id="cpu-provisional:gga-1:blarglike:8334"; player_identity_confidence=0.62; entities=[]; refs: 0cab415c9b1a468eb2dcdec4304dadd5
- **31.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:636; refs: 53049d0939ff465597bb7004cf217f7f
- **32.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:640; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 25 times through 36.8s; refs: 4042c0bccead44feb91a54c4ba511637, c521362a1c37427f8e782bcb7dc964c4, b581c155fb11490f83dba3e5991e36ff, +22 trace refs
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:640; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 36.8s; refs: 8a2acf564a9b4b5e8ad79e7b12873184, 314397fcf21b4614b26037d4945b8a24, 767f640dc1dc492b8c9af6e908571af5, +22 trace refs
- **32.00s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:640; refs: 1ccba37b696a4992899807eb393723c6
- **32.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 403b34a91af641f892d6f25a1e9dba9f
- **32.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:644; refs: f34f423c2773408da513f5e1140963be
- **32.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8334, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="cpu-provisional:gga-1:blarglike:8334"; player_identity_confidence=0.62; entities=[]; refs: 225c6ef72e6a409188fb4c1128be5e27
- **32.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:648; expected_effect="produce the documented effect of ArrowUp"; repeated 12 times through 36.8s; refs: 7622c94ab0574ed5b604b1bc4dd666fc, 3df65e4c75d742e7ac621472fda57929, bd066cec702d452d9eda6cae2cd5ef68, +9 trace refs
- **32.40s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:648; refs: 8a134029bac54ae8beb119a14aa87029
- **32.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8334, identity=0.62, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="cpu-provisional:gga-1:blarglike:8334"; player_identity_confidence=0.62; entities=[]; refs: 5a6162a7529146be86d20f6822e9906e
- **32.60s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:652; refs: 2d9ce5cb90c1427196a676bcd57ff752
- **32.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:656; refs: afe9340d2de14ffa93736d4912ef0060
- **33.00s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:660; refs: 3c82b976184b4dc99719db072f9ddf3e
- **33.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:664; state="active"; refs: 106263ee6fef4db7970432a7fe8819c0
- **33.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:664; refs: 6594ce68693f4f098f24a2460d4b072c
- **33.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8334, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:664; player_track_id="cpu-provisional:gga-1:blarglike:8334"; player_identity_confidence=0.62; entities=[]; refs: f9660be37c594a36ac08e25844f983ea
- **33.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:668; refs: b4dfe74256084453ac54332a25c8e0d7
- **33.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:672; refs: f13102e8df434b6897744a641d530619
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 70a19c0a0b8a405291b9d0b559f5ef1b
- **33.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:676; refs: d3ef2f23035d449c9035d5c1fe56d283
- **34.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:680; refs: be5e67d2835b400ab91d99eb7a0e8c8a
- **34.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:684; refs: e080c408bb2e49c9b5955bed0c4724ec
- **34.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:688; refs: edc935f7eaa04f1f8f8dccc46b85ae3c
- **34.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:692; refs: 839d19a92e344539acdcbe7edfda0478
- **34.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:696; refs: 31afd912cd844aa6891e9113d18e72ac
- **35.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:700; refs: 9dc435c1b4204b27b822f1d3f099555c
- **35.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:704; refs: 5b8d2bc63eee4fc1994d08696c6ce4e3
- **35.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:708; refs: d91036a2389a452eb3fe35a641c81357
- **35.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:712; refs: 3f34ef87d8824a5ab129b158a8c7729e
- **35.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:716; refs: 86fb1c48cce848ce8dcaceb5a83696e2
- **36.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:720; refs: e97d0eeec7a44814b231ba8cbfaf9e6a
- **36.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:724; refs: 13249db84a0d4912bb5e78c3d33bd809
- **36.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:728; refs: 42ccc5b7be5e40d49e5b7e5d6d8dd0a5
- **36.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:732; refs: f53e01f31bad4889a4dcd60ee3baaadd
- **36.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:736; repeated 2 times through 38.4s; refs: b56cf102559349f7a7e28819211a94f0, 993c81bc4a8e49eea3efca673cc8d4f2
- **36.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:736; refs: 1fc56e5376b0410c9f8f4bb0009c0b04
- **37.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:740; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 39 times through 44.6s; refs: 968e0bc31b21476b8b1eceb00cf62439, 57fb14ebdecb44289681991886ed46f9, 286a34c8c5f14b12a28d4ec9c7a9ab83, +36 trace refs
- **37.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:740; expected_effect="produce the documented effect of ArrowUp"; refs: ab6e761ffa434fcaa5428879b1e30543
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:740; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 33 times through 43.4s; refs: fb81ee52285c4d4c95b89cfd53fa4115, 18fdf12a0c0d4d49b90bd54dae415a0c, 26a54da45aec4c8b9f4218f2f0d37ade, +30 trace refs
- **37.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:740; refs: 3dcc7454a9384c198e48538ea19c02aa
- **37.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 8a415581addf4c409787dddf6e78cfb8
- **37.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:744; refs: e1f44b2df5504db0b00f1ffc0721be82
- **37.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:748; expected_effect="produce the documented effect of ArrowLeft"; repeated 12 times through 41.8s; refs: 0d80a8b2f7484da08970fb99581eacb9, fcf6019faf014ab6b6187d002175f55e, d767eea038f445e18161e59e835b4b6c, +9 trace refs
- **37.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:748; refs: e61ce77aac734cee99f021e34398c3f3
- **37.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:752; refs: 6f1e2f9055c741e7a125f91ba81ab618
- **37.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:756; refs: c9e2a503b7fc45d19917037a9f4e16a4
- **38.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:760; refs: 24f42ba55e1d42f1b490521772c115f5
- **38.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:764; refs: 42c6c58b215349afa0ded19e0f489ffc
- **38.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:768; refs: b0ea61b9868b41c9b8f529fd283f54ff
- **38.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:772; refs: 31f2a58018ea482fbef9968d2674cdf1
- **38.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:776; refs: cade0cdb64f545b0afa7935a93c25230
- **39.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:780; refs: d1f9f44026a5427e98ce1743ffaaf952
- **39.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:784; refs: dfca888937e049fb8427abb9f7cf3acb
- **39.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:788; refs: 338e656d46914402b2d729b9971519a4
- **39.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:792; refs: ace42db63d604f3d90c73cc42c9205ec
- **39.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:796; refs: f23073d408204cd3860f6af25d91c7f3
- **40.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:800; refs: ecf76fbb07c54d6183d278037027116a
- **40.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:804; refs: 3ba301f6ce264e3db7925efd096d1b3d
- **40.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:808; refs: 51017511c93d44438c3f75bdb417e10f
- **40.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:812; refs: 29454ff954824a38bca2712bbd5f903f
- **40.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:816; refs: 2f72156b64e6433b99ee8e8338dd5f06
- **41.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:820; refs: da884605f29f4fbc9a3f96a83e66930b
- **41.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:824; refs: 04448010ba144939ad1fdd8e92ca363d
- **41.32s | G2** Entity state changed: player appeared; state="appeared"; refs: 085d4e7ca6b34c9693d7d379053bde11
- **41.32s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3bf996fe24574434aa8c8a9b9bf23145
- **41.32s | G2** Entity state changed: resource appeared; state="appeared"; refs: e54a3d9348c649139d0a38421df8282d
- **41.32s | G2** Entity state changed: resource appeared; state="appeared"; refs: a28179b62aa7438384930af126624fbc
- **41.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:828; refs: 5e5588f7936349c3b9e0399545d199a7
- **41.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:832; refs: 3fc3d6c2a6b747ce9c4c8da08beadfdd
- **41.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:836; refs: cf02834c9d2d4000a71c6d5c8fc9a945
- **41.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:836; refs: 7eb9e117de464f078e41b809be458efc
- **41.88s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0e21b1b5ea934d3b8903b5cb3d4a45e2
- **41.88s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1d317bcec9654834b9d7def318b829b1
- **41.88s | G2** Entity state changed: resource moved; state="moved"; refs: 53293f4d55414e2c9793ecbda6cf4a79
- **41.88s | G2** Entity state changed: resource missing; state="missing"; refs: fed310f756914b65a2b16a578d988a0d
- **41.88s | G2** Entity state changed: resource missing; state="missing"; refs: 6b878e9307ba4ed98efdf590bd399594
- **42.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:840; expected_effect="produce the documented effect of ArrowLeft"; repeated 15 times through 44.8s; refs: 4a5eb471867d4c1580529546905ddec0, 09f47ab511ea4e04af6462e6afff19ff, c375c61bfe3f4c2194a22c8fc3929be3, +12 trace refs
- **42.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:840; refs: 9a29e9eafb6c421f9c1b5df3333075ac
- **42.15s | G6** Learning update: action_sequence; obs=gga-1:blarglike:640; outcome="repeated_stagnation"; repeated 4 times through 72.38040642510168s; refs: b0fe00ceffb041a9a15d606dd8690e34, b614523273064f678e6bae0bd5f7cc0a, aefce96b00e540e095c5361eb4f7bb0d, +1 trace refs
- **42.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:844; refs: 693c9d00d7b64d0ea680c32609e51b9f
- **42.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:848; refs: 21ece47cb3e14a8bad848d1f622a7842
- **42.43s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: da7b9d98609741b3a213bda35c7b946e
- **42.43s | G2** Entity state changed: resource moved; state="moved"; refs: 40813cebc0f841b2940f234724eb94b4
- **42.43s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e391fdaa85f74c8fafc2304690b682fa
- **42.43s | G2** Entity state changed: resource missing; state="missing"; refs: a39703091dad432788611a1cbabe87ae
- **42.43s | G2** Entity state changed: resource missing; state="missing"; refs: 35acdeb4bf1246ac809f0d63a4d983d6
- **42.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:852; refs: e03d384d8c2044638de2a24b72f14d73
- **42.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:856; refs: acdc61f124fd4b1dacf096210c10472f
- **42.98s | G2** Entity state changed: resource moved; state="moved"; refs: b95f4c2a9b3449e1bf2a9630739bd6c1
- **43.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:860; refs: 69a026b7989e49cbbeec335d35f8f10b
- **43.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:864; refs: c5886bfe30eb4b939b30469d6375818f
- **43.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:868; refs: 1085127e564c4b9f80d695b5f341dd0d
- **43.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:872; state="success"; refs: f71d1fe3281f4ba3aa0842bfa403f192
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:872; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: e1cbbce4cd9f4128b952617adcfce88d
- **43.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:872; refs: d769f0a3ffb84bf588ff48730ac57f95
- **43.80s | G2** Entity state changed: resource moved; state="moved"; refs: 43f9e65384e84f21ba4efafae853a642
- **43.80s | G2** Entity state changed: resource moved; state="moved"; refs: ef36135a80e44eddac75da475586da5b
- **43.80s | G2** Entity state changed: resource moved; state="moved"; refs: 4afa253e75eb4b769a1d3dfa4bfb0512
- **43.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: ec122a1ee75e4917a9df1be5eb062b86
- **43.80s | G2** Lifecycle success; obs=gga-1:blarglike:876; state="success"; refs: 5ef24bcdd19a4e059a7f694d5146b32d
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:876; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 44.6s; refs: 5585cd920e3c4a88aeefbff6aca067a1, 0a27a22f397a4aab8b2fa741c57c0229, 6ad9cc5bb8374ab5bf6e07c77cf2bc7f, +2 trace refs
- **43.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:876; refs: d53e7bbba7a3485dae4dea8175e35fd7
- **44.00s | G2** Lifecycle success; obs=gga-1:blarglike:880; state="success"; repeated 4 times through 44.6s; refs: fe8e05e3fb9f484ebefa566ead41092a, 3c54a39bf82a4665ba9afc3fd533b57d, aeff6f8ef2e641b78bc292957f648656, +1 trace refs
- **44.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:880; refs: 06e8411982ee4346b99f75615492dc36
- **44.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:884; refs: 7d917944fa964e5bb214047eae4d4b1c
- **44.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:888; refs: 6db97a242546426b8ddd4da9345ae96b
- **44.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:892; refs: bc22b545421c4647a4a072a57a7fe0b1
- **44.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:896; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 45.0s; refs: ad4100724b6b4b4c9a3b1ae5e0d72548, 4e32d4dd8dc84950a627746fcce5991c
- **44.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:896; state="uncertain"; refs: d3612069a4cf4288bc26d6060ece6720
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:896; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 49.8s; refs: a464031686ee45119281a76f2b558703, 7a6a68dc5e9e487cba400793c6509ec7, b4222d035d714733ba72949d423c730c, +23 trace refs
- **44.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:896; refs: 40b71cc34308438581c946cd32345790
- **45.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 0a98ecc71c1d460f9bdf11adabd63624
- **45.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:900; state="uncertain"; refs: 737bd28acec64448abd51e88610a5611
- **45.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:900; refs: fa9d5b726d8c4f08acc1332c477f21fd
- **45.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:904; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 45.4s; refs: 22c11c75c5f14ee19b701d9b7ff67242, d4ffa5915df746599b30a1992bc2c28d
- **45.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:904; expected_effect="produce the documented effect of ArrowDown"; repeated 12 times through 49.6s; refs: 7dc285c6541948d0bc0fa38c83f2871b, d59c7a9156e34e6f914dcf0a7b2a2200, e6ca9b9eded2420a9899046e05fd51fc, +9 trace refs
- **45.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:904; state="uncertain"; refs: 1a1464c719d642488fa8800aaa3b37df
- **45.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:904; refs: 107e35a1469a498b96200b83f1830f29
- **45.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+3 provisional); obs=gga-1:blarglike:904; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 8d9448ccbe59461aa9cc02651fca247e
- **45.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:908; state="uncertain"; refs: e58e6d09e3eb4a03b52acaee32d86995
- **45.40s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:908; refs: 07850c11a8624bffbee552ae46c4c649
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 88b4fc542140435b8cbf8265d52c177a
- **45.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:912; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 22 times through 49.8s; refs: 4c04acf7124741deb78c9d4f1792aff0, 8782d6e11f764c528d985356d28f93f9, 43ac42c8cf4a4960a699e51821379466, +19 trace refs
- **45.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:912; state="uncertain"; refs: 713b929579184fa9a317362114b2fa51
- **45.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:912; refs: dc718bb77ec44a90a4b6cf76d7aaf9f2
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: eac21c0b16f74e2086b93e927cc45ce6
- **45.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:916; state="uncertain"; refs: 5b67e85f975d4f7298b840aa46fc6b35
- **45.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:916; refs: 554b2159209a4e5eab862647398dea5d
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8f8c2bd95ce8405188a07ac330fe63cb
- **46.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:920; state="uncertain"; repeated 9 times through 47.6s; refs: 69d3ae82a54940ccb76c4920c36f2fa0, 59f01ddecac245f0bcbe61d255892876, 3902916e70ab46e09e6f8b06b33aad8e, +6 trace refs
- **46.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:920; refs: ef24d18b1ba7490d913c9ee9aeee06ef
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 627832aa313940aab8bc9284bcfb19e3
- **46.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:924; refs: f370e9394e1a4044aacb51f12bb69f0a
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bcd5c422800243a6a6e98ddc57d6c826
- **46.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:928; refs: 855da55cbcf44fc89ab2c8a358d24cb3
- **46.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:932; refs: a8abf25d6ffb47debbb011426be20e79
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: cec5cd2e0581416d914dd04f9a87384b
- **46.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:936; refs: 11250324ec6e447480dcfd7bc14f64ec
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 2e21b480edb14a7ca1928382bb3b411c
- **47.00s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:940; refs: 6823ef4f64b8439d92e52ffc8f6bfb12
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: ca049c2dd3824915985ad764fbd64a28
- **47.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:944; refs: 0376319ad4e64f24a64a8e437080300d
- **47.40s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:948; refs: 5becfcfe9535433a94f326661a0092c8
- **47.60s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:952; refs: 64845606eabb48f9b3cbe6a52aced5fc
- **47.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:956; state="active"; refs: 44e60fb3dd3a4f8e923671090163cdc3
- **47.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:956; refs: 8d495fedf9494a5a9e710cb8142db92d
- **48.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:960; refs: 2f56b4a063384ddf90dc07d2d7d7cf8f
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 52b78507d2eb4c46ac26f5c854bdeca5
- **48.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:964; refs: 63914ae00cd64db0949f7c69e6e22b1f
- **48.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:968; refs: 86dfd288719647eb8b921d9b5f05aec8
- **48.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:972; refs: db5f55f2e3c947828915a50723d6cbd0
- **48.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:976; refs: 7eb211af25e64177b37942bcec5b6734
- **49.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:980; refs: e31f83b8437a47e2a170af51775498fd
- **49.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:984; refs: f0da68cc13d74e969cf115ed52d671f9
- **49.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:988; refs: 9e0e0650a1c94b0bb18b46aa5a7f178b
- **49.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:992; repeated 2 times through 51.2s; refs: 088f10fe30ff4e699ae728e87d7526da, 36f314c2db864098adb644c6488b519e
- **49.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:992; refs: 239e1a25122844ada94a70cc88d01b01
- **49.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:996; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 50.0s; refs: 8a58eb73329c4edbb06849b971eaf81a, a3e9a1417258492aba4bf282b3d285ad
- **49.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:996; refs: 92cc3346db9e42aebfb8959fcc1012a2
- **50.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1000; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 33 times through 56.4s; refs: 7d4576a29e3f4c28a06ef1ec5377224b, 5c06039d242247af92a589b40877e713, 2967e166d13945b38798070fd5bc333e, +30 trace refs
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1000; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 33 times through 56.4s; refs: 3b2c9fd6c58d4f12bec39d49aafa31e5, 99e21e9bb7bd44feb48d9bddec9b9b2c, 9be713d3631441d68e5dbe3a5418497d, +30 trace refs
- **50.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1000; refs: 1486b0fb27974865b9fcfb748f5623b7
- **50.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 0cc2c496fdd64b96b9f5dc473750d87e
- **50.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1004; refs: 62dae823480a465e8a1e73bd3730544a
- **50.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1008; expected_effect="produce the documented effect of ArrowRight"; repeated 11 times through 54.4s; refs: 2eb07a1b29be454087a2af38cf5691a2, f4f1b95823e0497389c3879f8d34511d, 24536d7459594bb182986c6ae013538c, +8 trace refs
- **50.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1008; refs: 93ddeaf846f64a3090c4cb8263ae4017
- **50.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1012; refs: 66cc5e45a9c74a8ba082adfcab3e21ad
- **50.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1016; refs: 76c816ca70284b388e28ce1a81c6dda9
- **51.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1020; refs: 6ee2c11135cd494597c095ff0dc9f83f
- **51.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1024; refs: 0cf573bfa3424ab3ad9cb5ff56d4fae3
- **51.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1028; refs: b438b74a8e4c4f9983a6723ce2e6a93c
- **51.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1032; refs: 66a4aaf2dbd94d158b00dbca34ce722a
- **51.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1036; refs: ceb0051779df4394a0dd0a0b29790005
- **52.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1040; refs: 12364c5a9fa04863bacb002a4a46af96
- **52.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1044; refs: 718b2a1f6d0541209bed41512b49652d
- **52.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1048; refs: 141bdde0eef94854b10e4bd33af6274d
- **52.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1052; refs: 6750df8b85544ef99d898a33f45c70dc
- **52.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1056; refs: fcb77707e97f41fd9f67b3256e2bf15f
- **53.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1060; refs: 1f2e120ab8574ef0b36613f1360d4fd7
- **53.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1064; refs: 986ef53d8726472cb8888aa1f6b177a9
- **53.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1068; refs: 9cc8780c0eec44339e8ee2069f229c56
- **53.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1072; refs: 1dbd48fe5da348dab22a031998b9166e
- **53.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1076; refs: 61a2db02e5a94e5d99055091a8ea3dd8
- **54.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1080; refs: f831bcf1c2d9496db0a23b1b4e2ddd40
- **54.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1084; refs: 250bd2a7e4374f6fb80ab8916cdeb300
- **54.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1088; refs: bbdd3b1216324617b42b26709075b273
- **54.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1092; repeated 2 times through 56.4s; refs: 314546be9c6b49dab50f9dfed6293d37, 76ec143cc6cf42dc874882671baf60d2
- **54.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1092; refs: c48b0707bf1342649b477888b7c71ffd
- **54.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1096; expected_effect="produce the documented effect of ArrowRight"; repeated 10 times through 56.6s; refs: 63fc2a1305f241448d9441d90af8c68e, 959bbdf5b00d46d999fa376db158a5fa, 88b0164231dd417ebc7b810a1db434a7, +7 trace refs
- **54.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1096; refs: b5e691cb1597409383f8666a5859e78c
- **55.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1100; refs: e057edf7193b40b5aa9512974339f7ec
- **55.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1104; refs: 533fa649a9194a7e845def6c2ffa2f88
- **55.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1108; refs: 294e4bc77a6f41f79a71833c3e0d647c
- **55.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1112; refs: 2b380587d1e341d598e2826b52e4fc7c
- **55.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1116; refs: ed429b1e02564f2aaa4c3df1a0bca7d7
- **56.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1120; refs: 50ba21c52a1f4b2da71fd5ee4e9eebf0
- **56.20s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1124; reason="lifecycle_state_not_applicable:active"; refs: a3ad4095ac6942d8b1f3c673dde21ef7
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: 580efb83ffb74d1d93cf32198daf7149
- **56.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1124; valid=true; value=0.0; refs: efe63aa8e0d944f1b0d83f9f6003b5f4
- **56.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: 632f9c4fc4114dc6b3c0581f0a74a1e6
- **56.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1124; valid=true; value=2.0; refs: e17ebe45e15c4968b072457a3b2d79c8
- **56.40s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1124; reward=0.0; repeated 11 times through 58.6s; refs: 9dc3f2e4b0bf4182ae7033be84d5d2c0, 89d2bf499cb545b1adb376eb6fa3e04b, 31f6220813fe49ec96b58704647f0d2a, +8 trace refs
- **56.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1128; refs: c2669ecada8a4a8ebad17aa5705bca8c
- **56.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: 163074f9087d42fc800263a60eb7aee8
- **56.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1128; valid=true; value=0.0; refs: 48e54d7ad9fe498ba27525a43c5f67df
- **56.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1128; valid=true; value=1.0; refs: 4a5ab99886e54b55b05a56078b6ac762
- **56.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1128; valid=true; value=2.0; refs: f3c200f1f8d14cadab0f6b7c1e8c2313
- **56.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1132; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 17 times through 59.8s; refs: 8c5307eec09f41ce9a83032d0d02f1a8, 24090717118347e08629db4cab9e45cd, 79ff7c8e9e39443daf6e7b110deb9cb0, +14 trace refs
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1132; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 57.8s; refs: 94005948f266412c8c0fc37b06abc0af, 1677760921fe47b88041474d04372e6e, 7307a0d8f52a4cd58ef4f4922a00d662, +4 trace refs
- **56.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1132; refs: 8afae923ae914094a0d47e931e4a2193
- **56.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 0f459b6e01d243f0bcbfbe7a817795cd
- **56.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1132; valid=true; value=0.0; refs: 10cb1978a8f841e3912af5d39ad69952
- **56.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: 2cadf123c3a74968a692f6e82a3ea5af
- **56.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1132; valid=true; value=2.0; refs: 1ad8e2156af145da9f49fbba61c4cf3c
- **56.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: c23f0454ca764a9d95be6419c49853a6
- **56.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1136; expected_effect="produce the documented effect of ArrowLeft"; repeated 16 times through 59.8s; refs: 96508b6d52834c38ae7e4e36e058e488, c2ace2b062c7439d9c0f3f70d389624b, a846d63d3e20436fbb41df41f4338f54, +13 trace refs
- **56.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1136; refs: ccc1116cc6484d66ab624b5119594145
- **57.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1136; valid=true; value=0.0; refs: 9df8490bff4f4265934b3349d5822147
- **57.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: 7fd21ddcff3749f39e2f1528e5662274
- **57.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1136; valid=true; value=2.0; refs: cf1608bdefc447d6b2bb8833e6a8a966
- **57.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: 2dbb31540a60474992bede49e3792a06
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: ad1cd3cb37f14cb58c417769b8a34723
- **57.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1140; valid=true; value=0.0; refs: 437aa855292c4bb187939fbeda99fb2d
- **57.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: 9ec87e6ed61441029fec4c25769fa426
- **57.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1140; valid=true; value=2.0; refs: fd1384e55c584370a31907bbab9c8d3a
- **57.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: afba29e7c7d24cc2af4c02087f3d7ff7
- **57.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1144; refs: 1f5b795c82ff4b2eba249da0ed6c703e
- **57.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1144; valid=true; value=0.0; refs: 5a351e22ab16482eb0fa34d6bb8738bf
- **57.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: a97d0f357b2e4f6994e49ad6dc53e15d
- **57.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1144; valid=true; value=2.0; refs: 3c8c33354bc541c3a686fbdc03b0e651
- **57.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: a70ba8855bc84181bc5a463b763d5c0a
- **57.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1148; refs: be0b91ef3467446dac93ce139a35c473
- **57.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1148; valid=true; value=0.0; refs: 7cca0b4281594b0d8c731bc30f185606
- **57.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: a0883c8a67674ed485e1a6bdd3e086be
- **57.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1148; valid=true; value=2.0; refs: 0124dc9598bb4f4b8600343bd94cd122
- **57.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: 93c1e885a44349b7bab8fa29a9cc4948
- **57.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1152; refs: 173f7224c1b741dc849a6dcd5ef51891
- **57.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1152; valid=true; value=0.0; refs: 5920e18615d64d718b55c39d27d3ddfe
- **57.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: cc94bcc2f8af4a35aa878e5d5a583c64
- **57.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1152; valid=true; value=2.0; refs: 985833e29130406a8709592d26c91689
- **57.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: 5968178d5dae4b46aefd21f3de95820d
- **57.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1156; refs: 0e655d838ef34b5f81703ff1b2b7b6b5
- **58.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1156; valid=true; value=0.0; refs: 1b216e1ae5a54d0ab0335c3574ab7c84
- **58.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: db3d6ab13cc44a2290d9c98fb2ae1a05
- **58.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1156; valid=true; value=2.0; refs: 0d2f9ebc10cb4ae1835b87e89e510967
- **58.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: 6078eb827f7c4502a160f3972b650e45
- **58.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:1160; state="success"; refs: 1f4e152d979043438b859e9d290ccac6
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1160; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 8fb69d4039074616a95e62c534efe57a
- **58.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1160; refs: e64906f829e14e12a9148e2c65316efc
- **58.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 459695ccb820455baf4e9c693116efba
- **58.20s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:1164; reason="lifecycle_epoch_or_applicability_changed"; refs: 0c35d87ea9d0445da8e5a3c0505d5813
- **58.20s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1164; reason="lifecycle_epoch_or_applicability_changed"; refs: 5cd9710468a14d53bde3edefe269fd04
- **58.20s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1164; reason="lifecycle_epoch_or_applicability_changed"; refs: 0569d850d9e34cd2a45ba29497079772
- **58.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1164; reason="lifecycle_epoch_or_applicability_changed"; refs: 18c5b62373254afca763ca88926a907d
- **58.20s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1164; reason="alternative_visual_anchor_missing"; refs: 4cfd2aa42e034a7ca823e390098bb2b5
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; refs: a6bb10fbbeaa4463811f9aa9c4929881
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1164; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 59.0s; refs: 7ee40f7e6c8d41268abdda0647ce88a9, c8bddcf0b221489db963a89a711c0dd3, 70ca0156fa3b45398e05601bcdb22c59, +2 trace refs
- **58.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1164; refs: fbffa938c6d34780989ca85130de0d02
- **58.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1164; valid=true; value=0.0; refs: aa6a99334ea04ff89ebe5dd7167b52b5
- **58.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1164; valid=true; value=1.0; refs: 5248884834ee4f359d9151c4b3d6abcc
- **58.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1164; valid=true; value=2.0; refs: cb4b00e305624ffd8832d32d2e9aebc8
- **58.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1164; valid=true; value=1.0; refs: 9f22bf6f7a9b41fb8118d234ae9e349d
- **58.40s | G2** Lifecycle success; obs=gga-1:blarglike:1168; state="success"; refs: 68c3a6906a4c4479ba00c1b98bda0184
- **58.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1168; refs: 149251783a4f4d41b5d9e73d719340f1
- **58.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1168; valid=true; value=0.0; refs: afbc16db82a14e7787393fcca774fbbe
- **58.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 9ff16346099547b19c7542defda59daa
- **58.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1168; valid=true; value=2.0; refs: 201e4579faec488e82fd135ce6faca0b
- **58.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1168; valid=true; value=0.0; refs: 1aabe0ed433e4349be9a84aad5b5413f
- **58.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1168; reward=-0.85; refs: 367a90f1637e447b87b58a2452d17d80
- **58.60s | G2** Lifecycle success; obs=gga-1:blarglike:1172; state="success"; repeated 3 times through 59.0s; refs: 41c14fb6a7d5432999880891d09a40b4, 4dc045acf58b40b4868dd0ade02b9614, b391933c3d844ffea748e780f44b040e
- **58.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1172; refs: 7b50c0556efb4c7286f08572f12b445a
- **58.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1172; valid=true; value=0.0; refs: e5b73a3192454427ba83c066cb411da5
- **58.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: bd1205ebcf3e4af698a3ce66e0e201cc
- **58.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1172; valid=true; value=2.0; refs: 728bc8fca1fc40f891f380d548c53ebf
- **58.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1172; valid=true; value=0.0; refs: 48532e5ebe664fedabc5bdf6ee818c8c
- **58.80s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1172; reward=0.0; repeated 3 times through 59.2s; refs: 52783df6d8814e94a992cf57188e8d98, f6b8824ee2a0488396bce9d911405614, 0a72e31421164a1883d5136d789a3675
- **58.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1176; refs: b6a1a95f179141828990343d7ae7380e
- **59.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1176; valid=true; value=0.0; refs: 633fe2ace34f455c9a064d5a434ab7e8
- **59.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 908b5ce8815d4c8ca5de1a1b072a2ea1
- **59.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: 4cd123feb29a42299f611be3ce4cde1c
- **59.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1176; valid=true; value=0.0; refs: 253668b413004d31bfeb080b980ed10d
- **59.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1180; refs: f165234f7e7a413b9d8d736b6d95c423
- **59.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1180; valid=true; value=0.0; refs: d9bd71a5717d43c2a47eb4bcc8791f71
- **59.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 70536c305d89464cbc625333f36e2833
- **59.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: f7679956e99c47219f9312f1b2faaac2
- **59.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1180; valid=true; value=0.0; refs: 9f048fc23f2f4ca1b8c68ff78c0e66a0
- **59.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1184; state="uncertain"; refs: 9be459a49a084de095b8e44363791e48
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1184; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 59.8s; refs: b807e49fb961440c9b7715fe5be6212a, 75ff0b0ce7324c0f84ff8dc1323b78d7, 2a5922002f1c49c6b29cdb6283f084ac, +1 trace refs
- **59.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1184; refs: 849c09e3774047cda2bb4915bdedaac0
- **59.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 78da6dce75254a3abf2b30e0484495d8
- **59.40s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:1188; reason="lifecycle_epoch_or_applicability_changed"; refs: 873f33aa44d2434e9261832731f09d86
- **59.40s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1188; reason="lifecycle_epoch_or_applicability_changed"; refs: 8e9295904f7e481da8f1f116d24ac70c
- **59.40s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1188; reason="lifecycle_epoch_or_applicability_changed"; refs: 368f0187b30b47f4aed35c1c3b027587
- **59.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1188; reason="lifecycle_epoch_or_applicability_changed"; refs: 4236cfa8b2164ea096356680b92ddd3b
- **59.40s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:1188; reason="lifecycle_state_not_applicable:uncertain"; refs: a072a186ec754dc581b336b92799e311
- **59.40s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1188; reason="lifecycle_state_not_applicable:uncertain"; refs: b49478f92d124c0a9a92b9f0547bea72
- **59.40s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1188; reason="lifecycle_state_not_applicable:uncertain"; refs: 29443a4e7ad346b697d371cd1ec99fe8
- **59.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1188; reason="lifecycle_state_not_applicable:uncertain"; refs: c70b20c074554857a14e41636b1ee116
- **59.40s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1188; reason="lifecycle_state_not_applicable:uncertain"; refs: 7315c19912e3498e98cf0d49be74a744
- **59.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1188; state="uncertain"; refs: 9ba48e5e5fe34f0da16bcd3b2c81599d
- **59.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1188; refs: 3a9b8b6039ca4088bec42e4ab1c9fe51
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+54 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 060d11ff13e44c12a2ccc86d3a24fd02
- **59.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1192; state="uncertain"; refs: 7423e4c5ca834e80b7208f467b89b177
- **59.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1192; refs: 7e5ee38ad7ed4770ba8e948e0d69ad0e
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=54 (+3 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=54; refs: a2e85d7d5a9a4c91a7a846090ca805ff
- **59.75s | G2** Entity state changed: resource moved; state="moved"; refs: 684be08952f4417a9862fed317795af6
- **59.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: e68b0f976f9246539dcf2b830451daf9
- **59.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: d864cb25eb7342fd8eb168bca7c7560b
- **59.75s | G2** Entity state changed: resource missing; state="missing"; refs: f32635cf0c2b4fe2baa6bf584a0e37d6
- **59.75s | G2** Entity state changed: resource missing; state="missing"; refs: 773b4e96847b4ab1898f045410b1262e
- **59.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1196; state="uncertain"; refs: dc4052e0f7e44563a874a5587a91ee45
- **59.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1196; refs: 6fe62e0cff56496a84cf26bdcd0fbc69
- **59.97s | G2** Entity state changed: resource missing; state="missing"; refs: e720a67000474f7b98765d699e60ebcb
- **59.97s | G2** Entity state changed: resource missing; state="missing"; refs: 337bc25505a442b4b4df86e276ac62e8
- **59.97s | G2** Entity state changed: resource missing; state="missing"; refs: 024a5088aafc4219a2e26c4a1f2d46a3
- **60.61s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c2cac14ae1c34914b46452cec0003429
- **60.87s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e31e83533aeb4979a69119738aa1016d
- **60.87s | G2** Entity state changed: resource missing; state="missing"; refs: 8e60b309caee4ccba67dfc4605be2b4a
- **61.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7a7364953aa841f8af6a3ddb721f9c40
- **61.43s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: de3bb1bdcbcb47d9becca33023d94c50
- **61.43s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 81ec35eb02274589b125f774f2de27c4
- **61.43s | G2** Entity state changed: resource moved; state="moved"; refs: 99f5fb774229438aa15329565fd2ce56
- **61.70s | G2** Entity state changed: resource appeared; state="appeared"; refs: ba4c329438fd43bdbc255b3b206a3c88
- **61.70s | G2** Entity state changed: resource appeared; state="appeared"; refs: fcbdacd0acb242499fa64cde63aca240
- **61.70s | G2** Entity state changed: resource moved; state="moved"; refs: 90e53fefb6d448589e9206c5eb07c727
- **61.70s | G2** Entity state changed: resource moved; state="moved"; refs: 55bc1463bb0640e5ac9718f62985e883
- **61.70s | G2** Entity state changed: resource moved; state="moved"; refs: 8cadd7541c5540b5ba54ced9ef5b2284
- **61.70s | G2** Entity state changed: resource missing; state="missing"; refs: bb278b7c96534d1890c6cc60bfbf5dc3
- **61.99s | G2** Entity state changed: resource moved; state="moved"; refs: e0d1fdf2c29148649fc906222fdfaf60
- **61.99s | G2** Entity state changed: resource moved; state="moved"; refs: 13484d66b58e46628a4a6c25a435156c
- **61.99s | G2** Entity state changed: resource moved; state="moved"; refs: 3bee98f3df264f4bab92818b82277e56
- **61.99s | G2** Entity state changed: resource missing; state="missing"; refs: dc22be7855084d3f9ea8863c91835106
- **61.99s | G2** Entity state changed: resource missing; state="missing"; refs: e107d51e6be24fa6a5da0417b685e2ff
- **62.28s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 628cbf610b7d488da449f8ed6fda4e5c
- **62.28s | G2** Entity state changed: resource moved; state="moved"; refs: a0268212e08f454f913496173f895279
- **62.28s | G2** Entity state changed: resource moved; state="moved"; refs: b95c9464230f48af9a5d7a8a17fcddf1
- **62.28s | G2** Entity state changed: resource missing; state="missing"; refs: 987ab18d52f145f9b2a2bb620e46c528
- **62.57s | G2** Entity state changed: resource moved; state="moved"; refs: 426a5c0e740545909e0ea9098b33b4cd
- **62.57s | G2** Entity state changed: resource moved; state="moved"; refs: 872577b9480c4042be57fbbfc6da8d2a
- **62.57s | G2** Entity state changed: resource moved; state="moved"; refs: 2edae227fe3541418119dd5a6fbf6778
- **63.13s | G2** Entity state changed: resource moved; state="moved"; refs: 14c32ee3d14a4ef0822e2ddfb051b344
- **63.13s | G2** Entity state changed: resource moved; state="moved"; refs: 395ac6849e594ca5a72880c35a828433
- **63.13s | G2** Entity state changed: resource moved; state="moved"; refs: f8ccb0d6d3e443e6a2d6f3c054540747
- **79.51s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9372d7f8691a45e7a6c0484b6acc1327
- **79.51s | G2** Entity state changed: resource missing; state="missing"; refs: 898cee2dcb104660ac1a0cdb931a0813
- **79.51s | G2** Entity state changed: resource missing; state="missing"; refs: 7498bc48ad944541aa1d06d21895c9cf
- **79.51s | G2** Entity state changed: resource missing; state="missing"; refs: fd2ca37ed4b544528f2d996a1aa73ea9
- **79.71s | G2** Entity state changed: resource missing; state="missing"; refs: 71a4b14b6c0d4a3fb28c05be14eb11cf
- **80.50s | G4** Inputs released during interruption; refs: 7ec7a095e7cd44b3bc08166944997068

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 2 | 1 | 0 | 0 | 1 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | effective | 0.72 | associated | `984805b39373408f98545c2911531959` / `gga-1:blarglike:440` | Direct comparison of supplied pre-action frame 440 and post-action frame 444: player marker shifts right by one tile into open corridor; no visible collision or blocked movement. | 984805b39373408f98545c2911531959, 0442d0fb056e40ca81dcef499753c672, 83ccdc83f3124ea6a0705c17502f11c2, gga-1:blarglike:440, gga-1:blarglike:444, data/experiments/V10.2.25/20261208_1536/episodes/20261208_1536_r01_01_blarglike_blarglike/screenshots/frame-000000440.jpg, data/experiments/V10.2.25/20261208_1536/episodes/20261208_1536_r01_01_blarglike_blarglike/screenshots/frame-000000444.jpg |
| blarglike | cpu | unclear | inconclusive | 0.56 | associated | `a2f87903add342d29b12d345c667c2f6` / `gga-1:blarglike:76` | Direct comparison shows a one-tile upward move into an open corridor. The pair does not establish whether this route advances the active objective or approaches a useful target. | a2f87903add342d29b12d345c667c2f6, ca7adbc86fe14aff8bdf020a6c4341c1, 75b336665a10446197edcb7325cc322f, gga-1:blarglike:76, gga-1:blarglike:80, data/experiments/V10.2.25/20261208_1536/episodes/20261208_1536_r01_01_blarglike_blarglike/screenshots/frame-000000076.jpg, data/experiments/V10.2.25/20261208_1536/episodes/20261208_1536_r01_01_blarglike_blarglike/screenshots/frame-000000080.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 1}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `71.848s`; investigation duration this resume: `279.549s`; cumulative investigation duration: `279.549s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1329.312s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V889-03 | incomplete | incomplete | 98.006 | 200.0 |  |
| V102-02 | incomplete | incomplete | 58.337 | 200.0 |  |
| V887-03 | incomplete | incomplete | 65.779 | 200.0 |  |
| V102-01 | incomplete | incomplete | 57.427 | 200.0 |  |

Codex reported 5 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


