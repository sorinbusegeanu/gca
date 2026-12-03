# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.2", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: FAIL
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 0/4.
Value: `{"covered": [], "missing": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": [], "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.1d-run2"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 24, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 5, "instrumentation_overhead_s": 0.00020578602561727166, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 2390, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 5, "instrumentation_overhead_s": 0.000174759014043957, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 2194, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 5, "instrumentation_overhead_s": 0.00022069402621127665, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 2421, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 5, "instrumentation_overhead_s": 0.00020481494721025229, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 2215, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: INSUFFICIENT_EVIDENCE
Expected: Capture latency stays within the configured threshold.
Observed: No matching trace or benchmark latency samples.
Value: `{"count": 0, "mean_s": null, "p95_s": null, "threshold_s": 0.5}`

### R-02 — Decision latency: INSUFFICIENT_EVIDENCE
Expected: Decision latency stays within the configured threshold.
Observed: No matching trace or benchmark latency samples.
Value: `{"count": 0, "mean_s": null, "p95_s": null, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: INSUFFICIENT_EVIDENCE
Expected: Observation-to-action latency stays within the configured threshold.
Observed: No matching trace or benchmark latency samples.
Value: `{"count": 0, "mean_s": null, "p95_s": null, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attribution": [], "count": 0}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 4, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: INSUFFICIENT_EVIDENCE
Expected: Model inference and response parsing complete successfully.
Observed: No inference lifecycle evidence.
Value: `{"failed_requests": 0, "parse_failures": 0}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: INSUFFICIENT_EVIDENCE
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Lifecycle evidence not available.
Value: `{"missing_terminals": [], "proposals": 0, "requests": 0, "responses": 0, "unmatched": 0}`

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input ownership evidence unavailable.
Value: `{"held_at_end": {}, "owner_conflicts": 0}`

### R-09 — Action starvation: INSUFFICIENT_EVIDENCE
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-10 — Lifecycle ownership: INSUFFICIENT_EVIDENCE
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 0, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 0, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 0, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 0, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: INSUFFICIENT_EVIDENCE
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": null, "completed_without_physical_dispatch": null, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 0, "physical_inputs": null, "selected_decisions": 0}, "blarglike": {"completed_actions": null, "completed_without_physical_dispatch": null, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 0, "physical_inputs": null, "selected_decisions": 0}, "cavebots": {"completed_actions": null, "completed_without_physical_dispatch": null, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 0, "physical_inputs": null, "selected_decisions": 0}, "off_line": {"completed_actions": null, "completed_without_physical_dispatch": null, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 0, "physical_inputs": null, "selected_decisions": 0}}`

### F2-02 — Screenshot freshness: INSUFFICIENT_EVIDENCE
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F5-03 — Proposal freshness: INSUFFICIENT_EVIDENCE
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-03 — Macro horizon: INSUFFICIENT_EVIDENCE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: INSUFFICIENT_EVIDENCE
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F9-04 — Rejection penalty attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: INSUFFICIENT_EVIDENCE
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 0}`

### M-05 — Inference latency outliers: INSUFFICIENT_EVIDENCE
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 0, "games": {}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: INSUFFICIENT_EVIDENCE
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.500; success >= 0.200 after 3 attempts).
Value: `{}`

### E-02 — Recovery exhaustion: INSUFFICIENT_EVIDENCE
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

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
Value: `{"aligned": [], "directional_agreement": null, "horizon_s": 15.0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "pairs": 0, "reward_events": 0, "score_samples": 3}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Not applicable | F1-01 | NOT_APPLICABLE |
| F1-02 | Objective updates preserve provenance | Unimplemented | — | — |
| F1-03 | Objective consistency across strategy updates | Unimplemented | — | — |
| F1-04 | Intermediate objectives have observable completion criteria | Unimplemented | — | — |
| F1-05 | Objective changes have supporting evidence | Unimplemented | — | — |
| F1-06 | Completed or obsolete objectives are retired appropriately | Unimplemented | — | — |
| F2-01 | Screenshot availability and integrity | Missing evidence | F2-01 | INSUFFICIENT_EVIDENCE |
| F2-02 | Screenshot freshness at decision time | Missing evidence | F2-02 | INSUFFICIENT_EVIDENCE |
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
| F5-03 | Strategic proposal freshness | Missing evidence | F5-03 | INSUFFICIENT_EVIDENCE |
| F5-04 | Strategic proposal applicability | Unimplemented | — | — |
| F5-05 | Strategy lifetime and premature replacement | Unimplemented | — | — |
| F5-06 | Objective and strategy churn | Unimplemented | — | — |
| F5-07 | Guidance references valid action candidates | Unimplemented | — | — |
| F5-08 | Expected outcomes are subsequently assessed | Unimplemented | — | — |
| F5-09 | Actual influence of strategic guidance | Unimplemented | — | — |
| F5-10 | Strategy continuation, replacement and recovery effectiveness | Unimplemented | — | — |
| F6-01 | Macro response contract validity | Unimplemented | — | — |
| F6-02 | Macro compilation correctness | Unimplemented | — | — |
| F6-03 | Macro timing and execution horizon | Missing evidence | F6-03 | INSUFFICIENT_EVIDENCE |
| F6-04 | Macro activation and rejection reasons | Missing evidence | F6-04 | INSUFFICIENT_EVIDENCE |
| F6-05 | Macro completion and interruption consistency | Missing evidence | R-07 | INSUFFICIENT_EVIDENCE |
| F6-06 | Generated-controller source validation | Unimplemented | — | — |
| F6-07 | Generated-controller activation and initialization | Unimplemented | — | — |
| F6-08 | Controller action validity and applicability | Unimplemented | — | — |
| F6-09 | Controller failure, termination and fallback | Unimplemented | — | — |
| F6-10 | Actual controller utilization and gameplay contribution | Unimplemented | — | — |
| F7-01 | Decision cadence against the 200 ms target | Partial | R-04 | PASS |
| F7-02 | Missed decision boundaries and scheduling gaps | Covered | R-04 | PASS |
| F7-03 | Screenshot capture latency | Missing evidence | R-01 | INSUFFICIENT_EVIDENCE |
| F7-04 | Decision computation latency | Missing evidence | R-02 | INSUFFICIENT_EVIDENCE |
| F7-05 | Observation-to-action latency | Missing evidence | R-03 | INSUFFICIENT_EVIDENCE |
| F7-06 | Exclusive execution ownership | Missing evidence | R-08 | INSUFFICIENT_EVIDENCE |
| F7-07 | Intended versus dispatched input consistency | Missing evidence | F7-07 | INSUFFICIENT_EVIDENCE |
| F7-08 | Execution completion and cancellation | Missing evidence | R-07 | INSUFFICIENT_EVIDENCE |
| F7-09 | Key and mouse release correctness | Missing evidence | R-08 | INSUFFICIENT_EVIDENCE |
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
| F9-04 | Penalty applicability and contextual consistency | Missing evidence | F9-04 | INSUFFICIENT_EVIDENCE |
| F9-05 | Penalty effectiveness against objective progress | Unimplemented | — | — |
| F9-06 | Exploration and exploitation balance | Unimplemented | — | — |
| F9-07 | Utilization of successful actions and strategies | Unimplemented | — | — |
| F9-08 | Behavioural improvement over the episode | Unimplemented | — | — |
| M-01 | Model request and response completeness | Missing evidence | R-07 | INSUFFICIENT_EVIDENCE |
| M-02 | Response contract and schema validity | Missing evidence | R-06 | INSUFFICIENT_EVIDENCE |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Missing evidence | R-06 | INSUFFICIENT_EVIDENCE |
| M-05 | Inference latency and latency outliers | Missing evidence | M-05 | INSUFFICIENT_EVIDENCE |
| M-06 | Context budget utilization | Unimplemented | — | — |
| M-07 | Redundant prompts, screenshots and history | Unimplemented | — | — |
| M-08 | Useful proposal generation relative to inference workload | Unimplemented | — | — |
| T-01 | Trace schema and required fields | Covered | T-01 | PASS |
| T-02 | Event ID uniqueness | Covered | T-02 | PASS |
| T-03 | Event sequence integrity | Covered | T-02 | PASS |
| T-04 | Timestamp consistency | Unimplemented | — | — |
| T-05 | Correlation ID and reference integrity | Unimplemented | — | — |
| T-06 | Request, proposal and execution lifecycle reconciliation | Missing evidence | R-07 | INSUFFICIENT_EVIDENCE |
| T-07 | Trace drops, persistence errors and completeness | Partial | T-03 | PASS |
| T-08 | Consistency between traces and reported aggregate metrics | Missing evidence | R-12 | INSUFFICIENT_EVIDENCE |
| B-01 | Benchmark configuration matches declared protocol | Covered | B-01 | PASS |
| B-02 | Game and episode coverage | Covered | B-02 | FAIL |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


