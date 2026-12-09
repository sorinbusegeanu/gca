# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.54", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 87.71200093906373, "source_observations_complete": true, "updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3abd7db2022d405ba837d5f34240c664` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `75b6a5241b674d1d8d269690134ecbee` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fb548033b14d483fb1967568a382b631` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4b30d72985b14351b20b9d66fa9aac07` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `17a7c577f93a47c8af23dae714c0ef58` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `88f339e8ca11458eae07f63e9b5c3d86` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e49bcb7edb354642bb5264f8daaf5979` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ebd1be4a2e3142fcb4d3c9da74a6bacc` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `51b8775a4166435b9abc991011ce628d` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8cce11bad8d242a4b66e422666e82d5f` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `988d0e1c78ca40a58df60d06c1e73623` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `76a7c683381b4d0b97d0a169f83d295b` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 23, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 26, "motion_identity_observations": 22, "physical_input_events": 181, "semantic_identity_observations": 24, "spatial_updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `47d16d45a4bd4c1bbd31b202b2786275` at `17.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bb88acbb79ef4a5e84f415970ad1f56c` at `17.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `091c7e6e081a410683c4f94bddd23921` at `30.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e93da722829d4284932f1596bb1b345e` at `30.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f4e67c878c934f6eb24b3e52ac2ea9e5` at `30.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `da94e88691e64baebf124fa2d72296ee` at `31.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e6bff51e2f404fac88af1da3d61baa96` at `31.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9b4cb417986648a898d73327db6d1daa` at `31.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `75f0e8cdcd7e4658b49319796c229476` at `32.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c218ffe55e274367bb8cd63a69d25c72` at `32.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d72625b868ca41e7869bf8e7b31335f4` at `32.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b556eec49973424cbb5075b40861abaa` at `33.4s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0758_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.53"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6187, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [10.514975043013692, 27.362173793953843, 8.690359996049665, 31.164991754922085]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 4, "rejection_reasons": {"expired": 2, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3414, "prompt_tokens": 127620, "total_tokens": 131034}}, "bytes_written": 22526737, "dropped": 0, "dropped_essential": 0, "events": 6125, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0001277400879189372, "instrumentation_overhead_s": 1.1985794622451067, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 26, "saturation": 0, "serialization_s": 0.2064874768257141, "total_instrumentation_overhead_s": 1.1985794622451067, "trace_bytes": 22526737, "trace_writer": {"bytes_written": 22526737, "dropped": 0, "dropped_essential": 0, "events": 6125, "flush_complete": true, "flush_duration_s": 0.0001277400879189372, "instrumentation_overhead_s": 1.1985794622451067, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 26, "saturation": 0, "serialization_s": 0.2064874768257141, "total_instrumentation_overhead_s": 1.1985794622451067, "trace_bytes": 22526737, "write_errors": 0, "writer_busy_s": 1.0905471371952444, "writer_terminated": true, "written": 6125}, "write_errors": 0, "writer_busy_s": 1.0905471371952444, "writer_terminated": true, "written": 6125}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.07584, "p95_s": 0.0862, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.01525913959295373, "p95_s": 0.017929553985595703, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.111486, "p95_s": 0.1299, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 4, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 4}`

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.31604554096702486 s; successful requests 295/295; stage samples 1173.
Value: `{"recommendation_age_s": {"count": 288, "mean": 0.2899451047984864, "p95": 0.31604554096702486}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 288, "mean": 0.2899451047984864, "p95": 0.31604554096702486}, "inference_s": {"count": 295, "mean": 0.07371481780428439, "p95": 0.13124097709078342}, "preprocessing_s": {"count": 295, "mean": 0.02756204034470148, "p95": 0.07181098801083863}, "queue_s": {"count": 295, "mean": 0.03237572526243531, "p95": 0.08150504005607218}}, "submitted": 295, "successful": 295}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 1, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 288, "selected": 1, "visual_view_counts": {}}`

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
Value: `{"count": 1, "samples": [{"duration_s": 19.8, "end_s": 59.8, "first_observation_id": "gga-1:blarglike:800", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1196", "lifecycle_owned": true, "preceding_execution_id": "c18940192a2041108e7744d4052ff457", "start_s": 40.0}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `106c32c01fde4d5aae746cf064daddcf` at `40.0s`.

### R-10 — Lifecycle ownership: FAIL
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: Prolonged gaps with valid action proposals.
Value: `{"count": 1, "samples": [{"duration_s": 19.8, "end_s": 59.8, "first_observation_id": "gga-1:blarglike:800", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1196", "lifecycle_owned": true, "preceding_execution_id": "c18940192a2041108e7744d4052ff457", "start_s": 40.0}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `106c32c01fde4d5aae746cf064daddcf` at `40.0s`.

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"blarglike": {"decision_count": 297, "lifecycle_samples": 297, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 181, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 297, "cpu_suppressed_by_lifecycle": 119, "dispatched_actions": 181, "effective_actions": 182, "physical_inputs": 181, "selected_action_decisions": 182, "selected_decisions": 297}}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 18.9385745, "p95_s": 31.164992}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 10.853154330980033}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.15488215488215487, "lifecycle_s": 59.4, "observed_s": 9.2}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 7, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 10.853154330980033}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0758_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 10.589594239019789, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.013808091054670513, "provisional_before_first_decision": true, "request_id": "3cb45874c7914ebfb7886bc09a950d59", "stage_timings_s": {"commit_s": 0.05878403503447771, "eligible_wait_s": 0.0008308300748467445, "inference_s": 10.514975, "request_preparation_s": 0.000241192989051342, "route_to_request_created_s": 0.0007043740479275584, "scheduling_s": 0.012221129960380495, "validation_s": 0.00048817694187164307}, "validated_objective_delay_s": 10.587786221993156}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 153, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0758_r01_01_blarglike_blarglike", "guidance_event_id": "5bf5dde98f074886a2b8c3854c17f65a", "guidance_request_id": "3cb45874c7914ebfb7886bc09a950d59", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0758_r01_01_blarglike_blarglike", "guidance_event_id": "003c7e587d04419b8ab9007dd26246d0", "guidance_request_id": "3cb45874c7914ebfb7886bc09a950d59", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0758_r01_01_blarglike_blarglike", "guidance_event_id": "e8bc7cc55ad04152a621b0e3dc986221", "guidance_request_id": "3cb45874c7914ebfb7886bc09a950d59", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0758_r01_01_blarglike_blarglike", "guidance_event_id": "a21015ac5dc64fc7807a24215f71babc", "guidance_request_id": "3cb45874c7914ebfb7886bc09a950d59", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0758_r01_01_blarglike_blarglike", "guidance_event_id": "dc524c9246ef49288f96ac5271506c4f", "guidance_request_id": "3cb45874c7914ebfb7886bc09a950d59", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5bf5dde98f074886a2b8c3854c17f65a` at `8.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `003c7e587d04419b8ab9007dd26246d0` at `8.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e8bc7cc55ad04152a621b0e3dc986221` at `8.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a21015ac5dc64fc7807a24215f71babc` at `9.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dc524c9246ef49288f96ac5271506c4f` at `9.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d511f699e5bc45ce89380c5676b2fa92` at `9.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2bdea30f45b041b7b810792533258814` at `9.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `da33ddad7f55421a88f73ad5777f7815` at `9.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `af1bb322c93b45539e77ee9e47b69945` at `10.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `823d241bffec4d159ed3379580302a0f` at `10.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f7b36914757b4c9390e9eb4b725fa8e5` at `10.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5e7666dfb4b54435a87a7512f03150a2` at `10.6s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 200}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 141}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 141, "invalid": 0}`

### V82-05 — Reward attribution: PASS
Expected: Attributed outcomes reference eligible physical executions.
Observed: Attributed reward events reference a physical-dispatch trace record.
Value: `{"attributed": 4, "unmatched": 0}`

### V82-06 — Objective reward learning influence: PASS
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: CPU updates require attributed execution, candidate identity and applied learning evidence.
Value: `{"invalid": 0, "learning_updates": 4}`

### V82-07 — Objective reward duplicate prevention: PASS
Expected: Each reward event produces at most one learning update.
Observed: Each reward event is applied no more than once.
Value: `{"duplicate_updates": 0, "learning_updates": 4}`

