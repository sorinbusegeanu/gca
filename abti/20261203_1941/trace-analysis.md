# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V8.8.3", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "20261203_1941_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.12738958689002702, "errors": [], "expected_aggregate": 0.12738958689002702, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "incomplete_reference", "compatible": false, "reference": "V8.8.3"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 72946, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"bytes_written": 34065444, "dropped": 0, "dropped_essential": 0, "events": 17616, "flush_complete": true, "flush_duration_s": 8.417799836024642e-05, "instrumentation_overhead_s": 1.0901833244715817, "producer_overhead_s": 0.04923215281451121, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 128, "saturation": 0, "serialization_s": 0.6128271657507867, "total_instrumentation_overhead_s": 1.139415477286093, "trace_bytes": 34065444, "write_errors": 0, "writer_busy_s": 1.8963774738949724, "writer_terminated": true, "written": 17616}, {"bytes_written": 26831618, "dropped": 0, "dropped_essential": 0, "events": 15095, "flush_complete": true, "flush_duration_s": 5.776900798082352e-05, "instrumentation_overhead_s": 0.7728628093900625, "producer_overhead_s": 0.04228668540599756, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 102, "saturation": 0, "serialization_s": 0.47583005123306066, "total_instrumentation_overhead_s": 0.81514949479606, "trace_bytes": 26831618, "write_errors": 0, "writer_busy_s": 1.280759662593482, "writer_terminated": true, "written": 15095}, {"bytes_written": 37345357, "dropped": 0, "dropped_essential": 0, "events": 20788, "flush_complete": true, "flush_duration_s": 7.777698920108378e-05, "instrumentation_overhead_s": 1.1037196782708634, "producer_overhead_s": 0.0516752713592723, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 82, "saturation": 0, "serialization_s": 0.6012474559247494, "total_instrumentation_overhead_s": 1.1553949496301357, "trace_bytes": 37345357, "write_errors": 0, "writer_busy_s": 1.8777682016370818, "writer_terminated": true, "written": 20788}, {"bytes_written": 32852216, "dropped": 0, "dropped_essential": 0, "events": 19443, "flush_complete": true, "flush_duration_s": 0.000308860995573923, "instrumentation_overhead_s": 0.8373863917950075, "producer_overhead_s": 0.03580487103317864, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 171, "saturation": 0, "serialization_s": 0.41569153653108515, "total_instrumentation_overhead_s": 0.8731912628281862, "trace_bytes": 32852216, "write_errors": 0, "writer_busy_s": 1.210602217062842, "writer_terminated": true, "written": 19443}]`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.05553755803869246, "p95_s": 0.105471, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5996, "mean_s": 0.010962366244162776, "p95_s": 0.013278, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5377, "mean_s": 0.2687844785571975, "p95_s": 0.32466190709965304, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attribution": [], "count": 0}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 15}`
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `7b82ef3492de48c2b5495caa62ffba42` at `300.7247340029862s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `bf0e3831c6644fc89e7400c031cabfcf` at `300.7249604879762s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `cf106398c1d44941893d48b64a50193b` at `300.7250309109804s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `9c1c1860c89c4b8d92104392d4c12104` at `300.7252389319765s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `ccda587abedf46c9a6bfdff45cc40883` at `300.7253059169743s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `be7f452c6975477ab00066c1e64822bf` at `300.7253857869946s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `8dc2ebab718746328f115ff024a86584` at `300.7254607579962s`.
Evidence: `episodes/20261203_1941_r01_cavebots/trace.jsonl` event `a3ae09c18ec543c8949f1d6a0159a097` at `301.68304795000586s`.
Evidence: `episodes/20261203_1941_r01_cavebots/trace.jsonl` event `d42f1cde9f5142c69cc827ad9ff9e1b3` at `301.68313621601555s`.
Evidence: `episodes/20261203_1941_r01_cavebots/trace.jsonl` event `384791f2e43744ddbc47cb40fa1d5c64` at `301.6832388789917s`.
Evidence: `episodes/20261203_1941_r01_cavebots/trace.jsonl` event `cf4a1aa7b6224c7fbc455d202ba8344e` at `301.68336687001283s`.
Evidence: `episodes/20261203_1941_r01_cavebots/trace.jsonl` event `e50f9142a1e44d50a8768cde35c866b4` at `301.6834510790068s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"missing_terminals": [{"episode_id": "20261203_1941_r01_cavebots", "expected": "acceptance, rejection or expiry", "id": "e33c942a0a8a42b098a5ba665cc3ef0b"}], "proposals": 71, "requests": 89, "responses": 89, "unmatched": 1}`
Evidence: `episodes/20261203_1941_r01_cavebots/trace.jsonl` event `89b4d768b9594e238be62294394965b7` at `301.684782205004s`.

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "owner_conflicts": 0}`

### R-09 — Action starvation: INSUFFICIENT_EVIDENCE
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-10 — Lifecycle ownership: INSUFFICIENT_EVIDENCE
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "cavebots": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 1325, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1480, "effective_actions": 1325, "physical_inputs": 3690, "selected_decisions": 1499}, "blarglike": {"completed_actions": 1492, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1492, "effective_actions": 1492, "physical_inputs": 2984, "selected_decisions": 1493}, "cavebots": {"completed_actions": 1085, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1466, "effective_actions": 1085, "physical_inputs": 5929, "selected_decisions": 1499}, "off_line": {"completed_actions": 936, "completed_without_physical_dispatch": 0, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 936, "effective_actions": 936, "physical_inputs": 4781, "selected_decisions": 1477}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5996 of 5996 eligible samples. 0 violated the rule.
Value: `{"eligible": 5996, "verified": 5996}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 69 of 69 eligible samples. 0 violated the rule.
Value: `{"eligible": 69, "verified": 69}`

