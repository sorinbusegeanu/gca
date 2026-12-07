# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: FAIL
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Benchmark configuration does not match the declared profile or its duration is invalid.
Value: `[{"actual": ["blarglike"], "expected": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "field": "games"}]`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 21.89592004287988, "source_observations_complete": true, "updates": 144}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `68b7dfa034064d6fa6b7a80c97446561` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6c29719083f0459684a4f305e57515e8` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6a3ebaa060c14960851aaf94934bad12` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d3841ec7d5b140af915be1df155055cd` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a5c226cff97a433b952542b1d55d0e93` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bc81307e0e7f48d69f937ecb85471236` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3e0149034f08489ba40db90fb0c2eaa4` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `02e40defce924bf9a45a70c00c34e5cf` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0bd4da4a7dba428fb8c9a0841ac9b3e4` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `38b31f05a77345b3bda70d4ed604c1ac` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0e9df15221184215a72ac86350b20308` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8a083dc42a2942a7a5d5eff8909f2df7` at `3.2s`.

### S-02 — Input-grounded player identity evidence: WARNING
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 0, "physical_input_events": 114, "spatial_updates": 144}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d03ba38a73da4d909563f356657a9e60` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4d9c2f55d7f341d29827ed1f55b6b527` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `45fb024e87384e65a71d74d3d653c72c` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3a2ace63150a49cebda0264b0e5fc6bf` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fe350f19281545978534d5d954f08757` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `450b963c1e1b4985a6b66030641d034a` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `987409585d714ece8091272fb34ed67c` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c12862594c5640a6b88ce7444ec897e5` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `539b1982f7064ca9a28aa98e28391c37` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a37d75b96d9b4a0cab261d25e0fc4292` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6e1a327cb901432eae672e5abb2b826a` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2dd68c1950324d6d87c0757f7a3a9977` at `8.4s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": ["blarglike"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 1, "expected": 1, "missing": [], "run_id": "20261206_2300_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": [], "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "invalid_current_configuration", "compatible": false, "reference": "V8.8.9"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V8.8.9"}]`

### T-01 — Trace schema integrity: FAIL
Expected: Trace events are valid JSON objects with required fields.
Observed: Malformed JSONL lines or events missing required trace fields were found.
Value: `{"event_count": 1925, "malformed_lines": ["artifact read: /home/zodrak/gca/data/experiments/V10.2/20261206_2300/episodes/20261206_2300_r01_01_blarglike_blarglike/trace_metrics.json: ArtifactReadError: missing artifact: /home/zodrak/gca/data/experiments/V10.2/20261206_2300/episodes/20261206_2300_r01_01_blarglike_blarglike/trace_metrics.json"]}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: INSUFFICIENT_EVIDENCE
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer metrics were not recorded.
Value: `[]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 147, "mean_s": 0.077683, "p95_s": 0.0851, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 146, "mean_s": 0.015685806488650148, "p95_s": 0.021364752028603107, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 147, "mean_s": 0.11359, "p95_s": 0.1257, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: INSUFFICIENT_EVIDENCE
Expected: Model inference and response parsing complete successfully.
Observed: No inference lifecycle evidence.
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0}`

### T-04 — Tactical recommendation age and processing stages: INSUFFICIENT_EVIDENCE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is unavailable s; successful requests 0/0; stage samples 0.
Value: `{"recommendation_age_s": {}, "stage_latency_s": {}, "submitted": 0, "successful": 0}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 80, "selected": 0, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "gga-1:blarglike", "expected": "response or inference terminal", "id": "b489de5ab8be4f59be4b2baa55895b69"}], "proposals": 0, "requests": 4, "responses": 3, "unmatched": 1}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cf6bc4c20ba74b17b4ca5d01c60faaa5` at `29.2s`.

### R-08 — Input ownership and cleanup: WARNING
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Inputs remained held after verified cleanup.
Value: `{"held_at_end": {"gga-1:blarglike": ["ArrowDown", "ArrowLeft", "ArrowRight", "ArrowUp", "mouse:left", "r"]}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: PASS
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"blarglike": {"decision_count": 146, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"blarglike": {"completed_actions": 24, "completed_without_physical_dispatch": 0, "cpu_opportunities": 146, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 99, "effective_actions": 99, "physical_inputs": 114, "selected_decisions": 146}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 24, "started": 25}, "terminal_executions": 24}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 9.255439, "p95_s": 18.218664}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 28.68164553702809}}`

### E-01 — Lifecycle uncertainty: INSUFFICIENT_EVIDENCE
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{}`

