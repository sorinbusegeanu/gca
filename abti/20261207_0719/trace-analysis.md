# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: FAIL
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Benchmark configuration does not match the declared profile or its duration is invalid.
Value: `[{"actual": ["off_line"], "expected": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "field": "games"}]`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 15.805580012965947, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `64386b4cd74d49ceae82f4a8e9ef7dd2` at `0.4s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `ba601015ddac4501b68cef724f1b0dd3` at `0.6s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `a82fce0e38474ef399b6c8c9970a2903` at `0.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `70d0ecac7f8f49408df3a01b651a4905` at `1.0s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `904f60106c5d42ef9b6795476e98f48a` at `1.2s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `3a8de37a681d4d13b224b994f64c2b44` at `1.4s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `582dca3b037e43e1be80c5d2b29dfcb5` at `1.6s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `35baf48a16f54e89aecb779be21fd1fa` at `1.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `69d38b1ddfb44268a078e75123e091d8` at `2.0s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `6e75e7e636994e299788420dabcb8fef` at `2.2s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `5b40a120de884d38a1288c58dbf2f8c2` at `2.4s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `71b2dfe988e443aba2cb1b8c6fa7b51f` at `2.6s`.

### S-02 — Input-grounded player identity evidence: PASS
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 3, "physical_input_events": 287, "spatial_updates": 297}`
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `6e75e7e636994e299788420dabcb8fef` at `2.2s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `62d51b58819740fabcead5ed709ea5e9` at `14.0s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `2723b945f78e44009dbe145412ca2c7a` at `14.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": ["off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 1, "expected": 1, "missing": [], "run_id": "20261207_0719_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.058898847631242, "errors": [], "expected_aggregate": 0.058898847631242, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "invalid_current_configuration", "compatible": false, "reference": "V9-score-validation"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "experiments"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4112, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: INSUFFICIENT_EVIDENCE
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer metrics were not recorded.
Value: `[]`

### T-06 — Required trace artifact availability: FAIL
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Required trace artifacts are missing; see exact paths in observed evidence.
Value: `{"errors": ["/home/zodrak/gca/data/experiments/V10.2/20261207_0719/episodes/20261207_0719_r01_01_off_line_off_line/trace_metrics.json: ArtifactReadError: missing artifact: /home/zodrak/gca/data/experiments/V10.2/20261207_0719/episodes/20261207_0719_r01_01_off_line_off_line/trace_metrics.json"], "missing": ["/home/zodrak/gca/data/experiments/V10.2/20261207_0719/episodes/20261207_0719_r01_01_off_line_off_line/trace_metrics.json: ArtifactReadError: missing artifact: /home/zodrak/gca/data/experiments/V10.2/20261207_0719/episodes/20261207_0719_r01_01_off_line_off_line/trace_metrics.json"]}`
Evidence: `None` event `None` at `Nones`.

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.049582, "p95_s": 0.052, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.00817340720837917, "p95_s": 0.01302660396322608, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.062687, "p95_s": 0.069, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 3, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 4}`

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.8073142579523847 s; successful requests 138/138; stage samples 550.
Value: `{"recommendation_age_s": {"count": 136, "mean": 0.6395628241456613, "p95": 0.8073142579523847}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 136, "mean": 0.6395628241456613, "p95": 0.8073142579523847}, "inference_s": {"count": 138, "mean": 0.42498902311469294, "p95": 0.4735813000006601}, "preprocessing_s": {"count": 138, "mean": 0.008935009515287516, "p95": 0.014122190012130886}, "queue_s": {"count": 138, "mean": 0.10149026402876293, "p95": 0.19324299902655184}}, "submitted": 138, "successful": 138}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 34, "cpu_agreement": 0, "dispatched": 71, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 136, "selected": 36, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": [], "proposals": 0, "requests": 4, "responses": 4, "unmatched": 0}`

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "official_executor_teardown": [{"episode_id": "gga-1:off_line", "evidence": "complete official episode result; GGA /stop releases inputs and closes browser context", "game_id": "off_line", "held_before_stop": ["ArrowDown", "ArrowLeft", "ArrowRight", "ArrowUp", "Space", "mouse:left"]}], "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: PASS
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"off_line": {"decision_count": 298, "lifecycle_samples": 298, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": [], "off_line": {"completed_actions": 260, "completed_programs": 28, "completed_without_physical_dispatch": 0, "cpu_opportunities": 297, "cpu_suppressed_by_lifecycle": 6, "dispatched_actions": 269, "effective_actions": 266, "physical_inputs": 287, "selected_action_decisions": 270, "selected_decisions": 298}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 28, "started": 32}, "terminal_executions": 28}`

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
Value: `{"deadline_comparisons": 3, "games": {"off_line": {"count": 3, "median_s": 5.3869, "p95_s": 21.799541}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:off_line": 32.21453608199954}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: off_line: uncertain/unknown 58.200/59.400s=0.980 > 0.500 (uncertainty branch)
Value: `{"off_line": {"fraction": 0.9797979797979798, "lifecycle_s": 59.4, "observed_s": 58.199999999999996}}`
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"off_line": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:off_line": 32.21453608199954}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261207_0719_r01_01_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "gga-1:off_line": {"actionable_guidance_delay_s": 32.01413067302201, "first_observation_id": "gga-1:off_line:8", "objective_request_delay_s": 10.029450679023284, "provisional_before_first_decision": true, "validated_objective_delay_s": 32.01355200796388}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `4783cf3097ec4e2cb3ee0044b3a4ceed` at `Nones`.
Evidence: `episodes/20261207_0719_r01_01_off_line_off_line/trace.jsonl` event `None` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 138, "association_rate": 0.0, "associations": [{"episode_id": "gga-1:off_line", "guidance_event_id": "bf71ade6f06a4b0a951cd050f1f371b9", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "1df69dfbaf03487280f32ab8c794f601", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "d4103298198d49f698a4f3ca431821d9", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "8d2c43bf37874c3680e2f746f846381f", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "93dfb432b249416da2e1547b16cf3e5f", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "7d192420783c487386e47f4ee788351c", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "1605e0f4073146b8a8967f516bb8f102", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "d7c3b8b08d7d462d9b43e0ed9d4f8178", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "13c61a8832f14b759e77389c0c7d7519", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "3d15d5df2b0045e6a30fbf9f7586b0c0", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "8f16e3bf8a424b6a8969e37d383b341d", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "47657bbb46504f7dab856df5c565a5e9", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "7826df236c114368bd4f48a08393be20", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "0f179cb3be924826955597f65d6ff74e", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "8941fed684624d9c9875aa5367868ea4", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "d0767fe71256443b8fe2b02222683144", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "5d012a3202f44d81b0fd4657f6aefbf3", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "f831d13f141d4e88a599d2989f44db1a", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "d94ef5b401664af4ba23b1b33e0aa5ac", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "e5665516dd984fd6a8c187a1442b4236", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "02214c52eb774b87b48a8111b4000bab", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "9f6a7ccf0d104a7d817fa34f6ff934c5", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "ec0eea15337d41c7a4ae50d291237c30", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "42846adb95954fc0baa0c1c2733384c8", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "495e58e7b1e24a6a85d44814be73aed6", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "d97f1dc3efe74f0e9c25ad6660b1c99f", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "e6fc504976a440b7a3943cd46baba168", "guidance_request_id": "4e3b9394802b443da6e30271d4935fc4", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "fd555ca8e48448e394445a88d32024cd", "guidance_request_id": "865588850184401e95448d925671d5fc", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "ab783099dd934153954874b75df3d61d", "guidance_request_id": "865588850184401e95448d925671d5fc", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "a075979d28de47d2a9208b0e45c0a105", "guidance_request_id": "865588850184401e95448d925671d5fc", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "86605a38e290455db4200a714cf7acf1", "guidance_request_id": "865588850184401e95448d925671d5fc", "objective_progress_events": []}, {"episode_id": "gga-1:off_line", "guidance_event_id": "5333cc6cbf7e4db4a65c050c32f67b61", "guidance_request_id": "865588850184401e95448d925671d5fc", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `bf71ade6f06a4b0a951cd050f1f371b9` at `32.4s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `1df69dfbaf03487280f32ab8c794f601` at `32.6s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `d4103298198d49f698a4f3ca431821d9` at `32.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `8d2c43bf37874c3680e2f746f846381f` at `33.0s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `93dfb432b249416da2e1547b16cf3e5f` at `33.2s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `7d192420783c487386e47f4ee788351c` at `33.4s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `1605e0f4073146b8a8967f516bb8f102` at `33.6s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `d7c3b8b08d7d462d9b43e0ed9d4f8178` at `33.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `13c61a8832f14b759e77389c0c7d7519` at `34.0s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `3d15d5df2b0045e6a30fbf9f7586b0c0` at `34.2s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `8f16e3bf8a424b6a8969e37d383b341d` at `34.4s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `47657bbb46504f7dab856df5c565a5e9` at `34.6s`.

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
Value: `{"aligned": [], "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 0, "pairs": 0, "reward_events": 0, "score_samples": 61, "uncertain_measurements": 0}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 277, "malformed": 0, "scene_transitions": 0, "trial_events": 277}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Covered | F1-01 | PASS |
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
| M-02 | Response contract and schema validity | Partial | R-06 | PASS |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Partial | R-06 | PASS |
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
| T-07 | Trace drops, persistence errors and completeness | Missing evidence | T-03 | INSUFFICIENT_EVIDENCE |
| T-08 | Consistency between traces and reported aggregate metrics | Partial | R-12 | PASS |
| B-01 | Benchmark configuration matches declared protocol | Covered | B-01 | FAIL |
| B-02 | Game and episode coverage | Covered | B-02 | PASS |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | FAIL |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


