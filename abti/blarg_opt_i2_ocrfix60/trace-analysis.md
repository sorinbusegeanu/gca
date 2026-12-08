# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.17", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 22.21078402362764, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `051d5152b1574316b8f59d54ae0287f7` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ed036d0075854cf68a98e5bc0fc8cb9b` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a380d5b1862740cfb65633364acacc15` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `28167166ae364930ba783a7a26bf07d3` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0afe6e66785d487693067b10568d85e5` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a0a8664166224c57be00d4049f92921e` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c65202eb362846dca954930b456450ac` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `71441fe4b0f947afb9b87eeba476fb71` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1bfb62f775a6402a875c29f327cb61ee` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `25a8ea4ef03a43f98cfdd965b4c708f1` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3f51c788861b492ab29f7e291dcf1b4a` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8b4b0a01772c44dc9b4c37193b129726` at `2.6s`.

### S-02 — Input-grounded player identity evidence: WARNING
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 0, "physical_input_events": 272, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `097f057444fd488b8f376aaeaedb0974` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `27337ae69f294581a057eb23d5a9ac81` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `317d0883c75f47269c6e0f2b19b1285a` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b7f3ce084dd84a6583f4a20ba1373263` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f1c107f0de5b4be59aab25d51d585924` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `84d420ef2c8b46149ae975b98499bc6e` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `33a1baba57c747a59c32a9d98dd188ec` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `96d20c2dd0d64a21bd43868f7a35296a` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `04c8bf08903749688ddc1e069ddb992b` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2a55b4cda4fe4fff94008d13194e1223` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `27961c7fb409440cb35e68a58013a28c` at `3.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f615f6bd794341129eb6f0f3ae57ede7` at `3.8s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "blarg_opt_i2_ocrfix60_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.16"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5756, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 3, "samples": ["TypeError: cannot use 'list' as a dict key (unhashable type: 'list')", "TypeError: cannot use 'list' as a dict key (unhashable type: 'list')", "TypeError: cannot use 'list' as a dict key (unhashable type: 'list')"]}, "inference_latency_s": {"count": 1, "samples": [19.98129834595602]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 5, "rejection_reasons": {}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 942, "prompt_tokens": 26579, "total_tokens": 27521}}, "bytes_written": 17544194, "dropped": 0, "dropped_essential": 0, "events": 5694, "finalized": true, "flush_complete": true, "flush_duration_s": 4.0727085433900356e-05, "instrumentation_overhead_s": 0.7931213213596493, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 8, "saturation": 0, "serialization_s": 0.17986491799820215, "total_instrumentation_overhead_s": 0.7931213213596493, "trace_bytes": 17544194, "trace_writer": {"bytes_written": 17544194, "dropped": 0, "dropped_essential": 0, "events": 5694, "flush_complete": true, "flush_duration_s": 4.0727085433900356e-05, "instrumentation_overhead_s": 0.7931213213596493, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 8, "saturation": 0, "serialization_s": 0.17986491799820215, "total_instrumentation_overhead_s": 0.7931213213596493, "trace_bytes": 17544194, "write_errors": 0, "writer_busy_s": 0.6385285721626133, "writer_terminated": true, "written": 5694}, "write_errors": 0, "writer_busy_s": 0.6385285721626133, "writer_terminated": true, "written": 5694}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.076708, "p95_s": 0.086, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.013806079137342163, "p95_s": 0.017836518003605306, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.110764, "p95_s": 0.1271, "threshold_s": 2.0}`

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
Value: `{"completed_requests": 1, "failed_requests": 4, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 5}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `536138b9f71f4172a7d3576942c78312` at `7.199705276987515s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c28bba5f6ec04031ad6f17c9f827bb0b` at `37.80667134304531s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `21273e852a2f4c398d01a945a1e37fc6` at `43.87445569608826s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `045558baf6714f5b9fd0ab7388984662` at `80.49687551800162s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.8705744979670271 s; successful requests 184/184; stage samples 734.
Value: `{"recommendation_age_s": {"count": 182, "mean": 0.7235058745731354, "p95": 0.8705744979670271}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 182, "mean": 0.7235058745731354, "p95": 0.8705744979670271}, "inference_s": {"count": 184, "mean": 0.41889523040520976, "p95": 0.4319578279973939}, "preprocessing_s": {"count": 184, "mean": 0.013404305787686177, "p95": 0.027256909990683198}, "queue_s": {"count": 184, "mean": 0.13941510330946388, "p95": 0.2633015760220587}}, "submitted": 184, "successful": 184}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 3, "cpu_agreement": 0, "dispatched": 178, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 182, "selected": 144, "visual_view_counts": {}}`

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
Value: `{"deadline_comparisons": 1, "games": {"blarglike": {"count": 4, "median_s": 13.452450552504766, "p95_s": 27.49850766605232}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: FAIL
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {}}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8b70eba715ba4c7eb8672bbf58ddf983` at `0.4s`.

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.20875420875420864, "lifecycle_s": 59.4, "observed_s": 12.399999999999993}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 3, "cues": 17, "unattributed": 3, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": "gga-1:blarglike:8", "objective_request_delay_s": 10.047813508077525, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike/trace.jsonl` event `549713f5bf114ebaa4692a2fc82d2fd3` at `Nones`.

### E-06 — Strategic intervention effectiveness: INSUFFICIENT_EVIDENCE
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 0, "association_rate": null, "associations": {"count": 0, "samples": []}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`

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
Value: `{"context_reuses": 0, "events": 355, "malformed": 0, "scene_transitions": 0, "trial_events": 355}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 222.12 | 0.008954046163223558 / 0.011629218002781272 | 298 / 0 | 268 / 30 | 0 | 0 | 268 / 0 | 272 | 0.2357006998221657 / 0.25692331802565604 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 184 | 137.148 | 0.4324543403946218 / 0.45334528398234397 | 184 / 0 | 144 / 38 | 38 | 0 | 3 / 3 | 178 | 0.23481477946670873 / 0.2586257120128721 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 182 (100.0%) |
| Strategic LLM | 5 | 3.727 | 15.054206851004285 / 27.49850766605232 | 1 / 3 | 0 / 3 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 3 (60.0%) / 2 (40.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 272}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.008954046163223558 / 0.011629218002781272 | 298 / 0 | 268 / 30 | 268 / 0 | 272 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 184 | 0.4324543403946218 / 0.45334528398234397 | 184 / 0 | 144 / 38 | 3 / 3 | 178 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 182 (100.0%) |
| Strategic LLM | 5 | 15.054206851004285 / 27.49850766605232 | 1 / 3 | 0 / 3 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 3 (60.0%) | 2 (40.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/182 | 0.0% | no attributable action-effect or objective-progress evidence (144); recommendation rejected without an execution outcome (38) |
| Strategic LLM | 3/5 | 60.0% | no accepted, applicable guidance influence record (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 93 / 0 | 132 | 132 | 0.0 | 0 |
| 30.0–60.0 | 150 | 91 / 0 | 140 | 140 | 1.0 | 0 |
| 60.0–80.49713548598811 | 0 | 0 / 1 | 0 | 0 | 1.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `b8ae64a4d4f440369d69ff15f1ba409f` |
| 1.2 | 0 | 0 | 0.0 | 0 | `3fe409d5d302499dbfcc46fa7d282eae` |
| 2.2 | 1 | 1 | 0.0 | 1 | `c8c8d30cb86b4c2d9ffac147828d6b94` |
| 3.2 | 1 | 1 | 0.0 | 0 | `252c43e99c864736ac38b200b83cfce3` |
| 4.2 | 1 | 1 | 0.0 | 0 | `4b38d08e667a4572bd98185d415867a3` |
| 5.2 | 1 | 1 | 0.0 | 0 | `2d0c3b83a031401eab31c3a2f762b2f1` |
| 6.2 | 1 | 1 | 0.0 | 0 | `cf41d16a1f4e47398758d3d4a68c544f` |
| 7.2 | 1 | 1 | 0.0 | 0 | `54ab6dfba5fc4ac7b3f0b75082b7176e` |
| 8.2 | 1 | 1 | 0.0 | 0 | `2b62c9851054424b89439f703d24d138` |
| 9.2 | 1 | 1 | 0.0 | 0 | `1bea1162857d4456a8a6d5f782969832` |
| 10.2 | 1 | 1 | 0.0 | 0 | `8c6d307c90464d69a4ce1cf383ac5664` |
| 11.2 | 1 | 1 | 0.0 | 0 | `5f2fc936f73b4af7b7e86fb127495c92` |
| 12.2 | 1 | 1 | 0.0 | 0 | `47e562a0fe8944a89b836c9231611954` |
| 13.2 | 1 | 1 | 0.0 | 0 | `df4ca66287994ef3b00efaf5da087058` |
| 14.2 | 1 | 1 | 0.0 | 0 | `7320cdc2e02c42ce9bbbb297f88cef13` |
| 15.2 | 0 | 1 | 0.0 | -1 | `69912828f23f4ceb87503ae408858054` |
| 16.2 | 1 | 1 | 0.0 | 1 | `80ddaaed4b0747fbb741202a2ded5d7d` |
| 17.2 | 1 | 1 | 0.0 | 0 | `1996c2eb0ea74f829d30f0e608ca5477` |
| 18.2 | 1 | 1 | 0.0 | 0 | `65b1c73eac164f65a777460378ba729b` |
| 19.2 | 1 | 1 | 0.0 | 0 | `0d8fa98ec94643a5859fc14f5560261d` |
| 20.2 | 1 | 1 | 0.0 | 0 | `1964c54912524c45ac21a8e377ca6974` |
| 21.2 | 1 | 1 | 0.0 | 0 | `b95c735e3e5c47a0895e34121166df8a` |
| 22.2 | 1 | 1 | 0.0 | 0 | `3c678aeb72a345d58c491fd4a4dfeaec` |
| 23.2 | 1 | 1 | 0.0 | 0 | `af9ee7426b694441902f7d434ee05b77` |
| 24.2 | 1 | 1 | 0.0 | 0 | `da6c9d48841d4275a0813f71c1b9aa12` |
| 25.2 | 1 | 1 | 0.0 | 0 | `93fe5bac9acf4a6bbcff6a3ba2938624` |
| 26.2 | 1 | 1 | 0.0 | 0 | `6aaaa66f76f14f4b91500865a45497dc` |
| 27.2 | 1 | 1 | 0.0 | 0 | `262a9d44655c4abe8c87f457b13445c8` |
| 28.2 | 1 | 1 | 0.0 | 0 | `fcb13c7be24e4d5faff983d19cdba845` |
| 29.2 | 0 | 1 | 0.0 | -1 | `8ae1e91bbf684a3e8138e5f5a7509d9c` |
| 30.2 | 1 | 1 | 0.0 | 1 | `294122a1f44f4ebf9439330fcdb1b041` |
| 31.2 | 1 | 1 | 0.0 | 0 | `e9a818e87c8944ea8eb49574ea3e84fd` |
| 32.2 | 1 | 1 | 0.0 | 0 | `cee5d3415bc744bdb816f579fdd2d8b6` |
| 33.2 | 2 | 2 | 0.0011098779134295228 | 1 | `d9e7542041e242cda14c1814f29891f7` |
| 34.2 | 2 | 2 | 0.0011098779134295228 | 0 | `695e38ccdb5843cb83982dcff3c1ec94` |
| 35.2 | 2 | 2 | 0.0011098779134295228 | 0 | `80c5687d74384e2eb0e49a41f2a936ab` |
| 36.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a8e9c1f5052d458a809e07bc8014d376` |
| 37.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d9141135b6e747a08d21586e4a7c62f9` |
| 38.2 | 2 | 2 | 0.0011098779134295228 | 0 | `0a5ce197797c4452b1b21f2e8fb55e3f` |
| 39.2 | 2 | 2 | 0.0011098779134295228 | 0 | `cf0c606529aa46bd993a8fa594f2e0b7` |
| 40.2 | 2 | 2 | 0.0011098779134295228 | 0 | `86b40006e33d4d518a7303340f868627` |
| 41.2 | 2 | 2 | 0.0011098779134295228 | 0 | `58f25be3b6164bc99657a4a365aa1641` |
| 42.2 | 2 | 2 | 0.0011098779134295228 | 0 | `be6e6406cc7c41828060fed80d418fa6` |
| 43.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ed8dd67f17694b198fe16e4e2fc58055` |
| 44.2 | 0 | 2 | 0.0011098779134295228 | -2 | `b7cf52cbc99a4dfc9b2b827451177e4e` |
| 45.2 | 0 | 2 | 0.0011098779134295228 | 0 | `d26547a696e9453dadd7e927b122aa7e` |
| 46.2 | 1 | 2 | 0.0011098779134295228 | 1 | `b6916a5f90a74bed8555baf03aac65ec` |
| 47.2 | 1 | 2 | 0.0011098779134295228 | 0 | `3ca7c3213dd147ebae6e082b1fdfbbe4` |
| 48.2 | 1 | 2 | 0.0011098779134295228 | 0 | `a77be8105fae42f785e50030ea8d8d01` |
| 49.2 | 1 | 2 | 0.0011098779134295228 | 0 | `a70a82feec8e401cbcf688b224d8c243` |
| 50.2 | 1 | 2 | 0.0011098779134295228 | 0 | `8e1a442d4ffb4c29b3a996eb6f5abc6b` |
| 51.2 | 1 | 2 | 0.0011098779134295228 | 0 | `923f91d97e78416f8129e27a5e2c106e` |
| 52.2 | 1 | 2 | 0.0011098779134295228 | 0 | `d4dfa6ed44054e5b933b1fc4f3b955cb` |
| 53.2 | 1 | 2 | 0.0011098779134295228 | 0 | `8d78ee59969d464daaa9928b94c3bc04` |
| 54.2 | 1 | 2 | 0.0011098779134295228 | 0 | `8eeeda67b4914bcf963c80c4ebbb9d0d` |
| 55.2 | 1 | 2 | 0.0011098779134295228 | 0 | `26e75a6ceb1d4cccb4ef3573aeba2b22` |
| 56.2 | 1 | 2 | 0.0011098779134295228 | 0 | `df2ea24e6cea46cf8ff9e890798427a8` |
| 57.2 | 1 | 2 | 0.0011098779134295228 | 0 | `24a203e09d2e47dcb0a494428031514a` |
| 58.2 | 0 | 2 | 0.0011098779134295228 | -1 | `6366100052114ec88926044e9b578ea6` |
| 59.2 | 0 | 2 | 0.0011098779134295228 | 0 | `abfad249d8824db2806c8f264e7654d5` |
| 60.0 | 1 | 2 | 0.0011098779134295228 | 1 | `13e0dcd6caf44beaa4ed5397ae5ec30b` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 85df217552a949f794898e0bfea76201, f7d497eeaf4e4e308521b0a3d4f94102, 65b105cc143c4fc9a1f9dcb2a617dfab, 50cfe7cec30c48cdbe2b8e92c9ef0201 / action:0d44223ff9a2d01f | 3641b14895b340c597c2d23183f46b7c, 03066837e17c4425878a9cd02fb26f05, b229d715bc614e59860d8ba2700ae65d, 2cf06a65b7cd4ec9939814fa001e77f2, b5ef6e993f604f7dbee459c546625056, d55b91a769f04b77a3f063f9f41991ea, a0c966934cae425eaa8673f0fea3988c, 0abf526874a1477497856695eb90f3af, 776d834c2f26447a9b173398b3b58770 |
| repeated_stagnation | ineffective | 0.9 | 85df217552a949f794898e0bfea76201, f7d497eeaf4e4e308521b0a3d4f94102, 65b105cc143c4fc9a1f9dcb2a617dfab, 50cfe7cec30c48cdbe2b8e92c9ef0201 / action:0d44223ff9a2d01f | 2177da205b0c40ebbd590cb1d3512eda, 03066837e17c4425878a9cd02fb26f05, b229d715bc614e59860d8ba2700ae65d, 2cf06a65b7cd4ec9939814fa001e77f2, b5ef6e993f604f7dbee459c546625056, d55b91a769f04b77a3f063f9f41991ea, a0c966934cae425eaa8673f0fea3988c, 0abf526874a1477497856695eb90f3af, 776d834c2f26447a9b173398b3b58770 |
| repeated_stagnation | ineffective | 0.9 | 3583c809d42a4bc7bb81a47201bbd792, 574b7e3e12864a849bba54ada6566a24, 3d7b72fd0c3b4944942739361b77b50c, 7bbdfa72997648cda9da5fcd353c74a8, 32d13a8fa1a446189310168879de9860 / action:88dec47c43791522 | 4526c672bfcd47abb8d2e6021082b170, 67512220f29d48b4a71bd9661e7375dd, 0d6bbfb7aabf4dfbba0caae17b345ea7, 920198573c1248108923017b7421e383, 6bfeff6bf12a4b1186ef5425e0506d26, bfe93f4f3f584eb99e4fe3a5e4b52c6e, da9ed0f515ea423ca50d5a968165c9cd, 1a2bf859bb3c426585ae8d6cced7184c, a741b0d8e70b41de800377c21f6dca62 |
| repeated_stagnation | ineffective | 0.9 | 3583c809d42a4bc7bb81a47201bbd792, 574b7e3e12864a849bba54ada6566a24, 3d7b72fd0c3b4944942739361b77b50c, 7bbdfa72997648cda9da5fcd353c74a8, 32d13a8fa1a446189310168879de9860 / action:88dec47c43791522 | 1c620de49e9d4f72863774ed96a749b3, 67512220f29d48b4a71bd9661e7375dd, 0d6bbfb7aabf4dfbba0caae17b345ea7, 920198573c1248108923017b7421e383, 6bfeff6bf12a4b1186ef5425e0506d26, bfe93f4f3f584eb99e4fe3a5e4b52c6e, da9ed0f515ea423ca50d5a968165c9cd, 1a2bf859bb3c426585ae8d6cced7184c, a741b0d8e70b41de800377c21f6dca62 |
| repeated_stagnation | ineffective | 0.9 | 7bbdfa72997648cda9da5fcd353c74a8, 32d13a8fa1a446189310168879de9860, cd139a5fd22143ee945888205eb7668f, e6126035fd4d414d9f1a80801f22b888, 6b3ba9015a84455398857f25a1df07d1 / action:88dec47c43791522, action:0d44223ff9a2d01f | b0ff29324cfc4c4f90a561989e3d5866, 1a2bf859bb3c426585ae8d6cced7184c, a741b0d8e70b41de800377c21f6dca62, fa9f05f0f3f340c3a4779864f408d501, 903a19d7ce5047c5a97751aa22b58739, fb520eaf4b464fb488c67c6bd52da195, 50273679fa6747cb8f9c4a82caeea736, 3a556babccb1417c989e882064644d8e, 9207eca6755b445fab9e035b0cc2c7d7 |
| repeated_stagnation | ineffective | 0.9 | 7bbdfa72997648cda9da5fcd353c74a8, 32d13a8fa1a446189310168879de9860, cd139a5fd22143ee945888205eb7668f, e6126035fd4d414d9f1a80801f22b888, 6b3ba9015a84455398857f25a1df07d1 / action:88dec47c43791522, action:0d44223ff9a2d01f | 9054610378944d31b159b8f0f1da2696, 1a2bf859bb3c426585ae8d6cced7184c, a741b0d8e70b41de800377c21f6dca62, fa9f05f0f3f340c3a4779864f408d501, 903a19d7ce5047c5a97751aa22b58739, fb520eaf4b464fb488c67c6bd52da195, 50273679fa6747cb8f9c4a82caeea736, 3a556babccb1417c989e882064644d8e, 9207eca6755b445fab9e035b0cc2c7d7 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `240bb0d0e2c4465fa22b8507917d28f7` / `gga-1:blarglike:40` | 37e6a0fa6d2b4f6aba365ff460afe8cf, d4ab477fc80c4bc0bb4efbbb06a04e96 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `78cacc556c8e47e7a99f33b163dcc437` / `gga-1:blarglike:48` | c283c828411e42759df1d592cfdf07c9, 094d6873846b4738a2e19841f6ee90ce |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c6dbb8c0f47347ca94d7ecf89c81f4c3` / `gga-1:blarglike:56` | 9c71d2624994445d993f83747d388ac6, 268aafc7274e48838559190d298709de |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `8af1dc54409940028a6a5c2fb2fc51ba` / `gga-1:blarglike:60` | d0905ee9f1294eb5b1cf8cfb0da2b89d, b4676d1cd3fd4960a377c073a8dc0fa1 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `116513411b4a404d89da5496b7c7326b` / `gga-1:blarglike:68` | 9e63ac6c63454854a89f7042f6af47ad, 7bd196e59fdd4fd28284c571d7ca759d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0cdc726fcf1e44abbb1f92a7bfc5753f` / `gga-1:blarglike:160` | 2b4e834fa1b14494bb6751d5e376222d, 5876d876367d46bfa8bd36e83fa41489 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2233ba5738da4996b7bc61352a066859` / `gga-1:blarglike:164` | 294029776edf4762902196f0fbfe6aee, abef54be56ba4bb49e84f48187f50289 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `24a07dda20db496887bc3ebccb330a75` / `gga-1:blarglike:172` | 529733f3f45e4b9a9645fb4b003cd609, 2bb33405380e4a54b57ee1b5a2d0adb5 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6668a115dfe1420d968d34b33834a578` / `gga-1:blarglike:256` | cac2cb65da264d4c837882b505afec35, 9b2025fd78224afda9c9afdd6be905b1 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c7028e853b9949b39b8d4dcc795d4110` / `gga-1:blarglike:260` | 6a2b7ee6bba4413798e691925d521601, fc1f6261cd1c4ef2a11ea7b15b589479 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `960320e628e74b8983396b48482b1dd4` / `gga-1:blarglike:284` | 1b04fb0f706b477db32dc76764a176f2, d43d1d8da5334d5e9b1ff1e769700549 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b566ee92fa44447388abe8d5e1c0c678` / `gga-1:blarglike:288` | 901b7dfca2584d53a49dc84cd98ccab4, 6afb1a95ddde43b4acf25d5da6bd3e15 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | 045558baf6714f5b9fd0ab7388984662 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=182
- **Strategic LLM:** insufficient_outcome_evidence=2, invalid_or_erroneous_recommendation=3

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 0 | 0 | 0 | 0 | objective_model_unavailable=4 | 0 / 0 | 0 | 0 / 0 | 0 | indicator_discovery_or_registration | no_indicator_definition_proposed=1 | 1734b6b3fd3b43e7891479df84a637be, 1d9a0dc340664a36979863301f9bb270, 0f0e8edd9e134494b0c170c8034803a9, 0c8d3c083c4f4e1f9036556bf16ce876 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 205 | 6 | 63 | available (97) | no_positive_active_gameplay_evidence=93, two_frame_activity_or_title_transition_confirmation_not_reached=93, no_confirmed_post_dispatch_gameplay_input_interval=89, feature_frame_not_fresh_valid_or_same_episode_scene=69, current_terminal_loading_or_overlay_evidence_blocks_active=13 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 549713f5bf114ebaa4692a2fc82d2fd3
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 8 times through 1.8s; refs: efa8b1d549ee4c03940fc3ef3dcaed68, 83642b5497bb42adb2994f9ee3de6d04
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: b2e408771c70469386d84b2f2e3b29e7
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 36.4s; refs: 1734b6b3fd3b43e7891479df84a637be, 0c8d3c083c4f4e1f9036556bf16ce876
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 8b70eba715ba4c7eb8672bbf58ddf983
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 051d5152b1574316b8f59d54ae0287f7
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 097f057444fd488b8f376aaeaedb0974
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 76637aa3f85a46a1a83326b150aa2f5a
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 8c43063e926141d69200e2a1305223ad, f8d52e046c7b48628dd06920545e287c
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 8dbedb4f36254944aaf65c43de5c9cf4, aca1270f3d104aa38ce995d9edd1a738
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ed036d0075854cf68a98e5bc0fc8cb9b
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.24, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.24; entities=[]; refs: 28167166ae364930ba783a7a26bf07d3
- **1.20s | G6** Action trial ended: 89164c7cb340453dab36f983248cd07d; obs=gga-1:blarglike:24; refs: 714ca9786d644ccb9c31def81443d35b
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 037086f23e884b24bfd9c02223cc0bcd
- **1.40s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:8; refs: d3c237a536514f71a7d685df00406fd4
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 4399e2b080304610b379d9ac44b3eacd
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: f3839e426490403db7e0318763788ec1, 0f12626c41c24d9d99cf3678768f2bdb
- **1.77s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:32; changed_cpu_decision=true; visual=unclear; refs: 1bda13c1ef104112afac049a5bf3628a
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 27337ae69f294581a057eb23d5a9ac81
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 457b606439b94b72b65cfab88458e97f
- **1.80s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:28; refs: 2bc04b1f9ea1433192e4d2f44d2eb96c
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.13, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.13; entities=[]; refs: 71441fe4b0f947afb9b87eeba476fb71
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 2.2s; refs: efc4bdcf3e864944870a6f22bcab7fb5, 128c7af1f2ec42d29d303888d5d3c198
- **2.00s | G6** Action trial completed: 1d387e51a8614d46aa968199d00c42c2; obs=gga-1:blarglike:40; refs: b229d715bc614e59860d8ba2700ae65d
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 12 times through 4.2s; refs: a37c5e9519154fffb5e7397b438d7ae7, b9f0d734c6284623a9387bc031f71954
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 4c873f0da34b49be9472f03ff0e48afb, 36549c1c3a9c44b7a63206fef904a068
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.13, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.13; entities=[]; refs: 1bfb62f775a6402a875c29f327cb61ee
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b7f3ce084dd84a6583f4a20ba1373263
- **2.20s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:36; refs: 612d4183461147d5a7a0103a19dab87d
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.13, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.13; entities=[]; refs: 25a8ea4ef03a43f98cfdd965b4c708f1
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 2.6s; refs: 505ca2f9b961431eb8a0129507f1e929, 5ccd30bd2a0646469292135d808e8556
- **2.40s | G6** Action trial completed: fa27e9934f1347f09a682c5a8e1d69fb; obs=gga-1:blarglike:48; refs: e37dc25c67164e42a7ff6c23508bfe5e
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 5c848a837bdc42b198ed30ed875b5fb5, 6c695b3bbef44ecbba3f60e1adab8665
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:121, identity=0.13, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:121"; player_identity_confidence=0.13; entities=[]; refs: 3f51c788861b492ab29f7e291dcf1b4a
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 84d420ef2c8b46149ae975b98499bc6e
- **2.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:44; refs: 154e9ae53ad14fc9ba88f64d44f206cc
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.36; entities=[]; refs: 8b4b0a01772c44dc9b4c37193b129726
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, switching_cost=0.035"; visual=unclear; repeated 2 times through 3.0s; refs: 52fab0ee184940ecbf16595281ba7698, e16563029bb54047bce90158035833a0
- **2.80s | G6** Action trial completed: 50fcd608e1a4482eb60711443e808f34; obs=gga-1:blarglike:56; refs: 8db76db6585f407e9ac2c43ccda90671
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 7.8s; refs: 43afe051f2b146df9ed7fe8a038a6f57, abcc99c5104e4cfd8dd24836a2fa08fb
- **2.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:52; refs: 010147ff24de493696cb5f8d5949c682
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 96d20c2dd0d64a21bd43868f7a35296a
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.54; entities=[]; refs: de7de74642c949f9bed8ee02b6de2405
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 3.8s; refs: d2bc7800be874738b3e0113b82512df6, f28a359bfcea4c02af65c28af9b863a8
- **3.20s | G6** Action trial completed: 3d3cfafae28f484abc37da29fb413966; obs=gga-1:blarglike:64; refs: 5b085652dab24d1587ace4f655f03ceb
- **3.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:56; refs: 4c36659d20d147468b2e56b5e15c2d2b
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.44; entities=[]; refs: ec153cc1ba844c898f5212d51c5a89b7
- **3.60s | G6** Action trial completed: 6e8e11d11afb48d69ab8dc85e7eb5140; obs=gga-1:blarglike:72; refs: 48fc2858eea8413391c95ca399648dfd
- **3.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:64; refs: b5580fdaa91b433bbdb4d4a5261810be
- **3.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:72; refs: 9d66c0801997487aa128dbc8b693839a
- **4.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:80; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 4.6s; refs: 51d846689d534342bc7c01445511757a, ace09ae6ea0a482fab923a38d384c4d1
- **4.00s | G6** Action trial completed: 54d1d192518f420d96e30a0056f8a397; obs=gga-1:blarglike:80; refs: 5767f3061af245579e2cf4f7d9bc38b6
- **4.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:76; refs: c8dbabe3bb0e4ea4ad9cfcf881b75d75
- **4.40s | G6** Action trial completed: a0381635e02947fb8e65e0802cc406a4; obs=gga-1:blarglike:88; refs: 21901fca032a4f49b7e436294180cb2f
- **4.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:88; state="active"; refs: 165053e895f241128cb541405e2db396
- **4.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:84; refs: 1ca674d9eccf4d1f935676c95b3e2b12
- **4.64s | G3** Tactical recommendation selected; obs=gga-1:blarglike:76; changed_cpu_decision=false; visual=unclear; repeated 14 times through 9.75048346305266s; refs: 4b352ac1d17c4546a122482c836e24fd, 8db63c3853164190ab3c984d5e6c3957
- **4.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:96; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 5.0s; refs: f02bfff34a594ff0a75f3c2c9ab8245f, 397ad5a6c67d4678b72028014d88d0b0
- **4.80s | G6** Action trial completed: f7052f3894ed485d92ff8d5ec168f781; obs=gga-1:blarglike:96; refs: 3f39b77c8d05465292a5ca9ba5c1857b
- **4.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:88; refs: cefeaa8f3df34122859b78a7f926502a
- **5.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:96; refs: 76a53922f88e475896cb6b61a9b2ec64
- **5.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:104; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 5.8s; refs: 8d5916cad3e247dd8dce8071a5188c1f, 6caa84177b9e4877ace340a306cd226f
- **5.20s | G6** Action trial completed: 6eb3504fee664b1ebc253b280e9b45ca; obs=gga-1:blarglike:104; refs: 9a5b2e13c647437a8adc61ea67f97d02
- **5.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:100; refs: 3f7298f265ae42e091d125d567744db2
- **5.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fe42f26e405f48748b3ee2977c64a352
- **5.60s | G6** Action trial completed: 1f3cf0b3b40640bca4d2838a0f01fd1d; obs=gga-1:blarglike:112; refs: 4d581ce86e1d4fa78fb1b0b0084ad61b
- **5.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:108; refs: b910cfef1033476ea1698b864de6fd6b
- **6.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:120; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 6.2s; refs: 22304c8a882d41e9ad40b7de71a5068f, 44fcd4232c374d98bbb1a67cf3dcf61a
- **6.00s | G6** Action trial completed: a6dd0566cb864127af99b8683760f435; obs=gga-1:blarglike:120; refs: dea8febf1f414eec89c77512b7a60d87
- **6.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:112; refs: b26936cdbf804b4c81f952f9860c3bfc
- **6.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:120; refs: 04d57b0485cb4daabd187b72af489f11
- **6.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:128; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 7.0s; refs: ffed91ec861b4e8e87ed076cc52c7cd5, 400c60e712124597a6375865f94d9185
- **6.40s | G6** Action trial completed: b776e1af276d446f80bb4727501c6787; obs=gga-1:blarglike:128; refs: bca6c5396c1f42cba20808b528abcf15
- **6.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:124; refs: 5f384e280a9a47d2ab1a95fc370c5cea
- **6.80s | G6** Action trial completed: 97ac3b440f8d4315b051c65c63b487f5; obs=gga-1:blarglike:136; refs: ab1b9dd3604a4cd7ad1a95833dc5b3e8
- **6.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:132; refs: d79e04e6fe8941f584ffe4cc3e969a83
- **7.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:144; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 7.4s; refs: 32bde58b1c8c42f6a4315b44dfb64b0e, 90db47607ca04ebf8cc2e1157ff5696f
- **7.20s | G6** Action trial completed: 774fdb1b23b34cce83e71ce718b73c7a; obs=gga-1:blarglike:144; refs: 93f61233677c4308a4eb2624ad222a27
- **7.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:136; refs: b65d2506573444e19b02a7e7ea9d71ea
- **7.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:144; refs: fcf3b58a5cbd46ec87194427937343a0
- **7.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:152; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 7.8s; refs: 68d168b109584def9df863b6b80c7509, 85adf272c2514fb680162d809d1367f9
- **7.60s | G6** Action trial completed: df08ae23e1fb4de7a5d0cffe3ded84a4; obs=gga-1:blarglike:152; refs: 91cb578ccf63440c81a43be11450bc19
- **7.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:156; repeated 2 times through 9.4s; refs: c63b1ef92b0a48668845c1ba68156055, 1dccfadc679e402b8f909a6c1fc9605c
- **7.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:148; refs: 3d629401021c4ba09b9f4ff03e1b4659
- **8.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:160; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 8.2s; refs: 59c9355715d04a18a4c3c17bd35a9510, 59dd6db79dfa4f3694f2d8bad8711727
- **8.00s | G6** Action trial ended: 0b56b19f98364d19be83750f40d23b4d; obs=gga-1:blarglike:160; refs: 8900719497fb4834bac4f428e1ae9753
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:160; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 12.6s; refs: 3cfe920c6ec5459bb8e934e3a8054949, 54f41a255b9e4d96a0b7b7c55c7b071f
- **8.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:156; refs: b526f52e563e453f8cdeef96c79ac6b0
- **8.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d3b5d62007254a1894360b88fba0dd95
- **8.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:168; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 8.6s; refs: 07776fbe7d5a4e5296674dda67ae80fa, c6915c31f62842c6b0c9d60b199f9ceb
- **8.40s | G6** Action trial completed: f3bfee9766fb43a2a7dfb63d106906f3; obs=gga-1:blarglike:168; refs: 3125a4290a744001810a5691c6227f23
- **8.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:160; refs: 5301e0d67f7f48339baeded4618bac96
- **8.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:168; refs: 3f9db7f2a3af4cb5b59e025d1cbe6a8e
- **8.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:176; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 9.4s; refs: 15fe72e8fd124531bef1b96e7025f40a, 96a82a536597498688efcc5f1c8c1c0e
- **8.80s | G6** Action trial completed: be136a565387451395e498ab6c1c994c; obs=gga-1:blarglike:176; refs: cf1a974e15e94a34a5e8e3a08bbd907b
- **9.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:172; refs: 205ca6f75c1a47d5bfc4f393fe4411bf
- **9.20s | G6** Action trial completed: 3d10719a8fc94b1eaa491ed28ce0e83a; obs=gga-1:blarglike:184; refs: 49e34d9a08614f9fbef32429bea29cae
- **9.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:180; refs: 2a5df60c68114ff290a89f856dfceb46
- **9.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:192; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 9.8s; refs: ed0ca9c881c843a1aadbff43e3437353, b899ecdca21b490aa51d9ba6ff05d641
- **9.60s | G6** Action trial completed: 70f4e9de436c4bbaa674820e28cfc653; obs=gga-1:blarglike:192; refs: c95c7e31f9ee45a8a1255b430582e211
- **9.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:184; refs: 8bb7b343c98a43d09c1c05a1e09d2c2b
- **9.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:192; refs: 991ffca8b4db470e9bd3010479cd48a7
- **10.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:200; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 10.6s; refs: fe8175efffc2413aa4558c1d43dff756, e53594736f6944678edf4b2464a17f0e
- **10.00s | G6** Action trial completed: 66c69692776a45558505ba683217d062; obs=gga-1:blarglike:200; refs: 97b2a3c39aeb449582da11f2c1dbf333
- **10.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:196; refs: db17803706724795990f9ffcfeee3d38
- **10.30s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:160; repeated 260 times through 79.43661796604283s; refs: 6044341881d3425c813e9791ebf92d8d, 1b8f41ecf6664c8aab229388962e7ed4
- **10.30s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:160; repeated 25 times through 79.44560952798929s; refs: f68329d8e1c845ea9546178cb9a69941, 5c67a5ba97d841198aae9a8168958e92
- **10.40s | G6** Action trial completed: 561b21ebc75a481398b2172e0f1e1f53; obs=gga-1:blarglike:208; refs: d8be3d103a644f88804486a698a83b40
- **10.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:204; refs: 4a9efcef801f4b80bb56f34e67bc9668
- **10.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:216; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 11.0s; refs: 663beaa78966447fb9e5ecd2ccadb26e, 93fda23da96f4797ac145cf0e246d07d
- **10.80s | G6** Action trial completed: 9ab07b5d24a343328c1075af28f00b84; obs=gga-1:blarglike:216; refs: 62eaaddefe9f4cb6a8ccba9c88ac3eb8
- **10.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:208; refs: 0a5e831144a94c429ab8ac9dd7f194f7
- **11.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:216; refs: 4db14da192404d1d83a8162bea0ec2ac
- **11.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:224; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 12.6s; refs: 988dfafd19e4482586e797b5b7dd8ba5, 4c34eb0ab13b46c981e1c46b5a84d857
- **11.20s | G6** Action trial completed: 99957db965ef45fdab900abf4288124a; obs=gga-1:blarglike:224; refs: 31dfef957a364bf386649d0fdd655149
- **11.38s | G3** Tactical recommendation selected; obs=gga-1:blarglike:176; changed_cpu_decision=false; visual=unclear; repeated 13 times through 16.27258507104125s; refs: 9f38504103744026bf7331c95d99c013, dc268798536d4f5ead88e3067f6c0da7
- **11.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:220; refs: 8c613ce7af364bd98b9a8d96b1569d88
- **11.60s | G6** Action trial completed: 14cc984ffe4c405f8fb97fafe5aaa11f; obs=gga-1:blarglike:232; refs: 6b8c124f661a4e8994904ac74983081e
- **11.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:228; refs: a0c160d8f2fd49a2b8debe5fda56c256
- **11.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:232; refs: ed746e62d9404ab6a12f7148cba00b7a
- **12.00s | G6** Action trial completed: c18b9931a99742c2bc7d799fa3c58421; obs=gga-1:blarglike:240; refs: 5f6439494f1845b8833e64ee927b7d3a
- **12.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:236; refs: c54dabba69d044f79e761a0c80a0e736
- **12.40s | G6** Action trial completed: 77186f75613f45b08c785cdc045c8df0; obs=gga-1:blarglike:248; refs: f39e74ad26f248c686f6c16463206a83
- **12.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:252; refs: 771b3e86790641bb8a26954b8af1cb29
- **12.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:244; refs: c35d0b8067514bca882e5a6084dad5e8
- **12.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:256; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 13.0s; refs: 9271b6ecf7da45fbb7ee4c8934ab0899, f327ea38c69e4d2cae068647788d0af8
- **12.80s | G6** Action trial ended: 9466e84493cf47cab7873a9778a81109; obs=gga-1:blarglike:256; refs: 8677858543eb4475b14c860e3ed71449
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:256; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 14.0s; refs: 2fb12c12c4904607926f4f82c3635810, 8a3440f4786b47df8831a61a95f69a17
- **12.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:252; refs: c9dc60cdc7774004b184409d9aa452a8
- **13.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 36b80453e4734fdbbef0532e398f01a3
- **13.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:256; refs: 07649ffafd09493ba881ad3e62064d6c
- **13.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:264; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 13.8s; refs: da56d93450714d2387f6f4d1f220688e, aaa9eb5bca194273a051b7a05395a977
- **13.20s | G6** Action trial completed: b00b49abd18f48a0be431c6e9678c458; obs=gga-1:blarglike:264; refs: 2b35692744e5445fa4de7b951c61e82f
- **13.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:260; refs: 211f360b32db4863bf470074a164d759
- **13.60s | G6** Action trial completed: ae69c891f8f9438b8a62a048446cbdb4; obs=gga-1:blarglike:272; refs: f8e231605e304bbc9544566b834b0053
- **13.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:268; refs: c414c84156014f14b4794b9031ed1372
- **14.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:280; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 14.2s; refs: 02c77bf04d9043daad08218a178d50da, 61fa46781f434c029c5a5f6f10cd00f4
- **14.00s | G6** Action trial completed: ec603b9448434f6399634187f3371709; obs=gga-1:blarglike:280; refs: 8cf39ea5077b4c1080256e434ab6fb90
- **14.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:272; refs: 6a06f7a1a68a48e39e21f789075b2c01
- **14.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:284; state="success"; refs: 4afb2ed0f3f947928ebbbd574a86737d
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 19663f4c8c2744c79fd696d95d32e781
- **14.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:280; refs: cc83e00a85b040c0b9cc18f2a144cf00
- **14.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 0a4f1868eb1f4c889d0948ecde1a5828
- **14.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:288; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 15.0s; refs: eb1b3ce9deb349eba5b8273834c24657, ac7c5cf3f3c74cf7a1c4373c025e8c51
- **14.40s | G6** Action trial completed: 8c1019454ece4b25917b2facbdfdbd40; obs=gga-1:blarglike:288; refs: cc468b3ac1b048b0ac43c8c4f91ec541
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: e8ef6ab9f8c44d319b382cda1b7d1b4c
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.2s; refs: 1a7848928b8a48c0bbb1f9720c39b40b, 830e08582f4b4535b1c78df991b5ad8e
- **14.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:284; refs: 2a0b611213ce41a4898ae541c2c93f09
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: f74d0cca7226446ca479f8bd5f93c95d
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; repeated 2 times through 15.0s; refs: 9bd691e12e2342c886bbe36723b2987c, a241660d285a4e5ab4ec98092a5d8edf
- **14.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:288; refs: d442e6d83e9d49ebbcbffc73e1bf6cbb
- **15.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:304; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 3 times through 15.6s; refs: 57c1d0178dc94c8c9603f4e9d79da8c9, 53b70b4a552447998250b2302fbadda2
- **15.20s | G6** Action trial ended: cc5396986c94432ba66dc5e3b11be036; obs=gga-1:blarglike:304; refs: 52ac3934a75845c59fbddac15d9979c3
- **15.20s | G2** Lifecycle success; obs=gga-1:blarglike:304; state="success"; refs: 075b33ae632e421bb4c9a80345d10e5c
- **15.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:296; refs: 30f581bc9c864d2e84d4de5fac244564
- **15.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 4482d705e3224c7cabd259b995e363b4
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 20.0s; refs: b2d494c979f54a6bb9bd0ac2e8038f88, 03f877265de748f0ba6801aff9d0c53e
- **15.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4a2885080bcc4f3f88921912ed013c9e
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 35af17a435f3494ebbe6baa8989dd4f3
- **15.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:304; refs: a2d9e98992b54605a6f6fe7c36834b82
- **15.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:316; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 6 times through 16.8s; refs: dcf8eda56a3c43d48b9666d62f6e9337, 08accc802fe849edb2b0ad31f0ced4a4
- **15.80s | G6** Action trial completed: b6572c237925420aa7c0bbe18b7afe75; obs=gga-1:blarglike:316; refs: b5ef6e993f604f7dbee459c546625056
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 74ce97be31ff4644a7afb964391ea7d4
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 81f2fb291bd743488469dc11077b830c
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: 39ab673a8ea444a48071f4ce031fd098
- **16.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:312; refs: 9d4419ad35854b70b3e028bb638a32ae
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 77e4f68e69854e58988531bf50e41e9e
- **16.20s | G6** Action trial completed: 35a1e52299e7459286b458a1e6d517bf; obs=gga-1:blarglike:324; refs: a0c966934cae425eaa8673f0fea3988c
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 02f1c2c438b84f9b8998ea1bc2c193f6
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: aee0811effa74a8aafe084b99183acfb
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: e25eb1cc85d640eeb318afc7f0e8541c
- **16.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:320; refs: 3834347c7718436091e1d0ef016c7e74
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c633d74d086e4d6686867403a3046280
- **16.60s | G6** Action trial completed: 29adaa94a4d84f46acadd208dae612b7; obs=gga-1:blarglike:332; refs: 776d834c2f26447a9b173398b3b58770
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; repeated 9 times through 18.2s; refs: a1c874cded194ba98e738e4346fd49ac, f740704838a3436a99773b55bd1c4ed4
- **16.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:328; refs: 86a2038d8b514beaa51b446de701bfe4
- **17.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:340; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 17.2s; refs: 23164ca2d1d2472aace9edde73ee4f67, 2bf8cc69798a47a297c4341c318a08a4
- **17.00s | G6** Action trial completed: b9c52c664be24712b2ae6b733f84c819; obs=gga-1:blarglike:340; refs: 0db67b9c7d284ef3bac152d963002d4c
- **17.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:332; refs: 1a7ca725fc7e466792dcba58e4f87343
- **17.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:340; refs: 291b2f25d6394030a0831bb3a1f08007
- **17.38s | G3** Tactical recommendation selected; obs=gga-1:blarglike:264; changed_cpu_decision=false; visual=unclear; repeated 19 times through 26.301040934049524s; refs: 1735cc292e384cb1a343a9859600f100, 5cb7343af6564f5bbec3fb198efea33e
- **17.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:348; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 17.6s; refs: 19d3b6e99a0a42978029d2438130bd92, ced932e850934090b1aa556f017ebe58
- **17.40s | G6** Action trial completed: a8f6ba77844444b7b194f955cfdf47a9; obs=gga-1:blarglike:348; refs: 312759943e28462fb912e741120756f4
- **17.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:344; refs: fafbd461d73848678dfdc273f80afa86
- **17.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:356; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 18.0s; refs: bf28f568877d47b6bb4612b2407ce725, 8ef1466a219748c2bc061e52de59a5c2
- **17.80s | G6** Action trial completed: 721a21c59dbe46098a7fc8ad9a219526; obs=gga-1:blarglike:356; refs: cc9e959b01cf4773b71710d5fa3d1c94
- **17.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:348; refs: 3aaf9c4bea514dd0b7c1279ab576ee74
- **18.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:356; refs: f64fdf87a59f468c90219d14c7b2c523
- **18.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:364; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 18.8s; refs: b2dc609f3f8542ef83effebbd9a6c114, 48250fd4542440bb872dcc53ebdb10a5
- **18.20s | G6** Action trial completed: 14b159b848dc479986a4480bb4e7a1db; obs=gga-1:blarglike:364; refs: 9dcf1f3390a84b4cb18eb9bc2da5cb1d
- **18.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:368; state="active"; refs: 4323fc9534784790be5fd531380d04af
- **18.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:360; refs: 0a097e88bed34daaa5913f42fbabb1f6
- **18.60s | G6** Action trial completed: 46359094b8fc41b0aa585022c07af584; obs=gga-1:blarglike:372; refs: a66d2a6ac47846c099f5dcf61f1f66d9
- **18.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:368; refs: 41b0bff277644c329bd0eb6130c2ad06
- **19.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:380; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 19.2s; refs: a31182a8588b4950be9b58ac73e44a96, 5663c83728b64f708d281ee0e74d77ff
- **19.00s | G6** Action trial completed: 0b37ffc0a1bb4c9f8738d5953fb04ca4; obs=gga-1:blarglike:380; refs: 939876c2219a4cba83e0fda0a29191db
- **19.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:372; refs: c06b13e2217b4e05867d6c492e8462bb
- **19.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:380; refs: 1e9078cfdce647a68cffb7e0a362680f
- **19.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:388; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 20.0s; refs: 45d8df1a171447e9b900253f52569bf7, 2845b63d7ef749a3bdb8fbfcf6293053
- **19.40s | G6** Action trial completed: 70995cf9cbc24652b6223ef63259831b; obs=gga-1:blarglike:388; refs: 642b0a971694400b9af0acb07e08e43b
- **19.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:384; refs: 755c347ae4224af68cbde43b0ea0e41b
- **19.80s | G6** Action trial completed: aa12c9386df9424593a73f5e663ced7a; obs=gga-1:blarglike:396; refs: 5257657827eb48128a1a5221bf4ffb68
- **19.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:392; refs: 9dfd4ec866954e988390754ccb57ea22
- **20.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:400; repeated 2 times through 21.6s; refs: 4450005071d34b59907077ece8ea0ee8, 09cf896034f04553b21250f69fd98533
- **20.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:404; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 20.4s; refs: 42a166f2e20741c0bf2dc112cfabb4d2, eb56fdd371bf4e27a70c83069733a492
- **20.20s | G6** Action trial ended: c61e2c47437e4f3585569fae0d9a6d63; obs=gga-1:blarglike:404; refs: 5965a62bdec0420ea9fbba56365e6f0a
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:404; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 34 times through 26.8s; refs: d758d7f78597473ea8c33510f9fb2270, e92629c09bd64876a23c0e81b8bbed7f
- **20.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:396; refs: 345ec3283e444265af36d46542c491b2
- **20.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 940f3be044204021ab20893c556a2118
- **20.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:404; refs: 314953171aad4b45bfe604318a259078
- **20.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:412; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 21.2s; refs: 335172b9151443868196a165602c7a50, 5894632f5ab04a91b110022070a81051
- **20.60s | G6** Action trial completed: 9ffee32ee4a9429d9197eccfaf5c9853; obs=gga-1:blarglike:412; refs: 9943ed1bd2da4cdb8f00f1bf003adad5
- **20.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:408; refs: 689498125b2a4f3ca02599e74ffd3e7c
- **21.00s | G6** Action trial completed: d2db882700e24c1e92e1800f5a36f980; obs=gga-1:blarglike:420; refs: 28204ab71d754f69b6b5f5acea493111
- **21.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:416; refs: f2f5aad680a04db18a2bf31adcfc9347
- **21.39s | G6** Learning update: action_sequence; obs=gga-1:blarglike:328; outcome="repeated_stagnation"; repeated 6 times through 71.88316736801062s; refs: 3641b14895b340c597c2d23183f46b7c, 9054610378944d31b159b8f0f1da2696
- **21.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:428; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 21.6s; refs: 23799b1af1a244a0a9876eb65289f196, c91bc21790fa42b099072313f5b1eb31
- **21.40s | G6** Action trial completed: 5e273280aa97405b84c76cfaa1113a02; obs=gga-1:blarglike:428; refs: b6423fcfa6354653aadc2c9bc65556da
- **21.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:420; refs: a85c940006344796916f6a9228f30d24
- **21.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:428; refs: a882e0f30d34431983c6d001aa2f6aa2
- **21.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:436; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 23.2s; refs: b5350a9a112c47f8b0a90e818247f352, b6e55e8838a34bfcadb8c406f484fa4b
- **21.80s | G6** Action trial completed: 78669e8c52894960b72eb4be712d850f; obs=gga-1:blarglike:436; refs: 0fe6241da45f489c95b63e4c72f313d2
- **22.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:432; refs: b4cc251c6a984ebc86f12bf6a68e69a3
- **22.20s | G6** Action trial completed: 00ca761186064e71ba0a5ecfaa1da6d9; obs=gga-1:blarglike:444; refs: 7beaa92ba2904a9cbfb88b8e05624fb3
- **22.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:440; refs: ebe1592573924fe689c50f3e94adb7aa
- **22.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:444; refs: c96e5aa798ce46ca8a83fb094c47f33f
- **22.60s | G6** Action trial completed: 5e16040ff3e24b00bfd28fbb1b909f1b; obs=gga-1:blarglike:452; refs: 4be3fd68e01c46a4bcc39666f41433a2
- **22.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:448; refs: 06988986524148f7acd5b964f9c31306
- **23.00s | G6** Action trial completed: 04d6ccee52c449efa87e6a93f067fc49; obs=gga-1:blarglike:460; refs: af88699362f248cd9fcdc2f6d279dc68
- **23.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:456; refs: 8aae596b5e1e44f3a97753802e7d937c
- **23.20s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:464; repeated 3 times through 53.0s; refs: dc35a5c15b9a4f2b8bfddba3dd060e6c, 2922d5adcb0a414ebf4a5c76aaffc027
- **23.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:468; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 23.6s; refs: 2f57b211460140d782734bda9c58498a, 4ca0c6a7ce6647a1a210f087beefcef2
- **23.40s | G6** Action trial completed: b940798fd1ae4810b78b7b6a2ced2098; obs=gga-1:blarglike:468; refs: 81d93d3d8cc541989dd9b44415f46edb
- **23.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:460; refs: c69e6fbd5c2e4ecbbb66010b64634e1e
- **23.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:468; refs: 303d275614ae4e26ad08babffc38f833
- **23.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:476; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 24.4s; refs: c4dbcf643b9c403f9f3a238ca9a5352b, e4fc99f09211498f8abaacb4f4b5af8d
- **23.80s | G6** Action trial completed: d4707b2b23ee4711af2c11086b604373; obs=gga-1:blarglike:476; refs: 8d1b9d7b877941e89a989ca67aeae088
- **24.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:472; refs: 2771994951ec43908aa4ad208d8c67f9
- **24.20s | G6** Action trial completed: 8c172679679647a79ddc8a730c0d53a8; obs=gga-1:blarglike:484; refs: 0a1168353b9f4e8aad52f076de263dba
- **24.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:480; refs: ecb59ed324e8467fa6c6834eaaf43463
- **24.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:492; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 24.8s; refs: 448dd481d013429aaff05ef8cfb565b9, 869db1a843e240078962f40f69b6a1e1
- **24.60s | G6** Action trial completed: fd83da5755844220a391928721789673; obs=gga-1:blarglike:492; refs: 179156f51fed4a4f8328c599e72439f6
- **24.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:484; refs: 1338e757aef644ee92ffb2a0d1b8dacf
- **24.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:492; refs: 4d09ffe7b12a4d0e9b336a770979f04b
- **25.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:500; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 7275093922ec4a5a81fca8fcc690388b
- **25.00s | G6** Action trial completed: fa26d6ff3da747a29c5d2533c1e02d70; obs=gga-1:blarglike:500; refs: 64775c544ecf41acb72c90d9028faeaa
- **25.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:500; repeated 2 times through 26.8s; refs: 854fd42a64b041ed89fc52c0fcc620d7, db9e294e2ff4451ba1ca0169b1dbc3eb
- **25.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:504; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 76cc912bb8b54847b36889e5157d96f1
- **25.20s | G6** Action trial ended: b26349b928f040a5ace62c0f1b511a03; obs=gga-1:blarglike:504; refs: 6525552b2acc439499879a3c31ddd71f
- **25.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:496; refs: d56ae82f5bda469ab89f0347f5491af7
- **25.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:508; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 25.6s; refs: 49c5e68d5c004b5aa435305d5e8b4d57, b2fb336e66ae4bc9a15ec861a4263282
- **25.40s | G6** Action trial ended: 610b1bbc6a5a411e97449cd5c9315ef0; obs=gga-1:blarglike:508; refs: c41086685f6240329af86c8d398086e8
- **25.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:504; refs: cdce5c8f4a5447b4885dd2b4174f9d4f
- **25.60s | G6** Action trial ended: 42cd7bb0b5ba42ccb9b33ec99aa2c8ba; obs=gga-1:blarglike:512; refs: 68d95981b97749fa9ca5f81da041d72e
- **25.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:516; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: dad299b071944c6b9d28f1b89ac6eea2
- **25.80s | G6** Action trial ended: 06de0b686a8542f3b84ad5cf1abacb58; obs=gga-1:blarglike:516; refs: 9637f09847974fb99ceee6cd0053bd59
- **25.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:508; refs: 19cbab9a582247bea662b320d9d20ce0
- **26.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:520; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 26.2s; refs: 98c1a48b90cd4dcc9cfcfae43df4bb9e, fbb3c33b91254eaea7c23315d6c5a416
- **26.00s | G6** Action trial ended: 70f3fa3adde742d89002368685e07c18; obs=gga-1:blarglike:520; refs: 7d84df4f51924bde8be03ff91f0cc9f5
- **26.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:516; refs: 61da558f58e847a4a8be5bdb892e4c45
- **26.20s | G6** Action trial ended: 62f6a03bf46b4de3b617cd9732ab692f; obs=gga-1:blarglike:524; refs: 542f728d1d704294b1a06556495e0e1a
- **26.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:528; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: abdb46eb27bf48bf8fb5312646fb4192
- **26.40s | G6** Action trial ended: 2edd94306aeb44c68e692d27543cb395; obs=gga-1:blarglike:528; refs: a8f5bf720c1d4785964e5f6cb2a78e70
- **26.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:520; refs: d5b04260c922463db3e658b0cf4845f5
- **26.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:532; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 26.8s; refs: c7425518b5eb449e8ad9d6d6768706b6, af02b0dfb15a4d2b90f2b8b1b68db73e
- **26.60s | G6** Action trial ended: 01d976c9e1604ea0ac4c1d20ee3ff86a; obs=gga-1:blarglike:532; refs: ac1b36b075554065a1b6c5773c8f9627
- **26.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:528; refs: ceee99e87549493cb1b8ab4a62200524
- **26.80s | G6** Action trial ended: 34a09d72767b4a5f844f7aa091ca6d4f; obs=gga-1:blarglike:536; refs: 8b0f7add06434d9581b654a7ae433f7f
- **27.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:540; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 9b75cf7fa7ab453d98f8c8df50e21f14
- **27.00s | G6** Action trial ended: 7ef74bfd2e4c4a6bbf6140e4ff5a3538; obs=gga-1:blarglike:540; refs: 86b77731dc2944d58f2b993d4300abcf
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 28.2s; refs: d8a3830d57234a8e81359966ba98f280, 8f5569bd845946e79706b08688c1bc5a
- **27.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:532; refs: 28c1f8c920fc4452bd35df23eca46078
- **27.16s | G3** Tactical recommendation selected; obs=gga-1:blarglike:412; changed_cpu_decision=false; visual=unclear; repeated 22 times through 35.562784268986434s; refs: 7123c6171bb240aaa8a8337a0cdd42f4, 9a64e9de99e648ffab0eee892cda695b
- **27.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: bb9eed4a37ae49a29b29de1b2ba35f19
- **27.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:544; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 240be4374a864627b3bdcc201f82510d
- **27.20s | G6** Action trial ended: f378d6d8d52e4ec187815ec50ea394fd; obs=gga-1:blarglike:544; refs: d6cbc28e0939441b84fddd5fb8fe400c
- **27.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:540; refs: 22538d99061d4d2190279774ce2109d0
- **27.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:548; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 59ec40cf8e994e80b0ebaca3a397a2c7
- **27.40s | G6** Action trial ended: 844fe5fba24947f788edf8b2b5e5610d; obs=gga-1:blarglike:548; refs: 4764332b955f4a22b5ac733410341051
- **27.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:552; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 43daf10ede414750ab9a0f01f6dfec97
- **27.60s | G6** Action trial ended: be53fd983b7742e1b8eda85c202977ff; obs=gga-1:blarglike:552; refs: 9258b5cdfee84d84911c86b420e9a7ff
- **27.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:544; refs: eff99db029814fd39b78e471247249e1
- **27.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:556; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 4184199bafe34db882c1ce8322ffb3c9
- **27.80s | G6** Action trial ended: f12e6733da2840c5993dedb82372a2da; obs=gga-1:blarglike:556; refs: 63f92c1d14d1425c89c15d663e4229c2
- **28.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:560; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 3 times through 28.4s; refs: 85e78799d09b4941a0234a0117a74342, f6ec29f739254c8b9e0d8deb873f7f60
- **28.00s | G6** Action trial ended: 8e29f3e4cf7f4d98a6118aeae9e830aa; obs=gga-1:blarglike:560; refs: 84cb238a6bee4e3db781fc9effe2917b
- **28.20s | G6** Action trial ended: eb06656b5b984c589eb45a3c8e704dfb; obs=gga-1:blarglike:564; refs: 61fed807b27d4d1db38ada6a92f17b7e
- **28.40s | G6** Action trial ended: e4d004711d68435891372d028241f88b; obs=gga-1:blarglike:568; refs: a8ce1ccdf2244e60a43f5a9b32749f01
- **28.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:568; state="success"; refs: 3b775d9981754f9abc3214333d315fff
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:568; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 29cae386155541b0867558082e3ae32e
- **28.40s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:552; refs: 0926c5026e4040ba8c141fc459bf1bcc
- **28.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 822e83b7fbb448a5b261e4f343da3013
- **28.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:572; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 689319e166e243a99038c4150202c1e4
- **28.60s | G6** Action trial ended: 36a81775c985425c8c228992690be53c; obs=gga-1:blarglike:572; refs: 2fbf34b62ac94c7c8e40a924cc9acae2
- **28.60s | G2** Lifecycle success; obs=gga-1:blarglike:572; state="success"; refs: 7f6a5ccbc1aa4305b7caea9043779a60
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:572; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 29.4s; refs: 031b33a01d3f4af397f6559f2ea53750, 099e8f124f8d44c8a84d6151f7052298
- **28.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:568; refs: f4ec47a12bc0445e9542ff776bbe0395
- **28.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:576; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: a8f17c946a6c4671b972962f04ee92ba
- **28.80s | G6** Action trial ended: 0423802354bb4960b14c90084081a50d; obs=gga-1:blarglike:576; refs: 5f40ecb72e2049d98b178f3fe07e5537
- **28.80s | G2** Lifecycle success; obs=gga-1:blarglike:576; state="success"; refs: a2b810f336cb4fb89c3a93428bdd5186
- **29.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:580; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: dea0ba8a8571413da7e0fdf2e0ba77a8
- **29.00s | G6** Action trial ended: 65295c49556447f7bb95122095474308; obs=gga-1:blarglike:580; refs: a1302dcf6f484f9a92e68ff30502f2a1
- **29.00s | G2** Lifecycle success; obs=gga-1:blarglike:580; state="success"; repeated 3 times through 29.4s; refs: 38ace052acca49df901036965829117f, 06f939a4a5a4440e8cd19d8eae4b472c
- **29.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:572; refs: e2bb7e4623bd4be8b8a1fdb989d08e31
- **29.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:584; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 29.4s; refs: 3551408be3aa4c92a56e4ab5edcf8d1f, f68004d321c0413094165849760d5994
- **29.20s | G6** Action trial ended: e90f8453695348b183b0828992d264d2; obs=gga-1:blarglike:584; refs: ddde1f7ab75f46798d24ab5457a990bc
- **29.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:580; refs: bb4c46c8efde4f0683156936011770b8
- **29.40s | G6** Action trial ended: 19b81634e19345ecb18b52b76514e33b; obs=gga-1:blarglike:588; refs: 49130f5813764ab2aa1bac3a39dc9c75
- **29.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:592; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: d8177370e44f40e6bfefbebcc626d352
- **29.60s | G6** Action trial ended: ac56ac7ed4bb4838acb5447705d5aa10; obs=gga-1:blarglike:592; refs: ffa80efb8ef84ecaa42822ceae3f8b3b
- **29.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:592; state="uncertain"; refs: 63e80637f2d14e66bd54557136b62e83
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:592; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 31.8s; refs: 0b201439240f46959fef74ecc8a31e13, 7193e4cff8ba42e7838ad0177f61690e
- **29.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:584; refs: fffc71a9ccff4a0c8f9011d6542db1a0
- **29.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d20595828f734a8fbebbc9b2a3474829
- **29.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:596; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: e60cbebe0ba1431f9bb47bf45d731f1e
- **29.80s | G6** Action trial ended: 8462b05abe5d4b5ead1308be280ae23b; obs=gga-1:blarglike:596; refs: 0d6bbfb7aabf4dfbba0caae17b345ea7
- **29.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:596; state="uncertain"; refs: 485528d6ccda4a9d880aa8ff7b7fff79
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+54 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d06abd0a0c7f44fdad1c2124efd29ad3
- **30.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:600; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: f2423a59ee9244a89b16b67eb87fb896
- **30.00s | G6** Action trial ended: 058c2b066cd047f4affe1845f1dd267c; obs=gga-1:blarglike:600; refs: 6bfeff6bf12a4b1186ef5425e0506d26
- **30.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:600; state="uncertain"; refs: 71d075ff09e04af5b05b2ec839bee5ce
- **30.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:592; refs: af38853f20494ef18cef3e90c50acae2
- **30.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=54 (+3 provisional); obs=gga-1:blarglike:600; player_identity_confidence=0.0; entities=[]; entity_count=54; refs: b8a0d69c498740308fd52d0f42398753
- **30.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:604; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 763c0c908ed8421798d4e895bfdb9829
- **30.20s | G6** Action trial ended: a5e1cd44a4774e6c9f3eeedf2560c03a; obs=gga-1:blarglike:604; refs: da9ed0f515ea423ca50d5a968165c9cd
- **30.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:604; state="uncertain"; refs: 674a4bc51e1a40139c500b704150ddb2
- **30.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:604; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 5e2f946dd72c4b5c9c91d6c371661e53
- **30.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:608; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 9d547e852ed04593a7690d9b097f32f4
- **30.40s | G6** Action trial ended: 5c25ce9fa3ec47d2bb8217dbfd8fbc72; obs=gga-1:blarglike:608; refs: a741b0d8e70b41de800377c21f6dca62
- **30.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:608; state="uncertain"; refs: 630583c566984dde950a8a80ef1b80bc
- **30.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:600; refs: 5c33bfa711b64871acc46b1e902f9fbd
- **30.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:608; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 048d9f140b7242d7a7e328cbaf398ce9
- **30.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:612; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: e3ff200c3e24408ab2185d4a1eae2e0c
- **30.60s | G6** Action trial ended: a523e047353145cfba3cd72a61cdb5d6; obs=gga-1:blarglike:612; refs: c13b896edfd24de2ad1d9bd18ba22525
- **30.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:612; state="uncertain"; refs: 867dfcf1ba7c415f9f8f89c876567248
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8163, identity=0.27, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:8163"; player_identity_confidence=0.27; entities=[]; refs: 1923928cabc24a64bf1edf8be6e0ba3c
- **30.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:616; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 036d0a0763274a5f992da834fbb622bc
- **30.80s | G6** Action trial ended: fd45f5bdacc94048935ad0e6d33ff069; obs=gga-1:blarglike:616; refs: 903a19d7ce5047c5a97751aa22b58739
- **30.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:616; state="uncertain"; refs: dea915e4ff2348a29c1fad0ddd2595e5
- **30.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:608; refs: a7e34cbd90db4f4e82cf81d1694573c4
- **30.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8163, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="cpu-provisional:gga-1:blarglike:8163"; player_identity_confidence=0.52; entities=[]; refs: 27349ae24aa847ec8ec4818c9a5c4bfd
- **31.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:620; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: fad73cb69d1b4dce91c2b0c8409caeb3
- **31.00s | G6** Action trial ended: 4ecf8706579b464797a486855ca1ca66; obs=gga-1:blarglike:620; refs: 61b400d9d8d542118ebbe27c0ea069c5
- **31.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:620; state="uncertain"; repeated 8 times through 32.4s; refs: 35312ddbbf754909b2a730718c1002fc, d7c36cffb64d408ca9517fec1cf1ca74
- **31.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:624; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 50560c589e7142a7961b8c0a537d3682
- **31.20s | G6** Action trial ended: 0065001f19be4a0394bda13999a0f27e; obs=gga-1:blarglike:624; refs: 68453c5dcd6e43c2a41324fb56bfabd3
- **31.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:616; refs: 31f28c0d7fb045edb1b2aa99f628ad47
- **31.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:628; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 31.6s; refs: 5396369c97e9482a893305d41d5b72c8, f37a0e4c89214bea82b89027270d748e
- **31.40s | G6** Action trial ended: f5f7a34054e74f72b840b6718221f9eb; obs=gga-1:blarglike:628; refs: 4d8980144e63437db8df69eca96452b1
- **31.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:624; refs: 563aa6c7275b4b04a602028e66cf640f
- **31.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8163, identity=0.50, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_track_id="cpu-provisional:gga-1:blarglike:8163"; player_identity_confidence=0.5; entities=[]; refs: c24a6772fd8a440ea065331c0dbd8ee6
- **31.60s | G6** Action trial ended: ff541d056c2441a18adf9da4fa815bdd; obs=gga-1:blarglike:632; refs: 9bca0ceb6b304141ac02caff3705bb73
- **31.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:636; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 8bf49f17e534401791fa98969bc79b84
- **31.80s | G6** Action trial ended: e1ae544787b6410fb55eb20a50bf4c8c; obs=gga-1:blarglike:636; refs: 35da3ce8b8e04cf7b4d829c48c6ed390
- **31.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:628; refs: df8ec5e012c343a7a2f4d6187700790f
- **32.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:640; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 32.2s; refs: 40cf39a4109648aaaf996d6472d0b953, d5857ce658f54b84aba6f4aee49962e4
- **32.00s | G6** Action trial ended: 7c74a0de57574bf8b97e34ade3d333a8; obs=gga-1:blarglike:640; refs: 4d8abd7a82d841b4b797fd3a51274062
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:640; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 29 times through 37.6s; refs: abfd536eef7e4511bd5fa7435a49c73d, 6390c128bc8a4aaca9f8ea855f7be6a3
- **32.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:636; refs: 6ca4d8bbe01a4f9588dddbf131bae78b
- **32.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 3f351435ac5b4402bbd84d3e5a581d11
- **32.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:648; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 32.6s; refs: 0684acd6ad91435e9657258bb88fbe9f, 40cd6e88214442ec880b4aed5ff070d2
- **32.40s | G6** Action trial completed: 0aaf125aa0fb43da9fb94c26f7dee02f; obs=gga-1:blarglike:648; refs: c15d469df56342cc94b3e2cbbf6a80df
- **32.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:640; refs: f5538e1381bc4b9096b858707b62b4c2
- **32.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:652; state="active"; refs: d3174a8d9ed0458c8b7bc5af45f68b08
- **32.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:648; refs: 6dedbf89bc874676a9a0a611b0b52887
- **32.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:656; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 33.0s; refs: e126ac6b84414402a12da53e07dd637d, 386c502174a4485d84ccf6b162586e01
- **32.80s | G6** Action trial completed: e222232dc81641918c0f8c22d2cd7c89; obs=gga-1:blarglike:656; refs: 7040233d349042adac1d44410af7a81a
- **32.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:652; refs: 21095796cb58495690923a141dae951a
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4f4229cad3844b83986d04359ef26080
- **33.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:664; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 33.4s; refs: 0b909f01fa24495c94aca34a058a3cd1, a2db5a913904471cacc1f59c79cfbf67
- **33.20s | G6** Action trial completed: a6fbea08e10b45c8b02b171408426002; obs=gga-1:blarglike:664; refs: 5de8ace5eb794d1aad1e0453703120db
- **33.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:656; refs: 57744a3ab9414a12b1739bc4a8268d34
- **33.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:664; refs: eecc13e5199d4e9c90eebc691690ff64
- **33.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:672; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 33.8s; refs: 03ed5592c5ea46f3b7c1df0a3a32b4d6, e30f989d6bff4d8680943cc8f3d7c2b4
- **33.60s | G6** Action trial completed: 662b424a454047de9c02a2c4e1276f5d; obs=gga-1:blarglike:672; refs: a3d27cd365424596a45bf39ccd56f85d
- **34.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:680; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 34.6s; refs: e8fb8c0f3c264b93ae8c52da6f0cbd50, eb86ded9682d431badb264489d702c7d
- **34.00s | G6** Action trial completed: 76f634b09e48427e9f0fbb401dcbecd9; obs=gga-1:blarglike:680; refs: 2f723a5ea84b488aa6b37444b2a27510
- **34.40s | G6** Action trial completed: 53c57a44fe054f1eaa290c430971405c; obs=gga-1:blarglike:688; refs: fc9d1f9b24bb41159bca8a8d1369bb0b
- **34.40s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:668; refs: 78f437da8eba43dab083e9f8ed88071f
- **34.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:688; refs: c0803917531047b49501ef6f47956abf
- **34.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:696; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 35.4s; refs: 9f4cfa7002cf4f66a7e4f6f45d811654, bde7e3299eac473b9706cdd6dd856b9f
- **34.80s | G6** Action trial completed: de69c7e0f58749719bf0ad1a423e9240; obs=gga-1:blarglike:696; refs: f976a9b84bf644b39fdd19807e27c022
- **35.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:692; refs: c3730e74ff984aaba53bced4633c1ddb
- **35.20s | G6** Action trial completed: eb8b8a62f35a4330a12fe4d34aef51eb; obs=gga-1:blarglike:704; refs: 91b77e8620f8424288a50a78eb420a91
- **35.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:700; refs: b690cf7f6b8a4d2887b763b683bf7524
- **35.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:712; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 8 times through 37.0s; refs: 19e37d9f0f1c49ca856032f57e109e59, e494517ababf461581cd8fa7f256bfc9
- **35.60s | G6** Action trial completed: 0435fa9e0a7a4a8089363b9cbb479e3b; obs=gga-1:blarglike:712; refs: 0749af9b514b477cb0a5e2c2c4d277f4
- **35.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:704; refs: ee850bed762f4f3c93f6bb6b2fc5f611
- **36.00s | G6** Action trial completed: 54844e204ae045c1b6507e2b0e7f5c8a; obs=gga-1:blarglike:720; refs: e7e6ac110e214f4a9f50e3612b8be9e9
- **36.40s | G6** Action trial completed: 3e64bebe657b4a769b58cdcfed8dc69e; obs=gga-1:blarglike:728; refs: 30f2af7ba69e4adeab3c5d9bcfaf6088
- **36.40s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:712; refs: e2409bf9259244efb0b7c7305d893f4d
- **36.80s | G6** Action trial completed: 16deec4cd872420ab926f0b1b1c1f1d7; obs=gga-1:blarglike:736; refs: fba0c7d57f9d42d4978f761938dad6cd
- **36.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:728; refs: 5f60704bd1b74261bd6a71a7ef0896b4
- **37.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:736; refs: 9a5d750f7a674f3680235e5d88ab6fed
- **37.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:744; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 37.4s; refs: bbfdb0ec00ac48c493ba7e0e114c8761, 725a7249d22f4d149deb27303fa1a2b5
- **37.20s | G6** Action trial completed: 6c4d3d8f3f954f758eede26ff9f47895; obs=gga-1:blarglike:744; refs: 3b5eb2284b4f48d1a1fdbe74007e0581
- **37.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:752; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 9f1af290161547d99ed7370fa7407bf5
- **37.60s | G6** Action trial completed: afddd7a62d094adca0040f3d29ee77a6; obs=gga-1:blarglike:752; refs: 0f4782d174c743c4ae188ba7e388a0d7
- **37.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:752; repeated 2 times through 39.2s; refs: ca6c91bf51ea40a282e035964cf270d2, 7dcdcb0f3c704f2b907395abf07dc2c0
- **37.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:756; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 38.0s; refs: 55e175fed1444318800ac38798d4b0ce, 0e5b839906964eb9a4d5180241873b26
- **37.80s | G6** Action trial ended: 0303365a7ca14f5d9babdc6454c90704; obs=gga-1:blarglike:756; refs: 38aac6622d3f4f5999a7e7c6c24b8b2d
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:756; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 31 times through 43.8s; refs: 3b7432ba8ea646f7800379ba3c03a58e, 4b4c4e446a6e4829801deeb0b0d0b41d
- **38.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 5a374de9cd4044659e9d4eeb78753d60
- **38.00s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:740; refs: 745945d5b007430d975bfe679ce07b35
- **38.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:764; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 38.4s; refs: 5c2d3219a0984578bbf0a36476b35576, 1d30efc0af434e64b07adabf33726f00
- **38.20s | G6** Action trial completed: 76070bbabbe34b7db5e593b7d239097a; obs=gga-1:blarglike:764; refs: ae79ae2f98a640f09187f3dac7b7508c
- **38.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:760; refs: 064d1cd61be34edf9871def4ee5e58c4
- **38.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:772; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 38.8s; refs: 0bcf5fcafb534b44b1201fe472728bc2, 10e064aa45d64822b87a9bba635ef14e
- **38.60s | G6** Action trial completed: 57ad17fcca85491ba86e74e9e8a918bb; obs=gga-1:blarglike:772; refs: 4ef24e2beccc4b0694bc3ede1fdd4c66
- **38.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:764; refs: f25747e0b6e04afea2535a5e8c58e464
- **38.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:772; refs: d1706119e807403eb5b92aee5745ffeb
- **39.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:780; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 39.2s; refs: 46a367806a714b3fbb7b60af25a93700, 9a38126855cf431e99bd37342f017a64
- **39.00s | G6** Action trial completed: 1c6cf7e3e1124221b1fe8c91c44e8077; obs=gga-1:blarglike:780; refs: 1144cdb9f4b34be9924233db0836604f
- **39.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:776; refs: ef41da30d9cd4896876a6dc1086128d5
- **39.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:788; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 39.6s; refs: 0b84e8bdcca54e26a6e65aa0f9a0b6e7, e33ba1c5714742728b000745dd64e619
- **39.40s | G6** Action trial completed: fd728c4109b04ceeb80e6748ac09632d; obs=gga-1:blarglike:788; refs: e1fc192735ff48fca018f838239ce6eb
- **39.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:784; refs: f2830316e0e844508b2c71200147135b
- **39.59s | G3** Tactical recommendation selected; obs=gga-1:blarglike:596; changed_cpu_decision=false; visual=unclear; repeated 6 times through 41.728438063990325s; refs: 831d2e44ebd844f39f72e6131af4a294, 4372e4c2bae5422ead940986c3929035
- **39.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:796; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 40.0s; refs: 699370cb342a49d598346624c5501487, 3e6c893a53004d658f0b733f436c71d1
- **39.80s | G6** Action trial completed: e19df0565dd2463e86f819d1bbe8e84f; obs=gga-1:blarglike:796; refs: 8c8987c5ac8f4a7092a5cf5245aea05c
- **39.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:788; refs: 4450a686d41242619505f63b2329d680
- **40.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:796; refs: b0ebc2a3ff49460781145ffce4aca785
- **40.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:804; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 40.4s; refs: 18dd040fb221438ba80dc1cda67edd14, 7d59b742bbdb499bb25fd955f6a67338
- **40.20s | G6** Action trial completed: 51deecab32f94c6c84c49fc9f7ff3ba1; obs=gga-1:blarglike:804; refs: a769fffe158d40cf8005dfc8b3dbdc5e
- **40.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:800; refs: b82c6282f6b3488fb036d267c30fed1c
- **40.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:812; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 40.8s; refs: 30c315b2283d4bc8afb3ee9fca7ad207, 70f9a9ae5bab4f1c87aafd2676539dc6
- **40.60s | G6** Action trial completed: 8229b1406a214ed9af9bcbcd2851e807; obs=gga-1:blarglike:812; refs: 939c023158c94dc8a3259a5fcd074d1a
- **40.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:804; refs: 4b4df01a8b35406c8baf97b4c1a87bc3
- **40.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:812; refs: deeb245cef4f41839bfd0f52cd5aa0c3
- **41.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:820; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 41.6s; refs: 42ee35233d6b4299a62e0470e4544a49, d8c5f372016d4ca38cbe53632f0c3129
- **41.00s | G6** Action trial completed: bbd70293a48c4e30ac107d28e5800ccc; obs=gga-1:blarglike:820; refs: 27298141f88640a5a8a853c8ecb246f8
- **41.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:816; refs: 5eb08c95bfcf41899e9f93f5281c1fc8
- **41.40s | G6** Action trial completed: c85492e72169468bb75b12b863eb2012; obs=gga-1:blarglike:828; refs: c760820632af409bb37138c5b692ee7a
- **41.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:824; refs: 2a4a830754494a25a8a018d8c57f2e20
- **41.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:836; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 42.0s; refs: 66b52b8864bd411ca8fac540bdd8f0be, ee701c25c47f448ea6d59d6eb566fcbe
- **41.80s | G6** Action trial completed: 2ea433559dd8435cb6e89d157fd1a2d6; obs=gga-1:blarglike:836; refs: e478568a2eb243e0b0ce46e31f5ae119
- **41.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:828; refs: d99d7f2f79f74fff83122aba646e84a9
- **42.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:836; refs: 3a5a6e4a1530423eb8618e1baa6d3b46
- **42.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:844; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 42.8s; refs: 56f6399b4ab94e92be2fd3773aa94d70, d21bb09f33a54c549c8c02f13b056456
- **42.20s | G6** Action trial completed: a63db74670574a72af359848b7c34b42; obs=gga-1:blarglike:844; refs: 02d3a2c9e0a04acda802f0f5413814f9
- **42.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:848; refs: 6cf3bb4b3ea148b3b4299d71111845a9
- **42.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:840; refs: eb270e90787a487aaef11a7ba7f62df2
- **42.60s | G6** Action trial ended: a50203f43d1d46999c83cc94c83208b2; obs=gga-1:blarglike:852; refs: 649ec64db96645e4b5c56e6e1d7f449c
- **42.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:848; refs: 93c638fabbfa4383925c006df3d862d4
- **42.80s | G6** Action trial ended: 34f5ba5f1a39469d8e64b1f9cfae2515; obs=gga-1:blarglike:856; refs: 99fc456dac7c4b149265efc002a3b61e
- **43.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:860; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 3ca7b278cb1f40848f92c5febb7e7e97
- **43.00s | G6** Action trial ended: cef2dcdd11f4488cac092bced13c1c81; obs=gga-1:blarglike:860; refs: d0bd48bb94154c65b6b028485e5f30df
- **43.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:852; refs: 5898cea65f734544a8082b647c9b3c7a
- **43.08s | G3** Tactical recommendation selected; obs=gga-1:blarglike:652; changed_cpu_decision=false; visual=unclear; repeated 13 times through 49.33074017101899s; refs: 3281a30abff04671aed4d0269b78a32e, bda0f8194a944326a977b30ae8c5f841
- **43.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:864; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 43.4s; refs: 055fd4c740d241519fde985f912a92bb, 51b9348a4ae94745a40073a3024ef56f
- **43.20s | G6** Action trial ended: 873d1ca57744431381b2f769d5ef9c52; obs=gga-1:blarglike:864; refs: ea77af60aa704f85bada7436559104f9
- **43.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:860; refs: 2367c876a02b446a887cb7a4a5caff0d
- **43.40s | G6** Action trial ended: de2b9d4943324760a4c10ca53776c638; obs=gga-1:blarglike:868; refs: b389ec21c717429fa55405595d9b3b82
- **43.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:872; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 65c4c22c16f3464c8f1b4ba58c03ef6c
- **43.60s | G6** Action trial ended: 228d0b537c9b4a5ea11752581c8dcd71; obs=gga-1:blarglike:872; refs: 2d54d2100d7d4f7ab6eec9e7ebc192ff
- **43.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:864; refs: 00ceb7523cec475ca0c1baf85a48b13e
- **43.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:876; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 2f4a1c9d3e6b4b5ba22eaca8c428433c
- **43.80s | G6** Action trial ended: 2195431f69e24989be6b1b21b825989a; obs=gga-1:blarglike:876; refs: f683a23786144230a46535c4094b0b55
- **43.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:872; refs: 1ba79636f4b449dc9dcf2b5160a61f02
- **44.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:880; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 44.6s; refs: 7a5da197cf70404cbffbddc8c190d6ec, 6fd81ddc8e404fc8895421cbad75e137
- **44.00s | G6** Action trial ended: ea5c5bb0369048c9a771538b94a3e2d8; obs=gga-1:blarglike:880; refs: b25f550c15df417dabb04fa138782e25
- **44.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:880; state="success"; refs: 7ae621ecc56d416d97be41f285ddd16a
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:880; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b5dae7ab3885485a9f3897567cce8b34
- **44.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: cec0107d0ce440ed9a045231c76499e1
- **44.20s | G2** Lifecycle success; obs=gga-1:blarglike:884; state="success"; refs: d1ffdb6dd7f74b5290f8b6620a6c2c1a
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:884; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 45.0s; refs: 0f75293adfdf45d389977281915f9def, f9fbe04a2eb24b548096fc24dbbee3f0
- **44.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:876; refs: ab41df13be374909af18f6ff89ff25b2
- **44.40s | G2** Lifecycle success; obs=gga-1:blarglike:888; state="success"; refs: 363ea08d1e7c41bbbf8944eb1b90f53e
- **44.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:884; refs: f725f1f73f164f44879c4b6ea833d9fe
- **44.60s | G2** Lifecycle success; obs=gga-1:blarglike:892; state="success"; repeated 3 times through 45.0s; refs: 049e1f14a9a04e489b7a2b7e4a9914d8, 70d18e8d60db4db5b6b809a57fc839a0
- **44.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:896; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 45.4s; refs: af748d74db5e429bad6e9b698189e108, d3e59d020746467493c801a7e8e5f65a
- **44.80s | G6** Action trial ended: 77d7973f8c804bdd9b5a84723ad38ee3; obs=gga-1:blarglike:896; refs: e4cf796d85264e43b7faa61d4d206e38
- **44.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:888; refs: 0fa6f687b1194208be87866670332e58
- **45.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:896; refs: cbbe500d7c104b1c8bbca56bc8a93c79
- **45.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:904; state="uncertain"; refs: 167461f4d276451d9cc29619806c3f45
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:904; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 49.8s; refs: 7bb976462c834097855715062e20735e, 24834f84457d45d894b0e3b45927e124
- **45.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7278616f58374bc8931960037a7c7c16
- **45.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:908; state="uncertain"; refs: 868dd36ffb864569b0915c1317dc5764
- **45.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:900; refs: e18d56e905ae48b1a18ccef25388bffb
- **45.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:912; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 45.8s; refs: 2456ef38af0e4a5bbc96a5f2f602edfe, 39b80449774c47779d78c93399efbe15
- **45.60s | G6** Action trial completed: 708db5cceb994799ab935d83b3135b77; obs=gga-1:blarglike:912; refs: 50273679fa6747cb8f9c4a82caeea736
- **45.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:912; state="uncertain"; refs: 13f0a658be104cb1b99dfbaa5faf27bb
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3f9cdf1a8a9f4d95bc2b95cf39bf4f12
- **45.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:916; state="uncertain"; refs: dd3efb503c084d6ebf9c124655758b91
- **45.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:908; refs: 2ccc81f1b7c3488c83edb028aa023db6
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 9ed26bc60ae24292819e347630ed213f
- **46.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:920; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 46.2s; refs: dbdc24487f924073b9aaa6f1649e6488, 2d1d71eb39914162bbe131cbfd89bb5f
- **46.00s | G6** Action trial completed: 9d2cb6f19caf4931bcdb0ff63b40a376; obs=gga-1:blarglike:920; refs: 9207eca6755b445fab9e035b0cc2c7d7
- **46.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:920; state="uncertain"; refs: a72050284bc5440f9d4004193d2b85b9
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 9eac9e44e4f24f00bcb5b2f4d17458bc
- **46.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:924; state="uncertain"; refs: 777303e5446d4b54ab71fbf3553a6d03
- **46.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:916; refs: 50b53353534049b7bce1c0431bb90bfc
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9ce7585ef3c947cca8b0e33996d6ca24
- **46.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:928; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 46.6s; refs: 65969a94a3934bbeb5e36689d5b29c7e, 59bfe859b0464b88a8b98da32171688a
- **46.40s | G6** Action trial completed: 649e70f29f0a414f91c5a4a6548c176a; obs=gga-1:blarglike:928; refs: f47486cb621e45ec9f5cf2e49c1b3ec3
- **46.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:928; state="uncertain"; repeated 9 times through 48.0s; refs: 1bca55577c9c4fbfb8137464f3899bc7, 7564ec475d114025938101e8fb992040
- **46.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:924; refs: b4afcf4bdd4447fa922bc23c86351353
- **46.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:936; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 4 times through 47.4s; refs: 29f74f5e52c4472685c0fc2444f99890, f2c4dea5e1eb48028996ce30aef5d303
- **46.80s | G6** Action trial completed: ddc2495499184c71bf2448660092d905; obs=gga-1:blarglike:936; refs: aa290f73a11f44caacda83b891f3032b
- **46.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:928; refs: d27da47d92154fe8b7c05f83f6c23b09
- **47.20s | G6** Action trial completed: 5049111663db495fb0a2197d7f8e52ad; obs=gga-1:blarglike:944; refs: d434da75b0804abbacf221dbd594cb7d
- **47.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:936; refs: 908607a5f6114a0aa671cc28b8a93c9f
- **47.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:944; refs: 29803f82be2f4f4cb6d6cdd006fbbb00
- **47.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:952; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 47.8s; refs: 66a116de438f4029bb1242ead9049a86, 1e007f5e95f34394be33e8697e29ea5d
- **47.60s | G6** Action trial completed: b2fd4ba318084a558bddc41d7c6f2244; obs=gga-1:blarglike:952; refs: 94c1911a4eb84be38100c3167b1dc4e1
- **47.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:948; refs: a626f19b6fd348a4b1ebb0fc07ffcd52
- **48.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:960; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 48.2s; refs: de3657044f3642c68052d9ef3106beff, 5d801ed68d564b96ba189fd0aa41c3fd
- **48.00s | G6** Action trial completed: 5b44bc54ace14640b427461eab995627; obs=gga-1:blarglike:960; refs: 5b9bc32ed2a0463691f1eefee353dbbb
- **48.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:952; refs: 772dd6d241374aa486a62c9961c88d4a
- **48.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:964; state="active"; refs: 3051b0e7b51f42b699cfb8cf77a9941d
- **48.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:960; refs: 9854477a5dff44cda426f7335a44b2e0
- **48.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:968; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 49.0s; refs: 8d7ded4699a745c291b90b79f11b8bed, 1c7e81e6469c4856aa53b1280363383c
- **48.40s | G6** Action trial completed: f5fbb0d37da745388e7e383d95d09722; obs=gga-1:blarglike:968; refs: 4cee83cded7f456bab9c6dd2158949ba
- **48.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:964; refs: 59016c3588ee4ad598c47c12118957af
- **48.80s | G6** Action trial completed: 81f3dda777bf436f98b66f6299ee4a21; obs=gga-1:blarglike:976; refs: f7a54734d65843bf9a757d534e5adf78
- **48.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:972; refs: 5a15323dba7f446cafff2479ccf909ca
- **49.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:984; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 49.4s; refs: 4ea174546ad84ec4a423ce915debb5a5, b7c8069dfff04d078ff87620a51e9118
- **49.20s | G6** Action trial completed: c541c8645f8340d4ace2b0967bf385e3; obs=gga-1:blarglike:984; refs: d967946c62e24bdab10d0836c59d3c0c
- **49.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:976; refs: 4c01af93c4fc47c094407d4fc4dab9d7
- **49.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:984; refs: d959120f047d4d2380589ee765a24ae0
- **49.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:992; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 49.8s; refs: 3571dba172e44c37a852a638386b4aa4, 76bf835174044afba5d84c6b6625516b
- **49.60s | G6** Action trial completed: 90efbcd0dda64f559e14a2c714c30215; obs=gga-1:blarglike:992; refs: 178be71bd7944414917b4c18bf1b4141
- **49.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:996; repeated 2 times through 51.4s; refs: 52320d3f0de843f4a36d41656d7792a4, 55b95454e6b448009e0fb1d93b7578c3
- **49.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:988; refs: 25e01f4b864748f0877411107a245d7d
- **50.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1000; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 50.2s; refs: facb5d56031543c19698994c29fce27e, d7c9588c12e3465e9a274271bbb3c7b3
- **50.00s | G6** Action trial ended: 5928ade78a7241fbacf6182a99b147e8; obs=gga-1:blarglike:1000; refs: 46869396b4d346e39f175c58947cd564
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1000; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 33 times through 56.4s; refs: 2c7eb36e8dca4ad3b92a65bf8fb9b515, 9964a95df1c042c7a19317ed5c35fae8
- **50.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:996; refs: e53631dc918a4915821ecf3dbae102b2
- **50.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 36f847a029054e6280924ef3c6a92d6f
- **50.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1008; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 50.6s; refs: e68563ae14804a6caf82635c96f41b94, c6daae0491bb493592c71a339d6ce0d5
- **50.40s | G6** Action trial completed: 92eeb963a18b422d899badc87245780a; obs=gga-1:blarglike:1008; refs: 30fa02de533a4ff982424390c2a043e8
- **50.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1000; refs: d48c9ea4bdca45c49a009bd46647a140
- **50.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1008; refs: a032411a00e44869b39e20133f65e3f0
- **50.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1016; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 51.4s; refs: 82bcd02cea294368868c0b0d886e4f22, 3d81acf50d9e4c88ae52751ea8017519
- **50.80s | G6** Action trial completed: 486ffd441dd14209b3db643bf629c43b; obs=gga-1:blarglike:1016; refs: 98f6e700a1ee4e0c8cd59b985ec7fce1
- **50.95s | G3** Tactical recommendation selected; obs=gga-1:blarglike:768; changed_cpu_decision=false; visual=unclear; repeated 18 times through 58.376862113014795s; refs: 81b8ac7995ff453e8f21891ff5915653, f2f025b0bc814e6abea9e462533f4994
- **51.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1012; refs: 0b6b1478038d4ab7be0a801443c289cb
- **51.20s | G6** Action trial completed: dfda5f4c0d3c4e9cafe69a3c0d43b8d3; obs=gga-1:blarglike:1024; refs: af6b12174c534143bc72db7718bba85e
- **51.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1020; refs: 9ea204d61657452cad3c3eed9c44baf2
- **51.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1032; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 51.8s; refs: 5d2c540d79184d5e8d6bd65af2a9017e, 0a44429190f24d38ac30b62d4def6384
- **51.60s | G6** Action trial completed: 6609eb3a7eaf41969220d9904c455e8c; obs=gga-1:blarglike:1032; refs: e536a3cb65894da5a1b2e4c2ba38d932
- **51.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1024; refs: 6bcb84b0afe744348508f80488c3d921
- **51.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1032; refs: e2fe859ec9114b8e93ff1091b6b8c0a1
- **52.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1040; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 4 times through 52.6s; refs: 14118307b147429ba125cc8252e496c5, 6d778f79952f499d912704fdd9322678
- **52.00s | G6** Action trial completed: b9dafa09619a441fa852e9209a7be070; obs=gga-1:blarglike:1040; refs: 5866a62b82d241d0803a24e9bd4f1069
- **52.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1036; refs: 4363c542374443aa8adfa73d3b1e1d9a
- **52.40s | G6** Action trial completed: 21310bd2fe7a47ce9ff9173232a8e079; obs=gga-1:blarglike:1048; refs: e50f41e393164f2290b912ce14569360
- **52.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1044; refs: e45cfd3417d543189ee2c6d291ad500c
- **52.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1056; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 53.0s; refs: c896fd3782cd43a1a74ff44d2d385486, af7149e68eb84ce6aeee562b8726dc25
- **52.80s | G6** Action trial completed: ec490d4489394a4195a26748d1eaca92; obs=gga-1:blarglike:1056; refs: 004fc95293644fa9806b6974cf210e95
- **52.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1048; refs: 6ce1ac2856eb48c1a55fed46afa4baa9
- **53.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1056; refs: 915c58b8f17b4c40b420ada167577937
- **53.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1064; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 8 times through 54.6s; refs: d32d3106a4274553b31c13de01ff7be5, 2171f9cae3324556a8a1823f74c35175
- **53.20s | G6** Action trial completed: 9d9fdd87cd2348ebb5ed8da53b7ecad5; obs=gga-1:blarglike:1064; refs: 5522ad7c51fd4d8d8faf99eda39ed23e
- **53.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1060; refs: 184c7ed3d53f4ff09f55a569c5cb435a
- **53.60s | G6** Action trial completed: 44cc49f7fca04489962a879f078ebe8f; obs=gga-1:blarglike:1072; refs: 30ae5d94747c4ee9af4776c96d9f7e8a
- **53.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1068; refs: 7f6c04602411493e8a8a2b7bc601edaf
- **53.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1072; refs: b366a83e31674f59ad34d5d8f6d485b5
- **54.00s | G6** Action trial completed: 00c4a3f23a4f4230b2c2d2bcca94cbec; obs=gga-1:blarglike:1080; refs: 9cd9991788f045e7a06e8b01dbe4ab48
- **54.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1076; refs: 6b14071af1be47ea9c41a0996300e8a0
- **54.40s | G6** Action trial completed: 452fd8399cf5487ead97bfabd9106312; obs=gga-1:blarglike:1088; refs: c3dedf6b4e224b33ba46f9c520a555c3
- **54.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1084; refs: 481139455ac14fdc84d8c6d8cbc2d255
- **54.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1092; repeated 2 times through 56.4s; refs: 7e41b308833c4b2e811a559ad79e3ab5, ff8c8145a8bf42219b1f1ab0db365d26
- **54.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1096; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: c3f19d5f821c4b02bb223ca2e54fd49f
- **54.80s | G6** Action trial ended: 1d7b69c90dcc4b62a9395cb846691a5b; obs=gga-1:blarglike:1096; refs: dde41ef6c9534c268dd4a44d9888bba4
- **54.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1088; refs: 9f095c3c3b434c21a82248dd70cdeaf8
- **55.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1100; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 55.2s; refs: f875ebcf3efb4a97b35da8e6ed7a31d2, 8416eec78b3247b091e825d3e78adb28
- **55.00s | G6** Action trial ended: d910348656ef490d8a995686d16090d3; obs=gga-1:blarglike:1100; refs: 8635177d2dcf4824a29f4ac2100f8a7a
- **55.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1096; refs: 7723f2d5dec84e1cb41224c80110c9ad
- **55.20s | G6** Action trial ended: 4a7ab2d4a32d44ab84f6ad418b4e2ee5; obs=gga-1:blarglike:1104; refs: 9599bb8fdae24fcf8479b3fbb627a40f
- **55.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1108; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 4a8728e5f9774ed3b944b2d58ae8c48b
- **55.40s | G6** Action trial ended: de0ccb39a09c45e6b5782f469a87682d; obs=gga-1:blarglike:1108; refs: 4fe3e7320ec94f7f8df6b0df7edbb30e
- **55.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1100; refs: 78177b1e0b8a4b0b89c7bebf96067624
- **55.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1112; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 55.8s; refs: 509abc73ae734ca0a69033ce1b3192b4, dca85d2db4f144918ca5fc7412584147
- **55.60s | G6** Action trial ended: ff6a3fbff79e42d5b3da5899ab756a6d; obs=gga-1:blarglike:1112; refs: d528bec08d6f4764b461853974de0646
- **55.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1108; refs: 870d97ffad664325b84a8008abf36445
- **55.80s | G6** Action trial ended: 64352716a95841aeae1a8ca18bb65eaa; obs=gga-1:blarglike:1116; refs: e29684d0a2bc427a968df5b3c5418b77
- **56.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1120; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 96b76438f00148719f44509dc9420aee
- **56.00s | G6** Action trial ended: 72c67bda6685411282df9e66a0ac4624; obs=gga-1:blarglike:1120; refs: 15961c173d6f45588cd99652c546f713
- **56.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1112; refs: 39fb70a4fb5a4a1dbbaed2b01f38c166
- **56.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1124; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; repeated 2 times through 56.4s; refs: b46856a7f4a6499fbcaa7e770a4e4c4a, 808a2ca1780a47cc93a84bb9ca26a077
- **56.20s | G6** Action trial ended: 4d84f9339ef440b3978d831929b99aaa; obs=gga-1:blarglike:1124; refs: 93f228d3ccf84430ac93abc94c5b335b
- **56.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1120; refs: d9bea6b3951245318c5929b3bac8c59d
- **56.40s | G6** Action trial ended: b821f7ff0a55436a9d5618270b5f3bc5; obs=gga-1:blarglike:1128; refs: 6bcd8239823d4495a07dc774b47df231
- **56.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1132; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 5500766047aa4135affd961e877b70f3
- **56.60s | G6** Action trial ended: 21c587a1546a452a9e4d00e64a4c1380; obs=gga-1:blarglike:1132; refs: 8d4864c889254e268ea63de57c512b02
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1132; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 57.8s; refs: 4d16f3305375497db405ed609b627798, 9a6d75b7ab8a41ba81154a7d59b3737b
- **56.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1124; refs: 8a41ce8d3e1043fa82602d6eaed7d8c4
- **56.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 2d8bcb414c8c4712a4a1d9e4080487ab
- **56.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1136; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 2 times through 57.0s; refs: 4bd54e465d9341579ac186a82b20472b, b40af60685954f439d44a31a116c1e71
- **56.80s | G6** Action trial ended: 98303c74a14a441c9f1f2148bc7b3494; obs=gga-1:blarglike:1136; refs: 5e6ddc10feda46f5b9eeb8f05d32560b
- **56.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1132; refs: 48a56d7f9712493fb69d2b916b719f6f
- **57.00s | G6** Action trial ended: 168a5773ba914790a52f6af7b3492206; obs=gga-1:blarglike:1140; refs: 8aa8370197c64d7b8496c9ae9b3178bd
- **57.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1144; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: b646a96d7e424244a400ceae9bb7ad07
- **57.20s | G6** Action trial ended: 8a8a92935be34f3a8ee607a68d211a83; obs=gga-1:blarglike:1144; refs: 4d59a0d6701a4bedb9abe93e2b403362
- **57.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1136; refs: 036eec74ee4a4064b09feb19a67d979d
- **57.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1148; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 960ce16184c949558aac179297554b35
- **57.40s | G6** Action trial ended: d3d73c10236c4a188332a8facc5f0034; obs=gga-1:blarglike:1148; refs: 20cc07d433a74fbebccc09ce5ace705a
- **57.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1152; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; repeated 3 times through 58.0s; refs: 07246a9a22ed4cd3b98140b38641974a, e1ab2d17379b4c709fcb4c8b5964fedc
- **57.60s | G6** Action trial ended: b1703899c00849959fbd025d076c4d6c; obs=gga-1:blarglike:1152; refs: ba5bfa0c68e047a9b2694fcefbdd4269
- **57.80s | G6** Action trial ended: b679c41681824f1385b24a41f2c33f4e; obs=gga-1:blarglike:1156; refs: 51246339974c4b47bf2c00b762538742
- **58.00s | G6** Action trial ended: bba799b4780e4c1bad9d63bbddbd0a0c; obs=gga-1:blarglike:1160; refs: 46ac5a9b514d4474801acacb75c1a93c
- **58.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:1160; state="success"; refs: 728caaafa86841e18ea28de0465215d9
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1160; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 76f76812df3444788da129d495ede12d
- **58.00s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:1144; refs: 25eee562c85d4d8384110ccc1ab5900c
- **58.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 76d7ffc1c0d945b798b78f6fa6ce3e9f
- **58.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1164; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: c67c3ff7124a4c1598d29c2be989a08a
- **58.20s | G6** Action trial ended: ea555f7f213b4668a42df42d51992467; obs=gga-1:blarglike:1164; refs: 2972a4744a524eb2b761040501e64a5f
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; refs: 07a33c9451204ebc96ef98d9660dad29
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1164; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 59.0s; refs: 738310ac8f6b4ffda4b579a9f4b13d9b, 19656b82ebd94065b8a9c502c2a62ea8
- **58.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1160; refs: 195905bd5e49438396732323d1f59d75
- **58.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1168; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 16da2c8023774d4ba84277665ce0ff5e
- **58.40s | G6** Action trial ended: da397fb807e247ffb8dd959560352b5f; obs=gga-1:blarglike:1168; refs: 47d18a30b93548ad854e2dbbb1e1486c
- **58.40s | G2** Lifecycle success; obs=gga-1:blarglike:1168; state="success"; refs: 8096586397bf4d8b98ba13e0ecba3f5f
- **58.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1172; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 1a420e06178540f89339adda36e0af05
- **58.60s | G6** Action trial ended: ef4f7d1df0d842399c861da7f5341194; obs=gga-1:blarglike:1172; refs: b1917cfb4dfd464da5a1eb9b5026a8ee
- **58.60s | G2** Lifecycle success; obs=gga-1:blarglike:1172; state="success"; refs: 072ab47b17aa4a73a8b988e4c856639a
- **58.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1164; refs: fd6d4cca035443c6ac8d6a2803ff87e4
- **58.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1176; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 122ec4a257114af39d3245ca2a89e503
- **58.80s | G6** Action trial ended: 6edb193e3b004a43811cd6163abcc4b7; obs=gga-1:blarglike:1176; refs: b6b0cdeaf16c46b184e659b4ae225812
- **58.80s | G2** Lifecycle success; obs=gga-1:blarglike:1176; state="success"; repeated 2 times through 59.0s; refs: e7d3650f6f6644d2827551f422dcfb39, 9a9464c5af0f4c999d38209010878c0c
- **59.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1180; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: ff459c32a07a473085f986c38853005d
- **59.00s | G6** Action trial ended: 34693a5630114cd198b256dab1f2cb35; obs=gga-1:blarglike:1180; refs: a232ab334d864ff2b768ffbf4d8e3688
- **59.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1172; refs: 921f89e2e0824ffebee630bcd6e65734
- **59.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1184; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: cbc66cfd92b84aadbeec5dcef6104f9c
- **59.20s | G6** Action trial ended: 5fec585d74ce41bbaf60a72cf9107b2e; obs=gga-1:blarglike:1184; refs: b82121da328045d19048383033726ade
- **59.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1184; state="uncertain"; refs: 95be2481cd3a4d82b376b3fbaa1b0b38
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1184; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 59.8s; refs: 237d502da26147e1826b83e3e001bab6, 2dd8184d79444f9b99fe2205440dea81
- **59.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 9a85a8440f7941c3bdeede91fecc3832
- **59.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1188; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 6bfb10d8704546948920514a25b17c75
- **59.40s | G6** Action trial ended: f798ea5c5c0d44678bafdb2bfb4f664d; obs=gga-1:blarglike:1188; refs: 4a925178e65e49dbad77531e1af25a66
- **59.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1188; state="uncertain"; refs: a9968c6069b742d29b222f7a7a7dadfd
- **59.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1180; refs: 5f01c9a376fa49c09d925f67611d909e
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+54 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b0317d95de36481a8f06b4fa431584d4
- **59.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1192; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4, tactical_preference=0.12"; visual=unclear; refs: 8df6a89e251b4d6db3936405600ccfc8
- **59.60s | G6** Action trial ended: d59b46c5f7b049059d312d39491c195a; obs=gga-1:blarglike:1192; refs: 11137f34532e4589b04775ce4f38e217
- **59.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1192; state="uncertain"; refs: 7126caf241064271a0f36ba61f2dc54a
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=54 (+3 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=54; refs: 6312238961ca4a2a81927f192bb6dd52
- **59.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1196; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale="recorded score terms: exploration_bonus=0.4"; visual=unclear; refs: 0af572b409544121a17e784617fa0ca3
- **59.80s | G6** Action trial ended: fdf42f11b9a244e0bdd17b1b1259429f; obs=gga-1:blarglike:1196; refs: 54a4f85bcc7e4e8781c66a5b62c98e23
- **59.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1196; state="uncertain"; refs: ee861f742e614ad1b08dec3212825ae4
- **59.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1188; refs: 61a833084e9c485ba83ea2de16dd57f5
- **59.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1196; refs: eca72de077474ba49673dd2594748d05
- **60.25s | G3** Tactical recommendation selected; obs=gga-1:blarglike:904; changed_cpu_decision=false; visual=unclear; repeated 2 times through 60.69694582908414s; refs: 6c16720891da47bab455b433c456f469, aa3bd29007be41918444d57d531bf7ac
- **61.08s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:920; changed_cpu_decision=true; visual=unclear; refs: dc4af9716b664a4abd63e94e1124fe5c
- **61.57s | G3** Tactical recommendation selected; obs=gga-1:blarglike:928; changed_cpu_decision=false; visual=unclear; repeated 12 times through 65.88097117003053s; refs: c5d7025a787f403591be7557628e4bbd, 4b6cc69f8399408582616a4650f1a733
- **67.26s | G3** Tactical recommendation selected; obs=gga-1:blarglike:1012; changed_cpu_decision=false; visual=unclear; repeated 21 times through 75.0931480540894s; refs: f47be6126c9545a8a32da776b5ef1f53, 624b10e69331417fa269e7d5c31d61f2
- **78.84s | G3** Tactical recommendation selected; obs=gga-1:blarglike:1184; changed_cpu_decision=false; visual=unclear; refs: 58aa4493eb8e4d9da45206291871360c
- **79.25s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:1192; changed_cpu_decision=true; visual=unclear; refs: 0ef3098c78994549a77f9016b5c33117
- **80.50s | G4** Inputs released during interruption; refs: 89321f0125904d359b3fbb2fa133070b

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 3 | 0 | 0 | 0 | 3 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | unclear | inconclusive | 0.28 | unresolved | `b229d715bc614e59860d8ba2700ae65d` / `gga-1:blarglike:40` | Inspected both retained images: frame 40 is almost entirely black with a few sprites; frame 44 shows a dungeon layout. The supplied action event originates at observation 36 and no CPU decision tied to observation 40 is provided, so the pair cannot support an action-appropriateness judgment. | input.dispatched 317d0883c75f47269c6e0f2b19b1285a (source observation gga-1:blarglike:36), action.execution_feedback 2f3a74a861b4456c91f651782cfc5d99, observation.available 5d5ebb7bcaf147ba81539c24be11629e, learning.action_trial b229d715bc614e59860d8ba2700ae65d, data/experiments/V10.2.17/blarg_opt_i2_ocrfix60/episodes/blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike/screenshots/frame-000000040.jpg, data/experiments/V10.2.17/blarg_opt_i2_ocrfix60/episodes/blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike/screenshots/frame-000000044.jpg |
| blarglike | cpu | unclear | inconclusive | 0.25 | unresolved | `e37dc25c67164e42a7ff6c23508bfe5e` / `gga-1:blarglike:48` | The event list links the physical dispatch to observation 44, while the pair begins at observation 48; it does not establish a CPU choice made from the paired pre-action image. | input.dispatched f1c107f0de5b4be59aab25d51d585924 (source observation gga-1:blarglike:44), action.execution_feedback 6ea88d9c8fb8461cb1c73d4379dfa7b5, observation.available eebd26f09a4248bb81297fc72d196b5f, learning.action_trial e37dc25c67164e42a7ff6c23508bfe5e, data/experiments/V10.2.17/blarg_opt_i2_ocrfix60/episodes/blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike/screenshots/frame-000000048.jpg, data/experiments/V10.2.17/blarg_opt_i2_ocrfix60/episodes/blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike/screenshots/frame-000000052.jpg |
| blarglike | cpu | unclear | inconclusive | 0.22 | unresolved | `f050588e176b4ff9a676b0c0d7eb9d62` / `gga-1:blarglike:40` | The pair shows a visual transition, but the listed physical dispatch is sourced from observation 36, and the learning trial is a candidate-effect record rather than evidence that ArrowLeft was chosen at observation 40. | learning.action_trial f050588e176b4ff9a676b0c0d7eb9d62, input.dispatched 317d0883c75f47269c6e0f2b19b1285a (source observation gga-1:blarglike:36), data/experiments/V10.2.17/blarg_opt_i2_ocrfix60/episodes/blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike/screenshots/frame-000000040.jpg, data/experiments/V10.2.17/blarg_opt_i2_ocrfix60/episodes/blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike/screenshots/frame-000000044.jpg |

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

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `70.82s`; investigation duration this resume: `498.083s`; cumulative investigation duration: `498.083s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1246.2s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10217-01 | incomplete | incomplete | 134.083 | 200.0 |  |
| V10217-02 | incomplete | incomplete | 182.109 | 200.0 |  |
| V10217-03 | incomplete | incomplete | 92.903 | 200.0 |  |
| V10217-04 | incomplete | incomplete | 88.988 | 200.0 |  |
| V10217-06 | deferred | None | N/A | N/A |  |
| V10217-05 | deferred | None | N/A | N/A |  |

Codex reported 6 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