### E-02 — Recovery exhaustion: INSUFFICIENT_EVIDENCE
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 28.68164553702809}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261206_2300_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "gga-1:blarglike": {"actionable_guidance_delay_s": 28.42216317204293, "first_observation_id": "gga-1:blarglike:8", "objective_request_delay_s": 10.09793194802478, "provisional_before_first_decision": true, "validated_objective_delay_s": 28.42144238797482}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ed8bbfdf6a3f4f2aafcb4527920c703b` at `Nones`.
Evidence: `episodes/20261206_2300_r01_01_blarglike_blarglike/trace.jsonl` event `None` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 41, "association_rate": 0.0, "associations": [{"episode_id": "gga-1:blarglike", "guidance_event_id": "4cc1ff1d642347c8a4f18c61b69c48b7", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "4ea51fe832a041948ea57cd741ef64b3", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "37055e8adb6f4a00a064a611fda083f7", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "beb4b9dba50740aebcb847b30bd1cbda", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "891f29d3f19447e09a7cea061d2134ed", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "c6e426e5ce0f44e28f8c6661286fba84", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "2c9991d944db4d19abf6b29ba499f2ba", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "79cf3f9e2ad24242b46759592bbd7c50", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "a1a901eb18494b229bb9b358d93c3279", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "5aeac7037a4b41ceae7dbca7a90ebafb", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "b73cf864945342fb921252b554fc3f87", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "d20bf790078d4a15826fec888e731c15", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "59f8cd6fad59414e9e38732577441732", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "3789253481e24d99ac0ed09db1a58af1", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "338a20d93d9f40269b57f13483d41e00", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "48346f97dad24449ada1dab453bf07d5", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "11e413f028aa48a1b880a7ef2f87963d", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "e6ae2900de574d84af7984ff9547f66c", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "d1ad6197f259493792fc50e39e337fe0", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "ac9c32fba16e4be0a2f00e7dbacefdcd", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "a18e217624e747b3bed1b2a3a0599438", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "7b06f24866974ddd94d86f7d802e7366", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "f5d980faec3a4b89abb70925f011e5ff", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "953116efac7148eca400157adfa0b855", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "079f832afc1645e19df0ec69f03a3b37", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "46ddb3586b084106a494960d806fa9f6", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "49e869b16f784b718c4481cd6647db70", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "e527ad093b0d423d8c05903e28208c9d", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "22d8bc04baa345a0b6525c6fba6f3098", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "a122778baa4a49d79a155213978c7a0a", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "5c51d43c9b0e471dafcdac9bb1f1b8a8", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}, {"episode_id": "gga-1:blarglike", "guidance_event_id": "f1722fb7d45d4d019e6ea4358337fd3d", "guidance_request_id": "77c0cb0efe764850a70b148c58d0ffaf", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4cc1ff1d642347c8a4f18c61b69c48b7` at `21.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4ea51fe832a041948ea57cd741ef64b3` at `22.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `37055e8adb6f4a00a064a611fda083f7` at `22.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `beb4b9dba50740aebcb847b30bd1cbda` at `22.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `891f29d3f19447e09a7cea061d2134ed` at `22.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c6e426e5ce0f44e28f8c6661286fba84` at `22.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2c9991d944db4d19abf6b29ba499f2ba` at `23.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `79cf3f9e2ad24242b46759592bbd7c50` at `23.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a1a901eb18494b229bb9b358d93c3279` at `23.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5aeac7037a4b41ceae7dbca7a90ebafb` at `23.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b73cf864945342fb921252b554fc3f87` at `23.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d20bf790078d4a15826fec888e731c15` at `24.0s`.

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
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 31}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 109, "malformed": 0, "scene_transitions": 0, "trial_events": 109}`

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
| F6-05 | Macro completion and interruption consistency | Partial | R-07 | WARNING |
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
| F7-06 | Exclusive execution ownership | Partial | R-08 | WARNING |
| F7-07 | Intended versus dispatched input consistency | Not applicable | F7-07 | NOT_APPLICABLE |
| F7-08 | Execution completion and cancellation | Partial | R-07 | WARNING |
| F7-09 | Key and mouse release correctness | Partial | R-08 | WARNING |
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
| M-01 | Model request and response completeness | Partial | R-07 | WARNING |
| M-02 | Response contract and schema validity | Missing evidence | R-06 | INSUFFICIENT_EVIDENCE |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Missing evidence | R-06 | INSUFFICIENT_EVIDENCE |
| M-05 | Inference latency and latency outliers | Covered | M-05 | PASS |
| M-06 | Context budget utilization | Unimplemented | — | — |
| M-07 | Redundant prompts, screenshots and history | Unimplemented | — | — |
| M-08 | Useful proposal generation relative to inference workload | Unimplemented | — | — |
| T-01 | Trace schema and required fields | Covered | T-01 | FAIL |
| T-02 | Event ID uniqueness | Covered | T-02 | PASS |
| T-03 | Event sequence integrity | Covered | T-02 | PASS |
| T-04 | Timestamp consistency | Unimplemented | — | — |
| T-05 | Correlation ID and reference integrity | Unimplemented | — | — |
| T-06 | Request, proposal and execution lifecycle reconciliation | Covered | R-07 | WARNING |
| T-07 | Trace drops, persistence errors and completeness | Missing evidence | T-03 | INSUFFICIENT_EVIDENCE |
| T-08 | Consistency between traces and reported aggregate metrics | Partial | R-12 | FAIL |
| B-01 | Benchmark configuration matches declared protocol | Covered | B-01 | FAIL |
| B-02 | Game and episode coverage | Covered | B-02 | PASS |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | FAIL |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


