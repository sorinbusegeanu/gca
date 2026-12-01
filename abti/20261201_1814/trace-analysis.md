# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.0", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.15006020286338712, "errors": [], "expected_aggregate": 0.15006020286338712}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V7.1"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V7.1"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 38548, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 9276, "instrumentation_overhead_s": 0.2851029769262823, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 57861937, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9634, "instrumentation_overhead_s": 0.2699086717693717, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 56754458, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9284, "instrumentation_overhead_s": 0.29610874011268606, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 59124631, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 10350, "instrumentation_overhead_s": 0.19017788396740798, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 49771097, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5987, "mean_s": 0.06834751411391349, "p95_s": 0.121876, "threshold_s": 0.5}`
Evidence: `episodes/20261201_1814_r01_cavebots/trace.jsonl` event `dea1e278c5d448ff9d158a9640510f22` at `1.2846s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5987, "mean_s": 0.030502868882578922, "p95_s": 0.042943, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5243, "mean_s": 0.20066933169424062, "p95_s": 0.2134169880009722, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 9 decision boundaries were missed.
Value: `9`
Evidence: `episodes/20261201_1814_r01_blarglike/trace.jsonl` event `2b692de460ed4e85ad579fb9e8f3f8c2` at `1.600604249000753s`.
Evidence: `episodes/20261201_1814_r01_cavebots/trace.jsonl` event `ed78eb2633d346ab98dd6e37eabb440f` at `1.4009364260018629s`.
Evidence: `episodes/20261201_1814_r01_cavebots/trace.jsonl` event `f7a7680b2c8a47b29c52660ed4c49656` at `200.60062872599883s`.
Evidence: `episodes/20261201_1814_r01_cavebots/trace.jsonl` event `6d74e7bfce034855977a823d260c6847` at `220.0004711239999s`.
Evidence: `episodes/20261201_1814_r01_cavebots/trace.jsonl` event `a3e338f68e1340e0a141ac65fda5c26b` at `273.002966277003s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 8, "parse_failures": 0}`
Evidence: `episodes/20261201_1814_r01_asteroid_capitalist/trace.jsonl` event `27c56a87ca6c4e79956cdbd04a80bc70` at `300.58502769799816s`.
Evidence: `episodes/20261201_1814_r01_asteroid_capitalist/trace.jsonl` event `f0eb0d9d6e824ef9ba646edb9f80e74f` at `300.58527297899855s`.
Evidence: `episodes/20261201_1814_r01_blarglike/trace.jsonl` event `c4eb83fb158f40fe95a7e33bb5e1f430` at `300.4372007460006s`.
Evidence: `episodes/20261201_1814_r01_blarglike/trace.jsonl` event `998dfd27ca9b418bbec3d1887a926bc7` at `300.437241843003s`.
Evidence: `episodes/20261201_1814_r01_blarglike/trace.jsonl` event `4795cd97947e4c2ab28a8f4aa6374738` at `300.43726230200264s`.
Evidence: `episodes/20261201_1814_r01_off_line/trace.jsonl` event `3d1302ed47e04fe888df6ddd30efc7a8` at `300.3249946509968s`.
Evidence: `episodes/20261201_1814_r01_off_line/trace.jsonl` event `416765a4e2bc47a1a765bc295c35cc58` at `300.3250139669981s`.
Evidence: `episodes/20261201_1814_r01_off_line/trace.jsonl` event `6bf32e99ce2c45f1bf962503954bf5d2` at `300.3250324219989s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"proposals": 49, "requests": 62, "responses": 62, "unmatched": 1}`
Evidence: `episodes/20261201_1814_r01_cavebots/trace.jsonl` event `b037926fe085418ebfed6278638fcd5b` at `300.3239213380002s`.

### R-08 — Input ownership and cleanup: WARNING
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Inputs remained held at the end of recorded trace.
Value: `{"held_at_end": {"20261201_1814_r01_cavebots": ["ArrowRight"]}, "owner_conflicts": 0}`

## Codex Investigation

Configuration is valid, with 4/4 scored episodes under the stated 300-second, seed-67 protocol. Both supplied V7.1 references have compatible=true, so both are controlled comparisons. The aggregate 0.150060 is +0.086313 against 0.063747 and +0.021190 against 0.128870; scores remain as recorded. Per-game normalized scores: asteroid_capitalist 0.111111, blarglike 0.002220, cavebots 0.476667, off_line 0.010243. The aggregate improvement over both references is led by Cavebots and Asteroid Capitalist; Blarglike and off_line remain near zero. Blarglike's inspected frame shows mission success but only score 3. Off_line is confirmed still on its start screen at 200s, with score 1 and best 8; its Space macro appears only at 63s. This points to an observed failure to establish or maintain the game-start phase, though the precise cause of the macro's ineffectiveness is not established. Cavebots reaches 285 survival points but has no victory by the final sample; the inspected mid-run frame does not show a developed base. Asteroid Capitalist is visibly active at 200s, but progress is limited relative to its reference value of 5760. ABTI warnings include one screenshot latency over 0.5s, nine missed decision boundaries, eight inference failures/cancellations, one unmatched lifecycle item, and ArrowRight held at Cavebots episode end. The failure count includes cancellation classifications, so it should not be read as eight gameplay-impacting model errors without lifecycle-level review. No execution errors or decision timeouts were recorded. Confirmed findings are the visible states, scores and telemetry above; causal links between the warnings and low scores remain hypotheses.

## Investigation status: Limited

- Inspected bounded trace samples and representative screenshots, not every trace event or every frame of each recording.
- Historical references were checked for their saved configuration/results and bounded trace windows. Scores and compatibility are reported as recorded; no gameplay was rerun.
- Evaluator-side scores are diagnostic only and were not available to the gameplay agent.

## Analysis quality and limits

Read-only investigation only; no gameplay run and no writes. Representative screenshots were opened for all four games, bounded trace windows and related request/response, input, action and evaluator state logs were read, and the four saved videos were confirmed present and readable by file metadata. References' saved configs/results and bounded traces were inspected directly. Recommendations distinguish observed defects from causal hypotheses and include test and measurable acceptance criteria.