### F6-03 — Macro horizon: PASS
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 4 of 4 eligible samples. 0 violated the rule.
Value: `{"eligible": 4, "verified": 4}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2587 of 2587 eligible samples. 0 violated the rule.
Value: `{"eligible": 2587, "verified": 2587}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 10}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 86, "games": {"asteroid_capitalist": {"count": 24, "median_s": 6.4275695, "p95_s": 19.814682}, "blarglike": {"count": 15, "median_s": 5.467729, "p95_s": 41.327339}, "cavebots": {"count": 21, "median_s": 6.999874, "p95_s": 26.738382}, "off_line": {"count": 26, "median_s": 5.2529615, "p95_s": 20.330585}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: FAIL
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": ["evidence/frame_00000005.jpg", "evidence/frame_00000007.jpg", "evidence/frame_00000008.jpg", "evidence/frame_00000010.jpg", "evidence/frame_00000012.jpg", "evidence/frame_00000013.jpg", "evidence/frame_00000015.jpg", "evidence/frame_00000017.jpg", "evidence/frame_00000019.jpg", "evidence/frame_00000021.jpg", "evidence/frame_00000022.jpg", "evidence/frame_00000024.jpg"], "inspected": 5996, "missing_or_invalid": 5596}`
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `a563e996e3214a619a62cc77c27f517f` at `1.1325759390019812s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `48efc1674a2d42c287e7027dafaf5b33` at `1.3447222309769131s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `d5a62a6c5d844ae89bd19ac2e5c53f48` at `1.525952084979508s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `58550c724d0c4d3f8e0c986ef6538f66` at `1.7282981969765387s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `9ecb5956b33841d1bbf198fde0240127` at `1.9262041479814798s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `64728408a2054b6d99661464bcaf2bc0` at `2.1282145789882634s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `c7908bb00bfe418589d4cd89062b037a` at `2.3280773159931414s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `d882cc5c6cde44e3afd654fcb66e4e62` at `2.5282767549797427s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `e2e3c923446b4afea0272a75956fdece` at `2.733796998974867s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `426c5c275ce5473fb27e6daad60ca355` at `2.929930059995968s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `74f01218e69949f598f99fe298d3b548` at `3.1431067369994707s`.
Evidence: `episodes/20261203_1941_r01_asteroid_capitalist/trace.jsonl` event `35f4f257044245eaab9945f1930a931f` at `3.329743567999685s`.

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {"20261203_1941_r01_asteroid_capitalist": 22.321446852001827, "20261203_1941_r01_blarglike": 35.921526057994924, "20261203_1941_r01_cavebots": 28.66533854501904, "20261203_1941_r01_off_line": 28.7647609859996}}`

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.500; success >= 0.200 after 3 attempts).
Value: `{"asteroid_capitalist": {"fraction": 1.0, "lifecycle_s": 299.6001, "observed_s": 299.6001}, "blarglike": {"fraction": 0.9953284519505782, "lifecycle_s": 299.6009, "observed_s": 298.2013}, "cavebots": {"fraction": 1.0, "lifecycle_s": 299.6101, "observed_s": 299.6101}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.60179999999997, "observed_s": 0}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: off_line: exhausted 295.402/299.602s=0.986 > 0.250 (duration branch)
Value: `{"asteroid_capitalist": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6001, "observed_s": 0, "program_success_warning": false}, "blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6009, "observed_s": 0, "program_success_warning": false}, "cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6101, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": true, "fraction": 0.9859820601878895, "lifecycle_s": 299.60179999999997, "observed_s": 295.402, "program_success_warning": false}}`
Evidence: `None` event `None` at `Nones`.

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 9, "cues": 10, "unattributed": 9, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"20261203_1941_r01_asteroid_capitalist": 22.321446852001827, "20261203_1941_r01_blarglike": 35.921526057994924, "20261203_1941_r01_cavebots": 28.66533854501904, "20261203_1941_r01_off_line": 28.7647609859996}`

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
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 1191}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Covered | F1-01 | PASS |
| F1-02 | Objective updates preserve provenance | Unimplemented | — | — |
| F1-03 | Objective consistency across strategy updates | Unimplemented | — | — |
| F1-04 | Intermediate objectives have observable completion criteria | Unimplemented | — | — |
| F1-05 | Objective changes have supporting evidence | Unimplemented | — | — |
| F1-06 | Completed or obsolete objectives are retired appropriately | Unimplemented | — | — |
| F2-01 | Screenshot availability and integrity | Covered | F2-01 | FAIL |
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
| F6-03 | Macro timing and execution horizon | Partial | F6-03 | PASS |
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


