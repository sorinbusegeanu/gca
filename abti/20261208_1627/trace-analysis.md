# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.26", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 41.094923042692244, "source_observations_complete": true, "updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `55307c73ec214fd284e9ec5751bf9863` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e35f24c94960442389f5268815981df2` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `098dcc0cdb08458fa43f012740a6ec5e` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1689cae0297e46fe98cd8fbaaee7761f` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5c5cfcd0cc6748d4b9ddec12d8422d24` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `84853797b4e3438082c417f2549364fb` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `71b86be56ac045f9923a81298533eab3` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `68a9109f02c54759a7b1797515db598d` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `85a7b8b2fe9d46d9976fd27332cd8ad6` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `61546fde4e1b40acb3d89d63c29aa866` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1d209d15048d44a9964dd82ae042add1` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f300724b81324ca8977f0ac79f66564f` at `2.8s`.

### S-02 — Input-grounded player identity evidence: PASS
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 1, "physical_input_events": 272, "spatial_updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0f5228efd46b4c03a13238d00de69ec0` at `3.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1627_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.25"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6350, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [22.5207824150566, 16.126419674023055, 6.116364373010583]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 4, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2004, "prompt_tokens": 67990, "total_tokens": 69994}}, "bytes_written": 19945642, "dropped": 0, "dropped_essential": 0, "events": 6288, "finalized": true, "flush_complete": true, "flush_duration_s": 0.000151471933349967, "instrumentation_overhead_s": 0.8297318565892056, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 239, "saturation": 0, "serialization_s": 0.1985363798448816, "total_instrumentation_overhead_s": 0.8297318565892056, "trace_bytes": 19945642, "trace_writer": {"bytes_written": 19945642, "dropped": 0, "dropped_essential": 0, "events": 6288, "flush_complete": true, "flush_duration_s": 0.000151471933349967, "instrumentation_overhead_s": 0.8297318565892056, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 239, "saturation": 0, "serialization_s": 0.1985363798448816, "total_instrumentation_overhead_s": 0.8297318565892056, "trace_bytes": 19945642, "write_errors": 0, "writer_busy_s": 0.7193537591956556, "writer_terminated": true, "written": 6288}, "write_errors": 0, "writer_busy_s": 0.7193537591956556, "writer_terminated": true, "written": 6288}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.076575, "p95_s": 0.0876, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.013835250798249083, "p95_s": 0.018157487967982888, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.111218, "p95_s": 0.1276, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f2963236ad2b43b0b9eafaa3533a68cc` at `80.5033148980001s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.3164295090828091 s; successful requests 295/295; stage samples 1175.
Value: `{"recommendation_age_s": {"count": 290, "mean": 0.2887274002933329, "p95": 0.3164295090828091}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 290, "mean": 0.2887274002933329, "p95": 0.3164295090828091}, "inference_s": {"count": 295, "mean": 0.06307125847581459, "p95": 0.10529296100139618}, "preprocessing_s": {"count": 295, "mean": 0.01756540194856224, "p95": 0.03562552097719163}, "queue_s": {"count": 295, "mean": 0.021402792694536432, "p95": 0.0437883649719879}}, "submitted": 295, "successful": 295}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 6, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 290, "selected": 6, "visual_view_counts": {}}`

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
Value: `{"blarglike": {"decision_count": 297, "lifecycle_samples": 297, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 272, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 297, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 272, "effective_actions": 272, "physical_inputs": 272, "selected_action_decisions": 272, "selected_decisions": 297}}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 16.12642, "p95_s": 22.520782}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 22.947162579977885}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.228956228956229, "lifecycle_s": 59.4, "observed_s": 13.600000000000001}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 2, "cues": 18, "unattributed": 2, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 22.947162579977885}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1627_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 22.685912220040336, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "late", "objective_request_delay_s": 0.014367353986017406, "provisional_before_first_decision": true, "request_id": "c810b1b2daca4832bd36e4defb937e81", "stage_timings_s": {"commit_s": 0.14740892907138914, "eligible_wait_s": 0.001468569040298462, "inference_s": 22.520782, "request_preparation_s": 0.0002600279403850436, "route_to_request_created_s": 0.0007319559808820486, "scheduling_s": 0.012936556013301015, "validation_s": 0.0010882149217650294}, "validated_objective_delay_s": 22.684121245052665}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261208_1627_r01_01_blarglike_blarglike/trace.jsonl` event `aa076682c6fb4e35ad578c66d593166e` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 27, "association_rate": 0.0, "associations": {"count": 27, "samples": [{"episode_id": "20261208_1627_r01_01_blarglike_blarglike", "guidance_event_id": "5b5a68f51bb645348a6b730c1f912f96", "guidance_request_id": "c810b1b2daca4832bd36e4defb937e81", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1627_r01_01_blarglike_blarglike", "guidance_event_id": "d8f36eb82584495d8e9d0b63dfec93c0", "guidance_request_id": "c810b1b2daca4832bd36e4defb937e81", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1627_r01_01_blarglike_blarglike", "guidance_event_id": "f685af1df3ae4052a84f67cd4c5775cf", "guidance_request_id": "c810b1b2daca4832bd36e4defb937e81", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1627_r01_01_blarglike_blarglike", "guidance_event_id": "230aea1794424bc088a77e8b7ca24c09", "guidance_request_id": "c810b1b2daca4832bd36e4defb937e81", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1627_r01_01_blarglike_blarglike", "guidance_event_id": "32b99b780ec042e3b9cf151c138e4661", "guidance_request_id": "c810b1b2daca4832bd36e4defb937e81", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5b5a68f51bb645348a6b730c1f912f96` at `17.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d8f36eb82584495d8e9d0b63dfec93c0` at `17.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f685af1df3ae4052a84f67cd4c5775cf` at `18.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `230aea1794424bc088a77e8b7ca24c09` at `18.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `32b99b780ec042e3b9cf151c138e4661` at `18.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `31d9034025a54a3ebc65152b8a949aa6` at `18.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a8f880cd09ea4f6f842656ee9bc42d46` at `18.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a8833dc5fa024c69812ad613be100d90` at `19.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1b91d2690bc0440e9fc6b757c14301ca` at `19.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bb7b3de3ad8a49a1a5a4245977129c0c` at `19.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ec6bbc9fec634c13967bf80bdf3374e3` at `19.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6dff014ec80f433a9b2acf010d6ad3d4` at `19.8s`.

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
Value: `{"context_reuses": 0, "events": 349, "malformed": 0, "scene_transitions": 0, "trial_events": 349}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 297 | 221.357 | 0.008784887106518452 / 0.012008443009108305 | 297 / 0 | 267 / 30 | 0 | 0 | 267 / 0 | 272 | 0.23631145002796342 / 0.25669361802283674 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 297 (100.0%) |
| Tactical LLM | 295 | 219.866 | 0.08083548265927613 / 0.14079349301755428 | 295 / 0 | 6 / 284 | 29 | 0 | 0 / 0 | 6 | 0.235850722315566 / 0.24220358696766198 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 290 (100.0%) |
| Strategic LLM | 4 | 2.981 | 14.921188666666666 / 22.520782 | 3 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 4 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 272}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 297 | 0.008784887106518452 / 0.012008443009108305 | 297 / 0 | 267 / 30 | 267 / 0 | 272 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 297 (100.0%) |
| Tactical LLM | 295 | 0.08083548265927613 / 0.14079349301755428 | 295 / 0 | 6 / 284 | 0 / 0 | 6 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 290 (100.0%) |
| Strategic LLM | 4 | 14.921188666666666 / 22.520782 | 3 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 4 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/297 | 0.0% | no attributable action-effect or objective-progress evidence (297) |
| Tactical LLM | 0/290 | 0.0% | no attributable action-effect or objective-progress evidence (261); recommendation rejected without an execution outcome (29) |
| Strategic LLM | 0/4 | 0.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 147 | 145 / 1 | 135 | 135 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 2 | 137 | 137 | -1.0 | 0 |
| 60.0–80.50358118489385 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `6abc8896f3384795b9b9446258f897b2` |
| 1.2 | 0 | 0 | 0.0 | 0 | `d253b2c9e4694a47a452bd012d3ab4a0` |
| 2.2 | 1 | 1 | 0.0 | 1 | `42cef6b3449a4930800f004b854faaf2` |
| 3.4 | 1 | 1 | 0.0 | 0 | `8bebcf6b64374630847fdb7185332680` |
| 4.4 | 1 | 1 | 0.0 | 0 | `cb1e825183414e9c9e1391bab11b4c2e` |
| 5.4 | 1 | 1 | 0.0 | 0 | `6e060a71adc64769894e69b81d025bd3` |
| 6.4 | 1 | 1 | 0.0 | 0 | `04e2b849396242a3bc0933d6767e0d87` |
| 7.4 | 1 | 1 | 0.0 | 0 | `a6046221da0c4423be922a7f571371cf` |
| 8.4 | 1 | 1 | 0.0 | 0 | `a0aab4e9c98e41ffb49891ccbd761805` |
| 9.4 | 1 | 1 | 0.0 | 0 | `c24b582fe739427780a6c93cd1958b55` |
| 10.4 | 1 | 1 | 0.0 | 0 | `274fd14849c54681aff4eb17bbc36f1c` |
| 11.4 | 1 | 1 | 0.0 | 0 | `19f84ed92b074c5392b71bd06ce3564a` |
| 12.4 | 1 | 1 | 0.0 | 0 | `1363f721bde445a08c5c230aad54f4b2` |
| 13.4 | 1 | 1 | 0.0 | 0 | `4e149e5a12d34a5cb725f27b99749603` |
| 14.4 | 1 | 1 | 0.0 | 0 | `7c9379526c3447eabf0df99f60a31eba` |
| 15.4 | 0 | 1 | 0.0 | -1 | `5125b3ceb95c40a796de3c03fd7a1927` |
| 16.4 | 0 | 1 | 0.0 | 0 | `6c7386d786d8443aa348e71192479f97` |
| 17.4 | 1 | 1 | 0.0 | 1 | `f046bd0393354d3e893034ddb70564f3` |
| 18.4 | 1 | 1 | 0.0 | 0 | `25e2a9c48e2c4953b1a9edadaaecc4d8` |
| 19.4 | 1 | 1 | 0.0 | 0 | `7cb7365ea2794d94aa118c7483b8c2d1` |
| 20.4 | 1 | 1 | 0.0 | 0 | `7bef20edca2e47f38a304049c4de38b0` |
| 21.4 | 1 | 1 | 0.0 | 0 | `513b50825f484df382b2391a24697c85` |
| 22.4 | 1 | 1 | 0.0 | 0 | `ddda3e78fa8e4080ba3750e15f61c368` |
| 23.4 | 1 | 1 | 0.0 | 0 | `aea6e0c0811844dfaaad737a1038127a` |
| 24.4 | 1 | 1 | 0.0 | 0 | `efdef73bd5b6407cbc95461588e34005` |
| 25.4 | 1 | 1 | 0.0 | 0 | `a5f4009d169b4215b113493a197cffdc` |
| 26.4 | 1 | 1 | 0.0 | 0 | `c73bb7b14d0c46a3ac57a37a818a735c` |
| 27.4 | 1 | 1 | 0.0 | 0 | `4f11ecd4c9c94735905f11859f1c1087` |
| 28.4 | 1 | 1 | 0.0 | 0 | `1e909a8daa9d4300be9f3d66b0002610` |
| 29.4 | 1 | 1 | 0.0 | 0 | `0e8fe0aa089947c7beb3b0f013855dc6` |
| 30.4 | 0 | 1 | 0.0 | -1 | `96d56f5ee7cf48f68e231efa273b2cc8` |
| 31.4 | 1 | 1 | 0.0 | 1 | `b76b65ed6dc44c5b9470fd4afd862498` |
| 32.4 | 1 | 1 | 0.0 | 0 | `7c428a6c42bc44e8a5814945eae7ec14` |
| 33.4 | 2 | 2 | 0.0011098779134295228 | 1 | `aea2cccc938849e7a1d145701615b74f` |
| 34.4 | 2 | 2 | 0.0011098779134295228 | 0 | `78e10ae7f57f4ce4912be52e56ddb6c1` |
| 35.4 | 2 | 2 | 0.0011098779134295228 | 0 | `8c69037ba24a474b9463818c6f8ace66` |
| 36.4 | 2 | 2 | 0.0011098779134295228 | 0 | `33b47d6fc8d64b1984f9ed3775d72e3d` |
| 37.4 | 2 | 2 | 0.0011098779134295228 | 0 | `a5226f0275b94d02847ea5e4d6af8fcd` |
| 38.4 | 2 | 2 | 0.0011098779134295228 | 0 | `4c53d8c040554078bd288f649fee39bf` |
| 39.4 | 2 | 2 | 0.0011098779134295228 | 0 | `ece5b1a96fc5401aacb73c3b6c4a698d` |
| 40.4 | 2 | 2 | 0.0011098779134295228 | 0 | `48764c6b8519479b9bf0d10fce8de6b3` |
| 41.4 | 2 | 2 | 0.0011098779134295228 | 0 | `f299198f2bc648be9fca6028683a6b5f` |
| 42.4 | 2 | 2 | 0.0011098779134295228 | 0 | `4f0064a3a56d439e96d423c2258e122e` |
| 43.4 | 2 | 2 | 0.0011098779134295228 | 0 | `4d45e17efa2d477d92d44b60bbce6eff` |
| 44.4 | 2 | 2 | 0.0011098779134295228 | 0 | `beb96c5cf6764835bb806e7672b297e3` |
| 45.4 | 2 | 2 | 0.0011098779134295228 | 0 | `a0f95c9abfff43049dfce90e7230281b` |
| 46.4 | 0 | 2 | 0.0011098779134295228 | -2 | `c1868ebd64b5403ca50513971f4c1655` |
| 47.4 | 1 | 2 | 0.0011098779134295228 | 1 | `eeeada85747f45b3be4597cbd8212d86` |
| 48.4 | 1 | 2 | 0.0011098779134295228 | 0 | `6e4a26b319d04702a25762009bdf84c0` |
| 49.4 | 1 | 2 | 0.0011098779134295228 | 0 | `a99f39c6804747edbd430df45428e8d8` |
| 50.4 | 1 | 2 | 0.0011098779134295228 | 0 | `db7989ae00224c3a9bdfa0adb66c8108` |
| 51.4 | 1 | 2 | 0.0011098779134295228 | 0 | `cd11ef3804774f7f8de4c9afd60798fd` |
| 52.4 | 1 | 2 | 0.0011098779134295228 | 0 | `0fc46bab0a484328959d217d3932afa9` |
| 53.4 | 1 | 2 | 0.0011098779134295228 | 0 | `ee842f0eccc04e2dba88c8ff34fa3386` |
| 54.4 | 1 | 2 | 0.0011098779134295228 | 0 | `7eac1bf2bb494b8db314e5772e2057a6` |
| 55.4 | 1 | 2 | 0.0011098779134295228 | 0 | `620edf4ee66844d8aedccb3348ebff70` |
| 56.4 | 1 | 2 | 0.0011098779134295228 | 0 | `0668bc808d644d458713a95320b5fd1e` |
| 57.4 | 1 | 2 | 0.0011098779134295228 | 0 | `899dc72cc8e84fc1bb8e98276a3a9378` |
| 58.4 | 1 | 2 | 0.0011098779134295228 | 0 | `55e55dc3795d4e9b8b546cc1c7fb506b` |
| 59.4 | 0 | 2 | 0.0011098779134295228 | -1 | `e36ec61164c94fc2ac4487e7309ee7ff` |
| 60.0 | 0 | 2 | 0.0011098779134295228 | 0 | `6f5b42279cbf496fb1773129b3d004ac` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | c27334e31efa4d4f9a6153784dbe4e90, 718f7655538149c9949a36aa7a9d3f64, 373ffec2958648ca96fc9ce2ccf54d6a, 9b0991370f5e4381bf4a1f0964318475 / action:0d44223ff9a2d01f | 92dfa3170d5940eca902714848dac2d3, 22e5eed7d7e54613ab84d6c80f317248, dd6ca6b9c645469489956872214723d3, dfcc46f81a5243f9a0da76f60feab251, 77bd36b3684d4a1b8b210129c328348d, 0d26765a75f34685b0bb1a605f9639ad, 848c9fb3a7a147b281bd962f64130b6c, d683efd7afea4b55a5218dcb5ddca0c7, cbbdaa23720d45d08193831868a3feda |
| repeated_stagnation | ineffective | 0.9 | c27334e31efa4d4f9a6153784dbe4e90, 718f7655538149c9949a36aa7a9d3f64, 373ffec2958648ca96fc9ce2ccf54d6a, 9b0991370f5e4381bf4a1f0964318475 / action:0d44223ff9a2d01f | 048228f48c6f4400b4fb32e20a8eece2, 22e5eed7d7e54613ab84d6c80f317248, dd6ca6b9c645469489956872214723d3, dfcc46f81a5243f9a0da76f60feab251, 77bd36b3684d4a1b8b210129c328348d, 0d26765a75f34685b0bb1a605f9639ad, 848c9fb3a7a147b281bd962f64130b6c, d683efd7afea4b55a5218dcb5ddca0c7, cbbdaa23720d45d08193831868a3feda |
| repeated_stagnation | ineffective | 0.9 | 9b0991370f5e4381bf4a1f0964318475, 8897d606628d446581610bbe616d06d7, 2ac8fb9dc2ff462b9b07a3920c8b6eb9, d353f774cc55432489ed72d2114b64f3, 8e9cc52ac3534eb5bab81d20e19176bc / action:0d44223ff9a2d01f, action:88dec47c43791522 | 898ca5b1669a4c6aaa8a77bc8a1f24b2, d683efd7afea4b55a5218dcb5ddca0c7, cbbdaa23720d45d08193831868a3feda, 351da04394b844f196c44a798b3b96a6, 2ca6137c5f4743799e80c534d976ddcf, db344767405844a289b88816ce190a2b, 6899442f0d8b4a0b9e75061c2a92162e, 5eea2df3870741648ecd0d8574155945, d1b86d9fc477469399642d4ce197c58f |
| repeated_stagnation | ineffective | 0.9 | 9b0991370f5e4381bf4a1f0964318475, 8897d606628d446581610bbe616d06d7, 2ac8fb9dc2ff462b9b07a3920c8b6eb9, d353f774cc55432489ed72d2114b64f3, 8e9cc52ac3534eb5bab81d20e19176bc / action:0d44223ff9a2d01f, action:88dec47c43791522 | 86c7e5a317464838b6bfbbb6bde22faa, d683efd7afea4b55a5218dcb5ddca0c7, cbbdaa23720d45d08193831868a3feda, 351da04394b844f196c44a798b3b96a6, 2ca6137c5f4743799e80c534d976ddcf, db344767405844a289b88816ce190a2b, 6899442f0d8b4a0b9e75061c2a92162e, 5eea2df3870741648ecd0d8574155945, d1b86d9fc477469399642d4ce197c58f |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `145bea050d6949608a0c0b1d79de1fd4` / `gga-1:blarglike:248` | 07fb59e45dd9474fb5c24c581199cfba, f0494723ebc645cda5d71b27d44dfbe1 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b98b2bdc4efe45c8b4696571abe7056a` / `gga-1:blarglike:768` | 5901180378cc4daa8b56ac033cce5ae5, bdeb7f041c2d4ffe8d5e3f6727055afc |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `43c1c089e36240bcb42060b7c9f74738` / `gga-1:blarglike:772` | a3644f90fb2c4da681ea1e0e4efbbf60, 75dca85efbf646bab2528e019fd80075 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `30d0be50c85841eeb5fb3d0252e6a3dc` / `gga-1:blarglike:776` | cc413d3a72d94dc1a6ae2e8a970a67bc, 376cc62c7a6e4abb812a01ab4f25d3e4 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `8badf5ae051346849a2c556714e48d43` / `gga-1:blarglike:780` | a38a2b432a1249b186c0a550fa1a0dc5, 3cf13f58dcc64751b81cae86e4ee65e3 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `cdd5fae67eb34469a0d6caa63b3e5a78` / `gga-1:blarglike:784` | 709503e69b224e7eb3c40c7e92a6728a, cfab8909ce474f9781226d787c096085 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `aee4b71040a54d7bb1eb78b330ece678` / `gga-1:blarglike:788` | bc1671ecc43a4cf8909c67d3a80b4681, ba63ddba7f404a17a60427f436c36daf |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6d7cd1c328284dfab7f6ebb9c094d1bc` / `gga-1:blarglike:792` | 993731e3dd2c4152bc0c460b55455f3c, 30425798640b451b80c1137e71f0d609 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `42f23dc2ff3645f5919a76cd396cea24` / `gga-1:blarglike:796` | 4e1dee21b0754ef6bef8cd2e87a129fb, 8e5798fd285b4e5e80e560ff885be2c1 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `95742f0ae8a44a5680c00f0a88b254ae` / `gga-1:blarglike:800` | 1a87378b82754801844ed0b33172db47, b788df8c450f45ab9dbb73de560554ce |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `47c42c9626a3455db3eaec5b10c756de` / `gga-1:blarglike:804` | d45ff0c3c7f04ba685e78d7e9631b71c, 432b7bccb27e4cc39d8ba13f0489c004 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `07e82c07aff343bfbc9eaedf58cdc4c3` / `gga-1:blarglike:808` | 58e5085349d74765ae598b59550a24b9, 30d70fbd05d74411b80064978c3afa42 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | f2963236ad2b43b0b9eafaa3533a68cc |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=297
- **Tactical LLM:** insufficient_outcome_evidence=290
- **Strategic LLM:** insufficient_outcome_evidence=4

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 0 | 0 | 0 | objective_model_unavailable=1, another_strategic_request_selected=2 | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | indicator_discovery_or_registration | no_indicator_definition_proposed=1 | ac91d7c670d7459898971821b32695ee, 8b5f6a47923545a889d0a5929cc6bf0b, 617161eedff84f449049412f9dcfb2e7, ecea80446b31474389ded233c0a16a4d, c7533cfb22a242379c834710c686b2c5 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 200 | 6 | 67 | available (101) | no_positive_active_gameplay_evidence=97, two_frame_activity_or_title_transition_confirmation_not_reached=97, no_confirmed_post_dispatch_gameplay_input_interval=92, feature_frame_not_fresh_valid_or_same_episode_scene=78, current_terminal_loading_or_overlay_evidence_blocks_active=13 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1627_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 02c1252b8b4f4ee399e57f5ce54c26ae
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: b0bfa9aac8d14cc3b4c6421f1a922049, 2458b39687964dfab92236ad5d6c274f, c1c5f9c6bbaa4fd6b20b8c596ad0cde3, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 40f06f7303184e329ff8dc132a8680ef
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 37.2s; refs: ac91d7c670d7459898971821b32695ee, 617161eedff84f449049412f9dcfb2e7, ecea80446b31474389ded233c0a16a4d, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 0e997ea2553b4b0a87793c415452d71e
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 55307c73ec214fd284e9ec5751bf9863
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: cc346c59d50d4e6d98b2b1bb1ca0cbcf
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 53dd37f9eb944431b3c191d2c8109404
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 3 times through 1.0s; refs: 71c822c3eb6e473e9698bf26d72c76f0, 35e78ed6ba774ede92f23380d4ecae53, bfe787f5e1624a99b3ff34933e9962d9
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 08f83c320f7241f8aefbcb08bb24d832, a341dbfa46da465a842f5e386064a4ae, 432e85087fb648ab82b858e9ef5f4160, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e35f24c94960442389f5268815981df2
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 0d90ec5200f84418a26c5ff203ed836a
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 6a5bb6cc132c475ba02ee053f06d4668
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.31, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.31; entities=[]; refs: 1689cae0297e46fe98cd8fbaaee7761f
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 4b63d36c103749a79a150eed4df66002
- **1.20s | G2** Lifecycle title; obs=gga-1:blarglike:24; state="title"; refs: aa5a9ff3599d4ca98de8039218582abd
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 145e2c0c083146fcb69bf100ec1ef5e2
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 793901cf5ddb4158b2bd5543b4ae1bf1
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 76b221ac798b49c4b470e0125f9ae1d3
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 6b1348b209f24da2b55fad239abc266c
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 373c7e153c194213967c9c284655bedd, 85d4b1a9b8e844348d7743f9fab08f9a
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 404ccfcbba724f9bbf833198c33fdcc3
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 145b4f7b89ba437cb28b196285960cb8
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 9b09d158963b4b459dc02f0aae4a0e21
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 9fe3d93a92934ddd8638b165302f9623
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.17, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.17; entities=[]; refs: 68a9109f02c54759a7b1797515db598d
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 0b062457ae7f48838609bd73a842129f, 787cc1a9d46349928cb068b3944f912f
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: dd6ca6b9c645469489956872214723d3
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 17 times through 5.4s; refs: fba66b9748b1490f85223a483b4c42d0, cd9766aece8d4b42a8a49ff8131b2eb7, 5c8c0b9a39d748948d1ccdb7743191ee, +14 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: a8892b37252f414f8de3cedcbae9f5e9, 518eabed06c0430088f71ca03200af30
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: f58c2cea063c477e9097273a932e0889
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.17, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.17; entities=[]; refs: 85a7b8b2fe9d46d9976fd27332cd8ad6
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 2250a4bc595849189ad285344bb1b37a
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 81d933e61ae64e62af370d784acbf79a
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.17, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.17; entities=[]; refs: 61546fde4e1b40acb3d89d63c29aa866
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.8s; refs: 1e16aad74f744202a78426f70075803e, fd4b6f9eae804485be96288c2ce661e1
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: e5f59e4ba7a8488e9f46a61665fa34cc
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.8s; refs: 70711b27f99d4e9a8ac05dd9a55edec2, f438c80ce35d46a3880f453056f5f51d
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: db90c0cdd02c4806a408543f7f5b9f44
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.17, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.17; entities=[]; refs: 1d209d15048d44a9964dd82ae042add1
- **2.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 83085e4511364c2e8d859049cdedf473
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 2f5d55ff9909441bab240863427f8209
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.4; entities=[]; refs: f300724b81324ca8977f0ac79f66564f
- **3.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:60; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.2s; refs: 05c4b7619a464762a4e7558f6caf883a, 7bdc7f44e94248c3948706a5d165cb62
- **3.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:60; expected_effect="produce the documented effect of ArrowRight"; refs: 2eb45dbe0d064cca9a30aa9e53a6b982
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 22 times through 7.2s; refs: f038d90d331d4be285db73ae503170c8, 81f0bf24d1fe4d878f1d4d7b87157d5c, a5c5a2afb79a41f68c3925b4ee1e47ee, +19 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 5d028078e0bf430c8d4dab46d3b33cec
- **3.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 6a5311a78e9b4c0ba5dcb56d4c07d74b
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 479dfa6726ff4e169a2cc4f21aa38d8b
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.70, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.7; entities=[]; refs: 0f5228efd46b4c03a13238d00de69ec0
- **3.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:68; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 20 times through 7.2s; refs: 5f7c3362e2d84be9b2ab2a7b9fc7d556, 1a8129a23786444a92f0455e92019ebb, f1de7e9c1769411ebec983188109e2d8, +17 trace refs
- **3.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:68; expected_effect="produce the documented effect of ArrowUp"; repeated 10 times through 7.0s; refs: 245b4a01dd6f4f3aaa24c63ac4eddb44, 0cd88bfe319147169eceaadac151d7c1, e3a9898f75424b2fb192dfe936901538, +7 trace refs
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 38b3e1d0d3334f52a735d42ead5106f4
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.58, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.58; entities=[]; refs: 8223a3a8b6e34f2da032eaa4cc2935c2
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 726584656bee4d03b4e5ecf926fd6cf1
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.46; entities=[]; refs: f524af57fc4f4115871f3ebd8a73ad77
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 2897b4c5fdd34f6395ac08023cde3162
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: eeb68bce75174f618b630c723ddd0305
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 21c6e120fdc24e349117f6bc118e94fd
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: f38c2d8b428d4def9e7e47a54afe6e6e
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: b34eb4e95e4048b6b84cd067d002c23a
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 320e385ba40e49cca644449deb7e70fb
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: d9093db4496044a198b25d96a75b8010
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 6297698e7e974957bc4c8deae7ae153c
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 396c78fe63fa442f8906a5e06ee5dfa9
- **5.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:112; state="active"; refs: 5f1f385c4deb46169fc72f692eb0fe61
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: c0f2abd7b5d94238bc6ca6a20f419417
- **5.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ee1976ee2b8b480d93e66aea68661d82
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 7e05544551fa4b098aadc65bbc835040
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 5c5111de56e244b299fd43950633f775
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 797ea0c1edfb4f4f90e94a37f0ab9cda
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: a2eea533470c4448a0f944b64c5e4071
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 421c0c4322824725ade3e1cd054313b5
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: e19baa86239f4382b7476e26b44c53f7
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 9d06d2416ca243749cac63000d6492e3
- **7.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:144; repeated 2 times through 8.8s; refs: e5948678e6c146a0bc73dced2058564d, 7432397d8f614a199f388c2dc6938e92
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: fe2268ab86b94032bc09a2109a66b684
- **7.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:148; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 24 times through 12.0s; refs: e73e10ade0ae45dc97c5ec545ca78ac5, ec97cc934294477bb414609952135680, 8bd838e4ab744847bfa4209b2f6f2e75, +21 trace refs
- **7.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:148; expected_effect="produce the documented effect of ArrowUp"; refs: 85358589e04d4251aa0e78212fb6e9d4
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:148; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 12.0s; refs: b0c4b1e0fde24e9584a1e3a56e2e5816, aaefcc5e418c4863baaa8293d0cf9668, 547f25a3a1b94d04b885579c49e38ec2, +21 trace refs
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: abaa87ef23f54464b99d33d23d40f48d
- **7.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ab6b19e26d3144bd8a02c81027340e70
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: e4fb2199de5c4f2a8dc2efc3fb8003e5
- **7.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:156; expected_effect="produce the documented effect of ArrowRight"; repeated 11 times through 11.8s; refs: 8adce58ca21846e8a09fe947aa1c78cc, 02daff6442cd43edb49c37f6e7a932a5, 63e26299c0b94cca920f790b574ae6e5, +8 trace refs
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: bb82251a4fab462b8f361a264c918b8b
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: dabd2eb761dd4712b60c0b5bd545e62a
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: fac173720f6a43f88385fdd380be91d8
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 8f63acca29fc41f3ba4b7546c3e48c3a
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 9ff943ab478b4197a79fd6589975d2ba
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 23b6998466fc4628a6f61e10f38c12c1
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: f1fc08092d2f4d01bf7920e179cbcdb3
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 7a240d96d14a407680b64ae7e84f15ce
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 48117857e22f4f28a90cfa6109e04f7a
- **9.51s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:148; repeated 263 times through 79.50830597395543s; refs: 8dfb28a2b83f43c8b434e485ff6a5269, d1ad95209e034869b10fc67a4e15d461, c354add5ad624dc786a316bc9634f705, +260 trace refs
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 8d95c06cf9cf45a59d1b76530c63f091
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: d854636652ae4120890ea2d60b48387d
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: ad9cfff5660446bda5187a405f606e78
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 3be97e5e55464abfb0ee90766bb07172
- **10.40s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:208; repeated 2 times through 40.4s; refs: b485014899c5464cabbfebcc6077859e, ea9bbec24eb14debb737acf13a4e8ad1
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: b72f9fc527144f59b1c6ce97831b9bb0
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 37884a7532fb4c2abdd489d0353394e4
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 099d83f042d3462a8de01ba565a4b609
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 3b1a428d016f49378d855543dec6d9cf
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 76f1d3f0378c48ccb7d4a2af82d342db
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: c7337a675c284e728e4f50b6cbfd9a9b
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 1c16b7919ea04f05acab685ce4de3136
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 8066582c5cf74bf58ccb3b78cf866eac
- **12.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:240; repeated 2 times through 13.6s; refs: 7d251e25e896492baafe59e612fa161b, 6d2c0159cd6942dfae25c2e2190aa0cf
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: a79fe66beafa433d83a04fcbc88a7257
- **12.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:244; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 27 times through 17.4s; refs: 2930c19f9597439dbccb228d22a5d27f, f40a23c6145c4b7d8a99a61d26cfc602, 896cd92fb9844fe983ee23d6cf0661bd, +24 trace refs
- **12.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:244; expected_effect="produce the documented effect of ArrowRight"; refs: 8923e05656f742e7a0a606f55c04b73e
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:244; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 15 times through 15.0s; refs: 8be635d5537142a2bb0c70b8b5c125b0, cb5500671cb546af99de312e2e907e4b, ba5e0e218cd64967a3b63c94d63cd276, +12 trace refs
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: d5a00bf50e0a4a38829ed253e50282bd
- **12.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 864714935729483498b68de5fc148ddb
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 4d7cc2a7d4df41a28c855fd628acfdaa
- **12.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:252; expected_effect="produce the documented effect of ArrowDown"; repeated 8 times through 15.4s; refs: cb0cdd3715f344bda720906d8a14855c, 2fa849b153474a8dbe28300517fa0db0, b0248240e6234084922165b1555c75d8, +5 trace refs
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 9febdf26626d4f80a75c86222a6d1e36
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 417dabf4104d450a9e20178accb7526e
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 7e3fb60d7d024f14a61d1f3d51fabe20
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: adaf6d163e4e41fa94d7d6326e34626b
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 64d96adee11a4e8380c1623bf4b3465b
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 8b2dd23194ab47c495a55593ccbfc0ca
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 087d5d637b9d486dab6117b548defdab
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 75b470f3d3b74ec1ad4f974a636a4999
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 7dff8cda5cf5439297145dd9e58a1592
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: fb2bcb511e57475d9e338061020b85a0
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 2904a0509ca94e4b8e4e2fc2af5ec22e
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 76ed666886d54009aae36e4d3c658dd2
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 6e1ef52b7db2468c9b4288d38a1e1255
- **15.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:304; state="success"; refs: b211c6510c2545c4ae9c3cfcfd4fefed
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:304; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: be11993793ba43a7b6be9038f5a69ccb
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 68791ce34cfa40689ef53f1c690158e1
- **15.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: f9613e7071fc43f187a924d20afbaa89
- **15.40s | G2** Lifecycle success; obs=gga-1:blarglike:308; state="success"; refs: 11c9fbadf2e349f68e3495d8b4169c4f
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 16.2s; refs: 7289b12df2504114ac36831b8119b2d7, 44e0fad7969a416cb04b1bd374b6a7eb, b30a5703dc444be298b903520038fdfe, +2 trace refs
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 1b970d165c0d403d93013a44e24f0014
- **15.60s | G2** Lifecycle success; obs=gga-1:blarglike:312; state="success"; refs: 4743bcff49dd471ebc554d03161ba2fb
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 2ea7348264ff4b1ba8c0122828639413
- **15.80s | G2** Lifecycle success; obs=gga-1:blarglike:316; state="success"; repeated 2 times through 16.0s; refs: 80c5d635fc9b4f3e8e7d736c67a2d697, 7e5132a4e6aa485a9e30611a855119c2
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 80433c2517324bd198cfa7ecc3d40846
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: a9981a4ebda44c2da06dbf99c487eb2c
- **16.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:324; expected_effect="produce the documented effect of ArrowDown"; refs: 6e6ecae072ea4d24bad354c899df7717
- **16.20s | G2** Lifecycle success; obs=gga-1:blarglike:324; state="success"; refs: f668d521269940a29bc80bd34fcc7490
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: d0833e3dbb2a426485a01cde5d8ae671
- **16.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: 1c3b3821d2af4cc39063435771d2a892
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:328; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 21.2s; refs: b35e131f4d214ef09a5808af2f47c866, 4c6ea476e5ae4bcabe652c198a40c11e, 724a0eee3392490d9c4f19536657e7e5, +22 trace refs
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 325efd27fe37475299dd6eacc671d666
- **16.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 10ecd8c4462d4fcea883688f8394a20c
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; refs: 37265253f1cb41ca9e4321d11a74dde0
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 83df2e665230439f8a4de884b0c6e044
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+55 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cfdf46c4fe6e4c48b6524a0d5faf4679
- **16.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:336; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 17.2s; refs: 77bd36b3684d4a1b8b210129c328348d, 848c9fb3a7a147b281bd962f64130b6c
- **16.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:336; state="uncertain"; refs: c4409a2f31034721876c4df98eb374c9
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 04bfa249fed9441997b87e31bfbce37b
- **16.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=55 (+3 provisional); obs=gga-1:blarglike:336; player_identity_confidence=0.0; entities=[]; entity_count=55; refs: 3390a411d171416c86a27593f8437c37
- **17.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:340; state="uncertain"; refs: b32fea4327af432dbca16eb65a446932
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 70b3c7ccea4c40fe8a3aee0dcb8b796b
- **17.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:340; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 1356eecd653f4777b3367956a375bd03
- **17.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:344; state="uncertain"; refs: c6a478fb085c4374822f63da4f0f6702
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 74f37da53f2a4a3ba5497acfbe890f89
- **17.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:344; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 20899e5f80f84a539d7b6f0a3bd2f304
- **17.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:348; state="uncertain"; refs: 44b782fd946148a68337f5c999cf175c
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 47f68d9a9ae54c8bb6627c98e983eb17
- **17.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 916738f08e71434f841a10990e21fa2b
- **17.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:352; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 19 times through 21.2s; refs: f23eac5bcd874492a744513f7d227075, 20d62c4ddf23432e9c4efc9d222f5a70, 63beb25beb6a48e3a33f643df456d793, +16 trace refs
- **17.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:352; expected_effect="produce the documented effect of ArrowDown"; refs: cbbdaa23720d45d08193831868a3feda
- **17.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:352; state="uncertain"; refs: 8a07720a5b374ee697b1724768850b86
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: f62853e412e643f49a647d82f5c3c8b5
- **17.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:356; state="uncertain"; repeated 8 times through 19.2s; refs: 7669b976eba64095be07b6ccd6b226d0, 0438f21e76de4c89bfc4a84482bb70a3, ca40a81a2c6e437fba2a6c9f7c1a3a99, +5 trace refs
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 0b1af6fb5e7043709373a6d504de84e1
- **18.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:360; expected_effect="produce the documented effect of ArrowDown"; repeated 9 times through 21.2s; refs: 097e137cee4a47228d2ee3301a8624e8, 5ca449f667824e4083f6195db7b0ccda, b2fa7c16f7804c69bffd411450a287be, +6 trace refs
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: b696d8c766494a25b7a9375f4c55c448
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 68377929d993454bbc49e1e7f81185c5
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 0e5c48a800814037a6970c807e83487a
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 251c49ec81cd432a8433c58b7150bd8f
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 86e5681d3b894a6eb2b3ddc493e2b6e6
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: b15a46e4ae0d46aba90c98956c4fdff0
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: bd8f12f599a44223aaad70ccd447e150
- **19.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:388; state="active"; refs: 3a922309ebb0485093cea8e18e1345eb
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: e697ec0047ac4d12bf055e3376266c0c
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: e3fa9ae3690549db9040a35b1fe76c46
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 683b5ec4c9af4373a891c48b8f72a0f6
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 917a9c60095848d19dc871cf0466211e
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: 2225970ddbc4478186a2cb6bc897a9d3
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 8071d8542624460898619bba40bbb417
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: bc949bcb823f4d0980785fe9c5204c2b
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 6f1292289a464dd290b9c0e399c920d5
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: e8cd7f74783c4b71bab191109ae9d31f
- **21.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:424; repeated 2 times through 22.8s; refs: cc475a6cea1a45199cff3362572699c0, 8fa574b5df9c499e9b771e030cf2ed96
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: ec52e03e9b564f188f2ed0d0b6b345fa
- **21.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:428; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 8 times through 22.8s; refs: 65c93419b7524ba4a9e798d678c68583, bb1d9d0a427f42be804b4c9b364cfb57, 376877545d764c9686b56106ca20ad8e, +5 trace refs
- **21.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:428; expected_effect="produce the documented effect of ArrowDown"; refs: 098cd8b6d7ad47caa31e1be9efb4bf9f
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:428; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 40 times through 29.2s; refs: 86d52cad91434a03a2f8a676b8d007f3, e155f9366bae41aca07199e399b4e20e, 818e8dab204a473ba26585ea109a5553, +37 trace refs
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: eb07c59a63954881a0170f9e7bd0c3d0
- **21.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: f238a78a66e34ea698053862bcd84889
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 3bb104b1d31a4c458cf65c4ff44a7847
- **21.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:436; expected_effect="produce the documented effect of ArrowLeft"; repeated 3 times through 22.6s; refs: b28fe42d8724477493abffcaebed7a82, 688571cd95e74ac0b4a62483d6600dd4, a9f63859f81248e8b5262d125f6ac6c5
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 9c0acd9098b24b24af76dcf0eaa98509
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 68d3bfd125b644fe8659181ebda4b4a5
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 56ef4c72a3ba44ecb55e453b0b6c901a
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: df30ffb2cbf9445485929f2172526c2f
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: e62a4e014ad84ce69576bac3270bd61a
- **22.73s | G6** Learning update: action_sequence; obs=gga-1:blarglike:348; outcome="repeated_stagnation"; repeated 4 times through 53.37169901793823s; refs: 92dfa3170d5940eca902714848dac2d3, 048228f48c6f4400b4fb32e20a8eece2, 898ca5b1669a4c6aaa8a77bc8a1f24b2, +1 trace refs
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: 7805188e16f14fd6ae9b389446d602fb
- **22.95s | G1/G3** Objective refined: {'primary': {'text': 'Gather nutrients from flowers and batteries, then descend the stairs before battery power runs out; score is floor number × nutrients gathered.', 'source': 'd; obs=gga-1:blarglike:8; reason="Initial screen is a start prompt rather than active gameplay; begin before planning a route."; refs: 6a515ec14c4c4b14bf29a35c717bfe4a
- **22.95s | G1** Objective validated: Gather nutrients from flowers and batteries, then descend the stairs before battery power runs out; score is floor number × nutrients gathered.; obs=gga-1:blarglike:8; refs: aa076682c6fb4e35ad578c66d593166e
- **22.96s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:352; repeated 55 times through 58.2196885549929s; refs: bb972ac5937940d28f472e1d284a3d02, e395509f22824de9bc0522bd23db6922, 722f8dcb29714e568bc3f4bb0b564fce, +52 trace refs
- **23.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:460; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 42 times through 31.2s; refs: 310e65152181414f9a23b6b5ae02b613, 117400436d8044adb52b622567ee5c71, d4c0becba4f142c2b101b4a779f64d5b, +39 trace refs
- **23.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:460; expected_effect="produce the documented effect of ArrowLeft"; refs: 589f6b3b153a4ed9bc8fae4bf78da996
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 358bc3d8c65a44f3910b1f4bd830c0d5
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: e472ac824d0a4fa78f4b47ef1dddd441
- **23.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:468; expected_effect="produce the documented effect of ArrowLeft"; repeated 8 times through 26.2s; refs: 9f76e23e9b83419bb82215fb8c85db14, 787ccdd685cc49cd8acaf76366e65f48, 43e8e8e8179a40a287fe78af50e83d14, +5 trace refs
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: 690af04f5ac54333ad2d01de8d7c1075
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: dae2095a8645435abfa14b0654e54d53
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: 4545f3f70561417d979106f998583ce1
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: f10c5405ef754bbea6b0f8c1963e6bcb
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: 6ec7f6e00cee4f3ab44f7071ea04fc56
- **24.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:488; refs: b46b30091c9247febe671eb5e3c9bb21
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: c5be7852b28546dba276e5942d0be38e
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: ecb8c404d262408c849c08e3f09d8d6d
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: a2a5a4cf2c7f494f9e0e7822c32b2335
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: 76797aae3df44f099f7c5a7f5a86bf0b
- **25.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:508; refs: 43be65eb568647b4ae38f08ea664d9bc
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: d64d2e23071141d4a54997bfe39d1775
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: f95f2cea970844b3b40bd2814083bc1b
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: ffb175aa38634e008d67808c76db7449
- **26.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:524; repeated 2 times through 27.8s; refs: 42f6d4ad4c764d3ab009966152ee55ee, 81168850940844ec861dcf3d8d5d432f
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: 814d7525ef1f4fa8a2c3fafbac30b5af
- **26.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:528; expected_effect="produce the documented effect of ArrowLeft"; repeated 26 times through 31.4s; refs: 28422a71cddc42e99d903ab70943fa6b, 3c37dce7f4334c0488fab4aa290845ca, f6d046134a4147eca4d08e5578251155, +23 trace refs
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: 56237f944acc4e88878d5a09e7d41909
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: 3f99fe42db0c4b7881cdfcf9162589ec
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: f176c4914a794507b53a4970d3f8b6cd
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: 990692c8f1734d5589be94d6bd6eb6a7
- **27.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:544; refs: 38113175e9f94d98b0a47c421a060795
- **27.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:548; refs: d00ae30176e34adaace07d02ae45c505
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: eff5c247e27c4707b371aa99ff86a530
- **27.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:556; refs: 4d4e67f7c4e0422c81906559016bf718
- **28.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:560; refs: d61c971ed71c4136a22a08918880ff5c
- **28.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:564; refs: 2502c5d056e24ba5b10b06b6c1521eec
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: 84698c36713346ebbf7200f7956b68b0
- **28.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:572; refs: e9c91617a5ae4e58bb45c999a71cd4be
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: a67f3e8d47b74a39a328de8b0bc93424
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: 52d76d5aadb048818ee001b94f590e77
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: 2b541e6a0eab4a2c8a5e0f0edc408481
- **29.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:588; state="success"; refs: 40b67a81617e4823a2a6ec2e82926a97
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:588; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 067b779d2f4e415b86148d5976a7ac83
- **29.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:588; refs: d3b6d201827249a7b09a16192a74ce68
- **29.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 83305bf74f8549baa03c2d3333758f32
- **29.60s | G2** Lifecycle success; obs=gga-1:blarglike:592; state="success"; refs: f90d33429fe3470594f035a7c390c50e
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:592; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 30.4s; refs: 73ad30eee5594bff8960ccaedf7630fe, 1c1177e32acf406ab6a8b5ed17def25e, 3e50ab4d111744938157d5468519f9e2, +2 trace refs
- **29.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:592; refs: bf34621a7cc34960806a6de54df67771
- **29.80s | G2** Lifecycle success; obs=gga-1:blarglike:596; state="success"; refs: 1fb9d34a56e14622a8690a5988c9b274
- **29.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:596; refs: 8f141456d5df47b4913c56e9793b8a6f
- **30.00s | G2** Lifecycle success; obs=gga-1:blarglike:600; state="success"; repeated 3 times through 30.4s; refs: a88598bf82124ad69eafdbaf945ccf09, 527f0f20c6314f7ab9e2537febce739d, 70bc137e6e3f4e3aa877d6d163a194fb
- **30.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:600; refs: 495dd6c1e6544a81a6e02c0b03e3deb8
- **30.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:604; refs: 93172a0e674746358893560ca3a6f53f
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: 01ceb33cf10145a9811f2c5ee73c29b9
- **30.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:612; state="uncertain"; refs: 8cb86fa05ab54097adc4a7fecbcb706b
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:612; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 31.2s; refs: 4d4d8afb8b4f41818186a83248f8c4bd, 452de5992afa4f38bcee3a3753722fd3, 18c797623ced4610aea6463a377eacec, +1 trace refs
- **30.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:612; refs: da86c6e0b1544f4e969e7b04d5a9326b
- **30.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 3fadc1ad30784906a7785b438bf2c163
- **30.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:616; state="uncertain"; refs: 0745bfb06b064556be551940445b7151
- **30.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:616; refs: e8dadefc08bf4ab28f33eb624fde06c7
- **30.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+53 provisional); obs=gga-1:blarglike:616; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e66fa53660cf4baa8b71f69465df720c
- **31.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:620; state="uncertain"; refs: 97497dfa3fea4fca850a9cfca0777fea
- **31.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:620; refs: d21bfe13afb84b24a843a3421abcab75
- **31.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=53 (+3 provisional); obs=gga-1:blarglike:620; player_identity_confidence=0.0; entities=[]; entity_count=53; refs: 1fddec219b86493d80f9f0b4e05b4887
- **31.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:624; state="uncertain"; refs: e2b0b050bd344f51a5e9ba88355ce241
- **31.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:624; refs: 7e3f5399318b4b9a9cf4d357acca9d83
- **31.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:624; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: ba7064f3b84648c6af9940a99182ae9b
- **31.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:628; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 29 times through 37.0s; refs: 9158556fc6e64f589c62526584bfe95d, 0bc9c4676a2a48988a3184a8715ef5d7, 941f9cb129fe4ffea05f55ef772a22a1, +26 trace refs
- **31.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:628; state="uncertain"; refs: 637b5df1b817451fa008dddca2c2116f
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:628; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 29 times through 37.0s; refs: 0002cefe478e4b6bb3471d85d33dc41b, 00d02333dd724932a38c0f5b7f2e66f2, 4a3d06cbc10840d6844f4cc805f8e8ca, +26 trace refs
- **31.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:628; refs: a23e85d4f3ed4718b3f4aa76ab27541a
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=49 (+64 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=49; refs: cc251d49c550400185048008703c9fcb
- **31.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: f43bc1f35c9048b593f821f42d7b6214
- **31.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:632; state="uncertain"; repeated 10 times through 33.4s; refs: fa20ad87155647e7b9419530d4fdea5f, b660c69579b84b74b2c07fb06dc35b62, 2127976160d34f87902a1e107b1c9d9f, +7 trace refs
- **31.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:632; refs: dafcec0f45a04868aa6de6d9940876bc
- **31.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:632; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2e553596c10d49fc800a5881ac934659
- **31.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:636; expected_effect="produce the documented effect of ArrowUp"; repeated 14 times through 37.0s; refs: 4ae6e7d570014d50a97b63e3d422f770, e82d5a2626be448897a45640f698213e, d1c76d1fbc504b8f9c5f5a0b85b0e570, +11 trace refs
- **31.80s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:636; refs: 5fcbecfa91304ff4b9aa6ddf700511dc
- **31.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8432, identity=0.52, position=unknown, entities=66 (+53 provisional); obs=gga-1:blarglike:636; player_track_id="cpu-provisional:gga-1:blarglike:8432"; player_identity_confidence=0.52; entities=[]; refs: f45dc3e3fea64a689498137f252625bb
- **32.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:640; refs: 25f56418e16e4b34aae738a55182b6c3
- **32.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8432, identity=0.52, position=unknown, entities=170 (+52 provisional); obs=gga-1:blarglike:640; player_track_id="cpu-provisional:gga-1:blarglike:8432"; player_identity_confidence=0.52; entities=[]; refs: d812838ca13a418db8b735bf789d2c90
- **32.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:644; refs: 5ba9ec41a5254131bc38a9a051ef5e59
- **32.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8432, identity=0.52, position=unknown, entities=52 (+51 provisional); obs=gga-1:blarglike:644; player_track_id="cpu-provisional:gga-1:blarglike:8432"; player_identity_confidence=0.52; entities=[]; refs: 350a1187366e448e8e0ddcf7def5dce0
- **32.40s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:648; refs: 11cb980c23754bcba5d0c1657df25063
- **32.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8432, identity=0.52, position=unknown, entities=168 (+50 provisional); obs=gga-1:blarglike:648; player_track_id="cpu-provisional:gga-1:blarglike:8432"; player_identity_confidence=0.52; entities=[]; refs: 6b82d1f882d8465abe54e3183adba9f8
- **32.60s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:652; refs: 52c943752aea4ba795847ff529e91b9a
- **32.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8432, identity=0.52, position=unknown, entities=54 (+64 provisional); obs=gga-1:blarglike:652; player_track_id="cpu-provisional:gga-1:blarglike:8432"; player_identity_confidence=0.52; entities=[]; refs: aec797261f3549b6859aa6d0d26834a8
- **32.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:656; refs: 2f1b4008c4904409a1a7e6372d793d6e
- **32.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8432, identity=0.52, position=unknown, entities=68 (+49 provisional); obs=gga-1:blarglike:656; player_track_id="cpu-provisional:gga-1:blarglike:8432"; player_identity_confidence=0.52; entities=[]; refs: 6590a6e481ca4dcab3776b5a580ba33c
- **33.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:660; refs: 6f1bf2aa124e43ec9ce2b34c98d573fe
- **33.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8432, identity=0.52, position=unknown, entities=162 (+49 provisional); obs=gga-1:blarglike:660; player_track_id="cpu-provisional:gga-1:blarglike:8432"; player_identity_confidence=0.52; entities=[]; refs: dc097aec4d4f4a1f8abc9da2d89421de
- **33.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:664; refs: d1f9461437c64d8280cfc56658bf4264
- **33.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8432, identity=0.52, position=unknown, entities=55 (+64 provisional); obs=gga-1:blarglike:664; player_track_id="cpu-provisional:gga-1:blarglike:8432"; player_identity_confidence=0.52; entities=[]; refs: abcd8f42cb6842b5b0d6ea126957b9b0
- **33.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8432, identity=0.52, position=unknown, entities=73 (+49 provisional); obs=gga-1:blarglike:668; player_track_id="cpu-provisional:gga-1:blarglike:8432"; player_identity_confidence=0.52; entities=[]; refs: 3ba94669656f42958e87d78fd6cee864
- **33.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:672; state="active"; refs: 85e924cc5b0d4e42b35e40d7ec82bc04
- **33.60s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:668; refs: 6fc48bb5bc57499faf2e264633ccde10
- **33.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:672; refs: b6c22407b4f645dd9258f479c343b8c8
- **33.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8432, identity=0.52, position=unknown, entities=162 (+49 provisional); obs=gga-1:blarglike:672; player_track_id="cpu-provisional:gga-1:blarglike:8432"; player_identity_confidence=0.52; entities=[]; refs: 903eaceb0c9d4dc2927a7d3f6e21c879
- **33.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:676; refs: 7111124f6e9a44509be97b786b4a6dbb
- **33.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8432, identity=0.52, position=unknown, entities=49 (+64 provisional); obs=gga-1:blarglike:676; player_track_id="cpu-provisional:gga-1:blarglike:8432"; player_identity_confidence=0.52; entities=[]; refs: 1e0acd609c53453498dfa4295284ec93
- **34.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:680; refs: 1f6fab67075b43e490c4a2492c10b13a
- **34.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8432, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:680; player_track_id="cpu-provisional:gga-1:blarglike:8432"; player_identity_confidence=0.52; entities=[]; refs: 789fca3ae05d4f11aa3852afb41bd450
- **34.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:684; refs: e0c7d4dbd3314cb68f97f8d5c9f07a09
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8179c50aefca4c8aa0de4ce9bfdcc9f1
- **34.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:688; refs: 4b5246d8d924411cadfe702143bd3d5a
- **34.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:692; refs: d867efef10ed4121bd497d86e6b071ac
- **34.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:696; refs: 05f655bd833c4f349c78382d02501da3
- **35.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:700; refs: 42f3941cc0784cc8a83653ea11ca1742
- **35.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:704; refs: c22d72a4b032428f93e54c692e88e594
- **35.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:708; refs: 2a1b66edb440445a94fbf7c1149d127c
- **35.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:712; refs: b4781b037832435a848be86bbe16fe31
- **35.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:716; refs: 07d04d57597a4871b1ba0d184e2bb206
- **36.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:720; refs: a0b520125094418e9ac4f0aab01ca39b
- **36.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:724; refs: ba4bc0b2cdc14b3e9cd171d243b34a89
- **36.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:728; refs: 1ecf0480d5b7410dba8b57939cc722e9
- **36.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:732; refs: e976d5fe2fb14fcaba0c290b46e4456c
- **36.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:736; refs: 44ab8c4998c04af7ac011351704288c9
- **37.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:740; repeated 2 times through 38.8s; refs: 188aef6e8abf4da5994fb1af649c3760, a3503a917a1d4320bf28ee9bec8a6d21
- **37.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:740; refs: 6ea1ee9cccf84a4db1007fb06df49e54
- **37.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:744; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 38.2s; refs: 92d4c594f37a48689464f446822726fd, a353460a50e1405b845a5f00a00a659e, aa7e0f44a4764cf4802a3a70dee5d0d6, +3 trace refs
- **37.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:744; expected_effect="produce the documented effect of ArrowUp"; refs: 4d2b311a4d2f493d9ed7e5a0fa73c357
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:744; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 34 times through 43.8s; refs: 6003d7cfe2b141e5986be632805aa11b, 83144678ec944254a701067deee03e07, f4eb25238021400b9ee83b4894253e16, +31 trace refs
- **37.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:744; refs: 9335224cfeab4207a9ed5875f3443070
- **37.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 8ea20cbffbd44ce695a3b688362294b4
- **37.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:748; refs: d802013d9ac54412a0ce4ce2005cce48
- **37.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:752; expected_effect="produce the documented effect of ArrowRight"; repeated 12 times through 42.0s; refs: cfe1fe304bbb4f019da0e64d22dc9490, 616fbc13cf3a4fbf9e98698b5531531f, 6839899faefb490e8206dff47a5675dd, +9 trace refs
- **37.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:752; refs: 98599bc9a67e4783927d9a237bb01c31
- **37.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:756; refs: 9c7db495061844469d0f22ec5d377bd3
- **38.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:760; refs: 41e64bb1d0c544aa9b52a89a69b226ef
- **38.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:764; refs: a832059bbf9247e080b266a0fe1c1e8e
- **38.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:768; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 39.8s; refs: 805958d97f3943eebbc86e9eaa427b51, 51b58f9a653a4b4c8d6bc1eff5133810, f80b79c9039442599e95360ac74255ce, +5 trace refs
- **38.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:768; refs: 1008c3fd40b74a2692660f7349f7e176
- **38.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:772; refs: 181e6fb93e784205800365ec80045450
- **38.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:776; refs: 9b5cf36f57e141878537ad32a2264c04
- **39.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:780; refs: 3b5745e241ff47e3b8880dafe5c1e6e0
- **39.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:784; refs: 3517c5186b3c4cbc90a6bc76409c34cb
- **39.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:788; refs: 80f32a83679f4f0dae59f795716f7e11
- **39.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:792; refs: 553ba55c4fcd4e0196d98d17a9ec06cc
- **39.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:796; refs: e3631544e2af4fbb80421108109bde9f
- **40.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:800; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 40.2s; refs: c2b55b3da7934883bc18c4b5120aa9cd, 058fc622e1d647ebb0ff5491d110c6b4
- **40.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:800; refs: 6afb777f882c4a7a83da513efe49b806
- **40.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:804; refs: b2b2038ccf1e49189b73fae5cab0bb20
- **40.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:808; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 41.8s; refs: 4422218f78814e00a53c9849c949b245, e3b8106a884a43c5bd84abec54b746f0, e26251bca7f64ad39f09a9a990e00ada, +5 trace refs
- **40.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:808; refs: ccac28d740a34a64981a6b6113101174
- **40.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:812; refs: 29adf9bedb2545ca89f72c7d8a709027
- **40.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:816; refs: 27d86159f1624d378ae59fba673b735d
- **41.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:820; refs: 6357daea82f84d7f804b2c53d36a8a3f
- **41.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:824; refs: 53980307fb594699b5bcc2bdc5cec117
- **41.23s | G2** Entity state changed: resource appeared; state="appeared"; refs: fe8d4b53ffa44e588e6ec340edd8822b
- **41.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:828; refs: a6e8ef1e2bfd4718a0198ec936fce8f5
- **41.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:832; refs: aafb28fbb3d44597a47adb0ae41d5591
- **41.69s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4b9f5d0140024c4b91216cf9f5b833b9
- **41.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:836; refs: 4ca7899ddf3a403fbc42e60d90f5b6f2
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 5c5a2610388444129daadcd1e9644043
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: d6f96caccd5a4db5a2b257430aa36e58
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: df6785a7f017476e8518e6f98ec59e36
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f54bd41a562d42cbb4e12164d7da77fd
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 527317a64a4146bcabcfb0a418e4477f
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 32e66cf8b0ec47a88586d0cf53b578f2
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9e5f29ed81764c7096e6547539fa18d9
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 38a1d0e0c521456da72145f950ff7e89
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 76834bd92bdc4a2f8e0d8511aa98e87f
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9c0b8f8d18174c68a6754d56e8bf763e
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 12d745be5f8245c8ab59b2c2e4889118
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 7fec50b45bf84c21a8d18ea1ff8efb7e
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: dd6510eb0cb24082b8d542f5c4ade39e
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 0f212ae0283a4a1e972cacbe3bdcddf0
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: a64e604f0bec4f66b96b590412f65b02
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: eb273e82c70b4be3b618ff322e09690c
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 2dec6dd90bd0437f8484fcfe20cf265a
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 69dd635028f6431dbb249b1cc16314d6
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9799616451124a428a3ef8a1004fca9e
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 81e9cbec176242d2807aee5925d2375a
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 4f3fe6e26f3a4c8e89e8d2b43c5ae0b9
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: c683157c42954ce8afbfbd72211dc7a2
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: bca880e7fbd748978e4cc1999cdb9b70
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9a5d4eb1164f4621b80c7d52243a835a
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 28634b2b7eda40b6ad19c5fb3cb0c266
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: d68063d1dc0b45a49bbb7d4e67b74970
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: d3e4fe33fc554ccf965c80f8e48de595
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: b081d3253c77471283805cc820ca26c6
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 941131461db4466eb5471b4e3649a98b
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: c579687e03794fd6a37eaff6d4285800
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 986f4fc43c8445c09addab4bc35b9fdf
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e24d1265c61f4a43a51f83d1084f6985
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e610ae9607074e0898da6b9ae12dfc43
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 8984f7793c9c4999b004c881abcf2ba7
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: d29c1a4755194e99896a6daaaed6ae2a
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 479da9edfd544bc29ee5e571e1208d36
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 75f099e831cf47c78be61a89ed44f49e
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 7557c9416fa6438fbeb1dac7276e00a7
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: cf4a1c655ee045e69aa3bfcb9b17c8b5
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 2ffcbaa748d54ccc8a4208bce68b32e1
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 86a2ecc4ef544c469cb173bacfb71254
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: a1e02931a58045ea8ddae2000de219fb
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: b296722f7dcf448e8a5272f1cc31502b
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: db30a50e2bc94c38b0f55747a28a134c
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 78acb8a3f30f44cd9844d2c6c65be604
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 97f7cdc39caa4d75881c1420f8c0ba82
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 717777c71ddb447a89fc9ac96fbd948a
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9f1baed9be97491cbf8fb9eb37fbd47d
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 28627cb240034db49999ea027dae7f42
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 3909c22ad23c4bd6aa87bb932c000e5c
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9df55c63c6904d69817fac2ab2dc3705
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 2b367c0429b3454bb8d9e76d269366c1
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e93251465dca41848b77ac2693fd02ad
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 228825b1fcb349caa4143f93d269722a
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 819f5bf3b22e4fd1bb59819898555ff5
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 6e0ed344ee5c474a9651ac6afebff7bc
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f1b3a0a237094df4936fe69c9a3c9476
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 8f228e13c458478b9a87c12d1644b52e
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 6a0ba4ed579b452bbfd479b26b5df3ec
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 071f24db6a1b4900a1f2ceba5fca39ec
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: fd89884216db44e6aaae7f87725a7e7f
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f35b4e125861449b8cb85e55cb72357b
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 7493636a1fcc41158eebbf37f6be9266
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: bd45265289554615b1273b9f3ddb8830
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: a6d80140fa07432ea9b94d69db7391cc
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 42214fe70f7249288e0a6b0b412c057b
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 6971f6290caf49158b3886701edf4d04
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 74f99153063d4bf0b94bccb1f34afffd
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: b30301e5cab44384aa89f1e4d0f31613
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 33c1d4a5082b4e8ca578bcbbdb0b8092
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f5022d5a5b704a04b5af72578ac47fb1
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ef370d89943a44aea5284ae9469d1a90
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 0feb13f98a974177a45d72346fe3018f
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 5350cbc1bc39432ab91ce67a3a7f3838
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f2b3dbbdfdbc4548862d46fbcd8acdce
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 5e6aa38f826b4c31bfd8df35f724d420
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 71c417fa52cd4614b966f1035bfadaa0
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e04bf858e9434c9ea8da4859249594ca
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 949409a147ce47649cbcd69aa066fb9e
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 650a9068ba8b473bb4893fcc7adf72a0
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 6d28c3d89601402c933c749dad550972
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 4796cd11e72541618ba3b376b6940390
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9dfa8c27d93e4a6f963d8dd7b36aea26
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: cf1add6bbf974028946a231cca37dcf8
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 79512382e3184c2c8a4f0ab4be750aa7
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ba8ea08f5b6048bda6eb415929203f5a
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 5fed292aba944bd384d41632ec03c7d1
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f233c7a685974e7ea0c75b0c28ae20e1
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 1d05d34fe60a46dd908225b14f5480cd
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 455207e18a31443cacdf1ac89025f7f0
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 72c131a4a2f74634a9045ef28a7f91cb
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 529bb151512e46a291ad113cf9dba2b5
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 7a4d5372cc6543f3b505523d72bcb098
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 329f3276e90b4bbc8e74427cdd9703ae
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e1d9f2340be541a185705a0a7027a85a
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 81eabbc9ab8d41dd926a8aa93a763cd6
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: c6d06e1bce9d431dbda393ae9636b4d6
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9c502ed5834d43fa9e2b6139d4637ca1
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 57d032f04b1543ada7a7c9faa6507f33
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 826bab7273354cf9a9e57fd73c068617
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 5c1fb3b768244f96a006ddf3329d6f74
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 8816f91bcf1d4b41b8691726a9065d70
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 58eb5aea184a4afa92689439bdac119c
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: b55f18d10d8f4b00ad4f7dafb456d2ff
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 44f649b765144a9fa54e585c8c4254a0
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 4b2096e20ac34e2cad827a3d59091777
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 29518f279b6c435189a717541b6463d3
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 76aca26e739f442e8d012aed72ef3c65
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 11216029302c47d09c35ebaec69871a2
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: b7addd0d24974251a0c75578b07c0bc1
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 4e6042cb18bc4097a68bc0422e35a558
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 930744b3cde94bee95348d08d73f1401
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: aa06842003204d7bb20ffdb4a3892717
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: a0881e21beae47a0aea5545e74542fd1
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 955ddebdb0fd427d9d102ea1b9657a0d
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 98d48d142c694379905b792ad7d31c35
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: c410b16834924a57ad157cf8b8a4e2a4
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: d3221fb4b9d54978bf1e4e13dfb6edb1
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: bdb41a547a3c43b298200b2616938c6d
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 4f45f92df30548e584bc9e55e39f2927
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: b6aaf047311240878cdefed3c2a22112
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: c19f76a78f9648e0aabb8d01bc9f44f7
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 5a3733fddb3543b0a663ac8a036fe9e6
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 8671f1ba8f344d8a8802ee85aae45ba8
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 929dc04c344b4075bb68a030aa83f82f
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 1ad90327cd4046bea8c854379ee7ea94
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: bbba4768e01c4b9fbcd89df702e088ac
- **41.94s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f054249e2e364912acb16df67bd25c6d
- **42.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:840; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 42.2s; refs: d79ef288cd73436cb8fc1f005be04de5, 07a751b951ec42d7b592c160c9661dd1
- **42.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:840; refs: 0985cf45984a4df686cf0d7a34c52b6a
- **42.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:844; repeated 2 times through 43.8s; refs: f182aa71393946ab8ac9aa9593c1ddec, 8fabc5a3f7d240da8db355ec4b437b89
- **42.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:844; refs: a49ea4ace88f4f5387b14fdfa7e11bb5
- **42.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:848; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 42.8s; refs: 74b5d07f826a4e9b98d17a43acb46fc9, e1fb40837cdd42d2bbeb9b6295594404, f084525e3b064b2eb57877f24ca235d3
- **42.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:848; expected_effect="produce the documented effect of ArrowRight"; repeated 9 times through 44.0s; refs: 434f1a0a8e1a4c8aa9f59043cc7f2788, 53512ba06fb74a52ba46007a6d8342bf, d148186fbd2c47b2822bfe5ea5d7d042, +6 trace refs
- **42.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:848; refs: e86af9cddb624aab8d12de0e5f6efc9d
- **42.48s | G2** Entity state changed: threat appeared; state="appeared"; refs: f6cf68641b3647698dd3536f8627a693
- **42.48s | G2** Entity state changed: threat appeared; state="appeared"; refs: 0c4948038b8e4d30a0879121bfd38da7
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: d2960ab21327471dbcca29d46393133e
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ddd4d3036a4b4234b66b1d133400e0ac
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: abe6166d4e534acea1d5f4c4dd315bf7
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: c013dd84c5c6470dab37fabe45afec4c
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 750aa078f66d49eb93c539519b3dba82
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: fc62e437181a4b778ada89e034ad4515
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: d8b18ab6d9034588bc8eecab4afdc54c
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 07e58e9e6df24813902b5b44d3537a24
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 36f70d882af94834b29d2821dfca82f3
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f4eca51b718a45ea8bbb81998bf2a6e0
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e7ada55a97c7473c9cdc3a296cdf33ea
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: bb13f62802154939abd7f4bf1d81907b
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e4c70fed8a3c49db86f67bfc7f2881bf
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 50f95853c4d34b58a9b17042291fd849
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 55d6acbf89e445e785676e3d9578ec2e
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: c53a17c7cfd1463f94a28f0f68be6830
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 21d986e5ef7549f4a2bcc100a262d9c1
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 4476cf9f7c58435b96e134e6ee2dbb5c
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 1ae842b10ca5499eb9e63ce9ef96b7be
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 489bee455d5240c9b7900c193b3a0798
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f00a60a5e7f447c2b938cfc262415ff3
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: a1d51c0125ac4c78b5599283cb05f457
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: bde41349078a40cea1e7d3b295f4d250
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f9265a83e28a4336b4142b5c585b2b58
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: ee27def5d81c47498da7d3c70d8ab402
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 2b6b4de6e24e49f982dee3f1e35d9794
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 9718b6a0cf00442999381b6689802361
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: fd252b6d407649aaa8d3b76061e35fd0
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 3fdc76f4ae534714b8912c711da31013
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: fe068a33ae154566932293ea127a6cfe
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: cf64a05573d54982b9153cdf6e957ed6
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 0bb62da56dfe4c5c98a9e84f3ab35382
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: c4c446875af642c2a0d6ec78037f9fd0
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: e5f606584c114088aa42704416c2c27a
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 8314cbd97b264dcc9206b69f4e507c9f
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: fa392f1b5b7a46fd8c25c3e22a1c547a
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e9c8d08eaa35418cb19f5b0571a4b810
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 5a3b7199161349a694b9fcfb63f3ba4f
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: b94a32e2debc4689a514949e11417aaf
- **42.49s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 4f4061480f6d4e3c93e64b4851880358
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 6022fc49471748e7bc22251fa00158ca
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 4c250d91127f47079ee9fbe9759d8c43
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: caccfc6ed71040fa9887dd784c035a12
- **42.49s | G2** Entity state changed: obstacle moved; state="moved"; refs: 6773910765d94f5f80f803ff97a0bfb0
- **42.50s | G2** Entity state changed: obstacle moved; state="moved"; refs: 12c580f1eb7a496bb54606e0a1a6d983
- **42.50s | G2** Entity state changed: obstacle moved; state="moved"; refs: dbdacf8b04f54be5b5c65c2868d7e7b0
- **42.50s | G2** Entity state changed: obstacle moved; state="moved"; refs: c01c1b2025154e0188ce20365e538e62
- **42.50s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 65db4d7f7f77431ebeb830ca786fb574
- **42.50s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 3f3402a76ca84f66a2c29e7f93324c5f
- **42.50s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 7a0cad148e044478b6bec7d38c7c7e9a
- **42.50s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: aa43fa65392a4161a1ed60558ffa87fb
- **42.50s | G2** Entity state changed: obstacle moved; state="moved"; refs: cd1b3e0b392a4abb945ea3fb174ec9de
- **42.50s | G2** Entity state changed: obstacle moved; state="moved"; refs: 951793854a9d4b4195e40d0273b37b3f
- **42.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:852; refs: 324fbb9335034214a95ca04ba4c1d4b5
- **42.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 440e9640caf1414b81d8a18aca835022
- **42.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 75922df5de69489cb18a69a64cab1d5e
- **42.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:856; refs: 595a79366ae04313ad34dc48ccd35873
- **43.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:860; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: b4dba4b108e24df1a63ccab38e102398
- **43.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:860; refs: d6b88bcbb1364bb6b52352eac363dcc8
- **43.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:864; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 43.8s; refs: 948b72485970497d8742555b831f5ba9, ff307414012b4637ab153344f1dd1e00, 603c1274a2a24a0ca28eb1c17e40ac2d, +1 trace refs
- **43.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:864; refs: adde6c21e63d4ddfa30a62896c72fd3b
- **43.30s | G2** Entity state changed: threat appeared; state="appeared"; refs: 2ad7af6e39c24900b43c220762ae44a3
- **43.30s | G2** Entity state changed: threat moved; state="moved"; refs: e0a0b96f7ce24fa39114443ec1246981
- **43.30s | G2** Entity state changed: threat moved; state="moved"; refs: 5cbfba1226ac4d0dbd01278c9947dc57
- **43.31s | G2** Entity state changed: obstacle moved; state="moved"; refs: ebffa3145aac499682cc378ff306a840
- **43.31s | G2** Entity state changed: obstacle moved; state="moved"; refs: a411c1ce211148bbbb6d57b370400211
- **43.31s | G2** Entity state changed: obstacle moved; state="moved"; refs: c0db278737094bb48bc7e6e8c3b5bfab
- **43.31s | G2** Entity state changed: obstacle moved; state="moved"; refs: cf7127d0652543678a70855d004916b1
- **43.31s | G2** Entity state changed: obstacle moved; state="moved"; refs: 61d8bf6c6ea84c5e86a4293fa0675df9
- **43.31s | G2** Entity state changed: obstacle moved; state="moved"; refs: e5a95b6bba2744848c4562ca7dbd5f20
- **43.31s | G2** Entity state changed: obstacle moved; state="moved"; refs: ca7220d23ad247aa8351f3afc42290f1
- **43.31s | G2** Entity state changed: obstacle moved; state="moved"; refs: 99a02431024d497a878cd192226cd2d1
- **43.31s | G2** Entity state changed: obstacle moved; state="moved"; refs: f0ad7e61b40744eb9fa519f622085d97
- **43.31s | G2** Entity state changed: obstacle moved; state="moved"; refs: 271f37af1fad457f84f3bd13e67717cb
- **43.31s | G2** Entity state changed: obstacle moved; state="moved"; refs: 09bb9e67f3e34a639a8fc4de6b189297
- **43.31s | G2** Entity state changed: obstacle moved; state="moved"; refs: 98ef9aca0aab4a59a4defa2e24a81ce9
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 217dbd7ba43d4f55a187c6c802feccfa
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 27c26695ba5c452bacf1fac945877b4f
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 95aba732715e47bb8a26082a078d3876
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: c13021c48bb84ddeb8ff7f79860cd3be
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 73a7247d1c684f33aae0401430807ba1
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 7edcc8d261cf49b097b9f9f291c85286
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: b2fffbed64db48beba3468c750c67b3d
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: d4da2cd101ba481f9cd25ad1b577d721
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 60d9650ab1ba41259f8db1577c716ef6
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 65796d7fcdd24090aeffde5ad84cd69a
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 5c4d8095b1174496a84a9b74a1c79ca1
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 71579b9e2786497dade138a0523a254b
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 1f3008f6fb5840dfa628ad2eb9f27450
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: d4845e7d0298482bb256f1f32a4c6d97
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 208f7f684af64f078854ac30f069018f
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 37759e6d33f54fddb1091b1b096995ee
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f7b0488c91d544adbbbcc781cf199e99
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 6c717bacd0634afe90574a96cdd07cc4
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 03042843c34842cf86377c4d4475dad1
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: e6551e0747bb4f67890815ce06256610
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 38b55b431a4a4788a4e08e46f82cf852
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 9b3034e9838548babe090a764e817639
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 09b017f36c27430a9d1340491ae719be
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 5d67f3b4dc434eb8bbf8e23a7c4116e6
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 45da8bb3bc0e48d788e79c0b999a16b7
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 1eda01cdc76d4091bc8bbda8a6ebf404
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 382f5f9aa7ca4b7c839a924b567d7e96
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: afbfc60b5f2c4c6183d98db190b5706c
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 8a68afeeb6ba4129b628375bb15dee37
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 4c4d6562127a4f68b6e39c4fcd95fc41
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: e23e553082c44d858b56fc970f35a2db
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 5eecada2cb16422b89232e575467268b
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 54e6ce1c63734f2eaeb7932b964fa4f3
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: f7ef6c2dea934ed0a2c862519fc2e267
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 514a7760b6e84297b1f524096a43ea69
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 5d1cd79ff755466c9149a31b6a548325
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 14037255a7a640b2930ea6534bcbbb05
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 67d06b5b08804ebb870cfa85dcf3cd28
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: d9d8a2d03c154da0a016bc08f59e5aec
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: d2f7e39bb02d4772a88283993c218c1d
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: 4cceb5bb37ed4fb79ac0b793c2cde2f3
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: b4c5fcc1b5334171ba5550d8a4f536ff
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f2df6b101bf843fbbf54b85aab041805
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: c1314ebbed484c39a668a3e9ddb44692
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 0e76061512af450c805c0193f99c38bc
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 140221a42cd749c8891b5a61f09ed2da
- **43.32s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 8795f21f9c834068b3d521e8f5197577
- **43.32s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 1a48951612e9409a82f72d213947a333
- **43.32s | G2** Entity state changed: obstacle moved; state="moved"; refs: acf024eba18445ce9a7d2c8a603bab26
- **43.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:868; refs: 5965f494611d432e8117d19b8dfa5fba
- **43.57s | G2** Entity state changed: resource appeared; state="appeared"; refs: 42a03cfd0bc648a39c21ecf3786dadc0
- **43.57s | G2** Entity state changed: resource appeared; state="appeared"; refs: b5360883c0e04396b2d3cf61a7de61c6
- **43.57s | G2** Entity state changed: resource moved; state="moved"; refs: bfc7d001c500484aa342a46b08f48a57
- **43.57s | G2** Entity state changed: resource moved; state="moved"; refs: 7663bee6ede040c7b9d893f95449df58
- **43.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:872; refs: 7698d9b52b844d9083c6fafc45ed4671
- **43.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:876; refs: e83524e6bee041ab9465252d76e6da16
- **43.83s | G2** Entity state changed: threat moved; state="moved"; refs: fe2f2dfe6a284d58b7bdfe4613712777
- **43.83s | G2** Entity state changed: threat moved; state="moved"; refs: 4c090e1c8c8c47bcbe300fddcb470de5
- **43.83s | G2** Entity state changed: threat moved; state="moved"; refs: bb3f377041c349aba14249900df8baef
- **44.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:880; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 243a3ac4d57947c0acbe206cc11cdf43
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:880; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: c6db4a1d77d74cf0afdb5f558d87d30b
- **44.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:880; refs: 8eb56573faf14768988d96939dfd86f9
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 57bc1154a0494863a2edb9dc0584d6ec
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 9723b8b2e30047e899946cea76f72ddf
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: ec74fad542f04f37b1b7dd5d8dbb62fe
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: cf1fec36e9174a51837f6a312b5ad96a
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 3a325c17108c4e1085cca8b8e0ee2041
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: c94becfd88db48cf91f9efbf2db1b782
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 5ede4aa6487c4417b3d9bad35fe20cd8
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 61ecde540c4047c880630d88f229befb
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: d4bc5c75bee34b2695d1285108e396af
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 7101a12cb96a4c9292cf5671f9cc4a79
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 896b29860d8749219e147ff6f0490df3
- **44.11s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: dad4fbf29bce4b898f8723c6b1381773
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 654936bafdae4bfd8782ae4d83b1538d
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 3a83d32b077949fc8c2ba8510723ce76
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 6d8c3d80fa9240f7a8384bebb8de92d3
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 909e65db96fa4c85a66c30b4ac0a53ec
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 9190fff598514e799a8582b471a80afb
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: f268585a32694f1b9627605c45127fda
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 5bc4116d5eb94fff81f0a6da01b1d927
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 3961fa25ac584249a9e5f0fc92e1fab1
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 8a486e1394754fd58393a4fb83579178
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 991db453419f4a3a97791aadc5d6ba89
- **44.11s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: b6cb8110e9a3468988f52f2e6d4dcdf3
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: f4ebb458be4b4fb4ad7ea96b807081c7
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: b31ab2eb9f8a4a00b7314f9744cc99c6
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: a9de5f821b664288bb74d08d23a60021
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 2fc63642701242d7b869cd562d2d0059
- **44.11s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 8c511501e469425982a9afe42a42f28e
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: e7bb7ee828db423e99dcb8a13e15b4d6
- **44.11s | G2** Entity state changed: obstacle moved; state="moved"; refs: 6587d1eef4794f3183f6335a5b652bbd
- **44.11s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 604248dc711c4c46ba60a0ae0f82d67b
- **44.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 6ca742a593b942e7b4342945b3c6d3d9
- **44.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:884; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; intended_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 5910c8b2cb8447498a7f8d66dd8db635
- **44.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:884; expected_effect="produce the documented effect of ArrowDown"; refs: 2ebfb74725474578812644cbfd29110b
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:884; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 1070f56fe19b45629dd9409fcbf2bf33
- **44.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:884; refs: e6757cc6d13349a980a7dd464fab8e41
- **44.38s | G2** Entity state changed: resource missing; state="missing"; refs: de6c5813b11248e8a81891896a32a3e3
- **44.38s | G2** Entity state changed: resource missing; state="missing"; refs: 86be480bc6e342c39ca5bc653164d541
- **44.38s | G2** Entity state changed: resource missing; state="missing"; refs: 27229d98d6b84a85a6ee481172b25ed9
- **44.38s | G2** Entity state changed: resource missing; state="missing"; refs: 203c738897cd419db39d0fa5e76a6059
- **44.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 716c527feb274efd85638ca1467506ca
- **44.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:888; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: aabff84c311045dfb22b0e6d90dfcfef
- **44.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:888; expected_effect="produce the documented effect of ArrowLeft"; refs: d55f387daad248a089bf86255d607ddd
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:888; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 85d3599839e44aca9c68bbbbe9a38244
- **44.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:888; refs: 5012f6ffaaab4ff7a7a400e1a67e69dc
- **44.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 2d9b4b01a15d4da4b1a4e356a76ed6de
- **44.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:892; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; intended_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 41974858c876478bb7e93bbac8138998
- **44.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:892; expected_effect="produce the documented effect of ArrowDown"; refs: 7e467c86213d4450a198ebdc9eacec50
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:892; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: d6396110aeb84590aa44350ccdfbd6f3
- **44.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:892; refs: 83ab578dc98f4ad48e6a4b3de3dfe7d9
- **44.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e008e0b778c84a21bf7a0e3fc9d5d305
- **44.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:896; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 53322e7e534446939c56a3359b31d43b
- **44.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:896; expected_effect="produce the documented effect of ArrowLeft"; refs: 6221debe245e4b0d8a1cbbac534c3b0d
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:896; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 81f0381ecf8e454da7e875f12158411b
- **44.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:896; refs: ad38d0f4d9c946cabfc55be0f0ffedbb
- **45.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9b423bae6fd14510aaefec28750ce4bc
- **45.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:900; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; intended_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 592123c6a3d64112ac1d8faf7ea5a778
- **45.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:900; expected_effect="produce the documented effect of ArrowDown"; refs: 4413c4d0e39a494cabcde634949eb21d
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:900; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 6a87032fa73f4dce8ded25512b63357d
- **45.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:900; refs: 33ee2eb3637c45598e636f67291e5d84
- **45.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 1983b112d7a1438cbb4c56d07ba32db8
- **45.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:904; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 10 times through 47.0s; refs: baf5f270ebf14f268e4dd10bdb9bfce2, 8772681a421b41af8cf45d1661daa315, 65a7bd39e5464c0bb0fd1b6b007a4d7a, +7 trace refs
- **45.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:904; expected_effect="produce the documented effect of ArrowLeft"; refs: e96d8fc1aa41486193cdefd096fd8d9b
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:904; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 45.4s; refs: 7e516ecc159e46e9af308e68586520f6, 70882478276f44d585cde3db26a83563
- **45.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:904; refs: cd8c77acf08e44dc9d378a29193b4c55
- **45.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 75fb7375964e4ca08947ac8ca890e92b
- **45.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:908; refs: 1e16636f53af4e5c8d0e2ed29ae18153
- **45.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:912; expected_effect="produce the documented effect of ArrowDown"; refs: 1cb44d67d089458dad990432b82d2867
- **45.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:912; state="success"; refs: e91d696ccc504792bae8605463ff851b
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:912; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 7c80e48b3beb42c38efaf95485159f45
- **45.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:912; refs: d162fca17d83425ea1d7e6c764cc0f6f
- **45.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 34873e33cfd74c49a0274f411b86f87d
- **45.80s | G2** Lifecycle success; obs=gga-1:blarglike:916; state="success"; refs: 53a7aa813e8a4da3bca59e6664745611
- **45.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:916; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 46.6s; refs: 6e97eeb25e84464e929394c882677cf8, 142dd30dd56c4aa2ba56bb9eb1ebbbce, 086943aae2c241c9ba8037f5ab785f8d, +2 trace refs
- **45.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:916; refs: 750126c678cb44f6a1b8b2d38c0bffe6
- **46.00s | G2** Lifecycle success; obs=gga-1:blarglike:920; state="success"; refs: d4dbfb034c7f478ba2fa6eb3b12de84c
- **46.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:920; refs: 57ba21431e914d7a8ab9ef97dc188c3f
- **46.20s | G2** Lifecycle success; obs=gga-1:blarglike:924; state="success"; repeated 3 times through 46.6s; refs: 3b3c38e34d314502ad65551567f57f0b, de4a81c9fac34273863ffebb5edf3181, 3a27059df3c045edbfab1d94d98a775f
- **46.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:924; refs: 1de610cec83a40a5bc8868737ffa3d47
- **46.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:928; expected_effect="produce the documented effect of ArrowDown"; refs: f2e8b7f86ca341c690f38588302f0114
- **46.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:928; refs: 36dd6845df7646ffb3f5fde0129fe647
- **46.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:932; refs: 4e0a19ba3ec84d8cb8ddd964635d6b53
- **46.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:936; state="uncertain"; refs: 51e5f95a487d42098d2d04bca3a7ebea
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:936; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 50.4s; refs: 96ba0d74010642d5b7f9e57775c32fe5, 988c1637b83841d8a6f9772092768caf, d50ee07269d847909c469d1bb389e438, +16 trace refs
- **46.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:936; refs: 44564f315adb4d9ca9be1df29d9ae0ac
- **47.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: cf7a13012fcc42eba2bed13809ee9620
- **47.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:940; state="uncertain"; refs: 2025c88afb774725a862fadb722280df
- **47.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:940; refs: 12d1630cc9a3465ebf099829f471d6b9
- **47.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:944; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 47.4s; refs: 5ba7023639064013abf760fedd7d0c28, 040c030a96e54f1f968faaa3483a4fef
- **47.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:944; expected_effect="produce the documented effect of ArrowDown"; repeated 9 times through 50.4s; refs: fc42cdfc064e401a9f0c11bceb70ff8d, f930115410774c05a2eac5c2d8782cfd, 3d767d42d6534e5e99b599ea6624374d, +6 trace refs
- **47.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:944; state="uncertain"; refs: 4a22a5c284ba410986f1cf9f6a3574f2
- **47.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:944; refs: 6e642acd33e64aa78d7d0b835d0ed138
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ee4f444769e242cbb43f57203ec46e2e
- **47.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:948; state="uncertain"; refs: 0b01319d066d46f78372701478d5435e
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=133 (+48 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=133; refs: 83b6f45f865b489990bb3f20c38d364e
- **47.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:952; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 15 times through 50.4s; refs: 0c312554cf80472ba6363d6f66458b2c, f426515cde2c4ce48626065c76318009, 6c53a286a50c4e9483e960e7b3db1563, +12 trace refs
- **47.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:952; state="uncertain"; refs: bc9650cf255a480abe21a6d0e52ffcd1
- **47.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:948; refs: b6b9526544db408ba16f80237fd308d2
- **47.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:952; refs: 06ea9e4ef38e445392f202da6efb34fd
- **47.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:952; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 695bc77e74e045e5bc89dc9749b0a887
- **47.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:956; state="uncertain"; repeated 13 times through 50.2s; refs: 23ec6bbdc79440a78604d94f2ccd1e1b, e58b4f30a301445b808ddcb7fbb6dbf4, aa985899f94b43e6aa675f98fe8f03e6, +10 trace refs
- **47.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:956; refs: 40445ebfcf004f69af6db2c25dceb506
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a5aa395c3b3144238d90208a430accd3
- **48.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:960; refs: 47ac1e5cafb4485db42a1ee8c0a6c9dc
- **48.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:964; refs: 1e186a441c9749ffa3b2f971445c0899
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 975a6021c6c6452c886708967d7717a3
- **48.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:968; refs: 17718252890e4a1d9be6174af2d948a5
- **48.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:968; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 416b0877e67d4e9eaf8263493a2aef4e
- **48.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:972; refs: fbe7088326b0492eaafe13b001ba151c
- **48.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:976; refs: 35732d2414eb4505958feb4a59e0b8ed
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ffe1bb3a06b44e24984b28d35b1f471f
- **49.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:980; refs: 5e8e0c68a5a74ab19a78644ce5d38d94
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+49 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 055b353cc51e40d0af21aef5ebd590d7
- **49.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:984; refs: 1f87937e4dd74d66898539b4856be3a0
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=162 (+49 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=162; refs: 7e0271fdcdb747628517612bf0597882
- **49.40s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:988; refs: d0188e33e2d943dc8cf93deaf3601a9e
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=52 (+64 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=52; refs: d370776bdcc84fd28710428463dd6164
- **49.60s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:992; refs: cb0e8f4f6185448d85a0a98545fa9aa4
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+49 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2b8e916899f14bb781cffb73514aa313
- **49.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:996; refs: 43a9fd7c602d4b919ae206844c7aaaaf
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=49 (+64 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=49; refs: 2b1f033075144f57a3977a54332225ba
- **50.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1000; refs: 418b7a83ca8c4c99b618680bb7b53391
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 1900cba901f542b48f88d0f8ef965d8e
- **50.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:1004; refs: 18cafeee0e4946a1a1a042ed544d3892
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: fba8d8929e9f432a8d1c8c3b389c7ea1
- **50.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1008; state="active"; refs: 99db0a1390694cb1ad29257c96abc8c4
- **50.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1008; repeated 2 times through 52.2s; refs: 24d99bc62e924841aed62391d0433149, b59f8a1c62734ff18ea3142088ab0d19
- **50.40s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:1008; refs: 8c6a3d2158594e92830c06a50fb26c90
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+49 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 6315630b977045aa9c8203c0e3e6d4f0
- **50.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1012; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 47 times through 59.8s; refs: 5b925b8d679b41359c7ea480ff0f3b49, ba3270c194424f1c9b4f0e06d65862b9, 3af0e9f0de304ee69c1f11ac5a8d1aba, +44 trace refs
- **50.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1012; expected_effect="produce the documented effect of ArrowDown"; refs: 4cc79a5267a34b1bae67c2a0500d9677
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1012; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 41 times through 58.6s; refs: c02bc285ee0a4eb380a8df3b81d72e8d, 5a010e103bb24ef98b59e5141c875a4f, d9d921d509d0405fb1966010f3354e00, +38 trace refs
- **50.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1012; refs: 72f86cf00375429ca49355ac77ebc9ce
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=49 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=49; refs: 2b6e6835d4864a9fbe1a4c4b27e60c01
- **50.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 899a92a5b8b645cab652b8f2a7ca7d07
- **50.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1016; refs: 6995f4b3d0594d27aeb21e86dff06562
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3a056f78364f4370b41b5bc4d7dd27cb
- **51.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1020; expected_effect="produce the documented effect of ArrowLeft"; repeated 12 times through 55.4s; refs: a3f683652199477fa24bdc543800f73d, 08870e465d1741f294ad0da19beefefb, 8783c9c2e48f4bb4b33e54e0c912bf7e, +9 trace refs
- **51.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1020; refs: 91a00f92e1f54ad1ae851dfc7aa0740f
- **51.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1024; refs: 566953d87f244fe9908e42d690788dd9
- **51.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1028; refs: 152343f7b0d34ab59d0f9c42ef8acb43
- **51.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1032; refs: 59c8832777244d6db4b4cd9cdb766838
- **51.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1036; refs: 3209efa6bbbe481f9d6ecc4719e2e284
- **52.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1040; refs: d59aa41e5293451f8ea988d60d94e995
- **52.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1044; refs: 4af9de01104b4a8f9eb478e76a5dfa95
- **52.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1048; refs: bcb0358c2094451a86afadeee74cd866
- **52.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1052; refs: d5bb34da7940495e9bbfeeac6598b85e
- **52.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1056; refs: 0ddd5e463eb64d52b3d4c963428dd83c
- **53.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1060; refs: 940078b1df87405e80ced82c23abae19
- **53.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1064; refs: d41bea2b7ca94451a564d4cf4bbf058e
- **53.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1068; refs: d8d9c148d95748f59383fabc568c4092
- **53.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1072; refs: 4f3bf290e2bd43958fc6ee6d9b5d442a
- **53.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1076; refs: 7a3af89dc35643239ff173ab9d690901
- **54.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1080; refs: b9bf958efe314a678a3439c42650c03c
- **54.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1084; refs: aba149896bcb496ca53e7c4ad07ce8ad
- **54.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1088; refs: 29d9bae843fa4eb5a912def52b7d3edb
- **54.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1092; refs: f303f110608642ed8a536ff095816839
- **54.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1096; refs: c5b2116f59a946fab9300e0ad5bb791e
- **55.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1100; refs: 976240865daa4d46afeb11d62d7d8cfb
- **55.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1104; refs: db5829df8c39443fbedfca20e4e4d7b7
- **55.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1108; refs: 5d20a0ea2a104504ba065e07c69c6d0c
- **55.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1112; repeated 2 times through 57.2s; refs: 4bb94d48ad274d8db6a1328f03c640fa, 7bc6bd7886064ba08b070468e620fa1a
- **55.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1112; refs: b4fad504684a4a2f8e25a8d3dd7302ae
- **55.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1116; expected_effect="produce the documented effect of ArrowLeft"; repeated 21 times through 59.8s; refs: e1048d8bcfae4d6bbff6648398b54b88, 2f2be64523bf41bdb418a440b9cda9b4, ddeca73ccab5432489e925326306c3d4, +18 trace refs
- **55.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1116; refs: da40d57f713544db955480a185efc359
- **56.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1120; refs: 86962a12df8a455d81cd23e09b44267e
- **56.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1124; refs: a42c23ad4deb49b181440408cb08c164
- **56.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1128; refs: d9db97a636034d9a8d3309367130609c
- **56.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1132; refs: 7caab2d2125945a8ab2b0f00905f3126
- **56.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1136; refs: 2697a0260668433a9b6b584f5bb2adc5
- **57.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1140; refs: 894279eaba3e43c4be3784d741a11e2c
- **57.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1144; refs: bfb2cc7416304286a92cc1a6c62de729
- **57.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1148; refs: 587a29fd00d4417d9212cf62ac6d9f07
- **57.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1152; refs: 63973ae506e34c118b3f3a12323ac191
- **57.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1156; refs: 992536435cf54767b33bf1e0ae0106f0
- **58.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1160; refs: 639378694a9d48779a0767042e332cc3
- **58.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1164; refs: df7af69ce4a74d17852ff53668ed127a
- **58.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1168; refs: ce71af18c2794bff8a67e6d6245134df
- **58.49s | G3** Tactical recommendation selected; obs=gga-1:blarglike:880; changed_cpu_decision=false; visual=unclear; refs: b8c0fd36e0844de58fce44183595d37c
- **58.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1172; refs: dbad108a86b74bdba1766eed2434803a
- **58.75s | G3** Tactical recommendation selected; obs=gga-1:blarglike:884; changed_cpu_decision=false; visual=unclear; refs: 45e998633a374a35821f8e09ee9cfe92
- **58.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:1176; state="success"; refs: 241b8e0dac174654a22b8034fb946ef2
- **58.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1176; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: fff669bc747c4e8a8f6963108fe5ae5b
- **58.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1176; refs: 7b5de0fc4a22430fae5ab72a62c6f5a3
- **59.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 6bc7fe6965eb4451a8ba31653e900329
- **59.00s | G2** Lifecycle success; obs=gga-1:blarglike:1180; state="success"; refs: ff7690ccdbaa41a9a060bbca5bc34284
- **59.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1180; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 59.8s; refs: cf2d1b811e2947eaa9d3a43fde32e834, bd2ffa4882624e1ebf9de7ea9f3f2b2d, aa90093dc83e45c08926e7087b0fefcb, +2 trace refs
- **59.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1180; refs: f14ef3e32d30418eab4a4f2a48e05cd2
- **59.02s | G3** Tactical recommendation selected; obs=gga-1:blarglike:888; changed_cpu_decision=false; visual=unclear; refs: 49937d4624444385ae1cca209882d3f0
- **59.20s | G2** Lifecycle success; obs=gga-1:blarglike:1184; state="success"; refs: 55eb07dc2ddb40b2a286e3ed16184841
- **59.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1184; refs: 3417bc4a37b64d8281e169b6b6d4171d
- **59.29s | G3** Tactical recommendation selected; obs=gga-1:blarglike:892; changed_cpu_decision=false; visual=unclear; refs: 340d32ebbdb84c278a0d67845f33d8d2
- **59.40s | G2** Lifecycle success; obs=gga-1:blarglike:1188; state="success"; refs: b2d4d5dc5a3d42e4adc7fff1aa92c0f1
- **59.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1188; refs: 58eafec731b7407990361a7a3a4cc71d
- **59.56s | G3** Tactical recommendation selected; obs=gga-1:blarglike:896; changed_cpu_decision=false; visual=unclear; refs: b2711858d49a49d2a2a9062e0cd914f2
- **59.60s | G2** Lifecycle success; obs=gga-1:blarglike:1192; state="success"; repeated 2 times through 59.8s; refs: 0648887b714a43c78be655c38280c152, 0ae5ffdc1d504351987c68b4d8e91b99
- **59.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1192; refs: 2645be4df7b149c2992af11291145113
- **59.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1196; refs: 14756a7519ef41b6917136cee9b433d7
- **59.82s | G3** Tactical recommendation selected; obs=gga-1:blarglike:900; changed_cpu_decision=false; visual=unclear; refs: 058ab5ff28af470eb7dc0e1b6d0eb3f4
- **62.62s | G2** Entity state changed: resource missing; state="missing"; refs: 14c945ca21e340148a9b72f40c48c186
- **62.62s | G2** Entity state changed: threat moved; state="moved"; refs: bc099b630d8440a5a74ca6025c235159
- **62.62s | G2** Entity state changed: threat missing; state="missing"; refs: 6d16c6b8875641cd9a0f6d0fefa4c6a0
- **62.62s | G2** Entity state changed: threat missing; state="missing"; refs: a3867ee0d87a4a4aab4d4c1709cbdc3d
- **62.64s | G2** Entity state changed: obstacle moved; state="moved"; refs: dc8007630ef741da98def47968b9add8
- **62.64s | G2** Entity state changed: obstacle moved; state="moved"; refs: 47759f3e978b43bfae312d44e387fcac
- **62.64s | G2** Entity state changed: obstacle moved; state="moved"; refs: 837cebce5d9243af97ad7f868a803915
- **62.64s | G2** Entity state changed: obstacle moved; state="moved"; refs: aa89b4215c124b37ae6acf1e14ba1a5b
- **62.64s | G2** Entity state changed: obstacle moved; state="moved"; refs: 77c09bcf10b04b4f96cdaff0117d6fe7
- **62.64s | G2** Entity state changed: obstacle moved; state="moved"; refs: 5111c335d52248f3968c8282d103c5fd
- **62.64s | G2** Entity state changed: obstacle moved; state="moved"; refs: 5b43ca20c7bf446ba359e3bc76a4fcd9
- **62.64s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 499bd01b6d6f463aadad5accbecd2001
- **62.64s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 2b2638a187ba44ab862dc64919d7c36c
- **62.64s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: dc1ed6deb48b45efb2277e27b79e4bfb
- **62.64s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 8d33433d9282462485d34d08b92b41d2
- **62.64s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: de773d17b6be4231a4d166fd167c7116
- **62.64s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 40820ff0719c43169b83beb031a701ba
- **62.64s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 85ba326af850465aba68cae23864547a
- **62.64s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: c478bbcf705a4056a2a7e5fdbb7968dd
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 98895ffed22a4cf2be409fee41480ff7
- **62.64s | G2** Entity state changed: obstacle moved; state="moved"; refs: 0aeb9e3e0bb54c81bab12fee9969e818
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9bb798f0b54c49f9866d29f3f5777a4d
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 250872e98c79400abe7638fec71ad58c
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 359e76ae79034fb88030ef6301b30eac
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: a35ce696e3934a50992dd9f1a04f401a
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ffb386d880814d97abc23e808bf6a7f4
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ffe27d956ecc469887a14895319b44e7
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: bb1021a18cfa43b8a3772e0b8e54908d
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: d857ad591b2445e8a59ad4edd6c12016
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ef73926096e24ec9808a3e36aaf9a7b4
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 1910f586d4f84287ad842a6eba30f18d
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 42a21b58da00422da5e0256c25ee3457
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 0cef78e105f448f4ad788c8935b8cf68
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 70508aa1a51b4812a4fef65c89e9a7dd
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 1d65be5b459e4f08809ef7d6bc332a7e
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 5041b5057af84ff18e41911b3cd0240f
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 3d7bd6bfc8844209836f68ca4e71bdbd
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 2d0590e0b392480d851081fc4f77e47b
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 7f27c040777f45c88dfccf471eefab78
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: a9f37d24bf594a1dac6d485937af38ec
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f0f460435002445e86335f29babfe1ba
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 6a2c58656259448dbdde682c864c0126
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 6c7aefeb745940f1bd623bccf211b9cd
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 3ec61747cc8f4018b23fc67f7625a1d1
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 2abd8b3dd29b4c239dd70c7f8638a195
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 61b1336c24a341e1a7492a54871f0ea7
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 337c0051587f49c49249417a2bc2e104
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: dbee5fc9006e4bae8df2b5f333fee674
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9c814be7787e428da6197a9cea54da10
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 7eae299e33734f7f9f229757ec70006f
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9c23b34ec2524dd9aa8586a50be271f7
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ca5329b9606a4e78857daa5ad307cd5c
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f84b7b9243fa432f9eb8852793852d4d
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 27a7701bbfe74b63be674c35bd255484
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e72bda73b7844a0ea457fd82d0e50797
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: a2f2437fc5aa4b62a9216306701097da
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: c2fa88b77f714b219b6a5c8fafdbe73c
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 8dd191c4065f4a98af57e81a1652509e
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 37bebf9eb2dd4756b7561bf92f93a398
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: d40a1b95bddf4e51bd3d4fa2bc4ca815
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 66e9d6b239574bf39b6431ed226a144b
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9575882b9a1e401b9ce18545ab797f7a
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 15e53c990bf24c11b90d07519b85c8ff
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: fff2395a33704cad98384b32dc7ff2a3
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e9d6bc2a833e44978ae81ac05c7186c7
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 6c929b371b544b1faf55178b18b0360f
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 844f9750aea640098eee828de24553fb
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f80a02b8a9bf4d14b6c981776620ddde
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ad522c53a0c949e4aec9b9a479fefba8
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e5e677a282934b26b37c341a73278284
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: aa77ab474db646ac88cae6d33ea96f2b
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 16e6be340cde4addae8c909d399afa23
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f5984f4883ec4bcbac32a2497adbc504
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: a53d27f33850474881bf45c9cd78249e
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: b35f7e336dde464784e51889465ee1eb
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e9369122acae46bf82fe8eac4be52836
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ed4db2a06f4a4bb293d4604e91234a93
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 5fa6be4c20454d31af40e3a50690441e
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 1084388cc92749bf802abc7b496567ad
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f7165c4945b54c7c827762171058aadd
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: fe179d5054374134986e11d54995c0f2
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ec9d79753e964071b8aee7c72367b702
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 036b5df8c77c429e93e6bdb8383aeae4
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 024d7364ca6c4fb78bc0d6a3aeab620e
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 5a857981775a4978ba88259e8a5f741f
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 49faf965de634ee7ad6fb0fcbd167aa5
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: a90203824b8c4434ac36f9eb8cdd3b2a
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: d2c65427c9c7441587aab23c338d248d
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 786ffda6a1874cd19f59acd90c7fe10d
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 1a85142c771a438daeff6803bf44213f
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ce39365ee0a64178ba25953640411649
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f3330f2cca294f8c853b65a1efe4c3c4
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 89b21d35253740d1aa015c2ac56387e6
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 01754677f6a147b0b169c8cbf1dcee6c
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: bafa40ad57b04939bc06600a4edab95e
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: a9e787776e434bf4bf9a13f75e29c1e7
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 71ce622a6e684f9e9a218542f7d288bf
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 88f099ed8e5e4c16ae3f4dab64f017e0
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: a725bd56c3514d8c8b41bfbe77cf50b9
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 264e7819d1b04139b19e7a4460cc4f83
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 054d87c20d944f6eafc56449ca0c29b9
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 73e251017bc849bf8c7d8d07caa9708b
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 726df87969134a6cb1bea6fa77065b61
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 65577744d74f4c04bb137158cef25190
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ece1033e472e41e288ed5498eb443730
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 78933fe2cd9d4151aecbb3df3e2f45b2
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: c6d16ba5825d42b1a9d01acefc35db65
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 558bfbc46a5e49588beedf5d9ffe8a42
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 85d498f1eb4143329a9a0fc132a0e8f1
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 2eba4d2277c1422880110ebe01f32a1a
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 36b2f638e0ba4d5b9245125576dd4b90
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 493cdc662a724710aa8937f33697d4f6
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 5f9b5c3de13e40a499e245390a06dacf
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 68cc9f89cb8b4a008137c65cc9f22bb5
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 7622f466cb4041edbce2044861e8e338
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e5a8c61200b84efe9d3f6cfd63daffd2
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: ae69d7500cb243d49ac1122ea696cfe0
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 819b8e50eb224a98b7ef1bf81565e8be
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 99cdf9f0b89344999812dd0c39314613
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: c0bbd0493120419f9b5b7e611d1f2167
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 902f9678db26467dae348aad90260da4
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 85001e8dfff548949a527d243b6d82ed
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: afc462858bee45f786e2432039a4a173
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 594754f750bf440bb4e0c01b5cd9c357
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 53884925157a4e6e852cb7e4b5ec38ac
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 1e704374ed9c47ff8791fa5fbc4e1d86
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: cf3e5025c54e48a68cd5aef0a519839e
- **62.64s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 98a756fb40ab4422aff0597dacb65396
- **63.53s | G2** Entity state changed: resource appeared; state="appeared"; refs: eca107720218472c88d85679db015e8a
- **63.53s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6e6822bf08ac46a69b61236a93a82180
- **63.53s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e168880bf6ac401a9cef1d6eed7bbf98
- **63.80s | G2** Entity state changed: threat appeared; state="appeared"; refs: cde4c66c97be4cb98423af61e354c75d
- **63.80s | G2** Entity state changed: threat missing; state="missing"; refs: d4a0ecdfd506471b8bd14460159aab88
- **64.09s | G2** Entity state changed: resource moved; state="moved"; refs: 6334986bda8f47728b923c2ca8b3ce78
- **64.09s | G2** Entity state changed: resource missing; state="missing"; refs: 98a855d40bff4bfa9bffe6873030fea8
- **64.95s | G2** Entity state changed: obstacle moved; state="moved"; refs: b27ac605621e446da3739757e7f497ed
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: af307753e9c6494c8d547e6068fec2f2
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 482a1dd4a1f6404c9ddd0faa559b4814
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 2f342d9dc67446d8b1bc48c7df5d1c48
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 26ca9ee0e9da4c889df18f053bf9c7e1
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 6476a7b8c4f14e92970f59ddd5022c03
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 4f665c4e55d049a0bc2dd92961dfee92
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: b53bf7e3d65b4ab580f259bcf97ea79a
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: a9bdc3a3c36c4e7bbe67ec6778f30ce4
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 97d718d607ba467298063ead0ef38cec
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: f4c50508434941789a8b2825354379b7
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 12fb337dd81d40d497b9a337a9789e00
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: a650accd002d49dca31f0997d656e2d4
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 9750106e3aaa44b883d0c319b8cabb9e
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 6ced9a3d54da49bab8ee9cd9cb01cc29
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: a49861df2d974e648601fc298a08e7f4
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 33ad9436f25444a792106113036d2927
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 8855d21f61084502b1ff4a6c1b8f7239
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: e6397449006b424aac69c0f396c4719e
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 4975871474464c09889aa3c7f20cdabb
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 14f231ac81bf4e50b96a2b8cc283d653
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 1fe8947547c64b2d8ac05c1622504f99
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 0a90f6e38565468eb19e05935c3e8c83
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 4c250437b484424c836331d68b5d2715
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 281bb829820346aaafaa5b58ae3c835f
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: dbf5467b13f44eee876ac691d9a0906d
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: dad0929f6171499686d994e4034f7c24
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 3fde95abcc404c1b9fcd2e5a94cddfb0
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 369351c5bee545318aa16a14ceb8a827
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 187e7d4d6f874b7ebb4c923239e1047b
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 46ee78bd091741c29aeefcb859c1fdce
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: cc53dec03056423a9c5fb1e1e040c899
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 79e1b8345c964f3d90c57a810ad0f0cc
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: e33abd81b2394e09879dbbb9307c4051
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 2c3e1e666db44b819ddb42b9c9bc42d5
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: c95586d5ff8144088d83d8309d7968bc
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 5570c0c702db4ff59fabb67c56f6b4d8
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: adbcf133f02a48dd90041c68d0fb476f
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 909372ec352c4f23a05b7e37b509019d
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 2522690104ee4b63a1df9e8f1fa4c9ba
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 92eb73328027410c8c2e93e8c5c2b63d
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 917686f0ce8440f8922ec10070642132
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 8a25a9ed6519454db5f15f180ac7d18f
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: be8f786427824d269cc30d72327c0542
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 68b959141c4f447cbf538e729f0002b0
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: f6331a3152844b6fa069fd939c139b62
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 39d18fde12cb4be7a49023742ed67264
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 0e63461b420e430fa582573aa79d38a2
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: cb675ed32b9a4ae391e86987833dbffc
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 1bfeaff5d9934f3d8ef0657588d006a8
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 97a9f2d38b354c2c86ed9ea5fc18c142
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 52e5099f137b487d860371abd8282fe3
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: f64eddb864cc4674bf45323c42e01dd3
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 0bf88e72285d479cb3deb23bb6c43f21
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 73919f8a4731494ba7b180f7c8d46434
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: de554c87bfd54ab583256404fa60645b
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 164e8ff4fb854c8e82148f853d055b95
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 8d4c647ec1a24dd9a369794ed4a20a2c
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 5ae67d073bda46bcb7590b16e3fc0be5
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 6ad62d3c105a4e6c9e43fc784b875999
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: d9efaede8d514859b0d43bdaf04dd4d0
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 66b2605cb95941fdb7560a4e62b637bd
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: d91fda2f4da84c57a2cbac10934602bd
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 8d23e1c7608a471dbe3d01c10f345491
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 41e3748c395f4b6bb5ecb664f7c1c75d
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 4e3ac11838d34e0f833507930e3ccbc6
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 1bcf3db4e4e048eda31e8821e4e477bc
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: d306f31e72044043836995d6929a2b06
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 8a19ca4310a04588935a6b852144258e
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 53c6117ad6224df19b30817cd758349d
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 959538de16e74cdca33c2267b0eb8643
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 497bf9eb858c45b39451746e3838ed7f
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 8bc49a7ab67c46da87d26a9a6b3c1393
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 627b724db82f4548a83e45b2b5464875
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 8595c693d9dd428683b651e7d74fb760
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 517cd41efa154495b99577c2bb0adb67
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 67b8486105934eedb292952d7043b6df
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 3866f43e82be4e20866f20cd1246b505
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: efdf98b298d94dcb851e6d34f025d8f8
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: d11e188c3d354105a875e4b799cae171
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: ea8e4d420b3c4206a49b5268dadb697e
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 222fb4678f7c4781bf43115e099545bd
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 2e32c5244fd04f56a4c009c598694107
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 7f7258fa1a3447a1a4fcc0e1eaf957b3
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 3925b73055b94627aefae8ce55e2e9f0
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: c97784bd03814579a379758e933a307d
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 67beeec3aa0a437daf241a4c14f33be9
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 9adde30207b8461585f531e6c75338ac
- **64.95s | G2** Entity state changed: obstacle appeared; state="appeared"; refs: 257f68d9b3e24b1eb9a6cf0de5420ba3
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 1a6319fe0a7d491ca089edea653e87b2
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 778b8d9aa1bb484c8265cc8812e660a3
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 7938ab6f77eb4769af0116e4a25c52e7
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 17b4a35363d7485787066c568147b7bf
- **64.95s | G2** Entity state changed: obstacle moved; state="moved"; refs: d4c90616adf64dfe9ede854bceb7a7ae
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 2aa1def5542644ed91b42ddf5cbf2de2
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 4ece1c146b274cf4b98dd4233c6a307a
- **64.95s | G2** Entity state changed: obstacle moved; state="moved"; refs: 96f5d1b48cb344238e3ba1c29dafd34e
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: d41f7bd0f6214bbdae55d9449c5abd6d
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 71e5fb09eb3f47d5beb20833977a5d58
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 8ab91c523726400aa0f410983cc2407e
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 02dfe5c2b1574a3abd037b25b73cc8d8
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 1cc5e01b75b14097a6ba7f45a7af8fdb
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 8a22d122b05d451fbb204b8e9f03097b
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: bc6e259aaac5449594d2f6a385193348
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 1dbb856f35614e73892e53cf47a12fb2
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 068c177958864b7fbc5056e08b6ea1d0
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 5ce30f294793431d92ea8fb7b06dac3b
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 7b38da7b94cd4be4b9ff874ff4c74ba7
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 2d7d85faedc84b09b49b42a1f5d9c529
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 12eeb1356e9b46b1bc582d089ef80cd3
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 166e99a528c248999ec1fcb5e19dd4e6
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: b3077781d3d14495a6f4f1f2ab6e2ba7
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 7e963309ba5e40d9b4c878c8aabc74cb
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 59cbb2ecaee6400592a0638f2d239bd5
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 537ec91b24054393be9c16cf87e92d32
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: c4781ee0599e4692a625a0f8fa1fb8af
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 9966e6b5a56e41a5b61984469902ccc7
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 35d749552b804e2bb78e0eaa14a92664
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: 29098049c0ee42f49a9fd3a9c9a43967
- **64.95s | G2** Entity state changed: obstacle reacquired; state="reacquired"; refs: c47117174e1b42f3aea8de8e1c2eaf66
- **64.95s | G2** Entity state changed: obstacle moved; state="moved"; refs: f7968f24c4284ec6b5fb31ac5a02634c
- **65.19s | G2** Entity state changed: threat appeared; state="appeared"; refs: 924d972b776944cba5bb93e2298bf800
- **65.19s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: ae66a3350bb34bfdbf766778dfdb5130
- **65.19s | G2** Entity state changed: threat moved; state="moved"; refs: 8966f4b581b84005bf43e481f824f0b8
- **66.54s | G2** Entity state changed: threat moved; state="moved"; refs: d46a0807d7b5408a88946f43b6b35951
- **66.54s | G2** Entity state changed: threat moved; state="moved"; refs: 86ad69f3bfba4024b3834839f9c272b8
- **80.50s | G4** Inputs released during interruption; refs: 1aa2ff616f864d84b8629e0382314e36

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 1 | 0 | 0 | 0 | 1 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | unclear | inconclusive | 0.62 | associated | `a68b06cd400249b980fab34d3745dd74` / `gga-1:blarglike:772` | Both linked images are retained. They show the player in the same apparent position, an unchanged score, an open-looking rightward corridor, and a wall-collision message already visible before the paired action. The objective requires gathering resources, but the screenshots do not establish that moving right was the best available route. | input.dispatched a68b06cd400249b980fab34d3745dd74, learning.action_trial 2d5f052f67554ed98c663b56f3e06685, action.execution_feedback 0f2ceac79c5b41d48ed05d2bd5a5da6a, data/experiments/V10.2.26/20261208_1627/episodes/20261208_1627_r01_01_blarglike_blarglike/screenshots/frame-000000772.jpg, data/experiments/V10.2.26/20261208_1627/episodes/20261208_1627_r01_01_blarglike_blarglike/screenshots/frame-000000776.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `145.264s`; investigation duration this resume: `546.695s`; cumulative investigation duration: `546.695s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1156.275s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-PLAYER-IDENTITY | incomplete | incomplete | 173.652 | 200.0 |  |
| V883-01 | incomplete | incomplete | 119.819 | 200.0 |  |
| V887-04 | incomplete | incomplete | 197.496 | 200.0 |  |
| V887-03 | incomplete | incomplete | 55.728 | 200.0 |  |
| V889-05 | deferred | None | N/A | N/A |  |
| V10-VISUAL-QUALITY | deferred | None | N/A | N/A |  |

Codex reported 6 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