### V82-08 — Evaluator isolation: PASS
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 346}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 137, "pairs": 0, "reward_events": 39, "score_samples": 61, "uncertain_measurements": 98}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 357, "malformed": 0, "scene_transitions": 0, "trial_events": 357}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 297 | 221.316 | 0.00962521619694966 / 0.012501355959102511 | 297 / 0 | 178 / 119 | 0 | 0 | 178 / 0 | 181 | 0.23504324031618132 / 0.25370089802891016 | 0 | 0 (0.0%) / 94 (31.65%) / 0 (0.0%) / 203 (68.35%) |
| Tactical LLM | 295 | 219.826 | 0.10225214499317235 / 0.19920375500805676 | 295 / 0 | 1 / 287 | 33 | 0 | 1 / 1 | 2 | 0.23411003954242915 / 0.24036384304054081 | 0 | 0 (0.0%) / 31 (10.76%) / 0 (0.0%) / 257 (89.24%) |
| Strategic LLM | 4 | 2.981 | 19.43312525 / 31.164992 | 4 / 0 | 2 / 0 | 0 | 0 | 1 / 1 | 0 | None / None | 0 | 0 (0.0%) / 1 (25.0%) / 0 (0.0%) / 3 (75.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 181}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 297 | 0.00962521619694966 / 0.012501355959102511 | 297 / 0 | 178 / 119 | 178 / 0 | 181 | 0 (0.0%) | 94 (31.65%) | 0 (0.0%) | 203 (68.35%) |
| Tactical LLM | 295 | 0.10225214499317235 / 0.19920375500805676 | 295 / 0 | 1 / 287 | 1 / 1 | 2 | 0 (0.0%) | 31 (10.76%) | 0 (0.0%) | 257 (89.24%) |
| Strategic LLM | 4 | 19.43312525 / 31.164992 | 4 / 0 | 2 / 0 | 1 / 1 | 0 | 0 (0.0%) | 1 (25.0%) | 0 (0.0%) | 3 (75.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 94/297 | 31.6% | no attributable action-effect or objective-progress evidence (203) |
| Tactical LLM | 31/288 | 10.8% | no attributable action-effect or objective-progress evidence (254); recommendation rejected without an execution outcome (3) |
| Strategic LLM | 1/4 | 25.0% | no accepted, applicable guidance influence record (2); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 147 | 145 / 1 | 131 | 131 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 2 | 50 | 50 | 1.0 | 0 |
| 60.0–80.51826456503477 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `b1a4edd31e994da4a1f0b31a10c8c4cd` |
| 1.2 | 0 | 0 | 0.0 | 0 | `f7e30fb9c06943d88ee81a92a5647372` |
| 2.2 | 1 | 1 | 0.0 | 1 | `6e09f927263b43bc885cfd16c132c609` |
| 3.2 | 1 | 1 | 0.0 | 0 | `600d4b703e364a19b307a8511f17bd0e` |
| 4.2 | 1 | 1 | 0.0 | 0 | `be5113df7ca74dbfabffc60fe9e0a612` |
| 5.2 | 1 | 1 | 0.0 | 0 | `bb13ebe6d56d458daa4f575330c2bccf` |
| 6.2 | 1 | 1 | 0.0 | 0 | `2d83ed367cbd4adda0b73df6343fbfb1` |
| 7.2 | 1 | 1 | 0.0 | 0 | `2c81314b7a9c4b8aaea1f03a47a2c832` |
| 8.2 | 1 | 1 | 0.0 | 0 | `fd76518749904fc5b9af29352d497380` |
| 9.2 | 1 | 1 | 0.0 | 0 | `04685e77e91345a3be16cc99a8a0f424` |
| 10.2 | 1 | 1 | 0.0 | 0 | `57de07fe48de4e97a9d5b352779bb6ee` |
| 11.2 | 1 | 1 | 0.0 | 0 | `fe2e94cb5c6d470d8beb27618f70953d` |
| 12.2 | 1 | 1 | 0.0 | 0 | `678f1cb43be44470abc160948abbb993` |
| 13.2 | 1 | 1 | 0.0 | 0 | `f68c5de0b8204fdfa15d7eebc0bb2d1e` |
| 14.2 | 0 | 1 | 0.0 | -1 | `5150bb2cc0e44b1bbd31e54807a81d38` |
| 15.2 | 0 | 1 | 0.0 | 0 | `fb55b75114b54ccf83216f38f34f2086` |
| 16.2 | 1 | 1 | 0.0 | 1 | `751447f619e743b08d3f1000214d6bb1` |
| 17.2 | 1 | 1 | 0.0 | 0 | `c37df73d4d1b4e22a55604e2c06ab430` |
| 18.2 | 1 | 1 | 0.0 | 0 | `2346e940ef29473a9706ddf9dbf563fa` |
| 19.2 | 1 | 1 | 0.0 | 0 | `ac3516228d954bb58a3aeeb79a75da56` |
| 20.2 | 1 | 1 | 0.0 | 0 | `1d1dfa6909d142a0b9986164271c483a` |
| 21.2 | 1 | 1 | 0.0 | 0 | `fa447b6a48e141b3a26cf975a0c2ab1b` |
| 22.2 | 1 | 1 | 0.0 | 0 | `3117256ca5984d75b2e94ad417769632` |
| 23.2 | 1 | 1 | 0.0 | 0 | `645ae0b27ac14b38b5e9f439a2598af6` |
| 24.2 | 1 | 1 | 0.0 | 0 | `d5212304e817421bbfa54913f82828eb` |
| 25.2 | 1 | 1 | 0.0 | 0 | `bf042f214a0a483b97b4a1aae9e2276a` |
| 26.2 | 1 | 1 | 0.0 | 0 | `6a44b8c550854e84a5d8e617d9263e04` |
| 27.2 | 0 | 1 | 0.0 | -1 | `46ba7253439c41db89e100bc97755585` |
| 28.2 | 1 | 1 | 0.0 | 1 | `18105448a41c488d884f7fd9e54b66a7` |
| 29.2 | 1 | 1 | 0.0 | 0 | `2b40b8bb38104637b7fa17073662a6de` |
| 30.4 | 1 | 1 | 0.0 | 0 | `6e4becf8dc744a0c89d9141c1cd79f74` |
| 31.4 | 1 | 1 | 0.0 | 0 | `3b48a2b152b942a5a68d6633f92b42d1` |
| 32.4 | 1 | 1 | 0.0 | 0 | `b45210c2f178412aaa5b609f111c85bd` |
| 33.4 | 1 | 1 | 0.0 | 0 | `83c83ddfcb174454b854b6855a7cbc22` |
| 34.4 | 1 | 1 | 0.0 | 0 | `192f406b27c944d7a8161b6ee425487b` |
| 35.4 | 2 | 2 | 0.0011098779134295228 | 1 | `a84246f726c0452aa8ba8f87a8a6ff38` |
| 36.4 | 2 | 2 | 0.0011098779134295228 | 0 | `2512a6cae1e94d36a13b0de33504594b` |
| 37.4 | 2 | 2 | 0.0011098779134295228 | 0 | `5ae7e741ff9742a4a8caab2077aecbf6` |
| 38.4 | 2 | 2 | 0.0011098779134295228 | 0 | `55d2a7c6620b42b2bd959d7c79cf1a4b` |
| 39.4 | 2 | 2 | 0.0011098779134295228 | 0 | `9f18b00b737243559701f671c3844f64` |
| 40.4 | 2 | 2 | 0.0011098779134295228 | 0 | `1b79c58a6a0a433182eef10316c9d0db` |
| 41.4 | 2 | 2 | 0.0011098779134295228 | 0 | `99229879f8b94eab960ede025c819c71` |
| 42.4 | 2 | 2 | 0.0011098779134295228 | 0 | `cc885ef20f354511a346e76f5bf151d1` |
| 43.4 | 2 | 2 | 0.0011098779134295228 | 0 | `9195a47f87b241f8b4de678fe052b2f3` |
| 44.4 | 2 | 2 | 0.0011098779134295228 | 0 | `96c6fd2590de4b7e93c4bd002126da3f` |
| 45.4 | 2 | 2 | 0.0011098779134295228 | 0 | `b2499b6e0b654aadb93f1e96afe7efa5` |
| 46.4 | 2 | 2 | 0.0011098779134295228 | 0 | `80a306e0f4e44e3bbe7d9023505339be` |
| 47.4 | 2 | 2 | 0.0011098779134295228 | 0 | `0396dfdf7d1a4330b4473e59c53b1d7b` |
| 48.4 | 2 | 2 | 0.0011098779134295228 | 0 | `bfc720ae282545a9b75ee773b99adcd2` |
| 49.4 | 2 | 2 | 0.0011098779134295228 | 0 | `6fb25ac1aa2d4dd0987ad7265dd3a8e6` |
| 50.4 | 2 | 2 | 0.0011098779134295228 | 0 | `c16f4d9321984d9a9a368892bf4600c0` |
| 51.4 | 2 | 2 | 0.0011098779134295228 | 0 | `d5a0dc6fd01f47a38281dd21837b4a5e` |
| 52.4 | 2 | 2 | 0.0011098779134295228 | 0 | `dad2104b05f14104b11b501dfe93d4f8` |
| 53.4 | 2 | 2 | 0.0011098779134295228 | 0 | `8196d75fd3a04f3b8470d38be0249bdc` |
| 54.4 | 2 | 2 | 0.0011098779134295228 | 0 | `b0b19de6ec164c519ec47d40128d859a` |
| 55.4 | 2 | 2 | 0.0011098779134295228 | 0 | `6841c94ef2594b7c8ef8c8e6383b8c2c` |
| 56.4 | 2 | 2 | 0.0011098779134295228 | 0 | `175c953601ad4040bd0ae20e0ebefea4` |
| 57.4 | 2 | 2 | 0.0011098779134295228 | 0 | `75d3d07c8dd84907a113617064bd447a` |
| 58.4 | 2 | 2 | 0.0011098779134295228 | 0 | `4276614b3a154715a6414bd19f8b2c6d` |
| 59.4 | 2 | 2 | 0.0011098779134295228 | 0 | `f4afb88bd0a64a658b2e849785e132c1` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 0 | `645b96f12dfa4c46ad932b93caf8f607` |

### Representative erroneous and ineffective decisions

| Component | Quality | Confidence | Reason | Observation | Candidate / trial | Supporting events |
|---|---|---:|---|---|---|---|
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:32` / `a9b240595c5749c889aa39de0402ac59` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:e8563de5e62040b5935aad1ee357ec54, learning.objective_reward:fe7262a06d2547f192f6b27792081d27, action.effect_observed:4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:36` / `4c4f2c6037944e58a0430638df2a3dcf` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:e8563de5e62040b5935aad1ee357ec54, learning.objective_reward:fe7262a06d2547f192f6b27792081d27, action.effect_observed:4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:40` / `4e52b27b069647e2bfd9fc3bf5483a14` | `action:88dec47c43791522` / `None` | learning.objective_reward:4dc80ff7d2f44e47a9ce60e42d465461, learning.objective_reward:7bbbe3fa461e4443a31dff59a9d550a3, action.effect_observed:f6051400189f412fbeef7420a1412db6:action-effect:0, action.effect_observed:850de881cfaf4bbcafee96836d6c97f2:action-effect:0, action.effect_observed:7a72cc1860214c099628da4df3513d78:action-effect:0, action.effect_observed:e649e14d74e24266ac59fb957803b836:action-effect:0, action.effect_observed:0276e7b84fc2471ba7cd9d3c7639a13a:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:44` / `f3935f08899f48739cacc53a8c48072a` | `action:88dec47c43791522` / `None` | learning.objective_reward:4dc80ff7d2f44e47a9ce60e42d465461, learning.objective_reward:7bbbe3fa461e4443a31dff59a9d550a3, action.effect_observed:f6051400189f412fbeef7420a1412db6:action-effect:0, action.effect_observed:850de881cfaf4bbcafee96836d6c97f2:action-effect:0, action.effect_observed:7a72cc1860214c099628da4df3513d78:action-effect:0, action.effect_observed:e649e14d74e24266ac59fb957803b836:action-effect:0, action.effect_observed:0276e7b84fc2471ba7cd9d3c7639a13a:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:72` / `c30bb99fa3f843368561d415b541ee97` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:e8563de5e62040b5935aad1ee357ec54, learning.objective_reward:fe7262a06d2547f192f6b27792081d27, action.effect_observed:4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:76` / `1c8b5b6049f6407ebb67182c72f03716` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:e8563de5e62040b5935aad1ee357ec54, learning.objective_reward:fe7262a06d2547f192f6b27792081d27, action.effect_observed:4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:80` / `69ade3e89ea24e379099912b40090581` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:e8563de5e62040b5935aad1ee357ec54, learning.objective_reward:fe7262a06d2547f192f6b27792081d27, action.effect_observed:4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:84` / `d076f387af1644b6a641ea14015e3ab2` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:e8563de5e62040b5935aad1ee357ec54, learning.objective_reward:fe7262a06d2547f192f6b27792081d27, action.effect_observed:4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:88` / `ee3ada90a8dd48a6a5d8b9a0d5a704f6` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:e8563de5e62040b5935aad1ee357ec54, learning.objective_reward:fe7262a06d2547f192f6b27792081d27, action.effect_observed:4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:92` / `dfcab90e17274899849354ca8e31317d` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:e8563de5e62040b5935aad1ee357ec54, learning.objective_reward:fe7262a06d2547f192f6b27792081d27, action.effect_observed:4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:96` / `3a392921f71941dc9d2f38172e546fb3` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:e8563de5e62040b5935aad1ee357ec54, learning.objective_reward:fe7262a06d2547f192f6b27792081d27, action.effect_observed:4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:100` / `910555629f32479a96f623e3da5c99a1` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:e8563de5e62040b5935aad1ee357ec54, learning.objective_reward:fe7262a06d2547f192f6b27792081d27, action.effect_observed:4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 53bd33733f5e4e8f94d63eeff3e0c8c7, 6b4fa3351af14554bebd4e6671a6629b, c381025cbc154e6b9cdaeb57a1d9b700, 4de3e8810d6749e39e9c1537b65d7b74, 79773bd9cdcd45c287d51250d2b5e895 / action:2ddac5e22c8f2383 | 771a8df35c12438d893d5f5b5d1af745, 17252285d5b84e8aae741012b0d7d27b, 00cda36f7cc1487a9b29f56e0cfe40e9, 2036113eec3140d294bda57a93d473ed, 0111acb14dd7449db03fa53a5db44fa2, 786d35ec117d448d9426f46627776b09, 2d1be267c090413d96529de91d8a778f, 58869ff3fcaa4e70ab6ac5e42d2ffc0b, 03ed0326328942d881be5a11c0ae76d8 |
| unknown | inconclusive | 0.25 | 35d09ca7afab4264a794d65311c39346, 38f4a9a3d4dd499fbd60b7817c7cc122, 6c9b0b6f493240f180e9395d86cdf4fd, 707a27b6b8a7416080403e2a33e7bbc9, 926958d665dc449ebb359fab3e1f8487, a4728ae25aef4c748a2cfebdc7889a86, b50673e713f547fa82e4245a9c79c396, b63eb8769bbf4b0e9668d75304fe3366, ccb38758ca6e4c61b42cff852c1ffa12, e7d48afbaa964e9d99b89c67cb984c07 / action:88dec47c43791522 | cc2f158f22af4894babd005b98109bdc, 2dc9f8522e784c858f4bcd24444fdb83, cdaee2e688444ead817c279d5226d5bc, f67c39c217da48f9828a5b69bb477dd2, 41488e0b9c424e4f92de5366f9481899, c0a4832e9c5248128ad7fb057be6faf1, 205185937b0d4959ab329d1e638a170f, 526b8f66950d4dc19afe73b7f4efce68, 99863f3bd3a04fccb24064cd159400f0 |
| unknown | inconclusive | 0.25 | 35d09ca7afab4264a794d65311c39346, 38f4a9a3d4dd499fbd60b7817c7cc122, 6c9b0b6f493240f180e9395d86cdf4fd, 707a27b6b8a7416080403e2a33e7bbc9, 926958d665dc449ebb359fab3e1f8487, a4728ae25aef4c748a2cfebdc7889a86, b50673e713f547fa82e4245a9c79c396, b63eb8769bbf4b0e9668d75304fe3366, ccb38758ca6e4c61b42cff852c1ffa12, dd9a25eca1d84ea583067ba1723fb20e, e7d48afbaa964e9d99b89c67cb984c07 / action:88dec47c43791522 | 81adffcb632b471fa3282f64b0ffa4ad, 2dc9f8522e784c858f4bcd24444fdb83, cdaee2e688444ead817c279d5226d5bc, f67c39c217da48f9828a5b69bb477dd2, 41488e0b9c424e4f92de5366f9481899, c0a4832e9c5248128ad7fb057be6faf1, 205185937b0d4959ab329d1e638a170f, 526b8f66950d4dc19afe73b7f4efce68, 99863f3bd3a04fccb24064cd159400f0 |
| repeated_stagnation | ineffective | 0.9 | 6c9b0b6f493240f180e9395d86cdf4fd, b50673e713f547fa82e4245a9c79c396, 38f4a9a3d4dd499fbd60b7817c7cc122, e7d48afbaa964e9d99b89c67cb984c07, 707a27b6b8a7416080403e2a33e7bbc9 / action:88dec47c43791522 | 587e8544d6b5450baef791ba31900c16, c0a4832e9c5248128ad7fb057be6faf1, 205185937b0d4959ab329d1e638a170f, bba7f29fa2e344ceb1fb57ae7cd335a0, 48d10aa46b3a4238b587d4bb5fb76914, f67c39c217da48f9828a5b69bb477dd2, 41488e0b9c424e4f92de5366f9481899, 43e475e49d724c0da2b46c4920885c99, d66a9a720c5746339199fc05a2319fb3 |
| repeated_stagnation | ineffective | 0.9 | 6c9b0b6f493240f180e9395d86cdf4fd, b50673e713f547fa82e4245a9c79c396, 38f4a9a3d4dd499fbd60b7817c7cc122, e7d48afbaa964e9d99b89c67cb984c07, 707a27b6b8a7416080403e2a33e7bbc9 / action:88dec47c43791522 | 8602b3ea0be44850894ecf45fb579e66, c0a4832e9c5248128ad7fb057be6faf1, 205185937b0d4959ab329d1e638a170f, bba7f29fa2e344ceb1fb57ae7cd335a0, 48d10aa46b3a4238b587d4bb5fb76914, f67c39c217da48f9828a5b69bb477dd2, 41488e0b9c424e4f92de5366f9481899, 43e475e49d724c0da2b46c4920885c99, d66a9a720c5746339199fc05a2319fb3 |
| repeated_stagnation | ineffective | 0.9 | 6c9b0b6f493240f180e9395d86cdf4fd, b50673e713f547fa82e4245a9c79c396, 38f4a9a3d4dd499fbd60b7817c7cc122, e7d48afbaa964e9d99b89c67cb984c07, 707a27b6b8a7416080403e2a33e7bbc9 / action:88dec47c43791522 | 23511de9ab4840d88d1712705115d65a, c0a4832e9c5248128ad7fb057be6faf1, 205185937b0d4959ab329d1e638a170f, bba7f29fa2e344ceb1fb57ae7cd335a0, 48d10aa46b3a4238b587d4bb5fb76914, f67c39c217da48f9828a5b69bb477dd2, 41488e0b9c424e4f92de5366f9481899, 43e475e49d724c0da2b46c4920885c99, d66a9a720c5746339199fc05a2319fb3 |
| repeated_stagnation | ineffective | 0.9 | 6c9b0b6f493240f180e9395d86cdf4fd, b50673e713f547fa82e4245a9c79c396, 38f4a9a3d4dd499fbd60b7817c7cc122, e7d48afbaa964e9d99b89c67cb984c07, 707a27b6b8a7416080403e2a33e7bbc9 / action:88dec47c43791522 | 28c7223098204be28fdf67fff8db3bb2, c0a4832e9c5248128ad7fb057be6faf1, 205185937b0d4959ab329d1e638a170f, bba7f29fa2e344ceb1fb57ae7cd335a0, 48d10aa46b3a4238b587d4bb5fb76914, f67c39c217da48f9828a5b69bb477dd2, 41488e0b9c424e4f92de5366f9481899, 43e475e49d724c0da2b46c4920885c99, d66a9a720c5746339199fc05a2319fb3 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `c5e594b504ca4d4d8b9f236c19ff1e51` / `gga-1:blarglike:76` | 4dc80ff7d2f44e47a9ce60e42d465461, 7bbbe3fa461e4443a31dff59a9d550a3, f6051400189f412fbeef7420a1412db6:action-effect:0, 850de881cfaf4bbcafee96836d6c97f2:action-effect:0, 7a72cc1860214c099628da4df3513d78:action-effect:0, e649e14d74e24266ac59fb957803b836:action-effect:0, 0276e7b84fc2471ba7cd9d3c7639a13a:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `2911b08c4fa44bc5a869be1214aff75d` / `gga-1:blarglike:320` | e8563de5e62040b5935aad1ee357ec54, fe7262a06d2547f192f6b27792081d27, 4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `71222cbae2904f25a9ca98ed7eee97b0` / `gga-1:blarglike:328` | e8563de5e62040b5935aad1ee357ec54, fe7262a06d2547f192f6b27792081d27, 4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `80def21935ba4ca1be2d26719735503e` / `gga-1:blarglike:332` | e8563de5e62040b5935aad1ee357ec54, fe7262a06d2547f192f6b27792081d27, 4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `15fd7a0393c54a8cabb4ad68bb4fc9f5` / `gga-1:blarglike:336` | e8563de5e62040b5935aad1ee357ec54, fe7262a06d2547f192f6b27792081d27, 4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `a080365db78e4fee8f452a0815638820` / `gga-1:blarglike:340` | e8563de5e62040b5935aad1ee357ec54, fe7262a06d2547f192f6b27792081d27, 4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `bc78e5a260f24f619d040b94e151304f` / `gga-1:blarglike:344` | e8563de5e62040b5935aad1ee357ec54, fe7262a06d2547f192f6b27792081d27, 4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `52cc1d8afcaa4f1ea5ca9e6eb436d4d5` / `gga-1:blarglike:348` | e8563de5e62040b5935aad1ee357ec54, fe7262a06d2547f192f6b27792081d27, 4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `e71764476dd34705992ac9cf43f19a9f` / `gga-1:blarglike:352` | e8563de5e62040b5935aad1ee357ec54, fe7262a06d2547f192f6b27792081d27, 4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `2256daf035c24fd78e98ea70bf101b26` / `gga-1:blarglike:356` | e8563de5e62040b5935aad1ee357ec54, fe7262a06d2547f192f6b27792081d27, 4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `99f559f70d6841f7a3d5b55a07850897` / `gga-1:blarglike:360` | e8563de5e62040b5935aad1ee357ec54, fe7262a06d2547f192f6b27792081d27, 4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `d35a8fde0d7e497bab986cf0616491fa` / `gga-1:blarglike:364` | e8563de5e62040b5935aad1ee357ec54, fe7262a06d2547f192f6b27792081d27, 4c4f2c6037944e58a0430638df2a3dcf:action-effect:0 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| learning_failures | 137 | trace_explicit_signal | 2402ce4c88ae47cdbac31c03705bb5fc, 2093e0980fc249749cf88a30b5a1f2dd, be2f3770d7b64cf7ba9f3d369fb56001, 73f45348543f457ca9653c01a1f6b4cd, e44a46dd13f34114abf969a09f77b198, 3f2b54c91ec44300bb035b415f03c8cd, b013998bc55648d1ab7df819b03ca0a2, 05c39f05c83e48af9e49441bda94c0a3 |

### Component failure categories

- **CPU:** ineffective_decision=94, insufficient_outcome_evidence=203
- **Tactical LLM:** ineffective_decision=31, insufficient_outcome_evidence=257
- **Strategic LLM:** ineffective_decision=1, insufficient_outcome_evidence=3

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 8 | 8 | 4 | objective_model_unavailable=1, another_strategic_request_selected=2 | 102 / 200 | 57 | 43 / 0 | 2 | 8 | 4 / 141 | 4 | complete | extraction unavailable or outside expected range=196, no_compatible_confirmed_baseline=2, change_met_confidence_or_repeat_threshold=43, unchanged_within_tolerance=57, lifecycle_epoch_or_applicability_changed=8, lifecycle_state_not_applicable:success=404, lifecycle_epoch_changed=2 | 98da45f78937484990c47771f75ff993, 0e0e5085647b40289fdce6b19d483f4d, ff961db895e9445baf181609e66ec328, 2bbad9b8488a4c51ba1bc168f9c3ca8e, bd4917d7d480417886e2a60bca309508, b8b83e47251b49b993c7646bf5535682, 155f666f88954c11abc82d432fefd627, 70ecd61c88f04464bb03528cc065c2de |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 132 | 6 | 46 | available (168) | no_positive_active_gameplay_evidence=165, two_frame_activity_or_title_transition_confirmation_not_reached=165, no_confirmed_post_dispatch_gameplay_input_interval=162, feature_frame_not_fresh_valid_or_same_episode_scene=148, current_terminal_loading_or_overlay_evidence_blocks_active=109 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 46 | 10 | 10 | 36 | 0 | 8 / 66 | 20 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=11; assessment_returned_unclear=3; confirmed_execution_not_linked_to_decision=8; not_sampled_within_assessment_budget=44.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0758_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: c0263dceb84449d8bf21fb20e2b329db
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 4bfe59b52b174488971011fe8a4cfcb2, c8c01f6e3af14856b75dd8f8c6fb6a17, 711ccf391b5b4ca29c52bdd8d282c6a8, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 6ce80f6cd0224eb5b3454857b136462f
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 36.6s; refs: 98da45f78937484990c47771f75ff993, ff961db895e9445baf181609e66ec328, 155f666f88954c11abc82d432fefd627, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 9fdff72600b04bcd9e15b03ddf19f632
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 3abd7db2022d405ba837d5f34240c664
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 2 times through 1.8s; refs: 10c5dd72b22848a7a8973caef39a0d57, 0cf989516ec449c4bda81dfcebcde8b2
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d1e55caf0cfa411bbc520a78537c4723
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: a2bb4640cf56430db3cc4c1cd068a14e, c43e0d52c72e4c21a36b36643c3d3487, e92b31dae68a43e293f7d5b413764e38, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 81a091b3d68e410ab860d57ad096362e, 7907d27d375b4c7280f08f6a77470cc3, 1a7787f8222c499882eeb5dfd191cd90, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 75b6a5241b674d1d8d269690134ecbee
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fb548033b14d483fb1967568a382b631
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 4cab775838524e1f87ee3646edbff0f1
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 24526fc5be2e4f749e0322aa649c5618
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4b30d72985b14351b20b9d66fa9aac07
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 98631e4c9d5e4096bdf4092264e7d34b
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 7d4ab3be92c34bcfbe98877c4f65e08a
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 17a7c577f93a47c8af23dae714c0ef58
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 5634e7ddad62412c835a1b1dba66f9f7
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 6e2baf1fb3144453b923a29630dc5d2f
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 88f339e8ca11458eae07f63e9b5c3d86
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: a0f72fff60954da4bbf5a8b8636fd0ea
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: a9b240595c5749c889aa39de0402ac59, 4c4f2c6037944e58a0430638df2a3dcf
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: e276144b0b6447f6bede3d07e4745569
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e49bcb7edb354642bb5264f8daaf5979
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 047ee3ea30464edb9b6b69c52055466c
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: e14d4d796cb94e41a28fea101f1af0e0
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ebd1be4a2e3142fcb4d3c9da74a6bacc
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: c2080e95fb474d9693474f5f454c4247, cc363e342b284938b86fb5701550be8c
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 01f1e53921fb414fbb4e696e0e1540f5
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 66812295421f4d75adaabc437230c3f8, 0fa3a5f376e1467595dcf911247a365c, 49ea01a47ebb4c4ba32e49b33ac08e4b, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 4e52b27b069647e2bfd9fc3bf5483a14, f3935f08899f48739cacc53a8c48072a
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 2ededaff4469448c85cd860e3a8b4a98
- **2.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_identity_confidence=0.0; entities=[]; entity_count=56; refs: 51b8775a4166435b9abc991011ce628d
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 9cd0c2b55c034fc695e5bfa6dc1624fc
- **2.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:44; refs: cc4c9a82f8894da49cb6fa93eaffab7b
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:241, identity=0.12, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:241"; player_identity_confidence=0.12; entities=[]; refs: 8cce11bad8d242a4b66e422666e82d5f
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=inappropriate; repeated 2 times through 2.6s; refs: a5dced2876b64819b3bd958afabbfa73, 6f82f6eab8ce4449865a6258f0aad0c3
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 72cc938af44a459894f7eb47a25294d4
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=inappropriate; repeated 2 times through 2.6s; refs: 0ab7f3096a844e74be3de19723c7ab2f, b1e3357e5b454854b9af56a3b66a8f3e
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: c4e2364a397c4e5db6230ee94279050c
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: 988d0e1c78ca40a58df60d06c1e73623
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 08860a0b5c6d4c799ffdd967a0fdbb91
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 8fabcc2beb774998a110910ef94ed012
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: 76a7c683381b4d0b97d0a169f83d295b
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 917467d81c9b43529a04fab5367499ff, a35c96ee5b1d4dcb9b8a593ca2b52a67
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 99d1d957f96648f4af7a350092056a67
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: baa63ae4a7be4862a7216b292343d85c
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 3.4s; refs: fb2170c439b44e558de0391732411f8d, 210702e9a5b5460ea2eddd07b53d2d11, cde1452b7d9345468720d001178d1077, +1 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 395ace93c7484583a8f1d47172822c77
- **2.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 92fce010bd674a8d8d277c5ca1594edc
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: d0b96a2cc27c4f8c9824ae88751bc666
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 15 times through 5.8s; refs: 885b61a46dfa42bdb61af3ac7f29c9d6, be48b9bc4cf14f228637fb8b19823bf0, fda9aeab76c1422cb8cbd9a3a2dc8fa3, +12 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: f2c284f6280543dc820bcd931755b16e
- **3.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aa493c5387384d76936b9f899856b9c1
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.4s; refs: a6b669bcc4f04b30b9ca860a5f1fce1e, e7689cf1b78b440e90773e78e1b88ce6
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 3.6s; refs: 74d5b13dc47e499392e601f939bb8650, 410a67fc41fe43db9a4fdb6099490aae
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 15dafb92e7054ccf963caad27dd2ffb1
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.28, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.28; entities=[]; refs: c9ad9caf6dca48b184ccbe92933a0f8d
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: a6c1f2b4582546eda32a51ddb94deb13
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.28, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.28; entities=[]; refs: 7e5eb4e1819e4e84ae0c008a66a8f7bc
- **3.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:72; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 071cc26857984c038223abd1d0c33a87
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:72; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 22 times through 7.8s; refs: c30bb99fa3f843368561d415b541ee97, 1c8b5b6049f6407ebb67182c72f03716, 69ade3e89ea24e379099912b40090581, +19 trace refs
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: d1191f9767044f97a5c9c81c4a4bd147
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:781, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:781"; player_identity_confidence=0.45; entities=[]; refs: 2bdc8e7a345d44fb8aaabc5db96a73d3
- **3.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b54092d38c994349ac24749233288a48
- **3.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:76; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: d98a6a66a4004241901d4e9c2452f86f
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: b7d94161a61c4cf4840f846bf7b7565b
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:781, identity=0.45, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:781"; player_identity_confidence=0.45; entities=[]; refs: d6a5840dc345436b90fe98e8b526fe90
- **4.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:80; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 20 times through 7.8s; refs: b0c6e04ecc714822a0f1d0952a20e03e, bca384f8ce124f3e8b410386685158a5, 271795ae0fce4da29737c66c2ad704e9, +17 trace refs
- **4.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:80; expected_effect="produce the documented effect of ArrowDown"; repeated 10 times through 7.6s; refs: db0a984e7ae64911bdcf2062d46af5d2, b016007f35024a5bb91f98fce196c408, 0da6d7b98bc14cc7a2a35d0ced1b1a2d, +7 trace refs
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 5cffc46d5df54acda1d142fb7ccec9e1
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 50cd69507e7449b69a529d1c70048d41
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 89b74e819b8844c89df6342a64f388d0
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 517e32fd441c44f693715b3dc4a739b9
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 00666de8cf02489181874f670146089f
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 11af22fac0854c4da90a7f0794672cf9
- **4.43s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:72; changed_cpu_decision=true; visual=unclear; refs: 3b52bd40c5f84360b0536df25f259456
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: a1699a4bff0b426ba1c2fe2895bd40bc
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 85874874e2eb4e7db7eb1bacd86ac312
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: fb98060acf0f4e93b28ede0359d7fb7f
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 9db49ea5fc59496f96b0b6c42c2821f5
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 41ee608365434805a7a5211266e32ac0
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: a51f56e477a54faf810954f09bf5a7dd
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 5537e2e2002548b3bebcaccd4a979dd5
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: edb1eeb5efec44b6813a59635147b216
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 126caad1891a4831916bf7951b5221fc
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: bc4e170c95a14deab14fe79b91787f73
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 04b187d1e74d4fa2be1b268a4db83206
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: dfe82207766647598303e7bf1d50ecb1
- **6.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:120; state="active"; refs: 433dfda423524f21a413560a84b37a24
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 32679f0d34d94e98bf1a912d5004704b
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 9b007dcc3b324258a555090b23ace399
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 7920bafe6e284aab8e1bf618b877f906
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: a729fce22ad54a1a9c1cbf291ecb7043
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 33afafce73064944933381545fb1c025
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 44432a5ce1e04addb58f34aa44b5f798
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 0a5d8670ad7d40ba975d8cc93eedff68
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: b339dbcb487d4da3a4c69906bca6a08a
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 6645d1288d764aeb91c138ffddc7e9de
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 5b26298da5454ff0989edc82a4ccf22f
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: a37ff8ced83b48f683a8b87f9a625808
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: c0b500d7f363470db5b31816b364e217
- **7.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:152; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 334cac96afdc4d6ba37dabbc335324ac
- **7.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:156; repeated 2 times through 9.8s; refs: 863e656089a44c2da666220dd74b239b, 55a42ce3498f4fc7adabffbb9f0e5461
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: cfe694ec5db441daa9d1cc6e924c5ee6
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: ff104af4ba3c4c01b1f3f819981bdc8f
- **8.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=appropriate; repeated 29 times through 13.6s; refs: ed410d7167cc490f8a29080dbd16e105, 069daff60f8f42ebb17c98d1a7c217f9, 20b1cf134f384abdbfb4cf6888ed77ea, +26 trace refs
- **8.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:160; expected_effect="produce the documented effect of ArrowDown"; refs: 24c8a91112944bd98fc002ca9aee8ace
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:160; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=appropriate; repeated 29 times through 13.6s; refs: 3f2a416429d04f049cffa77eb1f8b9bb, 49f22383681846f9856e98c17ec2fbce, eeccd8cc48eb43c38713f5e38c1082db, +26 trace refs
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 22b1e67e34a74465809aa2390ddb1871
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 6881f353035a49c2a389b54997db6ec5
- **8.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 8365aa76aca3469ca65b5d43582fc7f1
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: fde8896e3a9444c29dc4d5ba0f34f813
- **8.40s | G1/G3** Objective refined: unavailable; obs=gga-1:blarglike:168; reason="verified_lifecycle_transition_completed_entry_objective"; refs: a83701d140c64a8bb83f2d36203e10f9
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: ee84305a43eb4a60a09d846de4829a48
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: bd054163e9cf427fb49d65f36d9b78aa
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: f00376ed21d643b4829fafa6e509f13f
- **8.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:172; expected_effect="produce the documented effect of ArrowUp"; repeated 26 times through 13.6s; refs: 542f6e67f377453bbfdbc945b8db696e, f0ea2792c6d14fb78fa12a79f46e163c, ca3031a94e134fd680b45f6c6419872b, +23 trace refs
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 1fa3bde1e376445f9d6dc77bd8148901
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 37e3b3e51e5246339f7e2005cbb57c0b
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 602d92c8988941659a330347459be5bf
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: fbb8d690c539450fb24ac5d7bbce8e57
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 36e1b0be56a14375b56483790d84da0e
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 68975d67aa2c4cffb4d1f50732151e27
- **9.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: ba6da1dd46a94c22959990bb33ed8453
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 34c20e9751f64abbb25cab0cc65ea9f0
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 111382a2141d476bb528100762c7c899
- **9.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:192; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: cf7c439991d045038d807065568ba3b6
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 16e91f9d7507483aadae35a1a00dd79f
- **9.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 680f1a76480a4101a5a87952f3fb70c5
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: ca6c3700a98c4292a556c4ad0b22a581
- **10.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:200; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: f054bc93f8a043aeb8676cfcd6a0e504
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: b6f3847255fc4bd59e14130bef74144f
- **10.31s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:160; repeated 259 times through 79.5624131540535s; refs: 41ff582f3f8f4977bf576c09443f5e45, 814adecd94754a08b9982c129133f0f5, fbb19e1838064a559678e63918308bde, +256 trace refs
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 0959f0cba6fa46888e9794d071c28615
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 19f983e964eb40668a63d6a765264120
- **10.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 079c7a5b75f54db2820f277b556292f6
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: c6661a845b2a4ffea383699bf1583f91
- **10.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: aca3f156504443058930eb5ca5fe40cf
- **10.85s | G1/G3** Objective refined: {'primary': {'text': 'Descend to lower floors by reaching the stairs before the battery runs out, while gathering nutrients to increase the score.', 'source': 'documented', 'eviden; obs=gga-1:blarglike:8; reason="The screenshot is a title screen awaiting a keypress, so starting the run is the immediate objective; the longer-term o; refs: 3adc0f07e2aa4f29a7532b605486daa2
- **10.85s | G1** Objective validated: Descend to lower floors by reaching the stairs before the battery runs out, while gathering nutrients to increase the score.; obs=gga-1:blarglike:8; refs: 3720a07289f940eba0535d890e6ada1e
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: ba17be0e5a3c4be895a53fa4a1eed9d2
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 9231a680f5024716ae18888cf2636a2e
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: d29ee16306f5478392a5fb2fa7185acd
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: babdd787faee4ab19f9a4b5de9f6a8d3
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 07e92adc003a4bcc967266114e97c819
- **11.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:228; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 6b400fcdb19e4a7dbc01d6641a3f56c2
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: e6c49101d438447da7cb4d8ee89cfa0a
- **11.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 11db223730014b139fe606c1bf87f7dd
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 896f79025b5147f6b61dff05a8ef87a1
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: a9cc17ad81764d869d239f2241cc8ab9
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: b165bdac9837403e93a54719a3bb71d8
- **12.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 8b4c691b34b64b6cafff36e6f00fe08c
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 6d40faea15a24df9acf3cc8b77ea8491
- **12.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:244; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: d3fa15f821294e47a656e4f828c62b60
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 5c9c815c3e264a0eb614c447c1b6d563
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: f758fb5a65384aac9ea059b3cfa22063
- **12.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 6f7436e9001346ee801df968dd93348f
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: c28e29912d534c0eaffc238d2a3daaa8
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 883a8a86a9cf4596b9c4b018669a02cf
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 4801d96c751b41b88d422a70fd0a53bb
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: acb42ab6abaf42d1919dc28ead3cee03
- **13.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:272; refs: e381d3aa46dc44619a188aac0042c6d7
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 45510c959e8044e38a68c61e5e19ce0b
- **13.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:276; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 11 times through 15.8s; refs: a03914409bb645798cc7df8527221a5f, aaf4a1b8807b48f5a97ec0517a7d9d12, 65736433423b4d72ae7ceb558a375ef2, +8 trace refs
- **13.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:276; expected_effect="produce the documented effect of ArrowUp"; refs: 0369654f78e041c5b4ca21a3db592919
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 03463d5ad98747a9b44989b0a7e0a0a1
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: f95ba97c2c654227b89f6f8c5019a6d4
- **14.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 2eb7e866442242d5b1a5c6b00aafe5dc
- **14.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:280; expected_effect="produce the documented effect of ArrowRight"; repeated 34 times through 20.6s; refs: 6bd51df629144453ab05cce1db610ddb, 53cae80f38184887bd25195ac87493e5, 486b3517611546d0a820575dea95396a, +31 trace refs
- **14.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:280; state="success"; refs: 6c258b8c956f4616b591449c2dd05d6e
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: f74b19a2aca04362b740538c2881999e
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: b4e1648e5cc9435bba2717b773ad54eb
- **14.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: b0826dd86a414adb840a1d2fec123c6a
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: 5bd5d79d97224893a0fecd7ceefee2c2
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.0s; refs: bac8e82c684e4034825346086781b5b8, d779e7a9d22b4e1491392fc94dddc1fd, 844780b26266436ab7d19f3dace9352c, +2 trace refs
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 3302afad614e415883ee824ba53a92ee
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 328a5cbbd512492fbe69cb4c3f256ead
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: f266abad7a0b407787c546652f33f1c3
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; repeated 3 times through 15.0s; refs: c83b25e7cb7448809d657a927f57ec2b, 7db284520637410b902a098095f46574, 0a12fcbb2b624ab182c04b30f59008c7
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: a09f9efe095b4fa69eb87b4492258bde
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 6d1a2248eadb40bab35e3fe57be0cf8d
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 88916241e02349c0875bc708026e3fcc
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 07992f45ef9149a89dd93525d47e5611
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 7df15bd65b11452c92cd6efe91476250
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4133, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:4133"; player_identity_confidence=0.12; entities=[]; refs: 6de1a303f0b745cb89882607fc54eca7
- **15.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: e047a28f0c0a4da488efb506445441f5
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:304; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 20.6s; refs: a4dbe4c024304ec8b316d6f33dece9fc, ee57b4198b0740faa6b54e260450c36a, ecccc9298cba4795a06d285ef73867a2, +25 trace refs
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 3d634dbf087f4fabb5e9ee754908b0a3
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 7134827e4fb84cf6bacb72b029654b43
- **15.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 3d24cdea9503432fb77bdc17bdf3b0cb
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: dc4b6d0587f94ac7b005eb6b4e428d53
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 7d851e10cf704f73a78e6164193541a7
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:494, identity=0.32, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:494"; player_identity_confidence=0.32; entities=[]; refs: 1fad79b9210a4a8ca2d2b3f6c78288a3
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: c66462908e3845d0b5c15c7a1e81abc6
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: df70083e47b849b696964c90a2eb278d
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:494, identity=0.32, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:494"; player_identity_confidence=0.32; entities=[]; refs: 6e27c5b3aef249ed8061487c2e0b7676
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 0a91086ac8854ac7963a5be24d2e54bd
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: a70f0451f3d144c1a522bc2131174cbd
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4110, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:4110"; player_identity_confidence=0.0; entities=[]; refs: 5447ab4e67f748f5ac7927c93f7f257b
- **16.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:320; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 4c02b34ea3f142d8b8edbe4cf85a06b2
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: f4588c61985842afa89cc52f94e76767
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: 68ee9b4c6d504248a711c4b971b3db5a
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4110, identity=0.00, position=unknown, entities=49 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:4110"; player_identity_confidence=0.0; entities=[]; refs: b34dca59d0a04f2b92e70055164ffcb3
- **16.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:324; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: cc43dc4ba4fa40d7a0b40c74ab53df02
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 5f74b0d9d25b4d83a80cd52f10f8efdc
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: da46dc006d394c618ff15b9d81fd4463
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8cc93d8a88c44891bd614e4c740f4233
- **16.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:328; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 0d69ef72977140a6864fc0cf331883db
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: 23b90ae1ddeb42799ba6d3cc858d14ed
- **16.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:328; refs: aa41b11555e34150be2df5cf1ef79cd8
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4447, identity=0.35, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4447"; player_identity_confidence=0.35; entities=[]; refs: 75d0255feb7a4ee1aa27b85a3b0566ac
- **16.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:332; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 40e4a62ad15a446e885e00376ba008a1
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; repeated 10 times through 18.4s; refs: 4b89ebf88ca54742a94a4ec67994c573, 1814b11fd7494506b7db3c46a2ea8717, d1cad1e8afae4a449c256aca080de8ba, +7 trace refs
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 6b1a44eb80b7471291a5e280c500612f
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4447, identity=0.35, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4447"; player_identity_confidence=0.35; entities=[]; refs: 09979562632f4a3884feaed2e2fa578c
- **16.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:336; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 17.4s; refs: f0cef0efa4e8456db549863c56d2a19e, a26fd807f9544e2287d07ec1b80db824, 9f02c82bbc5a4190b50310bc1c5c9511, +1 trace refs
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: b212198e3fd143fbb79214a4bb4bcfa1
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4552, identity=0.27, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4552"; player_identity_confidence=0.27; entities=[]; refs: 0569f57c03ab4e9b9337da9cb0c0b6c7
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: d176814b2b654ce3a2d91c6e58723453
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4552, identity=0.28, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4552"; player_identity_confidence=0.28; entities=[]; refs: c6b10710f0704a719784d3ce4179383d
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 56951f2f84714a72b53a0376682600e5
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4651, identity=0.62, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4651"; player_identity_confidence=0.62; entities=[]; refs: 47d16d45a4bd4c1bbd31b202b2786275
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: a4fd82b1512844b18053ac883528922f
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4651, identity=0.62, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4651"; player_identity_confidence=0.62; entities=[]; refs: bb88acbb79ef4a5e84f415970ad1f56c
- **17.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:352; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 59e63cb21e8b44e0bcdf41bc7dadcc47
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: db6a904154b440548dad09a565ea97cf
- **17.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 379fd89b061b4564bd6d1d8087744382
- **17.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:356; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 18.4s; refs: c2c5d1fc537d43b4837834f9ac234b93, 60b51debdca5486980e2a64a3d05b957, fcb6735104d747409a34f014d493c585, +1 trace refs
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: b61af0bb64d04b6982917039253c434d
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: b822d9d18bdc42b689745b289a7243dc
- **18.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 58b6428d6b9a4238924fe861f58687ce
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 13ec6b7536bf434e8befa7a9689fb075
- **18.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:364; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7971dc5cb1a141ce812f3e85b51ce867
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 6554c14cbbdc4585bb05e129f301a7d2
- **18.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:372; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: ff316a385b484c9ca455569b1dae56c3
- **18.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:372; state="active"; refs: 0dc7630f819b40d2957122783d51631f
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 2b085499f40848a894a5602063655645
- **18.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9eb24c4a5cfa40538d7da10cc2d95617
- **18.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:376; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 19.4s; refs: 81249aa19c2443fc9d6d0d5de3d4f961, 3af086df7c9a4f2aabb1b7cb4fcf5cb4, 7f0647610e5e46f8a5c5c178a2648dd5, +1 trace refs
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: b080d32e9b9e49b1b60348f1a3eb43d9
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 0f5bf68f9e434394855b5e72c916da02
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 58d0a785ea72455687e68c3f2aa4d7ff
- **19.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:384; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 41535ad48f9d4b6f9d70595eccc9d1a7
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 399ff7e57b334e028279422120d861cd
- **19.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4f550fc83f87493dbfb015edad193aaa
- **19.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:392; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: b8912df25f934df2a0d888abbd93be84
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 4f92d9af847f4c9087b08dcae97f41be
- **19.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:396; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 20.4s; refs: 34f7a79394c94c48af0a77002339597d, 3a5e79c4bf5246c8857d0dec8659c7bf, 95300da3e6814b49991c963d196b0ac4, +1 trace refs
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 9a38e92af03b40f9872f7804ca133dc1
- **19.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:396; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9d2c22a183614878b00b85277a4ec9d0
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 3d6ed116395546f588a5a1d053454d1f
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: b97bac63a49e4d75a3ca7320d03324c4
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: c9d002a584f94964a1f57cfe7aa0ad9e
- **20.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:412; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 7b1751fb63c64a6c815f6f002abeb460
- **20.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:412; repeated 2 times through 22.4s; refs: c7db4b937d9948e1b5f02966faa3fbae, 696a3a8dcb58413cbab3c63fcce2cc49
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 86fd6464920e4765932dde0bbc4cd877
- **20.76s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:320; repeated 71 times through 59.316375966067426s; refs: 626bb605854a48b0a80d5a970f7bec40, e1103bdee95a4549b83e6a05c7e3ba5f, da1b9da90eba46cf94cb1e843ead6465, +68 trace refs
- **20.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:416; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 21.4s; refs: a7b7c7cb3eaa49faa2e85c7a4bd55821, ac4a6f0f81ee4e81a703aadb98458a13, d60c97749c154be2ba42f51d53a7cbb3, +1 trace refs
- **20.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:416; expected_effect="produce the documented effect of ArrowRight"; refs: 00abb901ae76493cb0e6eed2eee97dec
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:416; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 26.2s; refs: c47692004bde4b39bcf396501569e117, 93fe66b362e54b6f83c470bc2a78840b, 67649258a1d446179d6dfc595035fb24, +25 trace refs
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 7011ddd253be41029d1300afb7247366
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: df8429929fee4ce0b99e4176a8411b6a
- **21.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 89ff28aef3d14e66b6d12be3525ebd38
- **21.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:420; expected_effect="produce the documented effect of ArrowLeft"; repeated 11 times through 23.0s; refs: c539deb2940248f3b2088b017637d3bf, 39a47384c4ea419aa2f411922d154719, 884e68c6e3af4bcdb42d39adb882ee08, +8 trace refs
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 9c1236977b9642c99edc6880d584170c
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 400c0e9858374bc8a9f47d3ba29dbb92
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: ef8fe076b39b4f86b2294f3fd4cbe98c
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 10fe8ce8d1a24e04be6655ec61fbf44a
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 09b46c5f47d24f65b105f6b6a2342824
- **21.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:432; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 7189529f71464c11b91dfcdca1a2a4f6
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 0fdefe1ce92548ceac56d25e899a560b
- **21.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:436; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 6214f80465464eea83e1b4f41b0e801b
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: a8297cfb8e9c4962b9e7d8848b6a3fdb
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5fc88d25ec474d35b65326f8c36a83dd
- **22.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:440; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 39 times through 29.8s; refs: 4611f93b1a484b488e61ebbc7d2f9ec3, d34893c12001482ca3193f4c283b20de, 51fc60658f924f6b9d26ebeca764c34f, +36 trace refs
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 7dfd7a5962624e119ddae539cbb2e4db
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b3eaedc136194c059a782a64f8adffe5
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: d1a516e9f377487ca82a7ff802b2946c
- **22.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:444; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d8465022dcb14c8e9c5739b771dc58df
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: bb7b325b5e004f0c85e7c7bc4cfbf8fe
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f499ef49d7d0498aa6dd1aa9867156fb
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: a756a318ee8140b3b1d38356870dabad
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: f2cf9d3f0b864c9aa328e68a6f2a4714
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f4e39b6629e94763aa25dc27252e5f46
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 0758677783da4ae9abc04952e7464e6a
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b66fab23f8144325963aa2a0b809ee64
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowLeft"; refs: f39c1cd9eeaf4cdc844031ce676d69e5
- **23.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:464; refs: ce003c647ed444a6b3d0cec6fe043c22
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d923d30ed52f48d59b58116603a4222e
- **23.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:468; refs: f8d56e8773a245639058ea6068460236
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1c49809506fb43f3b0ce3f38d0b30ca7
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowLeft"; repeated 7 times through 26.0s; refs: 2713bc27221844c3a2d93b72711162f7, 576484422f124e648394bb13c51e4479, 84c329128503439ba56c5c5476eb5592, +4 trace refs
- **23.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:472; refs: 26c61789eeea47f2949a1399bbf7da37
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c3e8e1d0283044c7a34181ee3e7f5150
- **23.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:476; refs: b0199656dc23470ea2536fd0c5c1707d
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ad48646605d34abfa81119f1f41731e7
- **24.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:480; refs: ac22f0fc4d804bd78d39bbf65dbcedeb
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d242aa0c949748098aa7c57259fd52d0
- **24.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:484; refs: 69abe545db9c41fea608c33641a99825
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0d8533351fac4cfd822f3e29dab610d9
- **24.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:488; refs: 187f6b0ce7c74972b8088325ac38e95a
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 99dcddd02dc54099af8a9ef6852ae744
- **24.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:492; refs: a5fb1304b39f4e60aae133f6e9f02893
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0628d14ddebc4c5ca67966f106a84606
- **24.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:496; refs: 16346603e33a4c7dbd53a02809298957
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3c356a5ede7e4bcd996a4935129f52c6
- **25.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:500; refs: a29857ddd4a8411db1ad5151e684f476
- **25.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:504; refs: 2b51fd3f5c744a378b97e450b9c6fb68
- **25.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:508; refs: 2ba65ca6b3f74d2c8a6399d279747f4a
- **25.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:512; refs: d335a9d0d76748fb8b427de2e53b2a1b
- **25.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:516; refs: 2604996855904f3a8628d9f488a2e29f
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f08d9f375650412e8457edf2646149d5
- **26.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:520; refs: cdad3bae696446199ede993ccd90beca
- **26.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:520; refs: 9135795c6150478aa97bf644ce514e80
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8718d8344d1b4f7bbecf1af714c60318
- **26.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:524; expected_effect="produce the documented effect of ArrowLeft"; repeated 19 times through 30.0s; refs: 2542919bcb7745edb1896671b5eb8f1e, 3cf3746d40344d0b97a4a95eb6133e7b, 9a003fe029914f03b724591f844b9e6d, +16 trace refs
- **26.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:524; refs: d7a0c90bce9b427fa6dc1ef2ef278827
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 06034db627de4f3e983483073f4a5ee6
- **26.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:528; state="success"; refs: 218744f9247c43c3a10e141c9d3232fd
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:528; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 0c213a9a84ea408bb59e8788e5385ca4
- **26.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:528; refs: 0979ed2ef49c4809b8b3ab52b0521f16
- **26.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: e9f90dea8b1045b7b63bf0f1ce7dfb1d
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; refs: ae9e087cd42e46098cc73fc01db37a3a
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:532; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.4s; refs: 5ad64ea7fc5e405db06957851a1c43c1, 8072054a93f74a99b57cbbe296f33614, 9d6221c1855e4dedbc2e30a2e261e130, +2 trace refs
- **26.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:532; refs: 9a4390676686498d8c8ec7ca9c97132a
- **26.80s | G2** Lifecycle success; obs=gga-1:blarglike:536; state="success"; refs: d6591c71af964c668f092e0095ba6a99
- **26.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:536; refs: f16394c64ad84b58bdda374f66bd5cf4
- **27.00s | G2** Lifecycle success; obs=gga-1:blarglike:540; state="success"; refs: b09e8016e1f24d968fb4833e138902af
- **27.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:540; refs: 9301245a395c4ecaad934bc339e93308
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 27cd21aaa4124699ace089574783520b
- **27.20s | G2** Lifecycle success; obs=gga-1:blarglike:544; state="success"; refs: 8cedc00b74a44edda215f1c168c7b812
- **27.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:544; refs: f55c228c09eb48c594d5d4091ba64c82
- **27.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:544; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4e30e3bba4774c6b9cfbd425c9e048b0
- **27.40s | G2** Lifecycle success; obs=gga-1:blarglike:548; state="success"; refs: 0deeb2458e824bdba8f818f1b0667783
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: 1134d37f91704554b95b7b57c8a121af
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4328, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:4328"; player_identity_confidence=0.22; entities=[]; refs: 46da77b0be9c440f904550c415a13f14
- **27.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: 3437700e655a4b2bbbcf2a5cc5039ff2
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:552; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 29.8s; refs: 3ae467d7d40149059fd39e01e6e6cda5, f6051400189f412fbeef7420a1412db6, 850de881cfaf4bbcafee96836d6c97f2, +8 trace refs
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: 34298b1e7ad94c95bd3c7a93ad5f826c
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7719, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:7719"; player_identity_confidence=0.22; entities=[]; refs: 4eb753ad25204854aec4362a7074bdef
- **27.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: fbe16f1bcb864897b28cf3be76b5d397
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: 0f4e0bd5563345cd8f4f71a196a7dcda
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: b69ddf3b8c6443e195bdb942a03a0ec4
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7719, identity=0.22, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:7719"; player_identity_confidence=0.22; entities=[]; refs: 7cab3c08962346a8b436e7dbbb54984a
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: 3fd88cd2a3c34ab085d23b7dfe6edb1c
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: 43d32fd9f03a4388a89ac0bc7303c7bd
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7719, identity=0.33, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:7719"; player_identity_confidence=0.33; entities=[]; refs: 2695d61abd1547db9b466d95f178fde9
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: bb887e164323487a9f67ced43d637a6f
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: f77cd15397a744dc883e2923d3cd90a1
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7719, identity=0.33, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:7719"; player_identity_confidence=0.33; entities=[]; refs: e4b587decdac4e08bd2bb20023d1a86e
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; refs: a16066c4a1df4a1c8467f50a01ebc69e
- **28.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:568; refs: 3e8c97497bc047d0ad419c626e647681
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 12342ba583914aa4a2ae1a09ac76f486
- **28.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:572; state="uncertain"; refs: ba58d7be9374470b9571777b5a4ae874
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: 1703c9a9c476412a99d202d938c967fd
- **28.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 405f3e894b3d4d0dad88a7523939193c
- **28.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:576; state="uncertain"; refs: 9e85353ec1de4f588d6699339d033422
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: e4707e21223f4608947f7a335746b2e8
- **28.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 374bceb340e44c82b0ed4a20c7afc55e
- **29.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:580; state="active"; refs: 3ba7d7a8265b4ddb9b7aac6748859dce
- **29.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:580; refs: 5d2fa6c8f35f42a4b2478cd9ae1ab902
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7949, identity=0.08, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:7949"; player_identity_confidence=0.08; entities=[]; refs: f6ffb05a48884b87968889a777d445e4
- **29.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:584; refs: c31823287b564d41aa605f9a6b333cac
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8046, identity=0.15, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:8046"; player_identity_confidence=0.15; entities=[]; refs: 9d191428ad964006af5900b7871c5d0d
- **29.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:588; refs: a4625bfb0fbe40978825676ab3c83600
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8046, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:8046"; player_identity_confidence=0.0; entities=[]; refs: 24aa1e22483a4ad9afd50ddd98d79a13
- **29.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:588; valid=true; value=43.0; refs: 70ecd61c88f04464bb03528cc065c2de
- **29.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:588; valid=true; value=1.0; refs: e85d7b63444445aab4436bf7f13b77df
- **29.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:588; reason="extraction unavailable or outside expected range"; valid=false; refs: d0a1b2c357e7408a8e443c0fc314d93d
- **29.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:588; reason="extraction unavailable or outside expected range"; valid=false; refs: d818dce535a14e28a8c7e271b2a51376
- **29.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:588; reward=0.0; refs: 2402ce4c88ae47cdbac31c03705bb5fc
- **29.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:588; reward=0.0; refs: 2093e0980fc249749cf88a30b5a1f2dd
- **29.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:596; refs: 4b7bf885f1834774b7cba20433eb2a0a
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2214506a47b1428fa1718096125902a5
- **30.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:596; valid=true; value=42.0; refs: f6e0977f44474727bbde5708d6ad5d17
- **30.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:596; valid=true; value=1.0; refs: 74aaf44eac2f4c969363e66d5105f89c
- **30.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:596; reason="extraction unavailable or outside expected range"; valid=false; refs: f8412d4760734306b06193a4c8da5f5b
- **30.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:596; reason="extraction unavailable or outside expected range"; valid=false; refs: 5d317617cd47455f9fa9fff9101e29f0
- **30.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:596; reward=-0.08372093023255814; refs: 4dc80ff7d2f44e47a9ce60e42d465461
- **30.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:596; reward=0.0; refs: be2f3770d7b64cf7ba9f3d369fb56001
- **30.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:596; reward=0.0; refs: 73f45348543f457ca9653c01a1f6b4cd
- **30.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:600; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 30.4s; refs: e9a7b22c78244205bcc848892c562695, f40421d88c0a444aba5d956aa533405e, 73aeba01f45a4410b336d6d30bdf80c1
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:600; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 30.4s; refs: 872c969dcbce41079221597f1f9c9353, cd661d5df97f45909e15487f886d00f7, ee69b99c849c4e7fb246cd57790af8bb
- **30.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:600; refs: e5236f02472c44cf97dbb6ce58422d63
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7700, identity=0.20, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:7700"; player_identity_confidence=0.2; entities=[]; refs: 4beff29d78bf479680919c776f54aa5c
- **30.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 622075b8e83c419b982a8d9c60dfb1ca
- **30.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:600; valid=true; value=41.0; refs: 5b553c1d131d4ee68010a012698ec172
- **30.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:600; valid=true; value=1.0; refs: 66d066c906394c4fbe4d58763f99d71d
- **30.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:600; reason="extraction unavailable or outside expected range"; valid=false; refs: 335088b0dc7241be9bde210f2e0f8f5c
- **30.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:600; reason="extraction unavailable or outside expected range"; valid=false; refs: bf4b2855022846c394f7da76e69c298e
- **30.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:600; reward=-0.08571428571428572; refs: 7bbbe3fa461e4443a31dff59a9d550a3
- **30.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:600; reward=0.0; refs: e44a46dd13f34114abf969a09f77b198
- **30.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:600; reward=0.0; refs: 3f2b54c91ec44300bb035b415f03c8cd
- **30.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:604; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 30.6s; refs: 1acb261f337f404d8a2241b7311cea40, 8c598970f9e94b74a4fe463cacf603c8, 88dd3f7140604ae6a9bab73bc8ca428d
- **30.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:604; refs: c9035017b3a84761a6c9972249382336
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7700, identity=0.20, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:7700"; player_identity_confidence=0.2; entities=[]; refs: 4b00fc90577e429e8132b38e55bb459c
- **30.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:604; valid=true; value=40.0; refs: 50294798b9bc4b66950089e1202b2239
- **30.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:604; valid=true; value=1.0; refs: c4ecbb9c6fc14bf192251bf1969f2e49
- **30.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:604; reason="extraction unavailable or outside expected range"; valid=false; refs: f4071101bcdb4163b43f53e9b09515e8
- **30.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:604; reason="extraction unavailable or outside expected range"; valid=false; refs: 058127bbae474c31bd3ddadd0a5e2e53
- **30.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:604; reward=-0.0878048780487805; refs: b013998bc55648d1ab7df819b03ca0a2
- **30.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:604; reward=0.0; refs: 05c39f05c83e48af9e49441bda94c0a3
- **30.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:604; reward=0.0; refs: 3c2a382f79ba4d9fa6e1a91609f6827b
- **30.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:608; refs: 3da5fb62708541bd97f37bdc97e91b6d
- **30.40s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.9; entities=[]; refs: 091c7e6e081a410683c4f94bddd23921
- **30.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:608; valid=true; value=39.0; refs: 05b2752527b54d948c3655399f4b6f6b
- **30.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:608; valid=true; value=1.0; refs: 24d4547505b84aeb82d7c4fc51cba53a
- **30.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:608; reason="extraction unavailable or outside expected range"; valid=false; refs: eb3f6ce2b118471db38a4d0f3ec2293f
- **30.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:608; reason="extraction unavailable or outside expected range"; valid=false; refs: 9bb95440b4e744c7986b107b33b3e712
- **30.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:608; reward=-0.09000000000000001; refs: 64c1ed1787084937b68d3079b35d3f17
- **30.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:608; reward=0.0; refs: 7647afcb380243fb8679c073c7589be7
- **30.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:608; reward=0.0; refs: 07adf18469c640e1bfda971528d99f1c
- **30.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:612; behavior="follow target:pink flower:gather nutrients:entity:23d5557743:pink flower:2"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; target_id="entity:23d5557743:pink_flower:2"; visual=inappropriate; refs: daa3252744004a74bd50962ecb263ba7
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:612; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=inappropriate; repeated 2 times through 30.8s; refs: d85950d97fbe4fc78193bd318241a0be, 7b80089adacf4dd5bf8736b5cf672d55
- **30.60s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.90, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.9; entities=[]; refs: e93da722829d4284932f1596bb1b345e
- **30.63s | G6** Learning update: action_sequence; obs=gga-1:blarglike:468; outcome="repeated_stagnation"; refs: 771a8df35c12438d893d5f5b5d1af745
- **30.80s | G4** Physical input dispatched: ArrowRight; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; refs: 502153a0ef4c4819973ea6395d3e724b
- **30.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:612; valid=true; value=38.0; refs: 0eed3f0f2c6d4683a7a98b62d4879007
- **30.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:612; valid=true; value=1.0; refs: b69708420b1847b7a2d11eb1a3d69fc5
- **30.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:612; reward=-0.09230769230769231; refs: ab108951b50d422580dd29cbfb59c6c9
- **30.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:616; behavior="follow path:region:gather nutrients:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; expected_effect="produce the documented effect of ArrowRight"; visual=inappropriate; refs: d69a50f3d0ca444ea85fc67c85601388
- **30.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:616; expected_effect="follow target:pink flower:gather nutrients:entity:23d5557743:pink flower:2"; refs: 64b48dfa20214db1947d994662d1af4b
- **30.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:612; refs: dbf5e3bf1b2c48fe906fb0e423ab3cd9
- **30.80s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.90, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.9; entities=[]; refs: f4e67c878c934f6eb24b3e52ac2ea9e5
- **31.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:612; reason="extraction unavailable or outside expected range"; valid=false; refs: e01252a4d6604ab4bec3e9e7c5f26a7f
- **31.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:612; reason="extraction unavailable or outside expected range"; valid=false; refs: b41bdb3cfa784bd4962a5a941749504f
- **31.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:616; valid=true; value=37.0; refs: d4be2db2a5374af78f4d5134ecb02e56
- **31.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:616; valid=true; value=1.0; refs: cab50f08cadc409a908414ae0370e79c
- **31.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:612; reward=0.0; refs: e1fc021f8fe64f0ea2e19d5039dcfbcd
- **31.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:612; reward=0.0; refs: 83daeb98144d416283c51d0bf363a763
- **31.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:616; reward=-0.09473684210526316; refs: eba7d0027741404385da8ad0c7a01742
- **31.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:620; behavior="follow target:pink flower:gather nutrients:entity:23d5557743:pink flower:3"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; target_id="entity:23d5557743:pink_flower:3"; visual=unclear; refs: 04d388a0bc4b44a9bbf3f109bfb6df86
- **31.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:620; expected_effect="follow path:region:gather nutrients:general"; refs: 7f902c342a4448e68041f8c06c05d6c3
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:620; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: eed2007624ea44aa9563c0e4cec4b5c8
- **31.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:616; refs: 291d08cbaf9248ef979a86f1f101191c
- **31.00s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.90, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.9; entities=[]; refs: da94e88691e64baebf124fa2d72296ee
- **31.20s | G4** Physical input dispatched: ArrowDown; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; refs: d98c6c641d484e24864d1e3006e52dfe
- **31.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:620; valid=true; value=36.0; refs: 2d7e4656b60a448295f90de6e177b7df
- **31.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:620; valid=true; value=1.0; refs: 7a065c9d1fad46a69c42c4cd2e2056d8
- **31.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:620; reason="extraction unavailable or outside expected range"; valid=false; refs: ee3a0d3310cf4bc0805dbb701114a339
- **31.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:620; reason="extraction unavailable or outside expected range"; valid=false; refs: 22cb341c18cb4f4d91e97521589be4c9
- **31.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:620; reward=-0.0972972972972973; refs: 55c05e230bd945e5be1fa7b03b51553e
- **31.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:620; reward=0.0; refs: 2d12cf5ba6cf4795aeea3c0dd7197037
- **31.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:620; reward=0.0; refs: 3a7355ee9e06448491e8a40c28fff320
- **31.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:624; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: acbfde9715604a60b17c56885dddac20
- **31.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:624; expected_effect="follow target:pink flower:gather nutrients:entity:23d5557743:pink flower:3"; refs: 6a561b5a803e4036bf73772dbdb828f1
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:624; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 9bd2cc63c0044df7980551512ed700f0
- **31.20s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:620; refs: bda009cb7a0a43e0854f8594d8fc57ee
- **31.20s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:624; refs: dbb91fef73b841fd9f8ebd10751d3994
- **31.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7700, identity=0.20, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="cpu-provisional:gga-1:blarglike:7700"; player_identity_confidence=0.2; entities=[]; refs: 11375e39ad084eb0bf4a0c8c802773ff
- **31.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:624; valid=true; value=35.0; refs: 89036fdea0604629bb1ab6e4686048db
- **31.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:624; valid=true; value=1.0; refs: 0238ea0bd03941eba92d1ea816605a0d
- **31.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:624; reason="extraction unavailable or outside expected range"; valid=false; refs: 4b4d8ec013a747bd928a22c6315bbb1f
- **31.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:624; reason="extraction unavailable or outside expected range"; valid=false; refs: 8b344d796cc243eba3b51895f4c756e3
- **31.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:624; reward=-0.09999999999999999; refs: c0a0fdb8165147d2b0648b373501cfa9
- **31.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:624; reward=0.0; refs: 24d88593ee1a490f9e50be8d1a7ae021
- **31.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:624; reward=0.0; refs: d8432ea5300a4e75b6288eb9c09b4a21
- **31.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:628; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 31.6s; refs: e6e7b1a3236a45af8bda68ffd1a2c901, dcf1017192524e34a277822e6157f571
- **31.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:628; expected_effect="produce the documented effect of ArrowDown"; refs: 1ed1b9fa553540088c754a80db79e18e
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:628; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 31.6s; refs: aff4e8099f1145a5ab74d1f52dcf6c9e, 91e727553c7b49d3923cad2d0147f243
- **31.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:628; refs: 031655120b5847a6af603d9c8a3f1a5f
- **31.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 581ef28077a94d7db7db76b584cf1ff2
- **31.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:628; valid=true; value=34.0; refs: 94bf50158f5d45ea8615894dcc09be06
- **31.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:628; valid=true; value=1.0; refs: 6a06677b06c14ce09cd099ed963f1009
- **31.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:628; reason="extraction unavailable or outside expected range"; valid=false; refs: 19f908b61342423787945fb8be5ad2ca
- **31.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:628; reason="extraction unavailable or outside expected range"; valid=false; refs: ab40682b6bb04968ab970d2841c1a62e
- **31.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:628; reward=-0.10285714285714286; refs: d550f9b6949f4b9eab5dc5d3d5a3dc75
- **31.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:628; reward=0.0; refs: 4ca06930125848cb8708bdcc98235c7e
- **31.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:628; reward=0.0; refs: aed12d72147f440bbb3b90bc3627d6da
- **31.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:632; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 31.8s; refs: 99a93810619243aea4a7d803f5b4fad7, 2876758db98041909c04519a0d567153
- **31.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:632; refs: 79fbcd0465124beda7b89502d3cbff85
- **31.60s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:632; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.9; entities=[]; refs: e6bff51e2f404fac88af1da3d61baa96
- **31.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:632; valid=true; value=33.0; refs: 39b6d92517114f28afee6d303c0a27de
- **31.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:632; valid=true; value=1.0; refs: 872af48823214866a510f6aeea07b885
- **31.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:632; reason="extraction unavailable or outside expected range"; valid=false; refs: e0e343f380fa4a84aedb8bcd53bf8796
- **31.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:632; reason="extraction unavailable or outside expected range"; valid=false; refs: bbc359b3625f47b7bc6ca9e8f0381f0f
- **31.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:632; reward=-0.10588235294117647; refs: b95b294d9af143abbe55c1f3fce4e121
- **31.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:632; reward=0.0; refs: c9b39344d60849fd9b8d9d7cd04e9f76
- **31.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:632; reward=0.0; refs: 4ef1acfa29dd4fc5b49398b3330d3f77
- **31.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:636; behavior="follow target:battery pickup:gather nutrients:entity:aec2091732:battery pickup:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; target_id="entity:aec2091732:battery_pickup:1"; visual=inappropriate; refs: 3487b957e7ee40b0aee3015d4feafe99
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:636; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=inappropriate; repeated 2 times through 32.0s; refs: 8c717c43d633455e9b185e50156ac650, 9d34befdb0dc430098d7f95633e73008
- **31.80s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:636; refs: b57e22c4b32d45bbb0c1d5477b23b9fd
- **31.80s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.91, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:636; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.91; entities=[]; refs: 9b4cb417986648a898d73327db6d1daa
- **32.00s | G4** Physical input dispatched: ArrowDown; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; refs: dc2f779dffaa4fb180ddb6751398a798
- **32.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:636; valid=true; value=32.0; refs: 8f816dbde40742aa902a5446a9469fe8
- **32.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:636; valid=true; value=1.0; refs: 15882ee7ab9e457ebc748e2d52404785
- **32.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:636; reason="extraction unavailable or outside expected range"; valid=false; refs: b096bd400a91467a86f38ea1248fcca9
- **32.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:636; reason="extraction unavailable or outside expected range"; valid=false; refs: 78366f5115ac4092b40a857f9e8bc73e
- **32.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:636; reward=-0.1090909090909091; refs: 3493f2cd84b74472af83732a32e9144d
- **32.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:636; reward=0.0; refs: 657bf39bdeba407fbed3f30971bbdf0b
- **32.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:636; reward=0.0; refs: 6058e6d801d145d0b3311edcf90979b5
- **32.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:640; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 6be05920b8844a7e890de9923e869e92
- **32.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:640; expected_effect="follow target:battery pickup:gather nutrients:entity:aec2091732:battery pickup:1"; refs: 371262f5e9284e81b8370b2ae71c90d2
- **32.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:640; refs: f8a7bd362cc947d1a5e17653489fd05f
- **32.00s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.91, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:640; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.91; entities=[]; refs: 75f0e8cdcd7e4658b49319796c229476
- **32.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:640; valid=true; value=31.0; refs: cd4a9229852840daa4169a813fed0461
- **32.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:640; valid=true; value=1.0; refs: 023d140197d24071b98dea8713b9465c
- **32.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:640; reason="extraction unavailable or outside expected range"; valid=false; refs: 4d89d49333cf4c10a3d293168575d84f
- **32.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:640; reason="extraction unavailable or outside expected range"; valid=false; refs: c4d47744ad9f44c5a233b68e2e0bdaa3
- **32.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:640; reward=-0.1125; refs: bf84fd07895f48b28d99286e0636c488
- **32.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:640; reward=0.0; refs: 929d378d1d714e4c944ea67678a94e15
- **32.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:640; reward=0.0; refs: 9e16c485824f420d8f59e6d35a7ab65c
- **32.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:644; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 8d7fb1cdbf764be88e743f37a7b8a61a
- **32.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:644; expected_effect="produce the documented effect of ArrowDown"; refs: 653fb781f3e748d1b3c61623ff6f794e
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:644; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 32.4s; refs: 040b9d69f8ce417bbf2edb84eeb5ca70, 0fa0d6112c8a40639fb7a52c59d42d5b
- **32.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:644; refs: 7a6e200bd86646de9d5a34729102001a
- **32.20s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.91, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.91; entities=[]; refs: c218ffe55e274367bb8cd63a69d25c72
- **32.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: fb88544ae117418b96a820a5f910c9ca
- **32.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:644; valid=true; value=30.0; refs: b4431f9d58e04d8fbee3be328605d45f
- **32.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:644; valid=true; value=1.0; refs: 355927d7d21f4886bcf22c0ee8063931
- **32.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:644; reason="extraction unavailable or outside expected range"; valid=false; refs: 17ddebc06ad74a16a5a5cc967f85ec16
- **32.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:644; reason="extraction unavailable or outside expected range"; valid=false; refs: 45817254e9494c49b3d93ee63bde833d
- **32.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:644; reward=-0.11612903225806452; refs: 8af5b8d7ca754c12b0a0faa8d54b74de
- **32.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:644; reward=0.0; refs: d202c9790b794e6aa4465c2a8b76797f
- **32.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:644; reward=0.0; refs: c64263a053774e33b0b4ded4e2dcfbf9
- **32.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:648; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 22ef05a53fe24c0eac5713229e1e1e87
- **32.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:648; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 32.6s; refs: f2f28445ba524e599f2beca317d25d9d, a98d9f54e84c4ea1832695f62188c151
- **32.40s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:648; refs: a60e3f98c5e24973b0fc0ac01fbcd55a
- **32.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7700, identity=0.20, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="cpu-provisional:gga-1:blarglike:7700"; player_identity_confidence=0.2; entities=[]; refs: b32b5953c15c459cbfc81e821ae245c6
- **32.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:648; valid=true; value=29.0; refs: 4d127f5966504d969d10e4170fb1289f
- **32.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:648; valid=true; value=1.0; refs: 0fffab1fed4b4039a453c5f48536a06a
- **32.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:648; reason="extraction unavailable or outside expected range"; valid=false; refs: 13197b9ca6b7432d889d7bc8896c0811
- **32.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:648; reason="extraction unavailable or outside expected range"; valid=false; refs: 19c9b10d5f8346d1b2bd8efab8833faa
- **32.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:648; reward=-0.12; refs: 06dc0a956b9c4841a48d839ab862ca05
- **32.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:648; reward=0.0; refs: 7cb5fdbf850540ac9020f287cf5ff0f6
- **32.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:648; reward=0.0; refs: f3f19a4e663d4c1b9ce5264c95f489e7
- **32.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:652; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 33.2s; refs: 9349893f9fc3473ca60f96d9063ccbf4, 7d2af394a2f84b798d72db113b0e5403, 1c5c0fb154774585b947303d4bd98a87, +1 trace refs
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:652; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 33.2s; refs: 8dcf02e79c08468db2e4fb26626ed026, 9653b0435e1b477d95bef46222179934, bc2a475622ea4bdab10944bb064c0c3d, +1 trace refs
- **32.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:652; refs: e061b97ab3c14915b551783c39214188
- **32.60s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:652; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.91; entities=[]; refs: d72625b868ca41e7869bf8e7b31335f4
- **32.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 24619d9844434347929c88a1df7cd210
- **32.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:652; valid=true; value=28.0; refs: a53f6d4b1856432da5f74a2cc0a4515b
- **32.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:652; valid=true; value=1.0; refs: be1f976dfe1c4113825883a08f02bf57
- **32.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:652; reason="extraction unavailable or outside expected range"; valid=false; refs: bc092d4f2ef940858651ceb6ceaacd40
- **32.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:652; reason="extraction unavailable or outside expected range"; valid=false; refs: 6d9eeb2fcdf647d98069b12615ebabef
- **32.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:652; reward=-0.12413793103448276; refs: 64f49222690e432a9d03be582cec0c61
- **32.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:652; reward=0.0; refs: 3de01d94d660421f80949709fcc0f542
- **32.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:652; reward=0.0; refs: caefc7df56494b7990c6ed321908c122
- **32.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:656; refs: 948de58c276544349fed2ab73c53aa9c
- **32.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7700, identity=0.20, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:656; player_track_id="cpu-provisional:gga-1:blarglike:7700"; player_identity_confidence=0.2; entities=[]; refs: 1a9b79d6550b48ecbde23f0eced161c1
- **33.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:656; valid=true; value=27.0; refs: 95c67af882a946ea8aa5392da973c66b
- **33.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:656; valid=true; value=1.0; refs: 13930c0e4d914877a12dd01abb9af98f
- **33.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:656; reason="extraction unavailable or outside expected range"; valid=false; refs: 755def8acfa3419886144a0bcb48fb6b
- **33.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:656; reason="extraction unavailable or outside expected range"; valid=false; refs: 8c38d5f1b5314494a70a8c5e3d55b944
- **33.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:656; reward=-0.12857142857142856; refs: 9720b5a5128a4c299f03bc2a43f0220b
- **33.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:656; reward=0.0; refs: b8741f7eb3064bd18bc7cbb09583e57f
- **33.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:656; reward=0.0; refs: 3d53b10edae64d33b202bb159ac777d8
- **33.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:660; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 33.4s; refs: f2a9505bec164bf799a7b2612505a9b2, 13cff4ad8d3f433cb28e70e43bcaf678
- **33.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:660; refs: 2c152962302c49de979719bbaef644dc
- **33.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7700, identity=0.20, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:660; player_track_id="cpu-provisional:gga-1:blarglike:7700"; player_identity_confidence=0.2; entities=[]; refs: d96ce403b8904ee78970d95dbdfe3844
- **33.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:660; valid=true; value=26.0; refs: bfeba4d797ea4ac7a7d4a9c9e6700333
- **33.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:660; valid=true; value=1.0; refs: e32a7d2dbf6f4d27b6ee46d41f30ecb1
- **33.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:660; reason="extraction unavailable or outside expected range"; valid=false; refs: 182d03fc9e014e98a3e821e916eeb2ae
- **33.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:660; reason="extraction unavailable or outside expected range"; valid=false; refs: ed944821fedb455fbe5e12b86917b8a9
- **33.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:660; reward=-0.13333333333333333; refs: 3aea58bee12d4ecdabeb43214c0b21b0
- **33.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:660; reward=0.0; refs: 0d2c17aaacfa4fa6961c04d604b35939
- **33.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:660; reward=0.0; refs: c028741141a847c388edbe966d856ea9
- **33.20s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:664; refs: 8bbe7716f4b04deabe44ebdc0bea542a
- **33.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7700, identity=0.20, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:664; player_track_id="cpu-provisional:gga-1:blarglike:7700"; player_identity_confidence=0.2; entities=[]; refs: d6bafa5e652c4113bd3e81cb980ba81f
- **33.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:664; valid=true; value=25.0; refs: 45b1e12c065946b5a95fdbdd4929bea8
- **33.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:664; valid=true; value=1.0; refs: 2ad79d9de0684e3da94e12e8f0608678
- **33.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:664; reason="extraction unavailable or outside expected range"; valid=false; refs: 5445e127399143e3b6077bbca6c51e1e
- **33.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:664; reason="extraction unavailable or outside expected range"; valid=false; refs: 5391037fbf31410b947192551f5f2e58
- **33.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:664; reward=-0.13846153846153847; refs: 29725ad64acb45c8a8fac119df6607d4
- **33.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:664; reward=0.0; refs: 096146da3c96463fb17a4b45c9501edd
- **33.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:664; reward=0.0; refs: 652fd13758e14228ac99aba40ab4702c
- **33.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:668; behavior="follow target:battery pickup:gather nutrients:entity:aec2091732:battery pickup:2"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; target_id="entity:aec2091732:battery_pickup:2"; visual=unclear; refs: b0ca3f2caa224d5a8c3a53bd454d0356
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:668; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 61b0810887f54210be4c989e124e9528
- **33.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:668; refs: 165595e39c844516b9d47373e24ac493
- **33.40s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.91, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:668; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.91; entities=[]; refs: b556eec49973424cbb5075b40861abaa
- **33.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:668; valid=true; value=24.0; refs: 8ed7d7df153e45c3a0ac6fbed8beded6
- **33.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:668; valid=true; value=1.0; refs: 888b47c295d7409ea33d9941fc612f31
- **33.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:668; reason="extraction unavailable or outside expected range"; valid=false; refs: 57279aecfd6d464daa1f58875a894f7a
- **33.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:668; reason="extraction unavailable or outside expected range"; valid=false; refs: b50edf170f104e0cb79929c022541d01
- **33.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:668; reward=-0.14400000000000002; refs: 07e8d14eb218408caa4be11c0923a358
- **33.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:668; reward=0.0; refs: bccf11fe96bd43dc9640249b115940d7
- **33.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:668; reward=0.0; refs: bf85b3ec43aa4b958ee3ea06191bf03e
- **33.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:672; behavior="intercept target:pink flower:gather nutrients:entity:23d5557743:pink flower:2"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; target_id="entity:23d5557743:pink_flower:2"; visual=inappropriate; refs: 7a4413ab86704b32841ea7ada446bad7
- **33.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:672; expected_effect="follow target:battery pickup:gather nutrients:entity:aec2091732:battery pickup:2"; refs: 7dbd7a4515704c6896d4f1f68b3c9175
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:672; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=inappropriate; refs: 8c21b555780f4cd390b08693c46396fc
- **33.60s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:672; refs: 651c73c4b93b4433a95e7cf92fb4228c
- **33.60s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.91, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:672; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.91; entities=[]; refs: 1e5cef3dd2ea4e1da278656e56e1522f
- **33.80s | G4** Physical input dispatched: ArrowRight; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; refs: 4efdabf6ca4749acb0972d0c65ec3759
- **33.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:672; valid=true; value=23.0; refs: b5907df56d3d4c8587d4ba89a6e394eb
- **33.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:672; valid=true; value=1.0; refs: 098dd32c1f9d4864a7290d84860e0e00
- **33.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:672; reason="extraction unavailable or outside expected range"; valid=false; refs: 5a80c4b618c94bcfa846b66a1e059173
- **33.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:672; reason="extraction unavailable or outside expected range"; valid=false; refs: af05d710deab4fdabd2afb69bafaa3dc
- **33.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:672; reward=-0.15; refs: a4b5728276864e1d82006992a71ee927
- **33.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:672; reward=0.0; refs: 6eff11826cb342cebe2c76fb8de68267
- **33.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:672; reward=0.0; refs: ffcc4f893d22434aa2603ea3e2c2b67d
- **33.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:676; behavior="navigate left"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 7f945a5bc7604fdfb6396bb49425c3b6
- **33.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:676; expected_effect="intercept target:pink flower:gather nutrients:entity:23d5557743:pink flower:2"; refs: 24d6ab3cab6344e0a2cf2d465d73f0c7
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:676; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 2ae7e5670fb446c5abbdbd0e2935d7f7
- **33.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:676; refs: 6047e85c941b4976aefe48722915c036
- **33.80s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:676; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.91; entities=[]; refs: 8155338fafd34b9aa82e7161ed61ca7f
- **34.00s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowLeft"}; refs: f7c3eaa6bda64ca39d791d033dd47014
- **34.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:676; valid=true; value=22.0; refs: 70ef02fcc92e441e9b315049e7e5529f
- **34.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:676; valid=true; value=1.0; refs: 3bb9d5ab410e40a180858ba56f75e207
- **34.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:676; reason="extraction unavailable or outside expected range"; valid=false; refs: 29fb2fddccaa4d098086a14e6f410240
- **34.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:676; reason="extraction unavailable or outside expected range"; valid=false; refs: a1e832b027814f4ba299056329bd1c00
- **34.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:676; reward=-0.1565217391304348; refs: 47ae3268bada45529c5e7b1a98e4a85f
- **34.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:676; reward=0.0; refs: b703fba5f2e743d0b628b37fb801d7c5
- **34.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:676; reward=0.0; refs: 74021bdad1444ca7acaa786b27cbf137
- **34.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:680; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 9 times through 35.6s; refs: 045c63ff6be3492ab8fc4b02a8211e5c, 5e44a5db541a4673816d7200aeca5a88, 5b318aea890e4ee690834fa01e50633c, +6 trace refs
- **34.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:680; expected_effect="produce the documented effect of ArrowLeft"; refs: 473e92f9aad147b0b2cc38320653dbdf
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:680; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 13 times through 36.4s; refs: 61ce5007dfb149b799fd69105335bb3e, ec12fef1fc2e4062924e09c583c64eae, 159c20bd6200409186397a78f1d397f9, +10 trace refs
- **34.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:680; refs: effaf4a265ca43f99cfaf75d227d2c4d
- **34.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b922ffef533348d5a7ccefda606b6bee
- **34.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:680; valid=true; value=21.0; refs: 49ef1fff794a4f6e84794a9eeb7342f3
- **34.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:680; valid=true; value=1.0; refs: 5ac57aada8654aa5a248cdd22eee3f0c
- **34.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:680; reason="extraction unavailable or outside expected range"; valid=false; refs: 03375fd05f324ddf8d12a2ff15a0ce96
- **34.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:680; reason="extraction unavailable or outside expected range"; valid=false; refs: ebda3f04b0cf4ede94af0f34da552df3
- **34.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:680; reward=-0.16363636363636364; refs: da702ec72d1349ef98612112b83ff806
- **34.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:680; reward=0.0; refs: 65934d246857452990fc128f3ff5aec5
- **34.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:680; reward=0.0; refs: 5476d7833964494ca94c62c87c90ce82
- **34.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:684; refs: 67be224e1e7440d99e4506bbc06103e3
- **34.20s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.92, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:684; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.92; entities=[]; refs: d56d8a364365422db71c80155fbcfaa8
- **34.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:684; valid=true; value=20.0; refs: 2adc64d9d51f4568830e057da8729f37
- **34.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:684; valid=true; value=1.0; refs: 084e157b95304bc1ae5f1f110621390b
- **34.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:684; reason="extraction unavailable or outside expected range"; valid=false; refs: 12ff749350da4889b3a58c3ff8e80cf0
- **34.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:684; reason="extraction unavailable or outside expected range"; valid=false; refs: 059a6de6beb64883a99c99b487a55dbf
- **34.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:684; reward=-0.17142857142857143; refs: bb41be015af149c49fe889c61d0b6b69
- **34.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:684; reward=0.0; refs: cbf3a2e8521a42f9a9f074a7f692679d
- **34.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:684; reward=0.0; refs: bba988dd5bb249219e9cce328739f505
- **34.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:688; expected_effect="produce the documented effect of ArrowDown"; repeated 4 times through 35.6s; refs: 7546281b1c8c41a6b9db94614441f8ea, 221ba9672e0246f684595c8abc68f0b6, a0ad1322fe6346b894e30a285d9f3e3c, +1 trace refs
- **34.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:688; refs: 2a90343cbf1042358f168628a70d6009
- **34.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7700, identity=0.20, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:688; player_track_id="cpu-provisional:gga-1:blarglike:7700"; player_identity_confidence=0.2; entities=[]; refs: 0df04550bab843889d2ca10e2de00c93
- **34.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:688; valid=true; value=19.0; refs: f6dc69fda0274402ba66870a4a1e1634
- **34.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:688; valid=true; value=1.0; refs: a90e1a24474c4c8ab1384d41721b1ec8
- **34.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:688; reason="extraction unavailable or outside expected range"; valid=false; refs: 2edd2f6743db45ec8ec03a23863fa34d
- **34.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:688; reason="extraction unavailable or outside expected range"; valid=false; refs: 4a80e730161646b48fbf90858b031949
- **34.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:688; reward=-0.18000000000000002; refs: 863182ec105541e0b77a223e5c1c7f87
- **34.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:688; reward=0.0; refs: d3437926fc53435aa389fd071102818c
- **34.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:688; reward=0.0; refs: 724ebb24105642c3bc6e7cee84cb806a
- **34.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:692; refs: f3b08930e1844eb888d66036b5a41e7e
- **34.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:692; valid=true; value=18.0; refs: 80ab20b51acd487cacd6f8d9691409a5
- **34.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:692; valid=true; value=1.0; refs: 296215a9e95345458c2bef22fdc91ed2
- **34.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:692; reason="extraction unavailable or outside expected range"; valid=false; refs: 28d385755c384122a7e367d2ee1f45a3
- **34.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:692; reason="extraction unavailable or outside expected range"; valid=false; refs: 40cd35d4c9214211b2029980fc961485
- **34.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:692; reward=-0.18947368421052632; refs: 4a2c8bab391a4b5f9b6bf94cd1801db9
- **34.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:692; reward=0.0; refs: eb64c1d13ff4478b9a96e2dd32c01985
- **34.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:692; reward=0.0; refs: 2ef607faa7164b479c2b655b09fb42fd
- **34.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:696; refs: 3dbcd9d329754938aee9ae84149129cc
- **34.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7700, identity=0.20, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:696; player_track_id="cpu-provisional:gga-1:blarglike:7700"; player_identity_confidence=0.2; entities=[]; refs: b186172471ad48c883bd33ab8bd12930
- **35.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:696; valid=true; value=17.0; refs: d2db9a6620214be09df4e06f732bd5a3
- **35.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:696; valid=true; value=1.0; refs: 94e71e24099846eaaf5df50863198285
- **35.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:696; reason="extraction unavailable or outside expected range"; valid=false; refs: 77f081f8e4e3447f866b30f0fa003195
- **35.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:696; reason="extraction unavailable or outside expected range"; valid=false; refs: a85e44a39b1747509af5eaeae2f6fcb6
- **35.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:696; reward=-0.19999999999999998; refs: ee8c4aca8d514b8cb4eccf31ec8c4cb9
- **35.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:696; reward=0.0; refs: 866214243a1740a5a69a08a460eeec01
- **35.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:696; reward=0.0; refs: f4d86bc8ad704be791b64403f17d4672
- **35.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:700; refs: fd624936a2f3476391ddfbd6b9893081
- **35.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:700; valid=true; value=16.0; refs: e67c1b2a04474e039b978950d0bba06f
- **35.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:700; valid=true; value=1.0; refs: 60c8a5065f474b6a90972b8e52d3c9e9
- **35.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:700; reason="extraction unavailable or outside expected range"; valid=false; refs: f14f8d04de7e4bdba55cf0aec68bf278
- **35.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:700; reason="extraction unavailable or outside expected range"; valid=false; refs: 154607f77d1f4440a95c781885ed6d6a
- **35.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:700; reward=-0.21176470588235294; refs: ba6d4a80eee54f8e92c1ff8a8ba19bb5
- **35.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:700; reward=0.0; refs: d88e2c546f43474893d484cfd036bb00
- **35.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:700; reward=0.0; refs: 77602c98805d4cb9846b79dac9852157
- **35.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:704; refs: 4cf6f3deaec840eca11bd872aba67950
- **35.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7700, identity=0.50, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:704; player_track_id="cpu-provisional:gga-1:blarglike:7700"; player_identity_confidence=0.5; entities=[]; refs: 4bf6b1df0822473cb799f77dc2629188
- **35.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:704; valid=true; value=15.0; refs: 3f847a1a39d145979d036ba227bf6982
- **35.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:704; valid=true; value=1.0; refs: 6cef8cdbf92d4b64837d5e72e3ea70f1
- **35.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:704; reason="extraction unavailable or outside expected range"; valid=false; refs: 6ae42502ffbf45e4a9d7523bc07c03b4
- **35.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:704; reason="extraction unavailable or outside expected range"; valid=false; refs: ca946a7fc059465cbefdaf1eb2251c53
- **35.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:704; reward=-0.225; refs: 2084ed8947024b0cae5e525b1f02464a
- **35.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:704; reward=0.0; refs: e3dc104b2e6a4cb886257a4cc7665f7b
- **35.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:704; reward=0.0; refs: 9f129dd1118945cba95e1dbbcdd7b034
- **35.40s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:708; refs: a1823ca0f2c9400ba57a316fce2faae1
- **35.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9862, identity=0.50, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:708; player_track_id="cpu-provisional:gga-1:blarglike:9862"; player_identity_confidence=0.5; entities=[]; refs: 46e31d3eab5e404e8651c978197c3e23
- **35.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:708; valid=true; value=14.0; refs: 2b9176319eed442e9b37d4fd6090f08b
- **35.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:708; valid=true; value=1.0; refs: c96890880ea4448e8faa3642e33c154a
- **35.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:708; reason="extraction unavailable or outside expected range"; valid=false; refs: e9e939cf030549d68b37e0a73d129d4e
- **35.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:708; reason="extraction unavailable or outside expected range"; valid=false; refs: e118a584dd03428b976aaa12b8dbf726
- **35.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:708; reward=-0.24; refs: d8b3582542d948309d189798ba815c7c
- **35.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:708; reward=0.0; refs: 168d14b0cbd24e8abeb188ef990092db
- **35.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:708; reward=0.0; refs: ea9b41d054564f4fab1bf582c5006662
- **35.60s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:712; refs: 1417682790134998bfaab00280e642f5
- **35.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9921, identity=0.50, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:712; player_track_id="cpu-provisional:gga-1:blarglike:9921"; player_identity_confidence=0.5; entities=[]; refs: d7e2a38a0fb44b25a5b45d9077e16284
- **35.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:712; valid=true; value=13.0; refs: aed8b7e13f2a43b5b8cb97b5c82393a2
- **35.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:712; valid=true; value=1.0; refs: 63586bd86de34ffb8f78e70555d82263
- **35.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:712; reason="extraction unavailable or outside expected range"; valid=false; refs: 2046ed84bd3b43deaa403e802b523f7c
- **35.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:712; reason="extraction unavailable or outside expected range"; valid=false; refs: a9f9d9f8c85f485aa62f300c5ec43c6a
- **35.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:712; reward=-0.2571428571428571; refs: 6b9be1088d7e4d7a9cc8112127571efa
- **35.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:712; reward=0.0; refs: 387e93cc43834b50a2669b80ed06132f
- **35.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:712; reward=0.0; refs: fb3d7b26ec2b4049a4987d1e03608805
- **35.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:716; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 36.4s; refs: 449ae590d939426882ad9a692f3b43e6, 21249270d5f643778e2d0f39777b700f, c113f65b097a404c8e71e1a26b372937, +1 trace refs
- **35.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:716; expected_effect="produce the documented effect of ArrowDown"; refs: 6ab22818654041c08390cdc1deedfd3b
- **35.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:716; refs: 4f634a3758404fb9b0c4e52fcf8942eb
- **35.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9979, identity=0.50, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:716; player_track_id="cpu-provisional:gga-1:blarglike:9979"; player_identity_confidence=0.5; entities=[]; refs: da754cdb4c364fbdb41b1485096f1609
- **36.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:716; valid=true; value=12.0; refs: a15bd99845504d108385fd7523dd08f0
- **36.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:716; valid=true; value=1.0; refs: cedb909a85d84405bbaa11162a538a1b
- **36.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:716; reason="extraction unavailable or outside expected range"; valid=false; refs: 7e4c481dcb7e469ca14c098ca8b47f80
- **36.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:716; reason="extraction unavailable or outside expected range"; valid=false; refs: 7177cdabf572425e9591056f5b7bae16
- **36.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:716; reward=-0.27692307692307694; refs: f0387919ee834b2b9d416ac5b966c74d
- **36.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:716; reward=0.0; refs: e61742a906b14095b96fc510dd52027d
- **36.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:716; reward=0.0; refs: b70c9526349f480db68af3461426d120
- **36.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:720; refs: 9b7a30fe5ce847718388d4e8750da4bf
- **36.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10038, identity=0.50, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:720; player_track_id="cpu-provisional:gga-1:blarglike:10038"; player_identity_confidence=0.5; entities=[]; refs: 223b8970d44944bca2cf12e8d2efdccb
- **36.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:720; valid=true; value=11.0; refs: 16513bdaa6664caf853341f1127f1efd
- **36.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:720; valid=true; value=1.0; refs: 20b9e7a43d9f45569d151d4da28c6864
- **36.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:720; reason="extraction unavailable or outside expected range"; valid=false; refs: 5bd1db8e848f453d82498f808b8952b4
- **36.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:720; reason="extraction unavailable or outside expected range"; valid=false; refs: 2689e0b3b3af4673ad3b0b17139cb51b
- **36.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:720; reward=-0.3; refs: bb631f8fa6f646eca04c6e2f2c5499d7
- **36.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:720; reward=0.0; refs: a5ee79d130d2492c879324053d3ed046
- **36.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:720; reward=0.0; refs: fc46b26d80584a018aeca637afb69baa
- **36.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:724; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 36.6s; refs: a42dbe0674f24a0ea37b80980b6114c1, bd4f5c1479bf48e4a32b355462a4f541
- **36.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:724; refs: 0bf6b14d180547d19ec6fc1eb9d95986
- **36.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7700, identity=0.50, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:724; player_track_id="cpu-provisional:gga-1:blarglike:7700"; player_identity_confidence=0.5; entities=[]; refs: 213a8f253b2b49ca93e6176d24213b8c
- **36.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:724; valid=true; value=10.0; refs: 15cc5b47cd8043c8a4de3ae84282cb35
- **36.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:724; valid=true; value=1.0; refs: b30501892a754f95b2c42dc8174f5c9a
- **36.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:724; reason="extraction unavailable or outside expected range"; valid=false; refs: 19eb76f080e94581bd72f115989cd80b
- **36.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:724; reason="extraction unavailable or outside expected range"; valid=false; refs: 1346ce6179e1464ab9f0c1b29f046a98
- **36.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:724; reward=-0.32727272727272727; refs: 62de891b5b094a3596df2df19593683e
- **36.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:724; reward=0.0; refs: 9cc6139a3f3247269e648697e43f0cda
- **36.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:724; reward=0.0; refs: 70bfacd8b41543919615f3b749d3cc22
- **36.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:728; refs: 2d97ce5912d84b2b9b8860917e4a4a3e
- **36.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7700, identity=0.50, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:728; player_track_id="cpu-provisional:gga-1:blarglike:7700"; player_identity_confidence=0.5; entities=[]; refs: 69e2dbe9a7aa4f898833af744c8c8a1f
- **36.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:728; valid=true; value=9.0; refs: b5521827b1ef4155b0a9fbef8d4aade6
- **36.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:728; valid=true; value=1.0; refs: 69a2ff4f92764560ac4e786b33093382
- **36.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:728; reason="extraction unavailable or outside expected range"; valid=false; refs: b2f49d5e03fc40e781802ef7cd891d3e
- **36.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:728; reason="extraction unavailable or outside expected range"; valid=false; refs: 0d3c82fc783e489fb786a9293109a6dd
- **36.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:728; reward=-0.36000000000000004; refs: e8563de5e62040b5935aad1ee357ec54
- **36.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:728; reward=0.0; refs: bee94e09f7bb4b438a0465ead0035352
- **36.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:728; reward=0.0; refs: ad2d7cbe71474532a41a1d5477b1c6f4
- **36.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:732; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 36.8s; refs: 94c00e54ac284f938de7c4e614ca9cea, 7b2449334a494dd494a70f4f6e2f4372
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:732; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 36.8s; refs: 3b14f52595024fd48858781f11bfe462, ce26c556f72b4a019518cbf419000e93
- **36.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:732; refs: c8eb2177d49547c9a60f14184e03f0e3
- **36.60s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.92, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:732; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.92; entities=[]; refs: 3ad3913890814bb190a3858d6bc62639
- **36.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e681fe93eb9a4fb2be64414109d02952
- **36.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:732; valid=true; value=8.0; refs: 7d8138df2a4d4506a5d9b90df394b2ad
- **36.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:732; valid=true; value=1.0; refs: 0aa2d022c6a44aee992bdc296fdd8f7a
- **36.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:732; reward=-0.39999999999999997; refs: fe7262a06d2547f192f6b27792081d27
- **36.80s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.91, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:736; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.91; entities=[]; refs: cb985303f4e3444295f4fb25f019dee2
- **37.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:732; reason="extraction unavailable or outside expected range"; valid=false; refs: e929eb9212364698bdd4c4a25f8bb56e
- **37.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:732; reason="extraction unavailable or outside expected range"; valid=false; refs: 211530ae5cfa4b6d8bf7d90e08d3bfd0
- **37.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:736; valid=true; value=7.0; refs: af5131bd41d8431ab9e3b019349a6689
- **37.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:736; valid=true; value=1.0; refs: c4a0de4827fd47d389a7d505a5b34db6
- **37.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:732; reward=0.0; refs: 5813f1bc79b04b9fbc1d33ed6cb0db9f
- **37.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:732; reward=0.0; refs: 9560831c319d4459ac02e9ba8c643323
- **37.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:736; reward=-0.45; refs: f5b7e57ae292450aadf184cec5a21ea4
- **37.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:740; behavior="follow target:pink flower:gather nutrients:entity:23d5557743:pink flower:5"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; target_id="entity:23d5557743:pink_flower:5"; visual=appropriate; repeated 2 times through 37.2s; refs: 750e5af322704cba8da1fc59e6f08ddc, daa589341ce1436ba803df0c8c806f6c
- **37.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:740; expected_effect="produce the documented effect of ArrowUp"; refs: 43b0cb1ce7bf474dae0eaf4ac2ff9bf6
- **37.00s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:736; refs: e1441e8938044b22b829ee283ba53099
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:740; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=appropriate; repeated 2 times through 37.2s; refs: 48c63ced66c147acaf625e4fcf456990, faee8f279c624476affd77d4bfdec97d
- **37.00s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:740; refs: b3ead94e51244ca3b9cc09fe01c600f5
- **37.00s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.91, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:740; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.91; entities=[]; refs: 0194a61d087849479e37e296b2d1dfed
- **37.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:740; valid=true; value=6.0; refs: 0d6111456828474b95684a9fa323c495
- **37.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:740; valid=true; value=1.0; refs: c888a611362f492eae325fe4b98801e0
- **37.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:740; reason="extraction unavailable or outside expected range"; valid=false; refs: d68eda89c50c42c0b7905956bc211515
- **37.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:740; reason="extraction unavailable or outside expected range"; valid=false; refs: 344af9cb727844f4a4fb5977a55cc3bb
- **37.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:740; reward=-0.5142857142857142; refs: cdaa86b0504444ff96409e8f55071e25
- **37.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:740; reward=0.0; refs: 004d1915c94c413ba3a84a4ff40d558d
- **37.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:740; reward=0.0; refs: 009f06ce6d7e4423bc69f07d88b34d7d
- **37.20s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:744; refs: a31e0033134244e0b9b517220668b1d8
- **37.20s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.91, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:744; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.91; entities=[]; refs: 094b2f7fa72942da8717fe2441cc3c19
- **37.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:744; valid=true; value=5.0; refs: 24b09410ff534bb88c1d4bb707904ff2
- **37.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:744; valid=true; value=1.0; refs: 6189cfe8fc6c439ba60aae5af02802d9
- **37.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:744; reason="extraction unavailable or outside expected range"; valid=false; refs: c70359290a794dc1bc8ac95905205a23
- **37.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:744; reason="extraction unavailable or outside expected range"; valid=false; refs: aa1898dae79c44fba4830faefb0c900a
- **37.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:744; reward=-0.6; refs: 10256e4124aa407ea28aa2fd43b57617
- **37.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:744; reward=0.0; refs: 677ea50f2bfc41e4ab6881f81cf578e1
- **37.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:744; reward=0.0; refs: c4001db5aaf54a06a4607ebd97e120cd
- **37.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:748; behavior="follow target:battery pickup:gather nutrients:entity:aec2091732:battery pickup:4"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; target_id="entity:aec2091732:battery_pickup:4"; visual=unclear; refs: 801bc2a282484d66a11fea3db3715823
- **37.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:748; expected_effect="follow target:pink flower:gather nutrients:entity:23d5557743:pink flower:5"; refs: 5cce0ea03db04774aff876aa10222abc
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:748; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: ca94936f41cd44ad91c46f897638a7a7
- **37.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:748; refs: 58991609b38549bea22c5679e279dc12
- **37.40s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.95, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:748; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.95; entities=[]; refs: df182c2c023f4ef5b3a810a8f4456f63
- **37.60s | G4** Physical input dispatched: ArrowRight; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; refs: cb6e27bb5caa46888e4286ff9a6b1428
- **37.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:748; valid=true; value=4.0; refs: c5aaca3533a84eba9b3371dd74f09baa
- **37.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:748; valid=true; value=1.0; refs: 626b7198a4214aad8d986a21206722cb
- **37.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:748; reason="extraction unavailable or outside expected range"; valid=false; refs: f40bae91372944819b8a3e48647bb8b3
- **37.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:748; reason="extraction unavailable or outside expected range"; valid=false; refs: 1606c9db49a8449d87fd68b0d5beebc1
- **37.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:748; reward=-0.7200000000000001; refs: 33f4e1ff2adf41a0b2cc88bd7766e473
- **37.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:748; reward=0.0; refs: 45fbd5c573494ca39a28cf9aac727b4c
- **37.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:748; reward=0.0; refs: 062694d017db4df883c590f1eb46db62
- **37.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:752; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 37.8s; refs: 5596b9e72ca540d1b314312bc1450843, ec4f2ca1c1f24b0095e3c3d30b46ca98
- **37.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:752; expected_effect="follow target:battery pickup:gather nutrients:entity:aec2091732:battery pickup:4"; refs: 7c1347cb65294b01a7c5c251c0372175
- **37.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:752; refs: 93259f6cab6f4d6486c7d3af8ef29ba4
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:752; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 37.8s; refs: b3830e8b98654dd88da681797899edd8, 3496eb08dbd64cd1b933bcea27928aac
- **37.60s | G3** G3 inference context validated at 22% utilization; obs=gga-1:blarglike:752; refs: 508e86c240fe498c90c0b856ab15e205
- **37.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10523, identity=0.50, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:752; player_track_id="cpu-provisional:gga-1:blarglike:10523"; player_identity_confidence=0.5; entities=[]; refs: 8f6e030d52054830bd8f0483bdd80c07
- **37.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 86bf9650314d462aacbebb4a325310ed
- **37.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:752; valid=true; value=3.0; refs: f1cfb84f841d4fa88ce2b9f06bfae134
- **37.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:752; valid=true; value=1.0; refs: 1a6d75bc58cd4cdb83494059f1eeca2b
- **37.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:752; reason="extraction unavailable or outside expected range"; valid=false; refs: 699d40855c3c454597050d630b6af7c4
- **37.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:752; reason="extraction unavailable or outside expected range"; valid=false; refs: 9744a2c78941493e815847659f4dd48e
- **37.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:752; reward=-0.9; refs: b28f997d71b44a8e8adb1d6f4b3f2562
- **37.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:752; reward=0.0; refs: b1283381d95745238824b8ba8761ca89
- **37.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:752; reward=0.0; refs: 1643d26de4044cb38148b939b9eb2392
- **37.80s | G3** G3 inference context validated at 32% utilization; obs=gga-1:blarglike:756; refs: c43eb34e91b146f598132b8789a49a83
- **37.80s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.96, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:756; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.96; entities=[]; refs: 41b55ceab75a44df8d145e2bc565ca56
- **38.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:756; valid=true; value=2.0; refs: 41000a2a8da04a6da37163dd50b10003
- **38.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:756; valid=true; value=1.0; refs: ad55d190630349208c1e37284fbc8fbb
- **38.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:756; reason="extraction unavailable or outside expected range"; valid=false; refs: 6b32af6d9e85449cb95e467846a3326b
- **38.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:756; reason="extraction unavailable or outside expected range"; valid=false; refs: 456a302beac64e058bb628de354151e0
- **38.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:756; reward=-0.9; refs: a48cfc40e2c84d7ba362ee3afe14827a
- **38.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:756; reward=0.0; refs: 5d0c0a0214704ba4b398ab349259cf3f
- **38.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:756; reward=0.0; refs: 50d92853220f496a87506f0156f38458
- **38.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:760; behavior="navigate right"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: c9efa184c08640a38bf9b31ed581029b
- **38.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:760; expected_effect="produce the documented effect of ArrowUp"; refs: bf277321b8dd42a0be535800c3105f9a
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:760; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 0e5fee432e104289851ae5ff3859c93f
- **38.00s | G3** G3 inference context validated at 22% utilization; obs=gga-1:blarglike:760; refs: 8fbd155e184b4a66a2f241b15343dd4d
- **38.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:760; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fee763cc47944037869df9c43228fca3
- **38.20s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; refs: 5bccfef91360456f8c0ad0394d95cfb6
- **38.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:760; valid=true; value=1.0; refs: 263b303ff3114b9e91d24c80c3821547
- **38.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:760; valid=true; value=1.0; refs: c0069a0b91424215a623a7919433c3e1
- **38.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:760; reason="extraction unavailable or outside expected range"; valid=false; refs: 2f6a7f4a2ab847da86b10edd6a542864
- **38.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:760; reason="extraction unavailable or outside expected range"; valid=false; refs: 673f2afef9254b05a02c0af1dfc88131
- **38.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:760; reward=-0.9; refs: 7273c98d95324462b971d0f9d273fe6d
- **38.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:760; reward=0.0; refs: ed046819768c4a23bf9ed7da74204d7d
- **38.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:760; reward=0.0; refs: 799dc3a875c64d168a1e838278b2c562
- **38.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:764; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 6 times through 39.2s; refs: 447caf2a95704a98a344bdf4420d2fcb, 4beff3ba046f416fb51773831bcec380, 234faffa164d41d0afaba76bdcf184b6, +3 trace refs
- **38.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:764; expected_effect="produce the documented effect of ArrowRight"; refs: 1966af697e714906a117d82a37d73608
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:764; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 39.2s; refs: 6b661918cdf44111b2ff6d4849177dfd, 92e26f73f2ee4eac89923ad55c954038, f10151a4b3c04b3b9140a8cf9ff1238b, +3 trace refs
- **38.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:764; refs: e3297766529a4b00b345d091575dc6ed
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: adfb138e137f4672ab840d3411d29673
- **38.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 66086974e82b47bdab5c242d003d3da8
- **38.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:764; valid=true; value=0.0; refs: 4dcd81c011094a34812e2596ccd518f7
- **38.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:764; valid=true; value=1.0; refs: e9603d7f536e460c82367fe4a3e829b8
- **38.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:764; reason="extraction unavailable or outside expected range"; valid=false; refs: 310ab2c905414430b935d3c240027a8c
- **38.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:764; reason="extraction unavailable or outside expected range"; valid=false; refs: 53edf059af05457faca13522ec2ca5cd
- **38.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:764; reward=-0.9; refs: 8c2d48713dcc4481b4077ab9fee271c2
- **38.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:764; reward=0.0; refs: 4bc7bfef813c4dccad8793c60d9fa61f
- **38.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:764; reward=0.0; refs: 0720b268979e48cab680a9ba960d9a28
- **38.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:768; refs: b1a05ec54c4d4279ad2f6641bf5ff102
- **38.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:768; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.54; entities=[]; refs: f9b755d02fd24f4aa65fdc5f3afbd32a
- **38.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:768; valid=true; value=0.0; refs: 6b53e88c5c5746d08e26bf3ef53a8afe
- **38.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:768; valid=true; value=1.0; refs: a22a38e43dcd44c3972e7e6af061f58c
- **38.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:768; reason="extraction unavailable or outside expected range"; valid=false; refs: 2d29fd64b16d4be2ad6a9a92f413f5ff
- **38.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:768; reason="extraction unavailable or outside expected range"; valid=false; refs: a6285908f616438aa334ff00dac6243a
- **38.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:768; reward=0.0; refs: 92b7116a7c85485b9cca4b32120eaf07
- **38.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:768; reward=0.0; refs: f428ca25a39347d19e6cfc368445c333
- **38.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:772; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 39.4s; refs: ff22e2a0a7284593873d46a9bb9f5c4b, 3f6ce0db0c784470b072d1f28220394c, 6e8af05a5483487687838d7b7709db50
- **38.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:772; refs: 9412c680e81e42b28747754b58c0a404
- **38.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:772; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.54; entities=[]; refs: a8c42723257240f9ab878e45cf81186f
- **38.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:772; valid=true; value=0.0; refs: 0f678b572af84d76b61b03abce2ede05
- **38.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:772; valid=true; value=1.0; refs: 4a9566ec3dc340b382a753e363fbb087
- **38.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:772; reason="extraction unavailable or outside expected range"; valid=false; refs: dfecd17c12b9478cb23a081ee151d830
- **38.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:772; reason="extraction unavailable or outside expected range"; valid=false; refs: 9cf050a1c37540ca91442222573c1731
- **38.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:772; reward=0.0; refs: f65e8ec3fbc948ccb6ad08f32c1a6e0c
- **38.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:772; reward=0.0; refs: cef40d87f6164646aa05f30fb378473b
- **38.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:776; refs: 3597e21405074d66859916f3bebbb815
- **38.80s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:776; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.96; entities=[]; refs: 600a283dd4bc4d36a3eec0999235fe02
- **39.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:776; valid=true; value=0.0; refs: eeb62e97113b45b2b5c71b7697ea5a86
- **39.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:776; valid=true; value=1.0; refs: dcfea6f2af4046159bf865eaaa436b40
- **39.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:776; reason="extraction unavailable or outside expected range"; valid=false; refs: 3bb65c5454c9457795e829d77b2806dd
- **39.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:776; reason="extraction unavailable or outside expected range"; valid=false; refs: e41a6ac52e2b4c02b45ee8d5b83ef212
- **39.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:776; reward=0.0; refs: d21d51a96d234f9883834360893facd3
- **39.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:776; reward=0.0; refs: 419ee78d63594a9180b651f75464390d
- **39.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:780; refs: 52d7abd354c1405b84173b945dc76432
- **39.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:780; valid=true; value=0.0; refs: 33a31e80dea346d293efade861ea7806
- **39.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:780; valid=true; value=1.0; refs: 18917ae1a75244bdaebaa093277e98b7
- **39.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:780; reason="extraction unavailable or outside expected range"; valid=false; refs: c2999b19634c4409bb00f2a625fa9cc2
- **39.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:780; reason="extraction unavailable or outside expected range"; valid=false; refs: 41525ef0a47d452fa87eada5303f8316
- **39.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:780; reward=0.0; refs: e4a658f9763d4c4aa561732d0613b9e2
- **39.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:780; reward=0.0; refs: 7167cee8a7fb4735b65a964d8fdad6e3
- **39.20s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:784; refs: 8fd921463d3945d988de5a648b186184
- **39.20s | G2** Spatial snapshot changed: player=entity:ef590a1dd9:player_bot:1, identity=0.96, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:784; player_track_id="entity:ef590a1dd9:player_bot:1"; player_identity_confidence=0.96; entities=[]; refs: ee0b5fffdaa044b68df8a00939bb9f2a
- **39.21s | G6** Learning update: action_sequence; repeated 2 times through 39.477951033972204s; refs: cc2f158f22af4894babd005b98109bdc, 81adffcb632b471fa3282f64b0ffa4ad
- **39.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:784; valid=true; value=0.0; refs: dc7d6f641eaf48bc9c9ca01724a4f669
- **39.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:784; valid=true; value=1.0; refs: f1e265220fc64c6d8dd224c2979f4f0f
- **39.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:784; reason="extraction unavailable or outside expected range"; valid=false; refs: d9a1bb13dedf4e9dbb5023b6511ce33e
- **39.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:784; reason="extraction unavailable or outside expected range"; valid=false; refs: 510293346a2c4d8bb0a05c68bfd689b6
- **39.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:784; reward=0.0; refs: 033db544284f4f7a9c7b1c877b8b288a
- **39.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:784; reward=0.0; refs: 68b7515df83c49f883d79f2be5ed7035
- **39.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:788; behavior="intercept target:pink flower:gather nutrients:entity:23d5557743:pink flower:4"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; target_id="entity:23d5557743:pink_flower:4"; visual=inappropriate; refs: bc7c7d1ad5d448908d137519dd97aea5
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:788; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=inappropriate; refs: dfc1ff216af7429b95baad9ef8e2c53d
- **39.48s | G2** Entity state changed: player appeared; state="appeared"; refs: e6230769550849c3b401847a509bd060
- **39.60s | G4** Physical input dispatched: ArrowRight; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase score and power.", "_beh; refs: 252cbeaf2fcf426aabfc996b077fb77c
- **39.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:788; valid=true; value=0.0; refs: 9d795505a8af45bd9c58a3963910fef3
- **39.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:788; valid=true; value=1.0; refs: d8d2061764ae4c2fa31a809ce6fc1c85
- **39.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:788; reason="extraction unavailable or outside expected range"; valid=false; refs: 35f3016a9a6c4e69876ed76e307c796c
- **39.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:788; reason="extraction unavailable or outside expected range"; valid=false; refs: b9243cbffcc5474db19c622b82af8cc9
- **39.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:788; reward=0.0; refs: 078e246247d349789c30be8fcd95e3d8
- **39.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:788; reward=0.0; refs: e304cf1bc1294fbe9bd3fb28fa62a4c1
- **39.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:792; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 26 times through 44.6s; refs: be75714d0ed745b0a29d8beb0a2aacbb, df3766dbedde4d95b79526921608c022, f5d7f8bfa04541bf84347e23ee11efe5, +23 trace refs
- **39.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:792; expected_effect="intercept target:pink flower:gather nutrients:entity:23d5557743:pink flower:4"; refs: 7a7510e8f4cb4321a2b8bc9572ad2a1d
- **39.60s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:788; refs: 0325e150f00a4715aa382c0cf7fb140c
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:792; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 569592413cdc448498735aa87eaef779
- **39.60s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:792; refs: 5b5b9a7468524b5289981ca4694a37c9
- **39.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:792; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 8319b15bbf3a46719e7c67abdea87799
- **39.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: c1ccb2be72e8423a803a82d974b925c3
- **39.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: cfdb61d307fa437ba08eb5742157eec1
- **39.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4df4ae7ae90d4024a497950baabc73d8
- **39.75s | G2** Entity state changed: player moved; state="moved"; refs: c0db52bd14834b9d8bef623260c91e27
- **39.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e56d73d4f3994c0e994d6a9cb286134a
- **39.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:792; valid=true; value=0.0; refs: abeca7fd992a48ec825b11ae5cb289c4
- **39.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:792; valid=true; value=1.0; refs: 921e5319b9344bfe8a75c7427759c1b1
- **39.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:792; reason="extraction unavailable or outside expected range"; valid=false; refs: 2334ac944fe94349a5b3b88e6b31f635
- **39.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:792; reason="extraction unavailable or outside expected range"; valid=false; refs: 7d0ab502f9534b1c85fe1f4c05aab509
- **39.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:792; reward=0.0; refs: e5e35b66fd244544afe46d40e7aa6c4d
- **39.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:792; reward=0.0; refs: e838b849f418427d89580786f4bbbd0d
- **39.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:796; state="success"; refs: 52d25d67a38c4c63b94be4dd7b0e25f7
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:796; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 7346329fdc034f14b3366c99c7e7c4a9
- **39.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:796; refs: 3e41e6ad25a449739cf5310b23caf2af
- **39.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:796; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 4e23c7d8f3dc4fb28079594260334a31
- **40.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:800; reason="lifecycle_epoch_or_applicability_changed"; refs: 757ddef25e8f485db4fc519306250984
- **40.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:800; reason="lifecycle_epoch_or_applicability_changed"; refs: 0e5f01b101524ee8ba2cd3eddf9eb4e9
- **40.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:800; reason="lifecycle_epoch_or_applicability_changed"; refs: 5e5d9d085fe74112830ddbd39cec183a
- **40.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:800; reason="lifecycle_epoch_or_applicability_changed"; refs: 509b3408dee246809d6c712a6d999929
- **40.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:800; reason="lifecycle_state_not_applicable:success"; refs: 41afcc7b366146b5a5f0b25f1940dc1c
- **40.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:800; reason="lifecycle_state_not_applicable:success"; refs: 96705562d53749088a5b17c485506d32
- **40.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:800; reason="lifecycle_state_not_applicable:success"; refs: cec56d0414b24c79995719ab7dd969f6
- **40.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:800; reason="lifecycle_state_not_applicable:success"; refs: 0df2f9c6760d4b5aa6b29f843e020631
- **40.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:800; expected_effect="produce the documented effect of ArrowUp"; refs: 804a6f6f928d449db7c74e8e24c195ef
- **40.00s | G2** Lifecycle success; obs=gga-1:blarglike:800; state="success"; refs: 6c389198bec246d2accba5ad6bf38167
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:800; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 100 times through 59.8s; refs: 106c32c01fde4d5aae746cf064daddcf, 0decff0068644066be8afd530f0ec047, 17cc91877cef41d897362761d52a7cb1, +97 trace refs
- **40.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:800; refs: 212e6c3ddc7c4e3d84acf196a8ef1aba
- **40.05s | G2** Entity state changed: resource appeared; state="appeared"; refs: ddb2f5e4a8aa411d96cfa6728a7234c2
- **40.05s | G2** Entity state changed: resource appeared; state="appeared"; refs: c419b9cf77f1492fa3eacb831ea8c696
- **40.20s | G2** Lifecycle success; obs=gga-1:blarglike:804; state="success"; refs: fb2b92136ff5466487a857d3c5ade345
- **40.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:804; refs: 4804b87aa9e445a89af15f5a368e6573
- **40.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:804; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 9ba608e3f76a44fdb73473459b6d59bb
- **40.30s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 40.868608896038495s; refs: b9135cf1da7342a2ba479e5188bff8f4, 9f30f092fbb045aebfc14f4ceab7b98f
- **40.30s | G2** Entity state changed: resource moved; state="moved"; refs: f6003047dfef480e8bf736ee75f46f7b
- **40.30s | G2** Entity state changed: resource moved; state="moved"; refs: 5a8dc54912d04c0e99587ed268d203aa
- **40.40s | G2** Lifecycle success; obs=gga-1:blarglike:808; state="success"; refs: f5d4a2f22c6f46378e64d097691cd702
- **40.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:808; refs: 8c3f3d98f32548ccadb7093fb1ce5a1f
- **40.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:808; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 08a173705b3945eeae98061c7cc8f36a
- **40.60s | G2** Lifecycle success; obs=gga-1:blarglike:812; state="success"; refs: 828ce99a284d4872a11ba8728a82c351
- **40.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:812; refs: 8b22392944ae49128f75b9008888f551
- **40.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 2f91d908a236492fbdb61e44f8eaab99
- **40.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:816; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 44.8s; refs: e757a28256a84acdb3717575707ddd1d, 3b36a83b39114a8b90d086723ce61ce0, e9ced988de2a4ed0b9b51e49a9e918ad, +3 trace refs
- **40.80s | G2** Lifecycle success; obs=gga-1:blarglike:816; state="success"; refs: ecd4ffc83d2a4a81b378d252d4f373a6
- **40.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:816; refs: 1ddae3f1314f42198cee77730980e8ac
- **40.86s | G6** Learning update: action_sequence; obs=gga-1:blarglike:624; outcome="repeated_stagnation"; repeated 4 times through 71.25625641306397s; refs: 587e8544d6b5450baef791ba31900c16, 8602b3ea0be44850894ecf45fb579e66, 23511de9ab4840d88d1712705115d65a, +1 trace refs
- **40.87s | G2** Entity state changed: resource moved; state="moved"; refs: 6df1999c1a7a44da9c8470e8043acf20
- **40.87s | G2** Entity state changed: resource moved; state="moved"; refs: b7aab8ab89c0432d94f218744359e779
- **41.00s | G2** Lifecycle success; obs=gga-1:blarglike:820; state="success"; refs: 074f5fcc15e841c9bbc5f1195d38606e
- **41.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:820; refs: 256bdfc2a3e244b69e9c5646297bd60b
- **41.15s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 41.42156932898797s; refs: 93d8579bad1c4700a8872e5ac4b006ac, f6ddb851c3b7455fbdd31d488548e366
- **41.20s | G2** Lifecycle success; obs=gga-1:blarglike:824; state="success"; refs: 87731c95cd8b481f8965bdd4a213ef0c
- **41.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:824; refs: 8e2424b5d8ed491499496bb04ec1d412
- **41.40s | G2** Lifecycle success; obs=gga-1:blarglike:828; state="success"; refs: e71fda412852456db4bc171b73c40663
- **41.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:828; refs: 6b382427e63a4708a74fe969c51c069e
- **41.60s | G2** Lifecycle success; obs=gga-1:blarglike:832; state="success"; refs: 5465c85cf6dc4d45bc6eae4d507e48f7
- **41.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:832; refs: ee224c4224bd48ed85424dc50c21ac76
- **41.68s | G2** Entity state changed: resource moved; state="moved"; refs: 939041c555454b5cbbf48c1c92b8034b
- **41.68s | G2** Entity state changed: resource moved; state="moved"; refs: 332eca30db6f463ca91f000ba731b85a
- **41.80s | G2** Lifecycle success; obs=gga-1:blarglike:836; state="success"; refs: ae5aca9c7a2a4d5b851d9150c000e95c
- **41.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:836; refs: 128a48aedd8d41368be958e23f16e031
- **41.95s | G2** Entity state changed: player moved; state="moved"; refs: 60b6118933b1444d94e138563ea0840c
- **42.00s | G2** Lifecycle success; obs=gga-1:blarglike:840; state="success"; refs: d1372ddf4733445796c0b0c5abce0856
- **42.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:840; refs: ed0ebc4eeda64505a167ddfbbda8e889
- **42.20s | G2** Lifecycle success; obs=gga-1:blarglike:844; state="success"; refs: 065d5d7cb6ed4cc19704fd5bc94c1a11
- **42.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:844; refs: ec9b45f62fbb4008bcca6f4c2d2e0e63
- **42.25s | G2** Entity state changed: resource moved; state="moved"; refs: edc0ce1ebed046dd9d77f199c8eba91b
- **42.25s | G2** Entity state changed: resource moved; state="moved"; refs: 6e689467c8014a22b33cb3a7e837c486
- **42.25s | G2** Entity state changed: resource moved; state="moved"; refs: 051738756a83492597f0fc7e72d0554f
- **42.40s | G2** Lifecycle success; obs=gga-1:blarglike:848; state="success"; refs: 5cfb4d84e8754b888a4b341c6ff799b8
- **42.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:848; refs: 071a618c4d064043836465ce262b3bbf
- **42.60s | G2** Lifecycle success; obs=gga-1:blarglike:852; state="success"; refs: 0375ecc81ad54322aa6966895047fa46
- **42.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:852; refs: 21679a4692464bf7af71df6bf80b5e3e
- **42.80s | G2** Entity state changed: resource moved; state="moved"; refs: ce1632a9f3e24e46ab76459b475bc9b9
- **42.80s | G2** Lifecycle success; obs=gga-1:blarglike:856; state="success"; refs: a852c7dcbdbe4515a180afff5d6fa688
- **42.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:856; refs: 0b422c0e737d40cdb0cde631053f67a8
- **43.00s | G2** Lifecycle success; obs=gga-1:blarglike:860; state="success"; refs: bb3edc74bed8441b896960afcba22781
- **43.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:860; refs: 7ea7db00ad9c46a7890e26aea6b235b3
- **43.20s | G2** Lifecycle success; obs=gga-1:blarglike:864; state="success"; refs: 6141fb38f7ba465e8a6741d2f6753312
- **43.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:864; refs: a5a836e709424f1f85d01bf5d348f359
- **43.39s | G2** Entity state changed: resource moved; state="moved"; refs: 22a47f9a224f4b6888544e80eb61f095
- **43.39s | G2** Entity state changed: resource moved; state="moved"; refs: 6ee04567a3434eb7bd690f8a67a88920
- **43.40s | G2** Lifecycle success; obs=gga-1:blarglike:868; state="success"; refs: 689ac066b9f94ffab7a14b70a11b5a04
- **43.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:868; refs: 31e4fca419554e6f80a8dd8de8b04b4e
- **43.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:868; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 3907350345024d57bd02566985c8be85
- **43.60s | G2** Lifecycle success; obs=gga-1:blarglike:872; state="success"; refs: 296e95211fbd4fcd98a4982500b4ecbe
- **43.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:872; refs: 2d2ce2f3877c4e839effcf0ef98c7fed
- **43.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:872; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 7ccb6ca6f1784adf9e5593d908ec084c
- **43.80s | G2** Lifecycle success; obs=gga-1:blarglike:876; state="success"; refs: 29cbcb12fd624d3ebfcdef6edb592b86
- **43.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:876; refs: 2c463cb2be974120850ba7d0c137665a
- **43.97s | G2** Entity state changed: resource moved; state="moved"; refs: 91ded62983b94316904dcf6bc80c73ba
- **43.97s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 44.23977682797704s; refs: 4db52f7dcb154c60a20ff010dcc135d9, d5c224c32aeb4806a6e486daec40f99a
- **44.00s | G2** Lifecycle success; obs=gga-1:blarglike:880; state="success"; refs: 1a554b83cdd14eb5b0e8ed1e7b83c5ce
- **44.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:880; refs: 81e0909bdc034c2ea41e61dad768891b
- **44.20s | G2** Lifecycle success; obs=gga-1:blarglike:884; state="success"; refs: 95198760ad474f578dd22fed194ee667
- **44.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:884; refs: e730cde4ba5f40ff817dbb701edaa109
- **44.40s | G2** Lifecycle success; obs=gga-1:blarglike:888; state="success"; refs: b998beac0e394a67aecbd353ad1fd7d4
- **44.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:888; refs: 111a1cff12f54bc3a609c4b38bee4439
- **44.60s | G2** Lifecycle success; obs=gga-1:blarglike:892; state="success"; refs: 600a3d5e176e4428874f975908294924
- **44.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:892; refs: ed98d1a16bc7438784b872b09452ae5b
- **44.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:896; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 34 times through 51.4s; refs: c0a57adbc4ba4abe8c9670294a0ed477, 3fa46ed1d27c4e4badf06987b609e9dd, ece08b6e4d9342868700ec15ad1f3088, +31 trace refs
- **44.80s | G2** Lifecycle success; obs=gga-1:blarglike:896; state="success"; refs: d9e7600b3bb448cfaa980c956fea1ac4
- **44.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:896; refs: d36315de69e047c187fc67a461610c44
- **44.81s | G2** Entity state changed: player moved; state="moved"; refs: d7bf0bf2bdfb4264accf5599c8265111
- **44.82s | G2** Entity state changed: resource moved; state="moved"; refs: 99182326d62843d9b7928f08be5672ea
- **44.82s | G2** Entity state changed: resource moved; state="moved"; refs: bef0e836c527474bae84ba8ea382d86c
- **44.82s | G2** Entity state changed: resource moved; state="moved"; refs: 6e36f05977ea4bc29af9fc5c5d22ddab
- **45.00s | G2** Lifecycle success; obs=gga-1:blarglike:900; state="success"; refs: cadb7a7e85864114a03b7a7dd654a187
- **45.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:900; refs: c7839ee176e24bfebe4fa365f25c83c0
- **45.20s | G2** Lifecycle success; obs=gga-1:blarglike:904; state="success"; refs: efbbeede8a554116bf726be1330835c1
- **45.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:904; refs: 4c114073a4644a73b7d41f2605bc86c6
- **45.40s | G2** Lifecycle success; obs=gga-1:blarglike:908; state="success"; refs: 2467d4a5f4a34d42872142085d87451a
- **45.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:908; refs: 72f3938155ed4e129b45a116237cd06b
- **45.41s | G2** Entity state changed: resource moved; state="moved"; refs: 30ff98102d894eba880c7f12755af686
- **45.41s | G2** Entity state changed: resource moved; state="moved"; refs: 8553ef634a0c472caf9cb927136bdd48
- **45.41s | G2** Entity state changed: resource moved; state="moved"; refs: d0d500972cdd42a6b0ba19cbbe2fcd72
- **45.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:912; expected_effect="produce the documented effect of ArrowRight"; repeated 8 times through 51.2s; refs: a2fed48b2bce4446ac487916b175597b, fcfe0d9ca9a048eab629e8128d19ac22, 71acb5f540bd4a07a80ae8e5cb3c5e22, +5 trace refs
- **45.60s | G2** Lifecycle success; obs=gga-1:blarglike:912; state="success"; refs: 124cea5cc13e40a581d91d304bcd3783
- **45.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:912; refs: f4615e53b35341878873dd36fe4f0eda
- **45.80s | G2** Lifecycle success; obs=gga-1:blarglike:916; state="success"; refs: 04cd394580e44e8ea683784e94f1232f
- **45.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:916; refs: acbfd7a58ca84bb9aad5c2e8210086e6
- **45.98s | G2** Entity state changed: resource moved; state="moved"; refs: b5f8f5af4b914fbc88390c17ac4a4d52
- **45.98s | G2** Entity state changed: resource moved; state="moved"; refs: 75d5f5f44c744746b3a8622e3a662cd9
- **45.98s | G2** Entity state changed: resource moved; state="moved"; refs: 9dcb8d3266ed49ac8abf2e6e4aea77c0
- **46.00s | G2** Lifecycle success; obs=gga-1:blarglike:920; state="success"; refs: 2413c8c012514e72a3f9cc8bb72c73b8
- **46.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:920; refs: ab4009ec98fa45169e7f1c4baf12bd4f
- **46.20s | G2** Lifecycle success; obs=gga-1:blarglike:924; state="success"; refs: 3b0640a826c341fc906d5d5d14b0936c
- **46.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:924; refs: 0bbba9505fc84ce788a28b7c49e89f2c
- **46.40s | G2** Lifecycle success; obs=gga-1:blarglike:928; state="success"; refs: ab2ae069c1404083af421e94f7e93f9c
- **46.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:928; refs: e9be7f23e74d4ca790de006103cedd9a
- **46.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:928; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: e72650631e044c66bd341b89afe3eaed
- **46.55s | G2** Entity state changed: player moved; state="moved"; refs: fb06a6e44a5144978b7e7a2e26f2c65b
- **46.55s | G2** Entity state changed: resource appeared; state="appeared"; refs: baaac568c8f84e6b893090c1146e24be
- **46.55s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3dc59a068cf54b33a75a98ef645af1cc
- **46.55s | G2** Entity state changed: resource missing; state="missing"; refs: f942c750564b432f91a6ce23a001ed38
- **46.55s | G2** Entity state changed: resource missing; state="missing"; refs: efbe377cc1934be2ae074e99fef9cef9
- **46.60s | G2** Lifecycle success; obs=gga-1:blarglike:932; state="success"; refs: c283d75f02344f2f93dabab4e0bdab5f
- **46.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:932; refs: b73de3535ce8496fa2c947d495855a00
- **46.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:932; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: a6b6dfa8b3444ce9b9387cea35f7ea02
- **46.80s | G2** Lifecycle success; obs=gga-1:blarglike:936; state="success"; refs: 8697af8f997843779ed5ed7e5cd98f79
- **46.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:936; refs: 884a924d7e1e48c6b2cd57902fffa422
- **47.00s | G2** Lifecycle success; obs=gga-1:blarglike:940; state="success"; refs: 94fb8c49733d42cf8825b21afce1a21f
- **47.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:940; refs: fb6f22874bd74a43aec160abc46e3b39
- **47.14s | G2** Entity state changed: player moved; state="moved"; refs: 6bea987ef6db4975a2d72b5dad943f92
- **47.20s | G2** Lifecycle success; obs=gga-1:blarglike:944; state="success"; refs: 4e2a304f27854037bd48e6857f62379a
- **47.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:944; refs: 08b88cb1537c4e27bd32dbf856ead9c0
- **47.40s | G2** Lifecycle success; obs=gga-1:blarglike:948; state="success"; refs: e9a348e24fbf4ddeab3d690c173a85e1
- **47.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:948; refs: 6b24cd0a58c04c48997c8c6898ac8ed3
- **47.41s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3bfe235995204db6bd75896d0e8952de
- **47.41s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1747ec1f766540c7a3f550b669f34504
- **47.41s | G2** Entity state changed: resource appeared; state="appeared"; refs: 46f3aafc606944f1bdc6e469bdf7b87b
- **47.41s | G2** Entity state changed: resource missing; state="missing"; refs: 00a4da32e6e84ff58b2b995df4a77eab
- **47.41s | G2** Entity state changed: resource missing; state="missing"; refs: b2044202443d49348e99a7ea9114aa11
- **47.41s | G2** Entity state changed: resource missing; state="missing"; refs: 89f831e7e2574df6890325f40c4bddf7
- **47.60s | G2** Lifecycle success; obs=gga-1:blarglike:952; state="success"; refs: 515dc87752314cb781a99c05d97c0143
- **47.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:952; refs: d308637c532a46e18d235ef2a00bab89
- **47.69s | G2** Entity state changed: player missing; state="missing"; refs: 3061cb6d7fb3454f95f005480ad37909
- **47.80s | G2** Lifecycle success; obs=gga-1:blarglike:956; state="success"; refs: aaec27976dff432e856c6c84822b457e
- **47.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:956; refs: b5fa8bd516ac4474ad41a2f6d5904cc4
- **48.00s | G2** Lifecycle success; obs=gga-1:blarglike:960; state="success"; refs: 52a7a6616a95457c9423447a99285b0b
- **48.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:960; refs: 6f8c023ecf5c4098b41f52aeda2751d2
- **48.20s | G2** Lifecycle success; obs=gga-1:blarglike:964; state="success"; refs: 217948ca43664b47b7bb263c1510cb7f
- **48.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:964; refs: 4fa331041b5d461a9c4e3e99e5c5202b
- **48.24s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 3356f0193de64ccca606b178f404dd3c
- **48.24s | G2** Entity state changed: resource moved; state="moved"; refs: 2264e5d601ab4695bd5d04951ba4c0cb
- **48.24s | G2** Entity state changed: resource moved; state="moved"; refs: 6281f53b63474f16bf374ae5f298d30c
- **48.24s | G2** Entity state changed: resource moved; state="moved"; refs: c4436c8de16745b7bfae05122c55164c
- **48.40s | G2** Lifecycle success; obs=gga-1:blarglike:968; state="success"; refs: 8edf12ab55a444999d145832ab02790c
- **48.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:968; refs: 8062eba2434343cf860b3cc258a9d6a6
- **48.52s | G2** Entity state changed: resource moved; state="moved"; refs: 8539563286584ffa96b738de0ebed123
- **48.52s | G2** Entity state changed: resource moved; state="moved"; refs: 005d800b6dfa4a3cb01a57d60020ed72
- **48.52s | G2** Entity state changed: resource moved; state="moved"; refs: a29458ebc835486c8b428a86538d9b2f
- **48.60s | G2** Lifecycle success; obs=gga-1:blarglike:972; state="success"; refs: 19a3e10bffdd44b6b6e126b6e32e0a28
- **48.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:972; refs: e5e0b1fcbeed44bf81f20c6e5e6198d1
- **48.80s | G2** Lifecycle success; obs=gga-1:blarglike:976; state="success"; refs: 3f17c813de0744199b5a24716cd1bf7e
- **48.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:976; refs: 3facad90dc684eef8280c6bd39b7f933
- **49.00s | G2** Lifecycle success; obs=gga-1:blarglike:980; state="success"; refs: f32e1edafe974839b4b3e2a2cdb74ca1
- **49.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:980; refs: c9bc745119234ad181810f69620afa70
- **49.08s | G2** Entity state changed: resource moved; state="moved"; refs: ede5f3d6d6ec429daf2522487515280d
- **49.08s | G2** Entity state changed: resource moved; state="moved"; refs: cc64a6125f954fa990604f95c5cb3cd8
- **49.08s | G2** Entity state changed: resource moved; state="moved"; refs: 0e13b31402cc4ab4a1e520ccffc6eebe
- **49.20s | G2** Lifecycle success; obs=gga-1:blarglike:984; state="success"; refs: edfaae28e960413ba916762e11b4a62d
- **49.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:984; refs: 0fd7e6402a6f445daaa8ec5c4820f01c
- **49.36s | G2** Entity state changed: player moved; state="moved"; refs: f19b6a5517a54c21a0ba6a787eb746b4
- **49.40s | G2** Lifecycle success; obs=gga-1:blarglike:988; state="success"; refs: cf28dddbcabe4de8ab76d564d78c88fa
- **49.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:988; refs: 954853910fbd43438268ccb75bb9e7c9
- **49.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:988; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 9e5b6fea315b4de6857255921098dd13
- **49.60s | G2** Lifecycle success; obs=gga-1:blarglike:992; state="success"; refs: a18a35f9a0984ecebedc0b56f89cf463
- **49.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:992; refs: 17a981107d1341e7b4913a2b49cef7b7
- **49.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:992; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 0065aa3cf9134cbf8a8d5c3615cf7fe4
- **49.80s | G2** Lifecycle success; obs=gga-1:blarglike:996; state="success"; refs: ee7e289978064d6fb52f0702165192b9
- **49.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:996; refs: f5cc5bc7f9994ccc995001d4d46759a7
- **49.90s | G2** Entity state changed: player moved; state="moved"; refs: 363212533070440288543c3bf87463af
- **49.90s | G2** Entity state changed: resource moved; state="moved"; refs: c64d5dde824749f5a42a21855011b2dc
- **49.90s | G2** Entity state changed: resource moved; state="moved"; refs: c086ccaae58e403ca8e367aeaa9f82bb
- **49.90s | G2** Entity state changed: resource moved; state="moved"; refs: cdbbbe246ba34a7987167f4b04cabb2e
- **50.00s | G2** Lifecycle success; obs=gga-1:blarglike:1000; state="success"; refs: deccdad304694c7197cadd0776535954
- **50.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1000; refs: 16286dbfb12445e78ea07eeb065833fa
- **50.20s | G2** Lifecycle success; obs=gga-1:blarglike:1004; state="success"; refs: 555ffa339015466b9a6a9daa13d541c7
- **50.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1004; refs: 0a66cf80f3914221975196c5e0668f10
- **50.40s | G2** Lifecycle success; obs=gga-1:blarglike:1008; state="success"; refs: c87607a9b802454e8fa786d3330b701f
- **50.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1008; refs: 1fc6646dbe124edcaf003c56ad92ff6e
- **50.60s | G2** Lifecycle success; obs=gga-1:blarglike:1012; state="success"; refs: f61ab8cd6eba4d299655e6be9cfdadd4
- **50.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1012; refs: 28e6616e6aac44b2960a42a80c0005f2
- **50.75s | G2** Entity state changed: player moved; state="moved"; refs: d0a2bcc9b9b745a8bdef77e929fba4e1
- **50.80s | G2** Lifecycle success; obs=gga-1:blarglike:1016; state="success"; refs: 266c7e55cbf14a30813f4a639edef6a9
- **50.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1016; refs: 770f172da0954f7083e2ffaf26f6d05b
- **51.00s | G2** Lifecycle success; obs=gga-1:blarglike:1020; state="success"; refs: 357db361118e4bbab1809930136c3b48
- **51.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1020; refs: dce87714b21f4b38ba8278297c94b1a1
- **51.20s | G2** Lifecycle success; obs=gga-1:blarglike:1024; state="success"; refs: 723a14ad7c624fbea91558665c985780
- **51.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1024; refs: ebfb699dd1694bf19a716b42756e3509
- **51.28s | G2** Entity state changed: player moved; state="moved"; refs: 9e98744508074de0a112b8f668a42d0c
- **51.40s | G2** Lifecycle success; obs=gga-1:blarglike:1028; state="success"; refs: a877dd6ab6a542dcb9f60beb94e33563
- **51.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1028; refs: 4cef7ed1e3ec4cf8ae5c313d30b6e9de
- **51.55s | G2** Entity state changed: resource moved; state="moved"; refs: b0798e3caefc479d905b1137392577ca
- **51.55s | G2** Entity state changed: resource moved; state="moved"; refs: 3740b716c1c44dc4884ae2ea0f85142d
- **51.55s | G2** Entity state changed: resource appeared; state="appeared"; refs: f181d4ea7c93416da0b148603d831746
- **51.55s | G2** Entity state changed: resource missing; state="missing"; refs: e5d81349e3084d4d8bfcfc1e509d7b23
- **51.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1032; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 53.0s; refs: f996728edfaf48a4a6b9fd7d447801d3, a59494e1f15a41a0be53454bb3db4841, a92768c70fc3423697ba86ce0d9c8ac4, +5 trace refs
- **51.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1032; expected_effect="produce the documented effect of ArrowRight"; refs: f8923e23887e48c7bfa454ab30f50265
- **51.60s | G2** Lifecycle success; obs=gga-1:blarglike:1032; state="success"; refs: 6a67bbe02fc249ab99caa078e0e4f809
- **51.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1032; refs: c4d49ca2f6ae43878ed5acf6bfcbe411
- **51.80s | G2** Lifecycle success; obs=gga-1:blarglike:1036; state="success"; refs: b616a3d4588142a59e7c871ec63d7bdf
- **51.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1036; refs: c50efd0a63424ece90ebec52a043c93e
- **52.00s | G2** Lifecycle success; obs=gga-1:blarglike:1040; state="success"; refs: 961b9fc66dda4f2f8f29b6df7b49a9d2
- **52.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1040; refs: 89cf759fad1542c8b8a487ced9b92564
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: 27518b3c506a4cca806c39e08e5fb933
- **52.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1044; refs: 39b1cbd88129438583a535f5a3daa640
- **52.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1048; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 53.2s; refs: 7cfd6d68f94345e5864917721657c0c8, 3a6fb6b669104b56a6fb3c0e09fc0255
- **52.40s | G2** Lifecycle success; obs=gga-1:blarglike:1048; state="success"; refs: 0b468d5b482441bf864ac6cafa6b385f
- **52.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1048; refs: bc5e15435f3e432289987288b142a104
- **52.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1048; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 3ea4116cce7741fc9fae4245a03051f5
- **52.60s | G2** Lifecycle success; obs=gga-1:blarglike:1052; state="success"; refs: 434ff6587aa94ab3809107ec650c34dd
- **52.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1052; refs: dcf940d426274548b09c44c7baca5cb7
- **52.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 896c4539388a4d07a0656c133b91fa4b
- **52.80s | G2** Lifecycle success; obs=gga-1:blarglike:1056; state="success"; refs: a24ca6bbfb4e4daba56066ea07dcf4d4
- **52.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1056; refs: 15cdd24a50f0431695763a3c48e5c94a
- **53.00s | G2** Lifecycle success; obs=gga-1:blarglike:1060; state="success"; refs: 47f12d377831485fa35b6aac270218aa
- **53.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1060; refs: d0d43063d03d460e88e193c47279864b
- **53.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1064; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 12 times through 55.4s; refs: 5a531e40218e4d7fa2eccc51aa29b0ce, 716b0735c4b44280b130758eb9ef4a70, 1a79606c095b45e58b027d13edc0c116, +9 trace refs
- **53.20s | G2** Lifecycle success; obs=gga-1:blarglike:1064; state="success"; refs: 6fda8c80bf66456ca88f0245ff8f5bd1
- **53.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1064; refs: 354ba74552d74a42804dec38919a91b2
- **53.40s | G2** Lifecycle success; obs=gga-1:blarglike:1068; state="success"; refs: f0824de16e4446bba734a8965755bee5
- **53.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1068; refs: 45d87fd43d90499c84dcd518390e8f9c
- **53.60s | G2** Lifecycle success; obs=gga-1:blarglike:1072; state="success"; refs: bbaeb9f04b074e4288447b9870f99477
- **53.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1072; refs: 455a76b1b0cf4d619ea6b02c8fad946d
- **53.80s | G2** Lifecycle success; obs=gga-1:blarglike:1076; state="success"; refs: 281c19dff6644f6bbd0b9ca20e5e7aee
- **53.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1076; refs: 81be391000d84005bdea9918f902a39c
- **54.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1080; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 55.6s; refs: 4eec32746eff4d0b8867d1776d1c5e0c, a0d808e116b54b12aaa76859bae8f712, 6bb5d855a9584c83a87e5319e7a42de9
- **54.00s | G2** Lifecycle success; obs=gga-1:blarglike:1080; state="success"; refs: a0ba23d41b344e588e7315448b37b8de
- **54.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1080; refs: d664af7d819e4cf5abb2de5643669f1b
- **54.20s | G2** Lifecycle success; obs=gga-1:blarglike:1084; state="success"; refs: 0b728b368a60436fa1511bdf1a7344be
- **54.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1084; refs: 7f954957d0a54eecb1e5ffd1f5345dd3
- **54.40s | G2** Lifecycle success; obs=gga-1:blarglike:1088; state="success"; refs: 796e3f0c7c784a459f31f51a17fde4c6
- **54.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1088; refs: 3cab1e4498b64fde8826e637597bbfc4
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; refs: d4f7bc5608334fdd8684936a305932ec
- **54.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1092; refs: 136458843c1546428f3b36540ad3b157
- **54.80s | G2** Lifecycle success; obs=gga-1:blarglike:1096; state="success"; refs: 893b06f094db43b68e5b7f26e960a10a
- **54.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1096; refs: 11da8a0c86ab43d58583e2cd745f095f
- **55.00s | G2** Lifecycle success; obs=gga-1:blarglike:1100; state="success"; refs: 34e0bbe8948c4838b09473fec0726399
- **55.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1100; refs: 9c3b9e2d8d6d46e9bf01df3061b56c83
- **55.20s | G2** Lifecycle success; obs=gga-1:blarglike:1104; state="success"; refs: e9f3faf7c262474abb8a382428b37ef9
- **55.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1104; refs: 9931c8764dbd4813a20b1e23633f5bc7
- **55.40s | G2** Lifecycle success; obs=gga-1:blarglike:1108; state="success"; refs: bd938f66c43c4d72854e363ebe76c2f2
- **55.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1108; refs: d91dabdde6874858a72d71543c075839
- **55.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 710c4b9c76b548f99a10fc709100da58
- **55.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1112; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 9 times through 57.2s; refs: 058405c16e584ad8911808f92e9a09ef, 683b60e996f04ca68aeb200373a37c8a, b0288db50f2c4267acc6f40525171036, +6 trace refs
- **55.60s | G2** Lifecycle success; obs=gga-1:blarglike:1112; state="success"; refs: 58882b355a0145a1bd2f9f6cc0114925
- **55.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1112; refs: ed340afd90c5464d8267778a58eded56
- **55.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1112; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: aa967d74530644f0adee0f01f0f5fdd1
- **55.80s | G2** Lifecycle success; obs=gga-1:blarglike:1116; state="success"; refs: cffa5e0acc034a3084a4cede67daa66a
- **55.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1116; refs: 7d68a4e05c694b269c6deac5faacd724
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; refs: 7e0d8e28a1f2430491f1bf4032ba20e6
- **56.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1120; refs: d9d0f74bdaaa400495cd0e3534224894
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: 9087aae30e6a49d18a6854c09cb6fd1f
- **56.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1124; refs: dc320f73f5424c11b36257df42cfce4a
- **56.40s | G2** Lifecycle success; obs=gga-1:blarglike:1128; state="success"; refs: 720493d018574807820ef7aaee82a2c3
- **56.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1128; refs: 13bbf5e7338b4244b724a7f74f0c8211
- **56.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1132; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 57.4s; refs: 379409bc97c34373a55499eb5e0ed321, ba7f478a516e41f7b6e2b5171ed3d068
- **56.60s | G2** Lifecycle success; obs=gga-1:blarglike:1132; state="success"; refs: 98bfdc538f3f4d08b6299a96ba4255f3
- **56.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1132; refs: 489a2b816789463caa93b6d2e2d85f18
- **56.80s | G2** Lifecycle success; obs=gga-1:blarglike:1136; state="success"; refs: ec13d2152d7f4f249636703a020cce22
- **56.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1136; refs: 28a888d589f447e4963eef7309457497
- **57.00s | G2** Lifecycle success; obs=gga-1:blarglike:1140; state="success"; refs: 8c2c325d058d46d283472fc7a2fc2872
- **57.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1140; refs: c04bf29e5f844faca4cf977c433b6888
- **57.20s | G2** Lifecycle success; obs=gga-1:blarglike:1144; state="success"; refs: b6b7dec9c32e44e0bacb76c305fbdc41
- **57.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1144; refs: 54a95209a826498e8c6868705ec49e5a
- **57.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1148; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 12 times through 59.6s; refs: cde542b9f29d468d9fa274b15536a685, dc992202c28f43cc9ad31728b3f7b11e, 6d95dd85b86a466eb224a76d6c4cd9b9, +9 trace refs
- **57.40s | G2** Lifecycle success; obs=gga-1:blarglike:1148; state="success"; refs: 7aa728a703f54093a82a5c750df60f7e
- **57.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1148; refs: 4d18c1bbc9044f06929fb61d3ff1a802
- **57.60s | G2** Lifecycle success; obs=gga-1:blarglike:1152; state="success"; refs: b0a4dee87abb4722838fcde1eb04954e
- **57.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1152; refs: 6fc5b9882e934929bd586599638490d5
- **57.80s | G2** Lifecycle success; obs=gga-1:blarglike:1156; state="success"; refs: b5c0e0d82b5c43dca4ac1af1f3ede172
- **57.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1156; refs: c9f72b8cd5f045e4b4bc2985b8d6c64b
- **58.00s | G2** Lifecycle success; obs=gga-1:blarglike:1160; state="success"; refs: 4722dca4588a45a8b5602fec4d69a4bd
- **58.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1160; refs: 0afeb892f7aa496bb3240513a9382533
- **58.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1164; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 59.8s; refs: a7371e938869437c8706cc609d92b9ac, a3b11ae352524124a937462ff87e5eda, 328b3d55bc4e403ead73c524218e5f36
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; refs: 93f76d456e3e45c196e02ff97f0c01d8
- **58.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1164; refs: 617b33bdaf46473e8b054699b14cb5f7
- **58.40s | G2** Lifecycle success; obs=gga-1:blarglike:1168; state="success"; refs: 5876d08627564aa089739ebb6348eefe
- **58.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1168; refs: 07e82301ad6a4c539fe65fe09f929469
- **58.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1168; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: cc627d7542e84d3aa887b1938b6f6ca6
- **58.60s | G2** Lifecycle success; obs=gga-1:blarglike:1172; state="success"; refs: 08be9a1ce1b440ffb80d8089bf3a479b
- **58.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1172; refs: 8e208cd6384f4bcfaabe4040b5868deb
- **58.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:9745, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1172; player_track_id="cpu-provisional:gga-1:blarglike:9745"; player_identity_confidence=0.39; entities=[]; refs: 5384ce24e79948f4ad48a16120a3ea2a
- **58.80s | G2** Lifecycle success; obs=gga-1:blarglike:1176; state="success"; refs: 9d60f539230d4ca7a23032a073b819d0
- **58.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1176; refs: e133dd545b4445a7acb692ec98fb5c48
- **59.00s | G2** Lifecycle success; obs=gga-1:blarglike:1180; state="success"; refs: a71a38de0ab84fe8a18160360f6f0f0a
- **59.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1180; refs: 6274fed5073e40839e790afe0cc90f06
- **59.20s | G2** Lifecycle success; obs=gga-1:blarglike:1184; state="success"; refs: 8f28218980f34c9a93e1b5934efbe9dc
- **59.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1184; refs: 2c514803772a4ee0a19b6c3c1b12215f
- **59.40s | G2** Lifecycle success; obs=gga-1:blarglike:1188; state="success"; refs: d12f8cb5594049c8b896921bc6243640
- **59.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1188; refs: 5f0236cc2bc04ce18dcc6b460b0c2587
- **59.60s | G2** Lifecycle success; obs=gga-1:blarglike:1192; state="success"; refs: 7573769bbc824f41ad52404493edc1de
- **59.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1192; refs: 5ab4eff0343343a3925b7066807c579b
- **59.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1196; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 242a26fe41714b649fadc5c62f39c70c
- **59.80s | G2** Lifecycle success; obs=gga-1:blarglike:1196; state="success"; refs: 35966a29b7794289b93959e96240422f
- **59.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1196; refs: baef6cdda5284f158dd975487c9ba23b
- **80.52s | G4** Inputs released during interruption; refs: 7ee4a211abe04a8eb6e35cbfabfe3537

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 11 | 0 | 9 | 0 | 2 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | inappropriate | ineffective | 0.79 | associated | `daa3252744004a74bd50962ecb263ba7` / `gga-1:blarglike:612` | The flower target is right of the player, while the linked post-action frame shows apparent upward displacement and no approach toward that target. | cpu.action_selection daa3252744004a74bd50962ecb263ba7, execution c8414c37135048d3b0ea35d440967bb8, observation gga-1:blarglike:612, observation gga-1:blarglike:616, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000612.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000616.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000612.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000616.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.75 | associated | `d69a50f3d0ca444ea85fc67c85601388` / `gga-1:blarglike:616` | The generic path behavior chose rightward input while visible battery pickups are below the player; the post-action frame shows no clear movement toward them. | cpu.action_selection d69a50f3d0ca444ea85fc67c85601388, execution 31f09703852349a9a69e25e96c335441, observation gga-1:blarglike:616, observation gga-1:blarglike:620, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000616.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000620.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000616.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000620.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.83 | associated | `3487b957e7ee40b0aee3015d4feafe99` / `gga-1:blarglike:636` | ArrowDown is opposite the direction of the visible upper-right battery pickup from the avatar. | behavior candidate action:semantic:behavior:follow_target:battery_pickup:gather_nutrients:entity:aec2091732:battery_pickup:1, CPU selection 3487b957e7ee40b0aee3015d4feafe99, selected lifecycle event a4314c692dcf47e8b68e9c3d91b51a99, execution fe75954abb574e05b83153015fef2649, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000636.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000640.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000636.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000640.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.78 | associated | `7a4413ab86704b32841ea7ada446bad7` / `gga-1:blarglike:672` | The flower target is above/right of the player; right-only input does not address the vertical separation, and the paired frames show apparent downward movement. | cpu.action_selection 7a4413ab86704b32841ea7ada446bad7, execution e60682fbc770418ab491a34ff2dbaef6, observation gga-1:blarglike:672, observation gga-1:blarglike:676, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000672.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000676.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000672.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000676.jpg |
| blarglike | cpu | appropriate | inconclusive | 0.56 | associated | `750e5af322704cba8da1fc59e6f08ddc` / `gga-1:blarglike:740` | The visible flower target is above the player and ArrowUp is directionally consistent; the paired scene transition prevents judging whether execution made useful progress. | cpu.action_selection 750e5af322704cba8da1fc59e6f08ddc, execution 3a4de26edb2149afa564f1ed9f050b69, observation gga-1:blarglike:740, observation gga-1:blarglike:744, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000740.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000744.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000740.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000744.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.81 | associated | `bc7c7d1ad5d448908d137519dd97aea5` / `gga-1:blarglike:788` | The target flower is above-left of the player, while ArrowRight points away from the visible target; battery falls from 6 to 5 with no shown objective gain. | cpu.action_selection bc7c7d1ad5d448908d137519dd97aea5, execution da3d636f11f348cabfa0b42105715764, observation gga-1:blarglike:788, observation gga-1:blarglike:792, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000788.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000792.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000788.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000792.jpg |
| blarglike | cpu | appropriate | ineffective | 0.77 | associated | `ed410d7167cc490f8a29080dbd16e105` / `gga-1:blarglike:160` | ArrowUp is a reasonable clearance direction given the nearby right-side wall, though the paired frames show little visible displacement. | cpu.action_selection ed410d7167cc490f8a29080dbd16e105, execution 8e6bced4982a43b7b3d0b012491e44ff, observation gga-1:blarglike:160, observation gga-1:blarglike:164, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg |
| blarglike | cpu | unclear | ineffective | 0.82 | associated | `a03914409bb645798cc7df8527221a5f` / `gga-1:blarglike:276` | The player appears to have completed the mission before this action, so the intended objective and whether further movement was appropriate are unclear. | cpu.action_selection a03914409bb645798cc7df8527221a5f, execution 0b576dda316245818988481ce31b93e0, observation gga-1:blarglike:276, observation gga-1:blarglike:280, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000276.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000280.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000276.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000280.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.83 | associated | `a5dced2876b64819b3bd958afabbfa73` / `gga-1:blarglike:48` | The level is sparse and open, and the player is not visibly blocked to the left; rightward motion is not shown to advance toward a visible goal. | cpu.action_selection a5dced2876b64819b3bd958afabbfa73, execution 280f1703ec4f4ee4afea5ec537581b2f, observation gga-1:blarglike:48, observation gga-1:blarglike:52, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000048.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000052.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000048.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000052.jpg |
| blarglike | cpu | unclear | ineffective | 0.79 | associated | `e9a7b22c78244205bcc848892c562695` / `gga-1:blarglike:600` | The left wall makes a leftward input unsuitable, but the screenshot evidence does not establish whether upward movement had a reachable objective. | cpu.action_selection e9a7b22c78244205bcc848892c562695, execution cdad800e9ec64f86af56a9bd87a2074d, observation gga-1:blarglike:600, observation gga-1:blarglike:604, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000600.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000604.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000600.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000604.jpg |
| blarglike | cpu | unclear | inconclusive | 0.47 | unresolved | `6be05920b8844a7e890de9923e869e92` / `gga-1:blarglike:640` | The supplied evidence contains the post-action frame only; without the pre-action frame, movement direction and state change cannot be assessed. | CPU selection 6be05920b8844a7e890de9923e869e92, available behavior candidates in event de4be89e1b114eefb0dfb07823951790, execution fac7a4f286e24063a31a8a92c1cc5aac, learning.action_trial 9740efd1394548a3bc31a640c496a54c, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000644.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000640.jpg, episodes/20261209_0758_r01_01_blarglike_blarglike/screenshots/frame-000000644.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 0, "failed": 1, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 4, "failed": 1, "incomplete": 1, "timed_out": 0}

Classification freshness: `retained_stale`; classification duration: `190.723s`; investigation duration this resume: `266.36s`; cumulative investigation duration: `658.477s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `6`; reused results: `0`; remaining budget: `1191.819s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| R-09 | complete | complete | 57.292 | 200.0 |  |
| GCA-ABTI-LOW-SCORE-01 | failed | failed | 116.477 | 200.0 | ValueError: updated_classification.roadmap_milestone 'V10.2' is unresolved or invalid |
| blarglike:reusable_behavior_effect_unverified | complete | complete | 92.59 | 200.0 |  |

Codex reported 3 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


