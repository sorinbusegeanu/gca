# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.0-corrected", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.1352066941850545, "errors": [], "expected_aggregate": 0.1352066941850545}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.0"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 39135, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 9051, "instrumentation_overhead_s": 0.2814421498696902, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 55926649, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9598, "instrumentation_overhead_s": 0.2718234318817849, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 55912788, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9686, "instrumentation_overhead_s": 0.29903601420664927, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 61941827, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 10796, "instrumentation_overhead_s": 0.19642502459464595, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 50996334, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5988, "mean_s": 0.06883434084836339, "p95_s": 0.117772, "threshold_s": 0.5}`
Evidence: `episodes/20261201_1859_r01_cavebots/trace.jsonl` event `99d36755d45e4f24a6ee6604cbd415d5` at `1.3112s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5988, "mean_s": 0.030621993486973947, "p95_s": 0.042971, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5402, "mean_s": 0.2007567688757715, "p95_s": 0.2147632119958871, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 8 decision boundaries were missed.
Value: `8`
Evidence: `episodes/20261201_1859_r01_cavebots/trace.jsonl` event `9374a9e859914605b2583083ed833e88` at `1.4018482600004063s`.
Evidence: `episodes/20261201_1859_r01_cavebots/trace.jsonl` event `451308d866744b0fbac67d93b6781f89` at `225.80218245000287s`.
Evidence: `episodes/20261201_1859_r01_cavebots/trace.jsonl` event `4d7ca23362d440a6aa31c6da4c81c578` at `229.0016959400018s`.
Evidence: `episodes/20261201_1859_r01_cavebots/trace.jsonl` event `49c10db24ff046f7a72f6ddf62db23f2` at `235.81783203899977s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 5, "parse_failures": 0}`
Evidence: `episodes/20261201_1859_r01_blarglike/trace.jsonl` event `b472b059ef2e4ae69604c8c6612cbc60` at `300.45037687799777s`.
Evidence: `episodes/20261201_1859_r01_cavebots/trace.jsonl` event `f8b5d2d8d5af479db2ca60cb18b02667` at `300.30994695499976s`.
Evidence: `episodes/20261201_1859_r01_off_line/trace.jsonl` event `d53c2366a3654e219f32f40e4c8c4f4d` at `300.32945189900056s`.
Evidence: `episodes/20261201_1859_r01_off_line/trace.jsonl` event `8e6d96ca0ef34fdea997957a0534f780` at `300.32963555400056s`.
Evidence: `episodes/20261201_1859_r01_off_line/trace.jsonl` event `5e14622ab9c94981b77a762ad8cdb750` at `300.32965305700054s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"proposals": 48, "requests": 57, "responses": 57, "unmatched": 3}`
Evidence: `episodes/20261201_1859_r01_asteroid_capitalist/trace.jsonl` event `54f5ff9f45594716a4ecb770d81b5fc1` at `300.5728711860065s`.
Evidence: `episodes/20261201_1859_r01_cavebots/trace.jsonl` event `edff41098c77440cb63460d03c82453e` at `300.3103799080054s`.
Evidence: `episodes/20261201_1859_r01_blarglike/trace.jsonl` event `20447ab4e95248368ba2fa3283c8463a` at `300.45103636600106s`.

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input events exist, but explicit ownership/cleanup evidence is incomplete.
Value: `{"held_at_end": {}, "owner_conflicts": 0}`

## Codex Investigation

Configuration validity is recorded as valid, and the reference is marked compatible; this is a controlled comparison. Aggregate normalized score fell from 0.150060 to 0.135207 (-0.014853). Per-game scores as recorded: asteroid_capitalist 0.093750 versus 0.111111; blarglike 0.002220 versus 0.002220; cavebots 0.433333 versus 0.476667; off_line 0.011524 versus 0.010243. Coverage was 4/4, with zero recorded execution errors and decision timeouts. Confirmed gameplay defect: off_line remained at its title screen at 150s despite instructions to press Space; inputs were dominated by arrows and Space appeared only in 22 short key events. The coach recognized the unstarted state, but this did not produce a successful start. Confirmed performance regression: asteroid_capitalist and cavebots scored below the compatible run; blarglike matched and off_line improved slightly. These single-run differences do not establish cause. Cavebots missed 8 decision boundaries versus 9 in the historical trace, so this is not a new regression. ABTI’s five R-06 parsing failures occurred after episode expiry, at roughly 300.31–300.45s, and state “V7 response fields do not match the coaching contract.” They indicate a response-contract/lifecycle issue, but the available trace does not show these failures affecting active gameplay. R-07 also reports three unmatched lifecycle records; examples include responses/proposals recorded after the 300s episode limit. The benchmark summary reports 57 model calls, mean decision latency 0.031s, and zero execution errors; strategic responses are background work and often take tens of seconds, so they should not be confused with per-step decision latency.

## Investigation status: Limited

- The WebM recordings were present but not decoded; I inspected screenshots from each game instead.
- Evaluator scores are diagnostic only. No claim here treats them as information available to the gameplay agent.
- This is a single run per configuration; score differences are controlled comparisons, not proof of causality.

## Analysis quality and limits

Read the corrected artifact set and the single listed historical directory directly by absolute path. Inspected bounded trace evidence, evaluator-side score progression, observations and screenshots for every game, actual input logs, and model request/response samples; inspected relevant source functions. No source or artifacts were modified, and no gameplay was run. Screenshot evidence was directly viewed; WebM contents were not decoded. Evaluator-side state is used only for diagnosis and was not treated as gameplay-agent input. The trace’s final score can differ from best score, so comparisons preserve the benchmark’s recorded best/raw and normalized values.
