# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.9", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": ["cavebots"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": ["cavebots"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 1, "expected": 1, "missing": [], "run_id": "F08-20261205-dynamic-candidates-r2_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.09666666666666666, "errors": [], "expected_aggregate": 0.09666666666666666, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.8.9"}, {"classification": "historical_context", "compatible": false, "reference": "experiments"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 2974, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 12358315, "dropped": 0, "dropped_essential": 0, "events": 2973, "flush_complete": true, "flush_duration_s": 0.00015597400488331914, "instrumentation_overhead_s": 0.24315019376808777, "producer_overhead_s": 0.0067711774609051645, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 36, "saturation": 0, "serialization_s": 0.1488588810316287, "total_instrumentation_overhead_s": 0.24992137122899294, "trace_bytes": 12358315, "write_errors": 0, "writer_busy_s": 0.3393777376622893, "writer_terminated": true, "written": 2973}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.052243371237458196, "p95_s": 0.074337, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.010268030100334448, "p95_s": 0.017536, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 101, "mean_s": 0.26611215246571596, "p95_s": 0.2866179762640968, "threshold_s": 2.0}`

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
Value: `{"failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "488e44d634f0438aa7da1d89a016aeed"}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "161484afc2dc4cba92163179bb48aefa"}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "de6ee92a8c4e49c0b32948d82c49796d"}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "0624c1857715482b86b530dca89d1316"}], "proposals": 5, "requests": 6, "responses": 6, "unmatched": 4}`
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `b6d7f8a9487c4b56abc1cdab29567e7f` at `61.599788065999746s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `dc9e3f17d6c0420aad1f2a7680171937` at `61.599802111973986s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `3f2e0081aedb4cd39fdae2cb2f139408` at `61.59981592796976s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `625b36ee34b44391ae25bd751f563552` at `61.59985752700595s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "owner_conflicts": 0, "release_failures": 0}`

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
Value: `{"cavebots": {"decision_count": 299, "lifecycle_samples": 299, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"cavebots": {"completed_actions": 99, "completed_without_physical_dispatch": 0, "cpu_opportunities": 291, "cpu_suppressed_by_lifecycle": 1, "dispatched_actions": 99, "effective_actions": 99, "physical_inputs": 218, "selected_decisions": 291}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.019801980198019802, "execution_states": {"cancelled": 2, "completed": 99}, "terminal_executions": 101}`
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `90608431be184081a68f0dd6f4ad8673` at `47.01618062698981s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `5f5365d6abf94167b4e7559e753cb71f` at `61.59902753500501s`.

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 299 of 299 eligible samples. 0 violated the rule.
Value: `{"eligible": 299, "verified": 299}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 1 of 1 eligible samples. 0 violated the rule.
Value: `{"eligible": 1, "verified": 1}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 86 of 86 eligible samples. 0 violated the rule.
Value: `{"eligible": 86, "verified": 86}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 2}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 5, "games": {"cavebots": {"count": 5, "median_s": 5.903826, "p95_s": 18.763375}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": [], "inspected": 100, "intentionally_evicted": 82, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"cavebots": {"fraction": 0.02348669540282921, "lifecycle_s": 59.5997, "observed_s": 1.3998}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.5997, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 10, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"F08-20261205-dynamic-candidates-r2_r01_cavebots": {"actionable_guidance_delay_s": 45.206891160982195, "first_observation_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots:0", "objective_request_delay_s": null, "provisional_before_first_decision": true, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `61c26b3727be40fc9b56c03c3ca04bad` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 73, "association_rate": 0.0, "associations": [{"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "13bcd85f52bd4c0ca21af4e9bc5da628", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "b11578be14264e4b8588d93cf63279c0", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "6b158c757c7f43e5abce437305483919", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "86c3c2652fdf40309d7a61b78563d223", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "f84c1b7b6d9f436482db9da81b8c227a", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "441331b801854ba98895206a0557aa28", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "0f36867ff68b48f5b9bc82a61619fa5c", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "7f839bb919b344a09394abf69037bbd6", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "628d45b5a4ca47e390dedd7e076cab9c", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "d348adce2e0e4aaba77bbca939b2e830", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "adc5ae1df9da4db18c34a0469f2dd17a", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "6d88c831a5154b60b4ae8c2326731c29", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "3ae1e230b60c4383b9583382d6b904c6", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "3291cfcbb7ec4166b4309255f464d2dd", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "a6e92d13372d47d19dea3e3fbac52c0c", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "ada3e78e64fc42c489e26476e344294e", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "ce96502fce424769a1c4f802f6486103", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "7c2cc6324c8849f99cff450fc49b6fb7", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "cee54ef77f114dc5bcc2e856415c788c", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "e635e684ed3f4dd1b3e8a8334e1db18a", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "4268813b829740e68395f29a14130087", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "282c32809778403db11843960a91815d", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "868a665cedd74b29a1efc230c2e834a0", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "9788e92705e84e30a64533809f989a3c", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "b5121b4a76f4431baab7c463c40768bc", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "33511f969cec4d738f456e3451ecae0b", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "af1810f1225c489d926ee6db4b649584", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "dae6739c1e1d4b5a868e2b4a3be0ded3", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "9c7ef9673afd4a53a7d16dcaaa162273", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "61e3d407170f4ae5bc6f178828326c59", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "ffa96d6e008a49ed9e222aaa6bbef4ba", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}, {"episode_id": "F08-20261205-dynamic-candidates-r2_r01_cavebots", "guidance_event_id": "a29d17b6cb93496a926af505c35bb938", "guidance_request_id": "deae80b994ec4238967207e5222c4dd3", "objective_progress_events": []}], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `13bcd85f52bd4c0ca21af4e9bc5da628` at `45.401487082010135s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `b11578be14264e4b8588d93cf63279c0` at `45.60231339500751s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `6b158c757c7f43e5abce437305483919` at `45.80105501500657s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `86c3c2652fdf40309d7a61b78563d223` at `46.00062375102425s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `f84c1b7b6d9f436482db9da81b8c227a` at `46.20102837000741s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `441331b801854ba98895206a0557aa28` at `46.40052189398557s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `0f36867ff68b48f5b9bc82a61619fa5c` at `46.601051078003366s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `7f839bb919b344a09394abf69037bbd6` at `46.80064231599681s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `628d45b5a4ca47e390dedd7e076cab9c` at `47.00112406897824s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `d348adce2e0e4aaba77bbca939b2e830` at `47.201051228970755s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `adc5ae1df9da4db18c34a0469f2dd17a` at `47.40061331097968s`.
Evidence: `episodes/F08-20261205-dynamic-candidates-r2_r01_cavebots/trace.jsonl` event `6d88c831a5154b60b4ae8c2326731c29` at `47.600500265019946s`.

### V82-01 — Indicator discovery and objective association: NOT_APPLICABLE
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Objective reward capability is disabled for this run.

### V82-02 — Indicator measurement integrity: NOT_APPLICABLE
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Objective reward capability is disabled for this run.

### V82-03 — Indicator temporal consistency: NOT_APPLICABLE
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Objective reward capability is disabled for this run.

### V82-04 — Objective reward semantics: NOT_APPLICABLE
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Objective reward capability is disabled for this run.

### V82-05 — Reward attribution: NOT_APPLICABLE
Expected: Attributed outcomes reference eligible physical executions.
Observed: Objective reward capability is disabled for this run.

### V82-06 — Objective reward learning influence: NOT_APPLICABLE
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: Objective reward capability is disabled for this run.

### V82-07 — Objective reward duplicate prevention: NOT_APPLICABLE
Expected: Each reward event produces at most one learning update.
Observed: Objective reward capability is disabled for this run.

### V82-08 — Evaluator isolation: NOT_APPLICABLE
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Objective reward capability is disabled for this run.

### V82-09 — Objective extraction runtime budget: NOT_APPLICABLE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Objective reward capability is disabled for this run.

### V82-10 — Offline reward/progress alignment: NOT_APPLICABLE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Objective reward capability is disabled for this run.

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 156, "malformed": 0, "scene_transitions": 1, "trial_events": 155}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Not applicable | F1-01 | NOT_APPLICABLE |
| F1-02 | Objective updates preserve provenance | Unimplemented | — | — |
| F1-03 | Objective consistency across strategy updates | Unimplemented | — | — |
| F1-04 | Intermediate objectives have observable completion criteria | Unimplemented | — | — |
| F1-05 | Objective changes have supporting evidence | Unimplemented | — | — |
| F1-06 | Completed or obsolete objectives are retired appropriately | Unimplemented | — | — |
| F2-01 | Screenshot availability and integrity | Covered | F2-01 | PASS |
| F2-02 | Screenshot freshness at decision time | Partial | F2-02 | PASS |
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
| F5-03 | Strategic proposal freshness | Partial | F5-03 | PASS |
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
| F6-04 | Macro activation and rejection reasons | Partial | F6-04 | PASS |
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
| F7-06 | Exclusive execution ownership | Partial | R-08 | PASS |
| F7-07 | Intended versus dispatched input consistency | Partial | F7-07 | PASS |
| F7-08 | Execution completion and cancellation | Partial | R-07 | WARNING |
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
| M-01 | Model request and response completeness | Partial | R-07 | WARNING |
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
| T-06 | Request, proposal and execution lifecycle reconciliation | Covered | R-07 | WARNING |
| T-07 | Trace drops, persistence errors and completeness | Partial | T-03 | PASS |
| T-08 | Consistency between traces and reported aggregate metrics | Partial | R-12 | PASS |
| B-01 | Benchmark configuration matches declared protocol | Covered | B-01 | PASS |
| B-02 | Game and episode coverage | Covered | B-02 | PASS |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


