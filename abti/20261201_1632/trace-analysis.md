# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V7.1", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.06374651290558743, "errors": [], "expected_aggregate": 0.06374651290558743}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.0"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V7.1"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 36071, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 8938, "instrumentation_overhead_s": 0.27467236087977653, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 52174492, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9706, "instrumentation_overhead_s": 0.2780149971804349, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 49441496, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 9570, "instrumentation_overhead_s": 0.3156043038070493, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 53293557, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 7853, "instrumentation_overhead_s": 0.19767096896248404, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 40031686, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5990, "mean_s": 0.06557293772954925, "p95_s": 0.11659, "threshold_s": 0.5}`
Evidence: `episodes/20261201_1632_r01_cavebots/trace.jsonl` event `fea1732dd9b54d858a5356a673aa512b` at `1.2978s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5990, "mean_s": 0.030464040233722872, "p95_s": 0.042903, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4480, "mean_s": 0.20080774745357285, "p95_s": 0.21232987900293665, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 6 decision boundaries were missed.
Value: `6`
Evidence: `episodes/20261201_1632_r01_cavebots/trace.jsonl` event `003b604e34eb4a058e49d845d33162f0` at `1.4003007889987202s`.
Evidence: `episodes/20261201_1632_r01_cavebots/trace.jsonl` event `a9263e0b64834c8fb8da54ab3608aef5` at `69.00105195499782s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 24, "parse_failures": 0}`
Evidence: `episodes/20261201_1632_r01_asteroid_capitalist/trace.jsonl` event `66356d0481794f85828929934c4a58cf` at `300.6087819919994s`.
Evidence: `episodes/20261201_1632_r01_asteroid_capitalist/trace.jsonl` event `5bf0f9bb73664c329cd23fe4880d47ad` at `300.60882767699877s`.
Evidence: `episodes/20261201_1632_r01_asteroid_capitalist/trace.jsonl` event `df78fba72161449b87a90848892201e5` at `300.608849829001s`.
Evidence: `episodes/20261201_1632_r01_asteroid_capitalist/trace.jsonl` event `1be605abe44b45f68e585184ab3b9e2b` at `300.60887198099954s`.
Evidence: `episodes/20261201_1632_r01_asteroid_capitalist/trace.jsonl` event `4e74addf7dab4b1a83e648e878f1097d` at `300.6088946029995s`.
Evidence: `episodes/20261201_1632_r01_asteroid_capitalist/trace.jsonl` event `98e306b1b8f445268873001fe4511b68` at `300.6090033569999s`.
Evidence: `episodes/20261201_1632_r01_asteroid_capitalist/trace.jsonl` event `f05c6d52b30948a0894a1bb705f314a4` at `300.60915106500033s`.
Evidence: `episodes/20261201_1632_r01_asteroid_capitalist/trace.jsonl` event `806824f518a34a7fbeb23f19af5c7bd4` at `300.609189376999s`.
Evidence: `episodes/20261201_1632_r01_blarglike/trace.jsonl` event `ed5a1c2f3c1f4798a29f59ab7ca82a84` at `300.4413215049972s`.
Evidence: `episodes/20261201_1632_r01_blarglike/trace.jsonl` event `552b82c657fc467995fffd0cacd68ecc` at `300.4413679529971s`.
Evidence: `episodes/20261201_1632_r01_blarglike/trace.jsonl` event `f009431bbefe4dd081e2e80baa5b276f` at `300.44144151100045s`.
Evidence: `episodes/20261201_1632_r01_blarglike/trace.jsonl` event `6c844afa3a224136b0e61e705064d8f4` at `300.441738608999s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"proposals": 83, "requests": 109, "responses": 109, "unmatched": 5}`
Evidence: `episodes/20261201_1632_r01_asteroid_capitalist/trace.jsonl` event `24c46c5eacd24540830d138b858195c5` at `300.6091969609988s`.
Evidence: `episodes/20261201_1632_r01_cavebots/trace.jsonl` event `b449c9919c0644efa245fc88e0419d7f` at `300.3280106409984s`.
Evidence: `episodes/20261201_1632_r01_cavebots/trace.jsonl` event `a346b056e0214fe5895901eca868a768` at `300.32810959799826s`.
Evidence: `episodes/20261201_1632_r01_cavebots/trace.jsonl` event `561a07d2f77f4a968ee86303405ac040` at `300.32812176099833s`.
Evidence: `episodes/20261201_1632_r01_blarglike/trace.jsonl` event `062b460c7927430bbd6d8d2b378aa469` at `300.4425444419976s`.

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input events exist, but explicit ownership/cleanup evidence is incomplete.
Value: `{"held_at_end": {}, "owner_conflicts": 0}`

## Codex Investigation

The supplied configuration_validity is valid, and both references’ deterministic compatible fields are true, so both are controlled comparisons. The run completed four 300-second episodes with 4/4 scoring coverage; recorded unweighted aggregate is 0.063747. Relative to compatible V8.0 (0.080851), this run is lower by 0.017104; relative to compatible V7.1 (0.128870), it is lower by 0.065123. Scores are preserved as recorded: current normalized scores are asteroid_capitalist 0.03646, blarglike 0.00111, cavebots 0.20333, off_line 0.01408. The per-game losses versus V8.0 occur in asteroid_capitalist (210 vs 320 raw), blarglike (2 vs 3), and cavebots (122 configured result; trace best 121 vs 154); off_line improves (11 vs 7). Versus V7.1, asteroid_capitalist and off_line fall sharply, cavebots is lower, and blarglike is unchanged. The cavebots configured raw score 122 differs from the sampled trace best of 121; this investigation preserves both records and cannot resolve that discrepancy from the bounded inspection. Confirmed gameplay defects: CaveBots spends at least the sampled early window on its Credits screen after actions aimed at the previous PLAY location; Off Line remains on its title screen at sampled observation 51 despite the visible Space start instruction and early arrow-key inputs. For asteroid_capitalist, the viewed sample shows the player far from a large enemy cluster and no score; this is an observation, not proof of a persistent strategic defect. Blarglike’s viewed sample shows battery 9/50 and only one point by the sampled moment, while the final recorded best is 2. Runtime is otherwise stable by the supplied report: zero execution errors and decision timeouts, but warnings remain for one invalid/over-threshold screenshot sample, six missed decision boundaries, 24 failed model requests, five unmatched lifecycle records, and insufficient explicit input ownership/cleanup evidence. The 24 failed requests appear at episode termination in the provided examples, so their gameplay impact is unestablished. The early CaveBots capture delay is a concrete outlier candidate; other impact from missed boundaries and failed requests is not established by the samples.

## Investigation status: Limited

- Inspected bounded samples from each game’s traces, observations, inputs, model requests and responses, plus evaluator score progression; did not inspect every event or every screenshot.
- Viewed a representative screenshot for each game. The saved WebM recordings were not reviewed.
- Evaluator-only scores are diagnostic evidence and were not available to the gameplay agent.

## Analysis quality and limits

Read-only inspection used the repository root and absolute artifact/reference paths; no gameplay was run and no source or artifact was modified. The score comparisons use the supplied validity and compatibility determinations. I reviewed representative screenshots and bounded JSONL samples for every game, plus reference result/config files and per-game final score samples. The saved videos were not watched and the traces were not exhaustively audited, so findings are limited to the cited evidence.
