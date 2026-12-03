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
Value: `{"aggregate": 0.08085121154171973, "errors": [], "expected_aggregate": 0.08085121154171973}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V7.1"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 39295, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 9308, "instrumentation_overhead_s": 0.29248456688947044, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 58425790, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9628, "instrumentation_overhead_s": 0.2786254841485061, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 56405238, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9468, "instrumentation_overhead_s": 0.30789168814226286, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 59116738, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 10887, "instrumentation_overhead_s": 0.1981710620711965, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 52006779, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5989, "mean_s": 0.0681082893638337, "p95_s": 0.119503, "threshold_s": 0.5}`
Evidence: `episodes/20261201_1651_r01_cavebots/trace.jsonl` event `b530c3d24dbc4d2097b90cb1125afaeb` at `1.3051s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5989, "mean_s": 0.030751236600434127, "p95_s": 0.04325, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5361, "mean_s": 0.20074289792165068, "p95_s": 0.21311962599793333, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 7 decision boundaries were missed.
Value: `7`
Evidence: `episodes/20261201_1651_r01_cavebots/trace.jsonl` event `b53a68b77e7e4abe9c1d3c37d0f0fd62` at `1.4003645630000392s`.
Evidence: `episodes/20261201_1651_r01_cavebots/trace.jsonl` event `725ed4700d934b2888216bff9f50fc56` at `17.01726799700191s`.
Evidence: `episodes/20261201_1651_r01_cavebots/trace.jsonl` event `0b1d23d2de8249898446bfaa4f46c549` at `242.200802637999s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 5, "parse_failures": 0}`
Evidence: `episodes/20261201_1651_r01_asteroid_capitalist/trace.jsonl` event `b55a9287035545b5b13a766c54a02e29` at `300.61138947400104s`.
Evidence: `episodes/20261201_1651_r01_blarglike/trace.jsonl` event `0a30103ccfdd42a88f21b066b5a21d51` at `300.4380272620001s`.
Evidence: `episodes/20261201_1651_r01_blarglike/trace.jsonl` event `6d2ededb5112450bafa4116b06ceaa43` at `300.43807129500055s`.
Evidence: `episodes/20261201_1651_r01_blarglike/trace.jsonl` event `2213c53c71374f4397f84e76a8ed3db5` at `300.4380927250022s`.
Evidence: `episodes/20261201_1651_r01_off_line/trace.jsonl` event `8cbf5e684ebf4683b6111f890f26c904` at `300.3290785089994s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"proposals": 53, "requests": 63, "responses": 63, "unmatched": 4}`
Evidence: `episodes/20261201_1651_r01_asteroid_capitalist/trace.jsonl` event `b0abf3ac67364ff39acca8688282317d` at `300.6114165750005s`.
Evidence: `episodes/20261201_1651_r01_cavebots/trace.jsonl` event `7b889538973c4520b9ffed244cd64568` at `300.32866904299954s`.
Evidence: `episodes/20261201_1651_r01_cavebots/trace.jsonl` event `9e59d81e8e7a46f98e11fdc051213e12` at `300.32880962700074s`.
Evidence: `episodes/20261201_1651_r01_cavebots/trace.jsonl` event `0679002a7f454393bd8ad274477880df` at `300.32882318299744s`.

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input events exist, but explicit ownership/cleanup evidence is incomplete.
Value: `{"held_at_end": {}, "owner_conflicts": 0}`

## Codex Investigation

The run is complete and configuration-valid. V7.1 is marked compatible, so the recorded aggregate comparison is controlled: V8.0 scores 0.080851 versus V7.1 0.12887, a decline of 0.048019. Per-game normalized scores are asteroid_capitalist 0.05556 versus 0.15104, blarglike 0.00222 versus 0.00111, cavebots 0.25667 versus 0.25833, and off_line 0.00896 versus 0.10499. The clearest gameplay-impact finding is off_line: its midpoint screenshot shows a title screen with zero battery and score 2; directional inputs continue around that point. This is consistent with early failure followed by ineffective play, although the sampled evidence does not identify the precise causal input or state transition. Asteroid Capitalist also regressed substantially; the midpoint view shows a crowded field and the final score sample has current score 0 and best 320, but this does not establish why performance fell. Cavebots is nearly unchanged in normalized score; its midpoint view suggests limited construction in that view, but the final evaluator score reaches 154, so construction should be treated as a hypothesis to investigate, not a confirmed failure. Blarglike improved slightly; its midpoint screenshot shows some progress, and should not be grouped with the regressions. The artifact report records 7 missed decision boundaries, one screenshot capture over the 0.5 s threshold (Cavebots at 1.3051 s), 5 failed/cancelled inference requests, and 4 unmatched lifecycle records. The request/response files and trace samples were inspected; episode-end cancellation is explicitly present in inference lifecycle records, so at least some cancellations are expected cleanup, not proven runtime faults. The benchmark reports 0 execution errors and 0 decision timeouts. V8.0 macros were accepted and completed, but their mean duration was 0.074 s against a 5 s configured horizon; this means accepted macros were very short, not that they failed to complete.

## Investigation status: Limited

- I inspected representative screenshots and bounded JSONL evidence for each game; I did not visually review the full recordings.
- The V8.0 source tree was dirty during the run. These findings apply to the recorded run and its captured configuration, not necessarily to the current checkout.
- Evaluator-only score readings are diagnostic evidence only; they were not available to the gameplay agent.

## Analysis quality and limits

Inspected the current V8.0 and listed V7.1 directories directly, including configuration/results, bounded trace sections, observations, inputs, model requests/responses, and representative screenshots for all four games. Also read source functions named above. The screenshots were opened directly; the video.webm files were not decoded or visually reviewed. Reference compatibility follows the recorded compatible field, and scores are preserved as recorded. No source or artifact files were modified, and no gameplay was run.
